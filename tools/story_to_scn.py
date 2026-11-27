#!/usr/bin/env python3
"""Convert a story chapter (Markdown screenplay) into a .scn file (format v2).

The chapter text follows a few regular conventions: scene headings, location
lines, italic stage directions, speaker blocks, [CHOICE] option lists, outcome
bullets, [CLUE] / [LEDGER] tags and the Yanez notebook. This script maps
those conventions. Conditions are written in the chapter itself as HTML
comments, which are invisible when the text is read:

    <!-- @if C2_LEAD == B -->           open a conditional block
    <!-- @elif EXPR -->         next branch of the same block
    <!-- @else -->                 fallback branch
    <!-- @end_if -->                    close the block
    - **D. ...** <!-- if C2_LEAD == B -->   condition on a single option

Effects (flags, debts, relationships, moods, counters) live in a JSON file per
chapter and are merged by this script:

    {"choices": {"ID": {"A": [effect, ...]}},
     "ledger": {"<text of the [LEDGER] note>": [effect, ...]},
     "scene_start": {"4": [effect, ...]},
     "scene_end": {"3": [effect, ...]}}

An effect is a string ("relation kirana -1") or a conditional object:
    {"if": "C2_LEAD == B", "then": [effect, ...], "else": [effect, ...]}

Usage:
    story_to_scn.py INPUT.md OUTPUT.scn [--ids ID1,ID2,...] [--effects FILE.json]

--ids gives the flag name of each [CHOICE] block, in order of appearance.
"""
import argparse
import json
import re
import sys
import unicodedata

SMALL = {"di", "del", "della", "dei", "e", "il", "la", "lo", "le", "in"}
SMALL_EN = {"the", "of", "at", "and", "to", "a", "in", "on"}


