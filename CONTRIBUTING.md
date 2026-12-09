# Contributing

Additions are welcome, most of all the ones that widen what these pages can look like or what they can be about. Open an issue first for anything large.

## A new look

1. Write `skills/visual-style/assets/looks/<name>.yml`. Copy `paper.yml` and change it. Say where every choice came from under `borrowed`.
2. `python3 skills/visual-style/scripts/check_look.py skills/visual-style/assets/looks/<name>.yml --css`
3. Paste the printed block into `skills/microworld-build/assets/examples/landforms.html` as `html[data-look="<name>"]{…}` and open the page with `?look=<name>`.
4. Make a sheet (`skills/visual-check/scripts/shots.py`), look at it, and add one frame as `<name>.jpg` beside the look file.
5. Add a short section to `skills/visual-style/references/looks.md`: where it comes from, what it suits, what it strains at.

## A new finish

A finish is a way of drawing the land (a woodcut, contours, a satellite false colour). `skills/microworld-build/references/picture.md` has the steps under "Finishes". Send frames from three camera angles with the pull request, and one in greyscale.

## A new world

A subject that is not a landscape (cells, a food web, a planet's atmosphere) needs a new section 1 in the engine and usually a new example. `skills/microworld-build/references/world.md` ends with what the engine needs from a world. A finished page under `demos/` with its `NOTES.md` is the best form of contribution.

## A change to a skill

- Keep `SKILL.md` under 500 lines and its description under about 100 words.
- Put the reason for a rule beside the rule.
- If you add a rule because something went wrong, add the symptom and the fix to the nearest "what went wrong" table (`look.md`, `traps.md`, `looking.md`).
- Add or update an eval under the skill's `.evals/` when behaviour changes: a `prompt.md` someone might really type, and an `eval.md` that says what a good answer has and what a bad one does.

## Before you open a pull request

```bash
python3 tools/check_skills.py
python3 skills/visual-deliver/scripts/privacy_scan.py .
```

Say in the pull request what you tested and what you did not, and whether an AI model wrote any of it.
