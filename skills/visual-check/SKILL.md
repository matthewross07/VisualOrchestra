---
name: visual-check
description: Step 5 of the visual-orchestra pipeline. Check a built science visual by looking at it - contact sheets of frozen frames, one frame at full size, one frame beside the source figure - and by running the page, number and look checks. Use after any build or edit of a microworld, when asked to review or critique an explainer page, or before anything is published.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# Check (Step 5)

The page exists. Now find out what it shows. Most of the quality of a microworld is made in this step, and the method is plain: freeze the story at many moments, look at all of them at once, fix what you see, and do it again.

You are done when you have looked at a sheet made after your last edit. Expect three rounds or more.

## Your task

```
        ┌──────────────────────────────────────────────┐
        ▼                                              │
  shots.py ─▶ look at the sheet ─▶ one frame full size ─┤ something wrong? fix, and go round again
        │                                              │
        ▼                                              │
  beside the source ─▶ check_page · check_ledger · check_look ─▶ phone · reduced motion ─▶ done
```

### 1. Make a sheet

```bash
python3 skills/visual-check/scripts/shots.py index.html 5 20 41 60 84 120 160 200 240
```

Choose the times from the storyboard: one inside every beat, plus the **midpoint of every camera move and every big change**. Middles are where a subject slides under the words or a half-built state says something false. Add one past the end (`?t=` greater than `END`) for explore mode. Extra state goes in `--params "mine=0.8&look=paper"`.

### 2. Look at the sheet

Open `work/shots/shot_sheet.png`. Read [references/looking.md](references/looking.md) the first time. Go through the frames three times, asking one question each time:

1. **Clear?** Cover the words. Does the picture alone say what the line says? Is there one thing to look at?
2. **True?** Is every in-between state something that could happen? Does each number match the ledger? Is the small print there?
3. **Good to look at, and in its look?** Is the turn colour the loudest thing? Is the land quiet? Is there empty ground? Does it match `work/look.yml`?

Write down what is wrong, frame by frame, before fixing anything.

### 3. Look at one frame at full size

A sheet hides small type and thin lines. Open the frame with the most on it at full size and read every word on it.

### 4. Put a frame beside the source

If the look's authority is `source`, `maker` or `designer`, put a frame next to the figure, the earlier work or the reference it was taken from. Ask whether one person could have made both. If not, the fix is in `work/look.yml`, and then in the look block. Do not nudge shader constants until it sort of matches.

### 5. Run the checks

```bash
python3 skills/visual-check/scripts/check_page.py index.html
python3 skills/visual-check/scripts/check_ledger.py index.html work/ledger.md
python3 skills/visual-style/scripts/check_look.py work/look.yml --page index.html
```

- `check_page.py` fails on network loads, private strings, a missing title or viewport, and unfilled data; it warns on missing `?t=`, `?seed=`, reduced-motion handling, live region, slider role, small print.
- `check_ledger.py` lists every number on the page that is not in the ledger. Each one is either a number the world measures about itself (fine, if the page says "this valley"), a scale label, or a mistake.
- `check_look.py --page` fails if the page's tokens are not the look file's.

### 6. The edges

- **Phone:** `shots.py index.html 30 90 --size 500x900 --name phone` shows the stacked layout. Headless Chrome cannot go narrower than 500 px, so check 375 px in a browser's device mode if you have one, and say so in the notes if you could not. Words readable, buttons reachable, small print not under anything.
- **Reduced motion:** open with the system setting on, or read the code path: world built, explore mode, no rain, no camera drift.
- **Another seed:** `--params "seed=3"`. The story must still be true on a different land.
- **Grey:** convert one frame to greyscale. The meanings must still be told apart by their backups.
- **Played, not frozen:** watch it once at speed in a real browser if you can. Say so in the notes if you could not.

### 7. Fix, and go round again

Fix the storyboard first if the problem is two things in one beat. Fix the look file first if the problem is the look. Then the page. Then make a new sheet; never approve from memory.

## Gate

- A sheet made after the last edit has been looked at, and one frame at full size.
- `check_page.py` exits 0. `check_ledger.py` leaves only numbers you can explain. `check_look.py --page` exits 0.
- The list of what you did not check is written down for Step 6.

## Resources

- `references/looking.md` — what to look for in a frame, the wince test, and common findings
- `scripts/shots.py` — frozen frames and a contact sheet, through headless Chrome
- `scripts/check_page.py` — one file, no network, no private strings, the accessibility and honesty basics
- `scripts/check_ledger.py` — numbers on the page against the ledger
- `../visual-style/scripts/check_look.py` — the page against the look file
