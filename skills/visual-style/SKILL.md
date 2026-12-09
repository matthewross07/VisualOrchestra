---
name: visual-style
description: Step 2 of the visual-orchestra pipeline. Decide what a science visual should look and sound like before it is storyboarded - from the designer's direction if they gave any, otherwise from the maker's earlier work, otherwise from the figures and prose of the source itself - and write it down as work/look.yml. Use when asked to restyle a microworld, match a paper's, lab's or brand's look, or when every visual is coming out in the same tone.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# Style (Step 2)

The brief says what the page claims. This step decides what it looks and sounds like, and whose taste that is. You write one file, `work/look.yml`, and every later step reads it.

The examples in this pack share a dark, glowing look because one person made them in one month. That look is one answer. If you reach for it without a reason, you have skipped this step.

## Whose look is it?

Go down this list and stop at the first rung that gives you something. Lower rungs fill what a higher rung leaves open: a designer's "warm, hand-made" does not say what colour water is, and the paper might.

| Rung | You have | Do | `authority:` |
|---|---|---|---|
| 1 | Direction from the designer: words ("like a field notebook"), a reference image, a `_brand.yml`, a house style | Follow it. Ask one question if two readings would give different pages. | `designer` |
| 2 | No direction, but the maker has earlier visuals: figures, talk slides, a lab site, films | Continue their hand. Run `palette.py` on three or four of them. | `maker` |
| 3 | Neither, but there is a source: a paper, a report, a dataset's documentation | Read its figures and its prose. [references/reading-a-source.md](references/reading-a-source.md) | `source` |
| 4 | Only a topic | Take the look from the subject: its materials, and the conventions of the best pictures in its field. | `subject` |

There is no fifth rung called "what the examples look like".

## Your task

1. **Gather.** Collect the figures, slides or reference images. For a PDF, `palette.py` pulls the figures out.
   ```bash
   python3 skills/visual-style/scripts/palette.py paper.pdf fig3.png --out work/style
   ```
2. **Look.** Open the swatch images it writes, then the figures themselves at full size. The script counts pixels; you decide what they mean. A colour that covers 2% of a figure can be the whole argument.
3. **Read the pictures** for six things: the ground, the ink, the one colour that carries the argument, how land or data is drawn, the diagram idiom, the type.
4. **Read the prose** for the voice: who is speaking, how long the sentences are, what it refuses to claim, how it ends.
5. **Sort fixed from free.** A few things hold in every look; the rest is yours to choose. [references/fixed-and-free.md](references/fixed-and-free.md)
6. **Write `work/look.yml`.** Every choice gets a line under `borrowed` saying where it came from. Things you saw and left out go under `left`, with the reason.
7. **Check it.**
   ```bash
   python3 skills/visual-style/scripts/check_look.py work/look.yml --css
   ```
   It refuses text that cannot be read on its ground, meanings that cannot be told apart, a look with no turn colour, and a look with no sources. `--css` prints the token block the build step pastes into the page.
8. **Say it back** to the person in two sentences, with a swatch: "White page, grey relief, red only for what people made, in the paper's own we-voice. Taken from your figures 3 and 4." For a long piece or someone's own research, wait for a yes before storyboarding.

## The look file

```yaml
name: paper
authority: source          # designer | maker | source | subject
from: "Braswell, Mallard & Ross 2026, figures 1 to 4"
ground: light              # light | dark
color:    { bg, ink, ink2, ink3, drop }         # the page and its text; hex in quotes
meanings:                  # one to four colours that each mean one thing
  made: { color, means, backup, turn: true }    # exactly one is the turn
type:     { display, display-weight, text }     # system font stacks only
finish:   { land, lines, block, floor, corners, bar, bar-corners }
diagram:  one line on the idiom of the right-hand panels
camera:   one line on how the view moves
pace:     one line
voice:    { register, person, sample, avoid }
borrowed: [ "what: where it came from", ... ]   # two or more
left:     [ "what you saw and did not take: why", ... ]
```

Three complete files are in [assets/looks/](assets/looks/). The format is spelled out in `../visual-orchestra/references/io-contract.md`. If the designer hands you a [brand.yml](https://posit-dev.github.io/brand-yml/) file, `check_look.py --from-brand _brand.yml` prints a starting point from it.

## How far a look reaches

| Depth | What changes | Cost |
|---|---|---|
| **Tokens** | ground, text, the meaning colours, type, corners, which finish | minutes: one block of CSS |
| **Finish** | how the land and the lines are rendered. Two exist: `dusk` (full colour, low sun, glow) and `relief` (a pale model, inked lines, a cast shadow) | an hour: one branch in the land shader and one in the composite, described in `../microworld-build/references/picture.md` |
| **Form** | the diagram idiom, the layout, the camera's manner, the pace | part of the storyboard; no extra build cost if decided now |
| **Voice** | who speaks, sentence length, what the last line does | free, and the most often skipped |

Say in the look file which depth each choice needs. If the look calls for a finish that does not exist (a woodcut, a blueprint, a satellite image), name it under `finish.land`, describe it in a sentence, and tell the person it costs a shader branch. Then build it; do not quietly fall back to `dusk`.

## What reads the look afterwards

- **Storyboard** takes `voice`, `pace`, `diagram` and the names in `meanings`. Lines on screen are written in the sample's register.
- **Build** pastes the token block and sets the finish. It adds no colour of its own.
- **Check** puts a frame beside the source figure and asks whether they belong to the same hand. `check_look.py --page index.html` confirms the page carries the look's colours.
- **Deliver** lists `borrowed` in the notes, so the maker can see what was taken from them.

## Gate

`check_look.py work/look.yml` exits 0, every entry under `borrowed` names a figure, page, file or instruction you really looked at, and the person has heard the look in two sentences.

## Resources

- `references/reading-a-source.md` — reading a paper's figures and prose for its look and voice, with one paper worked through
- `references/fixed-and-free.md` — what holds in every look and why, and the range of everything else
- `references/looks.md` — three built looks side by side, and sketches of others
- `scripts/palette.py` — ground, ink and meaning colours measured from figures or a PDF
- `scripts/check_look.py` — contrast, colour-blind separation, the turn, the sources; prints the token block
- `assets/looks/*.yml` — night, paper and survey, complete