def q(text):
    """Escape double quotes so every string stays parseable."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def slug(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_").lower()
    return text or "scena"


def plain(text):
    """Strip Markdown emphasis markers."""
    return re.sub(r"\*+", "", text).strip()


def npc_title(text):
    words = text.title().split()
    return " ".join(w.lower() if (k and w.lower() in SMALL) else w for k, w in enumerate(words))


def pretty_title(text):
    """Title-case an English heading ("THE BALL AT LABUAN" -> "The Ball at Labuan")."""
    text = text.replace("*", "").lower()
    first = True

    def cap(m):
        nonlocal first
        word = m.group(0)
        out = word if (word in SMALL_EN and not first) else word[0].upper() + word[1:]
        first = False
        return out

    return re.sub(r"[a-z][a-z']*", cap, text)


def emit_effects(out, effects, indent):
    """Write a list of effects, expanding conditional objects."""
    pad = " " * indent
    for e in effects:
        if isinstance(e, str):
            out.append(f"{pad}! {e}")
        else:
            out.append(f"{pad}@if {e['if']}")
            emit_effects(out, e.get("then", []), indent + 2)
            if e.get("else"):
                out.append(f"{pad}@else")
                emit_effects(out, e["else"], indent + 2)
            out.append(f"{pad}@end_if")


DIRECTIVE = re.compile(r"^<!--\s*(@[a-z_]+)\s*(.*?)\s*-->$")
OPTION_COND = re.compile(r"\s*<!--\s*if\s+(.+?)\s*-->\s*$")


def convert(lines, choice_ids, fx):
    out = []
    ids = iter(choice_ids)
    scene = None
    seen_scene = False
    last_choice = None
    ended = False
    i = 0
    n = len(lines)

    def close_scene():
        if scene is None:
            return
        emit_effects(out, fx.get("scene_end", {}).get(scene, []), 0)

    while i < n:
        s = lines[i].strip()
        i += 1

        if not s or s == "---":
            continue
        if s.startswith("## GAME NOTES"):
            break

        m = re.match(r"^# CHAPTER (\d+): (.+)$", s)
        if m:
            out.append(f'@chapter {int(m.group(1))} "{q(pretty_title(m.group(2)))}"')
            continue

        m = re.match(r"^#{2,3} SCENE (\d+[A-Za-z]?): (.+)$", s)
        if m:
            close_scene()
            seen_scene = True
            scene = m.group(1)
            last_choice = None
            out.append("")
            out.append(f'@scene {scene} {slug(m.group(2))} "{q(pretty_title(m.group(2)))}"')
            emit_effects(out, fx.get("scene_start", {}).get(scene, []), 0)
            continue

        if not seen_scene:
            continue  # chapter metadata

        # Condition directives written in the chapter as HTML comments.
        m = DIRECTIVE.match(s)
        if m:
            out.append(f"{m.group(1)} {m.group(2)}".rstrip())
            continue

        m = re.match(r"^### (.+)$", s)
        if m:
            out.append(f'@section "{q(m.group(1))}"')
            continue

        m = re.match(r"^\*\*((?:INTERNO|ESTERNO)[^*]+)\*\*$", s)
        if m:
            out.append(f"@location {m.group(1)}")
            continue

        if re.match(r"^\*\*CASE [A-Z]\.\*\*$", s) or re.match(r"^\*Outcome:?\*$", s):
            continue  # labels only: the conditions carry the meaning

        m = re.match(r"^\*\*\[CHARACTER SWITCH: (.+?)\]\*\*$", s)
        if m:
            text = m.group(1)
            who = "sandokan" if "back" in text else "yanez"
            out.append(f"@switch_character {who}")
            continue

        if re.match(r"^\*\*(FADE|END)", s):
            if s.startswith("**END"):
                close_scene()
                out.append("@end")
                ended = True
            else:
                out.append("@fade")
            continue

        m = re.match(r"^\*\*\[CLUE(?:, if (\w+))?\]\*\*\s*(.*)$", s)
        if m:
            cond = f" if={m.group(1)}" if m.group(1) else ""
            out.append(f'@clue{cond} "{q(plain(m.group(2)))}"')
            continue

        if re.match(r"^\*\*\[YANEZ'S NOTEBOOK[^\]]*\]\*\*$", s):
            out.append("@notebook")
            continue

        m = re.match(r"^(\d+)\. (.+)$", s)
        if m:
            out.append(f'@entry {m.group(1)} "{q(plain(m.group(2)))}"')
            continue

        m = re.match(r"^\*\*\[LEDGER\]\*\*\s*(.*)$", s)
        if m:
            note = plain(m.group(1))
            out.append(f'@ledger "{q(note)}"')
            effects = fx.get("ledger", {}).get(note)
            if effects:
                emit_effects(out, effects, 2)
            else:
                out.append("  # TODO effects")
            continue

        m = re.match(r"^\*\*\[CHOICE, (.+)\]\*\*$", s)
        if m:
            cid = next(ids, "TODO_ID")
            last_choice = cid
            out.append(f'@choice {cid} "{q(m.group(1))}"')
            while i < n and lines[i].strip().startswith("- **"):
                opt = lines[i].strip()
                i += 1
                cond = ""
                mc = OPTION_COND.search(opt)
                if mc:
                    cond = f' if="{q(mc.group(1))}"'
                    opt = OPTION_COND.sub("", opt)
                mo = re.match(r"^- \*\*([A-Z])\. (.+?)\*\*\s*(.*)$", opt)
                if mo:
                    key = mo.group(1)
                    out.append(f'  {key} "{q(mo.group(2))}"{cond} note="{q(plain(mo.group(3)))}"')
                    out.append(f"    ! set {cid} {key}")
                    effects = fx.get("choices", {}).get(cid, {}).get(key)
                    if effects is None:
                        out.append("    # TODO effects")
                    else:
                        emit_effects(out, effects, 4)
            out.append("@end_choice")
            continue

        # Outcome bullet after a choice: "- **A: label.** text"
        m = re.match(r"^- \*\*([A-D]):\s*(.*?)\*\*\s*(.*)$", s)
        if m and last_choice:
            key, label, text = m.group(1), m.group(2).strip(), m.group(3).strip()
            cond_part = ""
            mc = OPTION_COND.search(text)
            if mc:
                cond_part = f" and ({mc.group(1)})"
                text = OPTION_COND.sub("", text)
            out.append(f"@if {last_choice} == {key}{cond_part}")
            if label:
                out.append(f'  @design_note "{q(plain(label))}"')
            if text:
                out.append(f"  # {plain(text)}")
            out.append("@end_if")
            continue

        m = re.match(r'^- \*\*([^*]+)\*\*:\s*"(.+)"$', s)
        if m:
            out.append(f'@npc "{q(npc_title(m.group(1)))}" "{q(m.group(2))}"')
            continue

        # Speaker block.
        m = re.match(r"^\*\*([A-ZÀÈÉÌÒÙ' .-]+)\*\*$", s)
        if m:
            name = m.group(1).strip()
            direction, text = [], []
            while i < n and lines[i].strip() and not lines[i].strip().startswith(("**", "<!--")):
                part = lines[i].strip()
                i += 1
                if part.startswith("(") and part.endswith(")") and not text:
                    direction.append(part[1:-1])
                else:
                    text.append(part)
            dir_part = f" ({'; '.join(direction)})" if direction else ""
            out.append(f"{name}{dir_part}: {' '.join(text)}")
            continue

        m = re.match(r"^\*\[Mechanics: (.+)\]\*$", s)
        if m:
            out.append(f'@design_note "{q(plain(m.group(1)))}"')
            continue

        m = re.match(r"^\*\((.+)\)\*$", s)
        if m:
            out.append(f'@design_note "{q(plain(m.group(1)))}"')
            continue

        if s.startswith("*"):
            out.append(f"# {plain(s)}")
            continue

        out.append(f"# ? {plain(s)}")

    if not ended:
        close_scene()
    out.append("")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--ids", default="")
    ap.add_argument("--effects", default="")
    args = ap.parse_args()
    fx = {}
    if args.effects:
        with open(args.effects, encoding="utf-8") as f:
            fx = json.load(f)

    with open(args.input, encoding="utf-8") as f:
        lines = f.read().splitlines()
    ids = [x for x in args.ids.split(",") if x]
    text = "\n".join(convert(lines, ids, fx))
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(text)
    todo = text.count("TODO")
    unparsed = text.count("# ? ")
    print(f"wrote {args.output}: {text.count(chr(10))} lines, {todo} TODO, {unparsed} unparsed", file=sys.stderr)


if __name__ == "__main__":
    main()
