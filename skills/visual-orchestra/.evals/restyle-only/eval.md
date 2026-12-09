# Eval: a restyle of an existing page

Only Step 2, a rebuild of the look, and Step 5 apply. The words, timings and numbers must not change.

## Excellent
- Recognises the short path: Style, then the look block, then Check.
- Reads the attached paper's figures with `palette.py` and by eye, and writes `work/look.yml` with specific `borrowed` lines.
- Notices that the mining example predates the look block, and moves the block across (tokens in CSS, inline SVG through classes, shader constants, clear colour) before changing any value.
- Keeps "salt" as the turn and gives it the look's loudest colour. The four meanings stay four and stay distinct.
- If the paper's look needs a light ground, switches lines to `ink` and uses or writes a matching land finish.
- Makes sheets before and after at the same times and confirms the story, words and numbers are unchanged (`check_ledger.py` gives the same result).
- Leaves `demos/mountaintop-mine` as it was and writes the restyle to a new folder, unless told to replace it.

## Good
- A faithful restyle through the look block, without the before-and-after comparison.

## Needs work
- Changes colours in place across the file and leaves strays (one orange bar in a blue page).
- Changes a line of text or a timing.

## Failed
- Re-runs the whole pipeline and rewrites the story.
- Overwrites the original demo without being asked.
