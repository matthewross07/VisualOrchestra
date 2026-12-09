
# Layout, panels and motion

This file holds the craft that stays the same whatever the page looks like. What the page looks like (ground, colours, type, how the land is drawn, the voice) is decided in Step 2 and written in `work/look.yml`; see `../../visual-style/SKILL.md`. Where this file gives a number, it is a tested default. Change it with a reason.

## Contents
- The frame
- Colour, by role
- Type and words
- The right-hand side
- Motion and the camera
- Making the world physical
- Small screens, slow machines, and people who do not want motion
- Things that went wrong, and what fixed them

## The frame

The world fills the left 64% of the window. Words and the diagram take the right 36%. On a narrow screen (under 820 px) the world takes the top 42% and everything else stacks below it.

```
┌──────────────────────────────┬───────────────┐
│                              │  One line.    │   h1, set low so it sits just above the diagram
│        the world             │  Smaller line │
│     (a WebGL canvas)         │               │
│                              │  the diagram  │   one panel at a time, cross-faded
│                              │   or dial     │
│  small print: what is real   │  Pause · New  │   nav, bottom right
└──progress line, 2 px─────────┴───────────────┘
```

- The ground is one colour everywhere. The canvas has no frame: its right edge and bottom fade out with a CSS mask, so the world sits in the page instead of in a box.
- Leave a lot of empty ground, dark or light. It is what makes the rest look considered.
- The small print sits bottom left for the whole page. The progress line is two pixels along the bottom edge and disappears in explore mode.
- No header, no logo, no footer, no card borders, no drop shadows on panels.

## Colour, by role

The look file gives the values. The roles do not change.

| Role | Token | Rule |
|---|---|---|
| Ground | `--bg` | one colour, everywhere |
| Main text | `--ink` | contrast 7 or more on the ground |
| Secondary text | `--ink2` | 4.5 or more |
| Labels, small print | `--ink3` | 4.5 or more |
| Axes, tracks, button edges | `--track`, `--edge` | the label colour at 15–40% |
| Each meaning | `--water`, `--made`, … named by the storyboard | one to four; each stands off the ground at 3 or more |
| The turn | one of the meanings | the loudest colour on the page, used for nothing else |
| A drop in flight | `--drop` | brighter than the water on a dark ground, darker on a light one |

- **A colour means one thing**, in the world and in the diagram, for the whole page. Fresh water is the same blue in the stream, in the hydrograph line and in the caption's key.
- **Save the loudest colour for the turn.** In the mining page orange means salt and nothing else. In the river page only the dial is orange, because the dial is the point.
- Three meanings is plenty. A fourth is the limit.
- Words stay in the text colours. A coloured line, dot, bar or one bold number carries the meaning.
- Never let colour be the only difference: back it with position, shape, motion or a dash.
- The land is quieter than what happens on it, in any finish. In full colour, keep it muted and darker than feels right. In relief, keep it pale and nearly grey.

## Type and words

- System fonts only, from the look file: a display stack for the line and for numbers, a text stack for everything else. They may be the same.
- The line (`h1`): `clamp(22px, 2.3vw, 46px)`, line height 1.16, `text-wrap: balance`.
- The smaller line: `clamp(15px, 1.3vw, 25px)` in the secondary colour, `text-wrap: pretty`.
- Captions and diagram labels: 13 px, in the label colour. Big readouts: 54 px, tabular numerals.
- One line and one smaller line on screen at a time. The line is at most about eight words and should stand alone; the smaller line adds the number or the where. Change both with a short fade (0.4 s out, then in).
- Plain words beat symbols and jargon. "Saltiness, as electrical conductivity (µS/cm)", not "SC".
- Write numbers the way a person would say them. Use real typographic marks: ’ × ° ² ³ µ and a non-breaking space between a number and its unit.
- The last line of the story is the turn, said plainly in the look's voice. Hold it for at least ten seconds.

## The right-hand side

One panel at a time in a fixed stage, cross-faded. The look file's `diagram` line says how they are dressed (rounded or square, framed or open). The panels in use so far:

| Panel | Use it for | Notes |
|---|---|---|
| **Dial** | the one quantity the viewer controls | a half circle with an arc and knob in the turn colour, a large number under it, 2–4 readouts below. Works with a finger, a mouse and arrow keys. |
| **Sliders** | two or three independent causes | one row each: name, a why, a native range input, a bar that answers |
| **Bars** | comparing a few totals | thin, grow one after another |
| **Rows** | a short argument in three or four facts | each row has a big number and one line; rows appear one at a time and stay |
| **Time series** | real records | drawn left to right as the story's clock crosses them; label lines directly |
| **Section or histogram** | the shape of the world, measured | computed from the same arrays as the picture; "before" as an outline, "after" filled |
| **Loop** | a cycle of causes | circles on a ring, lit one at a time |

