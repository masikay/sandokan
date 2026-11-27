#!/usr/bin/env python3
"""Validate .scn files (format v2).

Checks: balanced @choice/@end_choice and @if/@end_if blocks, valid condition
syntax, known effect verbs and arguments, known variable names (declared in the
file or listed in a variable registry), no TODO left, balanced quotes.

Usage: scn_check.py [--vars story/variabili.md] FILE.scn [FILE2.scn ...]
"""
import argparse
import re
import sys

import scn_expr

PEOPLE = scn_expr.PEOPLE
FACTIONS = scn_expr.FACTIONS
VERBS = {"set", "flag", "relation", "mood", "debt", "count", "reset"}
SIGNED = r"[+-]\d+"


def load_registry(path):
    """Variable names found in the variable document: bold UPPER_CASE tokens."""
    names = set()
    if not path:
        return None
    with open(path, encoding="utf-8") as f:
        for line in f:
            for m in re.finditer(r"\*\*([A-Z][A-Z0-9_]{2,})\*\*", line):
                names.add(m.group(1))
    return names


def check(path, registry):
    errors = []
    declared = set()
    used = []  # (line number, name)
    stack = []  # entries: (kind, line, has_else)
    open_choice = None
    lines = open(path, encoding="utf-8").read().splitlines()

    # First pass: declarations made by the file itself.
    for raw in lines:
        s = raw.strip()
        m = re.match(r"^! (?:set|flag|count|reset)\s+(\S+)", s)
        if m:
            declared.add(m.group(1))
        m = re.match(r"^@choice\s+(\S+)", s)
        if m:
            declared.add(m.group(1))

    def cond(n, text):
        try:
            _, names = scn_expr.parse(text)
        except scn_expr.ExprError as e:
            errors.append((n, f"invalid condition ({e}): {text}"))
            return
        for name in names:
            used.append((n, name))

    for n, raw in enumerate(lines, 1):
        s = raw.strip()
        if "TODO" in s:
            errors.append((n, "TODO left"))
        if s.startswith("@choice "):
            if open_choice:
                errors.append((n, f"@choice {open_choice} not closed"))
            open_choice = s.split()[1]
        elif s == "@end_choice":
            if not open_choice:
                errors.append((n, "@end_choice without @choice"))
            open_choice = None

        if s.startswith("@if "):
            stack.append(("if", n, False))
            cond(n, s[4:])
        elif s.startswith("@elif "):
            if not stack or stack[-1][2]:
                errors.append((n, "@elif out of place"))
            cond(n, s[len("@elif "):])
        elif s == "@else":
            if not stack or stack[-1][2]:
                errors.append((n, "@else out of place"))
            else:
                stack[-1] = (stack[-1][0], stack[-1][1], True)
        elif s == "@end_if":
            if not stack:
                errors.append((n, "@end_if without @if"))
            else:
                stack.pop()
        elif s.startswith("@clue if=") or s.startswith("@clue if "):
            pass

        m = re.match(r'^[A-Z]\s+".*?"\s+if="(.+?)"\s+note=', s)
        if m:
            cond(n, m.group(1).replace('\\"', '"'))

        if s.startswith("!"):
            parts = s[1:].split()
            verb = parts[0] if parts else ""
            if verb not in VERBS:
                errors.append((n, f"unknown verb: {verb}"))
                continue
            if verb == "relation":
                if len(parts) != 3 or parts[1] not in PEOPLE or not re.fullmatch(SIGNED + "|0", parts[2]):
                    errors.append((n, f"invalid relation: {s}"))
            elif verb == "mood":
                if len(parts) != 3 or parts[1] not in FACTIONS or not re.fullmatch(SIGNED + "|0", parts[2]):
                    errors.append((n, f"invalid mood: {s}"))
            elif verb == "debt":
                ok = len(parts) >= 3 and re.fullmatch(r"D(1[0-8]|[1-9])", parts[1]) \
                    and parts[2] in {"open", "pay", "break", "convert", "weight"}
                if ok and parts[2] in {"open", "weight"}:
                    ok = len(parts) >= 4 and re.fullmatch(r"[+-]?\d+", parts[3]) is not None
                if not ok:
                    errors.append((n, f"invalid debt: {s}"))
            elif verb == "count":
                if len(parts) != 3 or not re.fullmatch(SIGNED, parts[2]):
                    errors.append((n, f"invalid count: {s}"))
            elif verb == "reset":
                if len(parts) != 2:
                    errors.append((n, f"invalid reset: {s}"))
            elif verb in ("set", "flag") and len(parts) < 3:
                errors.append((n, f"{verb} incomplete: {s}"))

        if '"' in s and (s.replace('\\"', "")).count('"') % 2:
            errors.append((n, "unbalanced quotes"))

    for entry in stack:
        errors.append((entry[1], "@if never closed"))
    if open_choice:
        errors.append((0, f"@choice {open_choice} never closed"))

    if registry is not None:
        known = registry | declared
        for n, name in used:
            if name not in known:
                errors.append((n, f"unknown variable: {name}"))
    return sorted(errors)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vars", default="")
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    registry = load_registry(args.vars) if args.vars else None
    bad = 0
    for path in args.files:
        errs = check(path, registry)
        for n, msg in errs:
            print(f"{path}:{n}: {msg}")
        print(f"{path}: {'OK' if not errs else str(len(errs)) + ' problems'}")
        bad += len(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
