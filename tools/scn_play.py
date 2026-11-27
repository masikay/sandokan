#!/usr/bin/env python3
"""Run a .scn file against a game state and print what the player would see.

This is a reference implementation of the format's semantics, meant to test
conditions and effects before the C++ interpreter exists.

Usage:
    scn_play.py FILE.scn [--state '{"C2_LEAD": "A"}'] [--choices '{"C5_Q1": "A"}']
                         [--trace] [--design-notes]

--state         initial variables (earlier chapters), JSON
--choices       answer for each @choice id; a missing id takes the first available option
--trace         print every effect applied
--design-notes  also print designer notes (@design_note lines)
"""
import argparse
import json
import re
import sys

import scn_expr


def new_state(initial):
    return {"vars": dict(initial), "relations": {}, "moods": {}, "debts": {}, "log": []}


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def apply_effect(st, text, trace):
    parts = text.split()
    verb = parts[0]
    if verb in ("set", "flag"):
        st["vars"][parts[1]] = parts[2]
    elif verb == "count":
        st["vars"][parts[1]] = int(st["vars"].get(parts[1], 0) or 0) + int(parts[2])
    elif verb == "reset":
        st["vars"][parts[1]] = 0
    elif verb == "relation":
        st["relations"][parts[1]] = clamp(st["relations"].get(parts[1], 0) + int(parts[2]), -2, 3)
    elif verb == "mood":
        st["moods"][parts[1]] = clamp(st["moods"].get(parts[1], 2) + int(parts[2]), 0, 4)
    elif verb == "debt":
        d = st["debts"].setdefault(parts[1], {"state": "absent", "weight": 0, "hidden": False})
        act = parts[2]
        if act == "open":
            d.update(state="open", weight=int(parts[3]), hidden="hidden" in parts)
        elif act == "pay":
            d["state"] = "paid"
        elif act == "break":
            d["state"] = "broken"
        elif act == "convert":
            d["state"] = "converted"
        elif act == "weight":
            d["weight"] = clamp(d["weight"] + int(parts[3]), 0, 3)
    if trace:
        print(f"      [effect] {text}")


class Block:
    """State of one @if chain while executing."""
    def __init__(self, parent_active, active):
        self.parent_active = parent_active
        self.active = active
        self.taken = active


def run_lines(lines, st, choices, opts):
    stack = []
    last_key = None
    i = 0

    def active():
        return all(b.active for b in stack)

    def cond(expr):
        ast, _ = scn_expr.parse(expr)
        return scn_expr.evaluate(ast, st)

    while i < len(lines):
        s = lines[i].strip()
        i += 1
        if not s:
            continue

        # Conditional structure is always processed, so blocks stay balanced.
        if s.startswith("@if "):
            pa = active()
            stack.append(Block(pa, pa and cond(s[4:])))
            continue
        if s.startswith("@elif "):
            b = stack[-1]
            b.active = b.parent_active and not b.taken and cond(s[len("@elif "):])
            b.taken = b.taken or b.active
            continue
        if s == "@else":
            b = stack[-1]
            b.active = b.parent_active and not b.taken
            b.taken = True
            continue
        if s == "@end_if":
            stack.pop()
            continue

        if not active():
            if s.startswith("@choice "):
                while i < len(lines) and lines[i].strip() != "@end_choice":
                    i += 1
                i += 1
            continue

        if s.startswith("@chapter"):
            print(f"\n######## {s[len('@chapter '):]}")
        elif s.startswith("@scene "):
            print(f"\n=== SCENE {s[len('@scene '):]}")
        elif s.startswith("@location "):
            print(f"[{s[len('@location '):]}]")
        elif s.startswith("@section "):
            print(f"--- {s[len('@section '):]}")
        elif s.startswith("@fade"):
            print("(fade)")
        elif s.startswith("@end"):
            print("(end of chapter)")
        elif s.startswith("@switch_character"):
            print(f"[now playing: {s.split()[1]}]")
        elif s.startswith("@notebook"):
            print("[Notebook]")
        elif s.startswith("@entry "):
            print("   " + s[len("@entry "):])
        elif s.startswith("@design_note"):
            if opts["design_notes"]:
                print(f"   (design note) {s[len('@design_note '):]}")
        elif s.startswith("@clue"):
            m = re.match(r'^@clue(?: if=(\w+))? "(.*)"$', s)
            if m and (not m.group(1) or m.group(1) == last_key):
                print(f"[CLUE] {m.group(2)}")
        elif s.startswith("@ledger"):
            print(f"[LEDGER] {s[len('@ledger '):]}")
        elif s.startswith("@npc"):
            print(f"  (optional) {s[len('@npc '):]}")
        elif s.startswith("@choice "):
            m = re.match(r'^@choice (\S+) "(.*)"$', s)
            cid, title = m.group(1), m.group(2)
            options = []
            while i < len(lines) and lines[i].strip() != "@end_choice":
                line = lines[i]
                mo = re.match(r'^  ([A-Z]) "(.*?)"(?: if="(.*?)")? note="(.*)"$', line)
                if mo:
                    options.append({"key": mo.group(1), "label": mo.group(2),
                                    "if": mo.group(3), "effects": []})
                elif options:
                    options[-1]["effects"].append(line)
                i += 1
            i += 1  # @end_choice
            avail = [o for o in options if not o["if"] or cond(o["if"].replace('\\"', '"'))]
            print(f"\n? CHOICE {cid}: {title}")
            for o in options:
                tag = "" if o in avail else "  (unavailable)"
                print(f"   {o['key']}. {o['label'].replace(chr(92) + chr(34), chr(34))}{tag}")
            want = choices.get(cid)
            pick = next((o for o in avail if o["key"] == want), None) or avail[0]
            print(f"   -> {pick['key']}{'' if want else '  (automatic)'}")
            last_key = pick["key"]
            run_lines(list(pick["effects"]), st, choices, {**opts, "effects_only": True})
        elif s.startswith("!"):
            apply_effect(st, s[1:].strip(), opts["trace"])
        elif s.startswith("#"):
            if not opts.get("effects_only"):
                print("  " + s[1:].strip())
        elif re.match(r"^[A-ZÀÈÉÌÒÙ' .-]+( \(.*?\))?: ", s):
            print(f"  {s}")
    if stack:
        print("WARNING: unclosed @if blocks", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--state", default="{}")
    ap.add_argument("--choices", default="{}")
    ap.add_argument("--trace", action="store_true")
    ap.add_argument("--design-notes", action="store_true")
    args = ap.parse_args()
    st = new_state(json.loads(args.state))
    lines = open(args.file, encoding="utf-8").read().splitlines()
    run_lines(lines, st, json.loads(args.choices),
              {"trace": args.trace, "design_notes": args.design_notes})
    print("\n######## FINAL STATE")
    for k in ("vars", "relations", "moods", "debts"):
        print(f"{k}: {json.dumps(st[k], ensure_ascii=False, sort_keys=True)}")


if __name__ == "__main__":
    main()