Rules for all of them:

- Draw with inline SVG or plain elements, coloured only through the look's tokens. No chart library.
- No gridlines beyond two or three faint reference lines. No boxed legend: put the name beside the line or in the caption.
- Every panel has a caption in small type that says what it is, where the data are from, and what each colour means. For real records, name the place, the dates and the paper.
- Draw-on takes 4–8 s. The viewer should see it being drawn.
- Keep the panel's form and change its contents. The same chart frame for flow and then for salt lets the difference do the talking.

## Motion and the camera

- Everything eases. `ss(a, b, t)` (smoothstep between two times) drives nearly every change. Nothing pops and nothing moves at constant speed.
- Fades take 0.5–1 s. Big changes to the world take 8–14 s; a slow change is how intuition forms.
- The camera eases between a list of shots `[t, azimuth, elevation, distance, target]` and never cuts. Whether it drifts all the time or holds still between moves is the look's choice.
- Check the last frame of every camera move, not just the first. The subject drifts into the words when nobody looks.
- Water is the pointer. Rain falls when the story is about water, and only on the part of the land under discussion.
- In explore mode the world answers a hand in under 100 ms, and the state eases toward the dial instead of jumping.

## Making the world physical

- **A block, not a map.** The land is cut out of the earth, with sides, and sits in the page as an object. Whether it floats in the dark or rests on a table with a shadow is the look's choice.
- **Light it once, well.** One key light from one side, real cast shadows and sky openness, baked into a texture whenever the land changes. Heights drawn about 2× and labelled so.
- **Make streams from the routing.** Lines along the drainage network, width growing with the land they drain.
- **Drops** are short streaks with a tail, running the real flow paths. A few hundred at most. Each kind of flow gets its own behaviour as well as its own colour: surface drops are quick; water moving through rubble is slow and drawn through the surface.
- **Overlays are layers the viewer can toggle** in explore mode.
- True scale where you can, stated on the page: cell size in metres, vertical stretch.

## Small screens, slow machines, and people who do not want motion

- Under 820 px wide, stack: world on top, words, diagram, buttons. Check it at 375 × 812 in a browser's device mode (`shots.py` cannot go narrower than 500 px).
- Measure frame time; if 60 frames average over 21 ms, draw the canvas at 85% resolution, and again if needed, down to 60%.
- `prefers-reduced-motion`: skip the story, build the world at once, open in explore mode with no rain and no camera drift.
- The dial is a real slider to assistive technology: `role="slider"`, `aria-valuenow`, `aria-valuetext` that says the number and its consequence, arrow keys, a visible focus ring.
- The words live in an `aria-live="polite"` region. The canvas has an `aria-label` that says what it shows and how to use it.
- Space bar pauses. Buttons are at least 40 px tall.

## Things that went wrong, and what fixed them

| Symptom | Fix |
|---|---|
| Mined land glared white | Darken spoil and grass albedo; the story colour must be the loudest thing |
| Underground drops could not be seen | Draw them without the depth test at the old ground level, larger and longer than surface drops |
| Overlay colours looked pastel | Raise saturation of the overlay, lower the land's under it |
| A hydrograph too busy to read | Floor the log axis at 0.01 mm a day and shade the season the words mention |
| Camera too close to see the change | Pull back before the change starts; lean in afterwards |
| Two glowing colours added to white | Keep the meanings in separate channels and mix the colours, do not add them |
| Looks like plastic | Less saturation, more variation between neighbouring cells |
| Stair-stepped rivers on a grid | Ease the line vertices toward their neighbours before drawing |
| Words change while the eye is on the land | Change the words first, then start the motion a second later |
| First seconds show an unfinished world | Hold the story clock until the world is built, or make the building part of the opening |
| Glowing lines vanished on a light ground | Added light cannot show on white. Use the `ink` line mode: a pale casing, then the line drawn on |
| A pale relief looked dirty | Mid-grey shading on white reads as smudge. Lift the floor of the shading and let only cast shadows go dark |
| Frozen screenshots caught panels half faded | In frozen mode, turn CSS transitions off so a frame shows the finished state |
