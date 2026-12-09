
# NOTES.md, heading by heading

The notes are the page's conscience. They are written for the maker, who has to answer for the page, and for a careful stranger. Keep them plain and complete. Two finished examples are in the repository: `demos/mountaintop-mine/NOTES.md` and `demos/river-begins/NOTES.md`.

## 1. Title and description

One paragraph: what the page is, the turn, how long the story runs. Then two small tables.

| File | What it is |
|---|---|
| `index.html` | the page |
| `src/template.html`, `src/build.py`, `src/<data>.json` | how it is built |

| Address | Shows |
|---|---|
| `index.html?t=94` | the story frozen at 94 s |
| `index.html?t=999` | explore mode |
| `index.html?seed=3` | a different world |
| `index.html?look=paper` | another look, if the page carries more than one |

## 2. What is real and what is invented

Say it in two sentences, then show how close the invented world is to the real thing.

| | This invented valley | Central Appalachia | Source |
|---|---|---|---|
| Relief | 310 m | 300–500 m | … |
| Stream length per km² | … | … | … |

List every model constant that stands for something physical (a bulking factor, an angle of repose) with its value and where the value comes from. If a constant was tuned by eye, say "chosen to look right".

## 3. Where the look came from

The look's name and authority, then the `borrowed` and `left` lists from `work/look.yml`, as sentences or a table. The maker should be able to see what was taken from their figures and what was left behind, and to say "no, not that".

## 4. Every number on screen

The ledger, tidied: claim, value, source, where in the source. Include numbers computed from packed data ("computed from `src/…json`; the paper does not report it") and the encoding's resolution.

## 5. What to be careful about

Every caveat from the wince test. Typical entries:

- where the picture exaggerates (vertical stretch, features drawn larger than life);
- where the model simplifies (no groundwater, one rock type, steady rain);
- where a line on screen is shorter than the truth, and what the full sentence is;
- where two sources disagree, and which one the page follows;
- days or values dropped from a real record, and why.

## 6. Not found

Sources that were paywalled, blocked or missing. Numbers that turned out to come from a press release and were cut.

## 7. Not checked

What you did not see with your own eyes. Be specific: "Checked in headless Chrome at 1600 × 900 and 375 × 812. Not checked in Safari or Firefox, on a real phone, on a projector, or played through at speed." Never "Nothing".

## 8. Sources, credit, and who made it

Papers with DOIs. Data with licences. Then a line on authorship, in the maker's own words where they have them. For example: "Made by <maker> with Claude (Anthropic) writing the code under direction. The science, the choice of what to show and the responsibility for errors are <maker>'s."
