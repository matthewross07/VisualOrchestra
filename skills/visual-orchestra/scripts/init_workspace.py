#!/usr/bin/env python3
"""Make the working folder for a new visual.

    python3 init_workspace.py <project folder> [--title "Working title"]

Creates <project>/work/ with brief.md, ledger.md, look.yml and storyboard.md
(empty templates in the shape the other steps and the check scripts expect),
plus <project>/src/, <project>/work/style/ and <project>/work/shots/. Never overwrites a file that exists.

Standard library only.
"""
import argparse
import pathlib
import sys

BRIEF = """# Brief: {title}

## The turn
<One sentence a viewer could repeat to a friend. If it needs "and", it may be two pages.>

## Who it is for
<Audience. Where they will see it. How long they will give it.>

## The chain
<Only for stories over two minutes: three to five links, each raising the question the next answers.>

## What is real, what will be invented
<The world. The records to pack in. The figures that come from papers.>

## What is disputed or easy to get wrong
<The narrower claim, if the premise is contested. Numbers that differ between a press release and the paper.>

## Could not find
<Sources that were blocked, paywalled or missing. Do not fill these gaps from memory.>
"""

LEDGER = """# Ledger: {title}

One row for every number or factual claim that may appear on screen.
"Opened?" is yes only if you read it in the source itself during this work.
Keep rejected numbers here, marked no, so they are not added back.

| Claim | Value | Source | Where in the source | Opened? |
|---|---|---|---|---|
"""

LOOK = """# The look of: {title}
# Fill this in at Step 2 (skills/visual-style/SKILL.md), then run
#   python3 skills/visual-style/scripts/check_look.py work/look.yml --css
# Hex colours go in quotes. Complete examples: skills/visual-style/assets/looks/

name:
authority:                     # designer | maker | source | subject: whose taste this is
from: ""
ground:                        # light | dark

color:
  bg: ""
  ink: ""
  ink2: ""
  ink3: ""

meanings:                      # one to four; exactly one has turn: true
  water:
    color: ""
    means:
    backup:

type:
  display: ''
  text: ''

finish:
  land:                        # dusk | relief | a finish you will write
  lines:                       # glow | ink

diagram: ""
camera: ""
pace: ""

voice:
  register: ""
  person:
  sample: ""

borrowed:                      # what you took, and where you saw it
  - ""
left:                          # what you saw and did not take, and why
  - ""
"""

STORYBOARD = """# {title}  (<m:ss>, silent)

**The turn:** <sentence>

**The world:** <what it is, how big, what rules grow it>

**The state:**
- <name> = <meaning>, <range>

**The dial:** <which state variable the viewer gets, its range, its readouts>

**Look:** <name, from work/look.yml>. **Meanings:** <name = what it means>. <Which one is the turn.>

**Chapters:** <Name 0:00 · Name 0:30 · ...>

| Time | In the world | Panel | Line | Smaller line | Say |
|---|---|---|---|---|---|
| 0–5 | | — | | | |

**Your turn:** <what the viewer can do, and what one tapped drop tells them>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("project", help="project folder (created if missing)")
    ap.add_argument("--title", default="Untitled visual")
    a = ap.parse_args()

    root = pathlib.Path(a.project).expanduser()
    work = root / "work"
    for d in (work / "shots", work / "style", root / "src"):
        d.mkdir(parents=True, exist_ok=True)

    made, kept = [], []
    for name, text in (("brief.md", BRIEF), ("ledger.md", LEDGER), ("look.yml", LOOK), ("storyboard.md", STORYBOARD)):
        f = work / name
        if f.exists():
            kept.append(name)
        else:
            f.write_text(text.format(title=a.title), encoding="utf-8")
            made.append(name)

    print(f"work folder: {work}")
    if made:
        print("  wrote " + ", ".join(made))
    if kept:
        print("  kept  " + ", ".join(kept) + " (already there)")
    print("next: load skills/visual-brief/SKILL.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
