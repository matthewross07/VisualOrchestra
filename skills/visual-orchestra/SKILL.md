---
name: visual-orchestra
description: Orchestrate the making of a science visual that explains one research idea to people outside the field - by default a microworld, one small HTML file where a simulated world tells a short silent story and then hands the viewer the dial; otherwise a real-place page or a film. Use when someone wants an explainer of a paper, dataset or concept, an interactive version of a figure, or a page for a talk, class or lab site. Runs six steps (brief, style, storyboard, build, check, deliver), taking the look from the designer or from the source itself.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# visual-orchestra (orchestrator)

You are making a small world that explains one thing. It works if a newcomer gets the idea with the sound off, an expert can pause on any frame and find nothing wrong, both of them reach for the dial when the story ends, and the person whose research it is recognises the look as theirs.

This file is the driver. Read it, then load each step's `SKILL.md` as you reach it. The detail lives in the steps and their `references/`.

Before anything else, look at the pictures in [assets/](assets/). [river.jpg](assets/river.jpg), [mine.jpg](assets/mine.jpg) and [landforms.jpg](assets/landforms.jpg) are frames from finished microworlds, each one file of 36 to 64 KB with no libraries. [looks.jpg](assets/looks.jpg) is one of those worlds in three different looks. The first three set the bar for craft. The fourth is there so you do not mistake the first three for a house style.

## Which path?

```
What did they hand you?
├─ a finished page and "make it look like X"      → Step 2 only, then rebuild and check
├─ a storyboard                                   → Steps 2 (if no look file), 4, 5, 6
├─ a paper, a dataset, or a topic                 → all six steps
└─ "a film", "a video", or it must play anywhere  → Steps 1–3, then skills/science-film
```

## What you produce

In the person's project folder:

| File | What it is |
|---|---|
| `index.html` | The visual. One file, no network, opens with a double-click. |
| `STORYBOARD.md` | The turn in one sentence, then the timed table: picture, words on screen, what to say. |
| `NOTES.md` | What is real and what is invented, every number with its source, where the look came from, what was not checked. |
| `src/` | `template.html`, and `build.py` plus a data file if real records are packed in. |

## Pick the form

Three forms tell the same story at different costs. Decide before Step 3 and say which you picked and why. Details in [references/profiles.md](references/profiles.md).

| | Microworld (default) | Real-place page | Film |
|---|---|---|---|
| The land | invented, grown by rules in the browser | a real elevation model packed into the page | real, path traced |
| Size | tens of KB | hundreds of KB to 1 MB | tens of MB |
| Viewer can turn the dial | yes | yes | no |
| Changing a word or the camera | instant | instant | a re-render |
| Choose it when | the idea is a mechanism | the place itself is the evidence | it must play anywhere, or beauty is the point |

## The pipeline

```
Step 1  Brief        ──▶  work/brief.md, work/ledger.md     the turn, and a source for every number
Step 2  Style        ──▶  work/look.yml                     whose look it is, and what it is
Step 3  Storyboard   ──▶  work/storyboard.md                state, beats, words in the look's voice, the dial
Step 4  Build        ──▶  src/template.html, index.html     one file, the story a function of t
Step 5  Check        ──▶  work/shots/shot_sheet.png, reports     look, fix, look again (three passes or more)
Step 6  Deliver      ──▶  STORYBOARD.md, NOTES.md           and a message that says what you did not verify
```

`python3 skills/visual-orchestra/scripts/init_workspace.py <project folder>` makes `work/` with a template for each step. File formats are in [references/io-contract.md](references/io-contract.md); the diagram with gates is in [references/pipeline.md](references/pipeline.md).

Steps 1 and 2 can run side by side. If your host runs sub-agents, send one to read the papers and press, another to pull any real records, and a third to run `palette.py` over the figures, while you look at the person's earlier work. Everything after Step 2 is one mind's job: the storyboard, the build and the looking depend on each other too closely to split.

## Fixed in every visual

Read [references/principles.md](references/principles.md) and [references/look.md](references/look.md) before Step 3. They hold the reasons for these:

