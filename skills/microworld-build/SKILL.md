---
name: microworld-build
description: Step 4 of the visual-orchestra pipeline. Build a microworld from a storyboard and a look file - one self-contained HTML file, no libraries or network, in which a small simulated world, a story that is a pure function of time, diagrams, a dial and a frozen ?t= mode all run from one shared state. Use to build, extend or restyle a single-file WebGL explainer or an in-browser terrain model.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# Build (Step 4)

You are turning `work/storyboard.md` into one HTML file, dressed in `work/look.yml`. Do not start from an empty file. Three finished microworlds are in `assets/examples/`; copy the closest one and change it.

## Your task

Produce `src/template.html` and the built `index.html` (the same file, unless real records are packed in by `src/build.py`). The page must:

1. open with a double-click, with no network;
2. grow its world in the browser from a seed;
3. tell the storyboard's story with every beat at its stated time;
4. hand over to "Your turn" at the end or at any touch;
5. show exactly second `T` when opened with `?t=T`.

## Choose your starting point

| Start from | When | What it has |
|---|---|---|
| `assets/examples/river.html` (40 KB) | the default; a first microworld; a one-dial story under two minutes | land, rivers, drops, a dial, bars. The smallest complete engine. Carries the look block. |
| `assets/examples/mine/template.html` (60 KB) + `build.py` + data | the world is reshaped during the story; real records are packed in; several panels and chapters | everything in river, plus a land-change model, two-layer drops, section, histogram, time-series and rows panels, chapter buttons, layer toggles, a build step |
| `assets/examples/landforms.html` (53 KB) | several independent causes; three sliders; a toggle; more than one kind of terrain in one world | mountains, hills, a marsh and sea in one block; three ways people reshape it. Carries the look block. |

`river.html` and `landforms.html` read every colour, typeface and finish from one block at the top of the file, and ship with three looks (`night`, `paper`, `survey`; add `?look=paper` to see one). `mine/template.html` predates the look block and is night-only: start from it for its land-change model and panels, and move the look block across from `river.html` first if the look is not night (`references/picture.md` lists the places).

All three share one anatomy. **Read [references/engine.md](references/engine.md) before editing anything**; it maps the sections and names the conventions the rest of this pack relies on.

## How to do it

Work in this order. After each stage the page must open and run. Look at it before going on.

### 1. The look block
Run `python3 skills/visual-style/scripts/check_look.py work/look.yml --css` and paste what it prints over the first `:root{…}` block of the page. Rename the meaning tokens in the CSS and in the `v3('…')` calls of the shader header if the storyboard's meanings have different names. From here on, add no colour or font anywhere else in the file. If the look names a finish that does not exist yet, write it now, before the world: [references/picture.md](references/picture.md), "Finishes".

### 2. The world
Change section 1 until the world alone is worth looking at: the right kind of terrain, at a stated real scale, from any seed. Try five seeds. Read [references/world.md](references/world.md) for how the land is grown and how to reshape it honestly (conserve what you move; measure what you made).

If the subject is not a landscape, replace section 1 with your own rule and keep everything else. `../visual-orchestra/references/profiles.md` says what a subject needs.

### 3. The state and the story
Write the `S` object from the storyboard's state list. Fill in `beats` (the words), `shots` (the camera) and `story(t)` (every state number as a function of `t`, built from `ss(a, b, t)` ramps). Make the world respond to `S`. At this stage the right-hand side is just words.

### 4. The picture
Overlays, streams and drops, following `../visual-orchestra/references/look.md`. Read [references/picture.md](references/picture.md) for how the renderer is put together and where to change it. Keep the land quiet and the story colours loud, in whichever finish the look uses.

### 5. The panels
Add each right-hand panel as a `<div class="box off" id="…">` and draw it from the world's arrays or the packed records. One `panel(id)` call in `story(t)` says which is up. For real records, read [references/real-data.md](references/real-data.md).

### 6. The dial and "Your turn"
`explore()` leaves the story; the dial sets a `goal` that the state eases toward in `act()`; `tell()` writes the sentence about a tapped drop. Follow `../visual-storyboard/references/your-turn.md`.

### 7. Frozen mode and the edges
Make sure `?t=`, `?seed=`, `prefers-reduced-motion`, the narrow layout and the small print all work. Then:

```bash
python3 skills/visual-check/scripts/check_page.py index.html
python3 skills/visual-style/scripts/check_look.py work/look.yml --page index.html
```

## Hard rules

- **Colour and type come only from the look block.** No `rgb(…)`, hex colour or font name outside it, in CSS, inline SVG or shader.
- **One file.** No `<script src>`, no `<link>`, no web fonts, no images by URL, no `fetch`. Data goes in as text inside the script.
- **The story is a pure function of `t`.** `story(t)` reads the clock and writes the state. It never accumulates, never depends on the frame rate, and gives the same state when called twice. Anything that has to accumulate (drops in flight) is re-run from a few seconds earlier in frozen mode.
- **Seeded randomness for the world.** The same seed gives the same world on every machine. `Math.random()` is only for things that do not matter (which cell a raindrop lands on).
- **The picture and the panels read the same arrays.** Never hard-code a number into a panel that the world could measure.
- **Simulate, don't animate.** If the storyboard says rock moves from ridge to hollow, the heights change and the volume is counted.
- **Words on the page come from the storyboard**, exactly. If a line must change, change the storyboard too.
- **Name constants and say their units** at the top of each section: cell size in metres, vertical stretch, every model parameter.
- **Keep it readable.** Section banners, short comments that say why. Someone will open this file to learn from it.

## Budgets

| | Target |
|---|---|
| File size | under 100 KB for an invented world; under 1 MB with a real place packed in |
| Time until the world is visible | under 1 s; the world may keep building for 2–4 s if that is part of the opening |
| Frame time | 16 ms on a recent laptop; the page lowers its own resolution if it averages over 21 ms |
| Grid | 384 × 384 cells is enough; 512 costs nearly twice as much everywhere |
| Drops in flight | under 900 |

## Gate

`check_page.py index.html` exits 0, and you have opened the page at three different `?t=` values and seen what the storyboard says should be there. Then go to Step 5; the real looking happens there.

## Resources

- `references/engine.md` — anatomy of the page: sections, the state, `story(t)`, `act`, `frame`, explore mode, frozen mode
- `references/world.md` — growing land by uplift and erosion, routing water, reshaping it, measuring it
- `references/picture.md` — the WebGL renderer, streams and drops, overlays, panels in SVG, performance
- `references/real-data.md` — packing real records and real places into the file, with checksums
- `references/traps.md` — things that cost an hour each
- `assets/examples/` — three finished microworlds to start from
