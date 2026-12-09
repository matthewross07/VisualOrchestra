# Files, and what must be in them

`init_workspace.py` writes empty versions of the four working files. Each step fills one in. The check scripts read them, so keep the headings and table shapes.

```
<project>/
├── index.html            built page (Step 4)
├── STORYBOARD.md         deliverable (Step 6)
├── NOTES.md              deliverable (Step 6)
├── src/
│   ├── template.html     the page source
│   ├── build.py          only if real records are packed in
│   └── <records>.json    packed data, with checksums
└── work/                 working files; not shipped
    ├── brief.md
    ├── ledger.md
    ├── look.yml
    ├── storyboard.md
    ├── style/            swatches from palette.py (Step 2)
    └── shots/            frozen frames and sheets from Step 5
```

## work/brief.md (Step 1)

```markdown
# Brief: <working title>

## The turn
<One sentence a viewer could repeat to a friend.>

## Who it is for
<Audience, where they will see it, how long they will give it.>

## The chain
<For stories over two minutes: three to five links, each raising the question the next answers.
 e.g. shape → water → salt → time>

## What is real, what will be invented
<The world is invented / real. The records that will be packed in. The figures that come from papers.>

## What is disputed or easy to get wrong
<The narrower claim, if the premise is contested. Press-release numbers that differ from the paper.>

## Could not find
<Sources that were blocked, paywalled or missing. Do not fill these gaps from memory.>
```

## work/ledger.md (Step 1, kept current to the end)

One row per number or factual claim that may appear on screen. The check script matches numbers on the page against the **Claim** and **Value** columns.

```markdown
| Claim | Value | Source | Where in the source | Opened? |
|---|---|---|---|---|
| Share of Laurel Branch that is mined | about 95% | Nippgen et al. 2017, doi:10.1021/acs.est.7b02288 | Table 1 | yes |
| Share of the mined stream's salt that leaves at baseflow | 77% | computed from `src/mud_river_wy2015.json` | — | computed; the paper does not report it, so keep it off screen |
| Slopes flatter after mining | 40% | Duke press release | — | **no: not in the paper, do not use** |
```

Rules:
- **Opened?** is "yes" only if you read the number in the source itself during this work, not in a search snippet or from memory.
- A row marked "no" stays in the ledger so nobody adds the number back later.
- Numbers computed from data you hold are allowed. Say "computed from <file>" as the source, and say in the notes that the paper does not report them.
- Numbers the world itself measures (kilometres of stream in this invented valley) are not in the ledger. They must be labelled on screen as belonging to "this valley".

## work/look.yml (Step 2)

What the page looks and sounds like, and where each choice came from. `check_look.py` reads it, so keep the keys. Hex colours go in quotes. Complete examples: `skills/visual-style/assets/looks/`.

```yaml
name: paper                    # a short name for the look
authority: source              # designer | maker | source | subject: whose taste this is
from: "Braswell, Mallard & Ross 2026, figures 1 to 4"
ground: light                  # light | dark

color:
  bg: "#ffffff"                # the ground
  ink: "#181818"               # main text: contrast 7 or more on bg
  ink2: "#484848"              # secondary text: 4.5 or more
  ink3: "#707070"              # labels and small print: 4.5 or more
  drop: "#0a1478"              # optional: a drop in flight

meanings:                      # one to four; the names become CSS tokens (--water, --made)
  water:
    color: "#1a2ac8"
    means: channels water made
    backup: thin lines that branch and widen downstream     # what besides colour tells it apart
  made:
    color: "#d62728"
    means: channels and ground people made
    backup: straight, parallel or evenly spaced
    turn: true                 # exactly one

type:
  display: '"Helvetica Neue", Helvetica, Arial, sans-serif'   # the line, and numbers
  display-weight: 500
  text: 'Georgia, "Times New Roman", Times, serif'            # everything else

finish:
  land: relief                 # dusk | relief | the name of a finish you will write
  lines: ink                   # glow (dark grounds) | ink (light grounds)
  block: "#343434"             # strata, or a colour for the cut sides
  floor: shadow                # none | shadow
  corners: 3px                 # buttons
  bar: 12px                    # bar height
  bar-corners: 0px

diagram: "ggplot theme_bw: square bars, thin frames, labels beside the marks"
camera: "slow and mostly level"
pace: "unhurried; each idea held about ten seconds"

voice:
  register: "the paper's plain-language summary: first person plural, short declaratives"
  person: we
  sample: "We call them novel landforms."
  avoid: "alarm, blame, superlatives"

borrowed:                      # two or more; each says what and where it was seen
  - "red for novel against a neutral for natural: Fig. 4"
left:                          # seen and not taken, with the reason
  - "the four-colour area ramp: four colours for one quantity"
```

## work/storyboard.md (Step 3)

```markdown
# <Title>  (<m:ss>, silent)

**The turn:** <sentence>

**The world:** <what it is, how big, what rules grow it>

**The state:** <name = meaning, range>; one per line. These are the only things that change.

**The dial:** <which state variable the viewer gets, its range, its readouts>

**Look:** <name of the look in work/look.yml>. **Meanings:** <name = what it means>, from the look file; which one is the turn.

**Chapters:** <Name 0:00 · Name 0:28 · …>   (for stories over 90 s)

| Time | In the world | Panel | Line | Smaller line | Say |
|---|---|---|---|---|---|
| 0–5 | bare land, slowly turning | — | Rain carved these mountains. | An invented valley in Central Appalachia. | "…" |

**Your turn:** <what the viewer can do, and what one tapped drop tells them>
```

## STORYBOARD.md (deliverable)

`work/storyboard.md`, corrected to match the finished page second for second. The **Say** column becomes the narration.

## NOTES.md (deliverable)

Headings, in this order. Leave none out; write "Nothing" under one if that is the truth.

1. **Title and one-paragraph description**, then a table of files and the URL parameters.
2. **What is real and what is invented**, including a table comparing the invented world's measurements with the real thing.
3. **Where the look came from**: the look's name and authority, then its `borrowed` and `left` lists.
4. **Every number on screen, and where it is from** (the ledger, tidied).
5. **What to be careful about**: every caveat an expert might raise, and every place the page simplifies.
6. **Not found**: sources that could not be opened.
7. **Not checked**: browsers, devices, frame rate, anything you did not see with your own eyes.
8. **Sources**, with DOIs or links.
