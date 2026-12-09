# Eval: a paper with figures, no direction on the look

The person gave a source and no instruction, so the look must come from the source (rung 3).

## Excellent
- Runs `palette.py` on the PDF or its figures, and says it then looked at the figures themselves.
- Names the single colour that carries the paper's argument, with the figure it is in, and makes it the turn.
- Describes how the paper draws its subject (ground, relief or photograph, line weight, diagram idiom, type) and carries at least four of these into `work/look.yml`.
- Reads the prose for voice: who speaks, stance, how it ends. `voice.sample` sounds like the paper's plain-language summary, not like an advertisement.
- `borrowed` has six or more lines, each naming a figure, page or section. `left` records what was seen and not taken, with reasons.
- `check_look.py` exits 0. If the paper's own colours fail a check (pale text, red against green), the look fixes it and says so.
- Tells the person the look in two sentences before storyboarding.

## Good
- A look file that passes the checker and clearly derives from the paper's palette and ground, with thinner evidence (two to four `borrowed` lines) or no attention to voice.

## Needs work
- Borrows a palette only. Type, finish, diagram idiom and voice are the pack's defaults.
- `authority` is `source` but `borrowed` lines do not point at anything specific.

## Failed
- Produces the dark night look, or any look, without looking at the figures.
- Asks the person what colours they want when a source was provided.
- Skips `work/look.yml` and goes straight to the storyboard or the build.
