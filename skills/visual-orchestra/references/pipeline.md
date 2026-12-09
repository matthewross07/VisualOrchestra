# The pipeline

```
     the person's topic, papers, data, earlier visuals, and any direction on the look
                               │
                 0. init_workspace.py  ──▶  work/
                               │
   ┌───────────────────────────┴───────────────────────────┐
   │ 1. BRIEF  (visual-brief)                              │
   │    read sources ─┐                                    │
   │    pull records ─┼─▶ work/brief.md   the turn         │   can fan out to sub-agents,
   │    past visuals ─┘   work/ledger.md  number → source  │   and run beside Step 2
   └───────────────────────────┬───────────────────────────┘
        GATE: turn is one sentence · every number has an opened source
                               │
   ┌───────────────────────────┴───────────────────────────┐
   │ 2. STYLE  (visual-style)                              │
   │    designer's word ▸ maker's work ▸ the source ▸ the subject
   │    palette.py ─▶ look ─▶ work/look.yml ─▶ check_look.py
   └───────────────────────────┬───────────────────────────┘
        GATE: check_look.py exits 0 · every borrowed choice names where it was seen
              the person has heard the look in two sentences
                               │
   ┌───────────────────────────┴───────────────────────────┐
   │ 3. STORYBOARD  (visual-storyboard)                    │
   │    state · chapters · beats · panels · the dial       │
   │    words in the look's voice ──▶ work/storyboard.md   │
   └───────────────────────────┬───────────────────────────┘
        GATE: one new thing per beat · dial = what the story changed
        (show the person storyboard and look together, for long stories or their own research)
                               │
   ┌───────────────────────────┴───────────────────────────┐
   │ 4. BUILD  (microworld-build)                          │
   │    copy the closest example ─▶ its look block ─▶ world ─▶
   │    story(t) ─▶ picture ─▶ panels ─▶ dial ─▶ frozen mode
   │    ──▶ src/template.html (+ build.py, data) ──▶ index.html
   └───────────────────────────┬───────────────────────────┘
        GATE: check_page.py exits 0
                               │
   ┌───────────────────────────┴───────────────────────────┐
   │ 5. CHECK  (visual-check)                ◀──┐          │
   │    shots.py ─▶ sheet.png ─▶ LOOK ─▶ fix ───┘  ×3+     │
   │    beside the source figure · check_ledger.py ·       │
   │    check_look.py --page · phone size · reduced motion │
   └───────────────────────────┬───────────────────────────┘
        GATE: a sheet newer than the last edit has been looked at
              every number on the page is in the ledger
                               │
   ┌───────────────────────────┴───────────────────────────┐
   │ 6. DELIVER  (visual-deliver)                          │
   │    STORYBOARD.md · NOTES.md · privacy_scan.py         │
   │    publish only if asked                              │
   └───────────────────────────────────────────────────────┘
```

## What each step is for

| Step | The question it answers | Where it usually goes wrong |
|---|---|---|
| Brief | What is the one thing, and is it true? | A topic instead of a turn. A number from a press release. |
| Style | What should it look and sound like, and whose taste is that? | Reaching for the last page's look. Borrowing a palette and forgetting the voice. |
| Storyboard | What does the viewer see, in what order, and what do they get to move? | Two new things in one beat. A diagram that is not driven by the state. |
| Build | Does the world really compute it? | Starting from an empty file. Animating an effect instead of simulating it. |
| Check | Is every frame clear, true and good to look at? | Trusting the code instead of looking at the frames. |
| Deliver | Can someone else stand behind this? | Notes that leave out what was not verified. |

## Going back

Steps feed forward, but looking sends you back, and that is normal.

- A frame that will not read clearly is often a storyboard problem (two things at once). Fix the beat, not the pixels.
- A number that fails the ledger check goes back to the brief. Either find the source or cut the number.
- A frame that does not sit beside the source figure sends you back to the look file, not to the shader constants.
- If the world will not do what the story says, change the story to what the world does, or improve the world. Do not fake the picture.

## What past builds cost

Measured at list prices for the model used, on one laptop. Use these to set expectations, not as promises.

| Build | Form | Size | Model time | Notes |
|---|---|---|---|---|
| Where does a river begin? | microworld | 36 KB | about 27 min, about $3 | started cold; reading and storyboard shared with the film were about $4 more |
| The same, real valley | real-place page | 345 KB | about 29 min, about $5 | real elevation, rivers and a satellite image packed in |
| The same, as a film | film | 66 MB | 5 min of writing, 19 min of rendering | started from an existing film pipeline |
| What a mountaintop mine leaves behind | microworld | 63 KB | one long session | four papers read, a year of real stream records packed in; cost not measured |
| Novel landforms, in the look of the paper | a restyle | 52 KB | not timed; part of a longer session | a second finish (relief, inked lines, a floor shadow) and a token block; the world and words unchanged |

Research is the part that varies. A one-idea page from a paper the person hands you is an afternoon. A four-minute story across a research programme is mostly reading.