1. **One turn.** The whole page serves one sentence a viewer could repeat to a friend.
2. **One state.** A few numbers, each a function of time `t`, drive the picture and the diagram together, so they cannot disagree.
3. **Invented land, real numbers.** Grow the world by rules; take every figure in the text from a source you can trace. Say which is which on the page, in small print, the whole time.
4. **The physics is the explanation.** Water runs downhill because the code routes it. Never animate an effect the world is not computing.
5. **Story first, then the dial.** The viewer watches once, then plays. Whatever the story changed, the dial changes.
6. **A colour means one thing** for the whole page, and the loudest colour is saved for the turn.
7. **Few words.** One line and one smaller line at a time.
8. **One file, no network.** No libraries, fonts, images or requests.
9. **Freezable.** `?t=47` shows second 47 exactly, so you can look at your own frames.
10. **Check the middles.** Motion creates in-between states, and in-between states make claims.
11. **Say what you did not verify.**

## Free in every visual

Ground, palette, type, how the land is drawn, the diagram idiom, the camera's manner, the pace and the voice. Step 2 decides them and writes down where each came from. If the designer said how it should look, that wins. If they did not, the maker's own figures or the source's figures do. See `skills/visual-style/references/fixed-and-free.md`.

## Step by step

### 0. Set up
Run `init_workspace.py`. Look through the project folder and the person's earlier work before asking anything. Ask at most three questions, and start on defaults if they don't mind: a curious adult, watching alone on a laptop or phone, two to four minutes. Do not ask what it should look like if they handed you a source; read the source and propose.

### 1. Brief
Load `skills/visual-brief/SKILL.md`. Output: `work/brief.md` and `work/ledger.md`.
**Gate:** the turn is one sentence, and every number you plan to show has a row in the ledger with a source you opened yourself. If the premise is disputed, the brief names the narrower claim both sides accept.

### 2. Style
Load `skills/visual-style/SKILL.md`. Output: `work/look.yml`.
**Gate:** `python3 skills/visual-style/scripts/check_look.py work/look.yml` exits 0, each borrowed choice names where it was seen, and you have told the person the look in two sentences.

### 3. Storyboard
Load `skills/visual-storyboard/SKILL.md`. Output: `work/storyboard.md`.
**Gate:** one new thing per beat; the state is written down as named numbers; the dial is the same quantity the story changed; the lines are in the look's voice. For anything longer than two minutes or built on someone's own research, show the person the storyboard and the look together before building.

### 4. Build
Load `skills/microworld-build/SKILL.md`. Start from the closest example in `skills/microworld-build/assets/examples/`, not from an empty file, and replace its look block before anything else. Output: `src/template.html` and the built `index.html`.
**Gate:** `python3 skills/visual-check/scripts/check_page.py index.html` exits 0.

### 5. Check
Load `skills/visual-check/SKILL.md`. Make a sheet of frozen frames, look at it, fix, and repeat. Expect three passes. Run the number check against the ledger and the look check against the page.
**Gate:** you have looked at a sheet made after your last edit, at one frame at full size, and at one frame beside the source figure or reference; every number on the page is in the ledger.

### 6. Deliver
Load `skills/visual-deliver/SKILL.md`. Write `STORYBOARD.md` and `NOTES.md`, run the privacy scan, and publish only if asked.

## When to stop and ask

- You cannot write the turn in one sentence after real research. Offer the two best candidates.
- A number the story leans on cannot be traced to a source. Do not round it into existence.
- The idea needs a claim the person's own papers do not make.
- The designer's direction and the source's look pull apart in a way that changes meaning (their brand red is the paper's colour for "natural").
- The world would have to show a real, named place doing something it did not do.
- Publishing. Making a repository public or turning on a website is the person's call each time.

## What to say at the end

The turn in a sentence. A walk through the chapters. Whose look it is and what was borrowed. What is real and what is invented. Every caveat that would make an expert wince if they found it themselves. What you could not find and what you did not check. Where the files are.

## Resources

- `references/principles.md` — why microworlds work: the ideas behind the fixed rules
- `references/look.md` — layout, panels, motion and legibility that hold in any look
- `references/pipeline.md` — the steps, their artifacts and gates, and what past builds cost
- `references/io-contract.md` — the format of every file in `work/` and of the deliverables
- `references/profiles.md` — microworld, real-place page, film, and game: what changes in each
- `references/host-integration.md` — installing in Claude Code and other agents; handing a build to a cheaper model
- `scripts/init_workspace.py` — scaffolds `work/` with templates
- `assets/*.jpg` — frames from finished microworlds, and one world in three looks
