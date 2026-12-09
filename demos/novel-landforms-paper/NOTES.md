# Novel landforms, in the look of the paper

This is `demos/novel-landforms/` redrawn in the look of the paper it explains: Braswell, Mallard & Ross (2026), "Novel landforms: integrating people as key drivers of process and form in geomorphology", *Earth's Future* 14, [doi:10.1029/2026EF008833](https://doi.org/10.1029/2026EF008833). It exists to show that a microworld's look can come from its source.

| Address | Shows |
|---|---|
| `index.html` | the paper look |
| `index.html?look=night` | the earlier night look, from the same file |
| `index.html?look=survey` | a third look, made from the instruction "make it feel like an old survey sheet" |
| `index.html?t=110` | the story frozen at 110 s; `?t=999` opens explore mode |

## What changed, and what did not

The land, the story, its timing, every word and every number are the same as in `demos/novel-landforms/`. What changed:

- one block of tokens at the top of the file (ground, text colours, the two meaning colours, type, corners);
- a second way of drawing the land, `relief`: a pale shaded model that keeps a little of each surface's tint;
- lines drawn on as ink with a pale casing, instead of added as glowing light;
- solid sides on the block and a soft shadow under it.

## Where the look came from

The full record is `skills/visual-style/assets/looks/paper.yml`, and the reasoning is in `skills/visual-style/references/reading-a-source.md`.

| Taken | From |
|---|---|
| red for what people made, against a neutral for what water made | Fig. 4, where novel landscapes are red and natural ones black |
| grey shaded relief, charcoal block sides, a soft shadow on a white page | Fig. 3, the 3D blocks of the three sites |
| deep blue channels | Fig. 3, the upper end of the upslope-area ramp |
| green for the marsh | Fig. 3c and Fig. 1 |
| sans-serif lines over a serif body; square bars | the figure labels against the journal text; the plain framed panels |

Left out: the four-colour ramp for upslope area (four colours for one quantity) and the per-site frame colours (the page has one world).

## What to be careful about

- The two reds differ: the paper uses red for novel *landscapes* in a chart; this page uses it for people-made *channels and ground* on the land. The meaning is close but not the same.
- The blue is water-made channels here. In the paper's Fig. 3 blue is one end of a ramp of upslope area.
- The colours were softened from the figures' raw values so they sit beside text on a screen.
- Everything in the notes of the original page about what is invented and what is real applies here unchanged. The original page was made in a different session and has no `NOTES.md` in this repository.

## Not checked

Frames were looked at in headless Chrome at 1600 × 900, and at 375 × 812 in one browser's device mode at one moment of the story. Not checked: other browsers, a real phone, a projector, the story watched through at speed, or the paper's authors' opinion of whether it looks like theirs.
