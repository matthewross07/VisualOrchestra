
# Reading a source for its look and voice

A paper already has a look. Its authors chose a ground, a way to draw land, and one colour for the thing they are arguing about. A page that explains the paper in that look feels like it belongs to them, and readers who know the paper recognise it.

## Contents
- What to look for in the figures
- What to listen for in the prose
- From what you saw to a look file
- When the source's look breaks a rule
- Worked example: one paper, start to finish
- When there are no figures worth reading

## What to look for in the figures

Look at every figure at full size before you measure anything. Then run `palette.py` and compare what it counted with what you saw.

| Look for | Ask | It becomes |
|---|---|---|
| **Ground** | White page, black slide, tinted paper? | `ground`, `color.bg` |
| **Ink** | Pure black, soft grey, a coloured ink? | `color.ink`, and softer steps for `ink2`, `ink3` |
| **The argument colour** | Which single colour marks the thing the paper is about? It is often the smallest colour in the figure and the one the caption names. | the meaning with `turn: true` |
| **The comparison colour** | What is it set against? Black, grey, a cool hue? | a second meaning, or the ink itself |
| **How land or data is drawn** | Shaded relief, a satellite image, contours, a photograph, a schematic? Lit from where? | `finish.land` |
| **How lines are drawn** | Thin and sharp, thick and soft, cased, dashed? | `finish.lines` |
| **The object** | Does the subject float, sit on a table and cast a shadow, fill the frame? | `finish.block`, `finish.floor` |
| **Diagram idiom** | Boxes and arrows, ggplot panels, hand sketches, a loop? Panel letters? Legends or direct labels? | `diagram` |
| **Type** | Serif or sans in the figures? In the body? Any small capitals, italics for variables? | `type.display`, `type.text` |
| **Density** | One idea per panel or twelve? How much empty space? | `pace`, and how many panels the storyboard allows |

A hue that returns in several figures was chosen. A hue that appears once may be a default of the plotting software. `palette.py` lists the ones that return.

## What to listen for in the prose

Read the abstract, the plain-language summary if there is one, the first paragraph and the last. Write down:

- **Who speaks.** "We", "the authors", nobody (passive), "you".
- **Sentence length** in the plainest passage. Count a few.
- **Stance.** Does it report, propose, warn, argue, wonder? A framework paper offers; a monitoring paper reports; an op-ed argues.
- **What it will not say.** The hedges are information. "We suggest" is a decision not to write "we show".
- **Its own words for its own idea.** Use their term, defined once, instead of a friendlier one you invented.
- **How it ends.** On a finding, a recommendation, open questions?

This becomes `voice.register`, `voice.person`, `voice.sample` and `voice.avoid`. The storyboard writes every line on screen in that register. A page for a cautious framework paper that ends on a slogan has changed what the paper said.

The voice of a source is a starting point for a general audience, not a ceiling on plainness. Keep the stance and the person; drop the jargon and the subordinate clauses.

## From what you saw to a look file

1. Write the observation and where you saw it: "red for novel, black for natural: Fig. 4".
2. Decide whether it carries over, and at what depth (token, finish, form, voice).
3. Put it under `borrowed`, or under `left` with the reason.
4. Soften measured colours a little for the screen if they are raw primaries (`#ff0000` on white vibrates beside text). Keep the hue.
5. Derive what the source does not give you. It will rarely have a colour for a drop of water in flight, or a small-print grey. Derive them from what it does have and say so.

Aim for six or more `borrowed` lines on a real source. Two is the minimum the checker accepts, and a look with two has usually only borrowed a palette.

## When the source's look breaks a rule

The fixed rules in [fixed-and-free.md](fixed-and-free.md) outrank the source. Typical conflicts:

| The source does | Do |
|---|---|
| Uses a rainbow or four-colour ramp for one quantity | Take one hue from it for that quantity and note the rest under `left` |
| Marks its key contrast in red against green | Keep one of the hues, move the other to blue or to ink, and give both a non-colour backup |
| Sets pale grey text on white | Keep the family and weight, darken until `check_look.py` passes |
| Uses a different colour per site or panel | A microworld is one world. Keep the colour that follows the idea, not the place |
| Has twelve panels in a figure | One panel at a time. The density goes into the notes, not onto the screen |

Say what you changed in `left`. The maker should be able to see that you noticed.

## Worked example: one paper, start to finish

The source: Braswell, Mallard & Ross (2026), "Novel landforms: integrating people as key drivers of process and form in geomorphology", *Earth's Future* 14, [doi:10.1029/2026EF008833](https://doi.org/10.1029/2026EF008833). Seventeen pages, four figures. No direction from the designer, so this is rung 3.

**What `palette.py` measured** (three of the four figures):

```
Fig. 3   ground #ffffff (light)   ink #323332   76% of the picture is grey or white
  #0000cc  indigo        12.3%
  #1aca8c  blue-green     8.5%
  #5e0f97  violet         1.0%
Fig. 4   ground #ffffff (light)   ink #130d0d   97% of the picture is grey or white
  #f60306  red            2.6%
Fig. 1   ground #ffffff (light)   ink #7c8385   90% of the picture is grey or white
  #138d8e  cyan           7.2%
  #efeb5b  yellow         1.1%
```

**What looking added.** Figure 4 plots natural landscapes in black and novel ones in red: two and a half percent of the pixels, and the whole argument. Figure 3 shows three sites as grey shaded-relief blocks with charcoal sides and soft shadows, sitting on the white page like models on a table, with channels tinted by upslope area from green through blue to violet. Figure 2 is a loop of circles and boxes inside dashed frames. Labels are grey sans serif; the body is a journal serif. The panels are plain ggplot frames with letters.

**What the prose sounds like.** First person plural throughout. "We suggest", "here we suggest a starting point". A plain-language summary in short declaratives. It closes on research opportunities, as questions.

**What it became** ([assets/looks/paper.yml](../assets/looks/paper.yml)):

| Seen | Where | Decision |
|---|---|---|
| Red against black for novel against natural | Fig. 4 | red is the turn; it marks only what people made |
| Deep blue for the largest channels | Fig. 3 | blue means channels water made |
| A four-hue ramp for upslope area | Fig. 3 | left out: four colours for one quantity. Width carries drainage area instead |
| Grey relief, charcoal sides, soft shadow | Fig. 3 | a new finish, `relief`, with a solid block and a floor shadow |
| Green marsh | Fig. 3c, Fig. 1 | the marsh keeps a green tint inside the relief; it is land, not a meaning |
| Orange, blue and purple frames per site | Fig. 3 | left out: the page has one world |
| Grey sans labels over a serif body | all figures | Helvetica for the line and numbers, Georgia for the smaller line |
| Plain framed panels, direct labels | Fig. 4 | square bars, no rounded corners, no legend box |
| A loop of circles | Fig. 2 | the page's own loop diagram keeps circles on a ring |
| "We suggest"; ends on opportunities | abstract, section 5 | first person plural; the last panel is three questions |

The finished page is `demos/novel-landforms-paper/` in the repository, and the same world in the maker's earlier night look is `demos/novel-landforms/`. Put a frame of each beside Figure 3 of the paper and the difference is plain.

What this example does not show: the words of the two pages are the same. The night version was already written in the paper's we-voice, so the voice half of the look had nothing to change.

## When there are no figures worth reading

Some sources have only tables, or figures made by default settings nobody chose. Then:

- Go down a rung: take the look from the subject. Salt marsh at low tide, a coal seam, lab glassware, a herbarium sheet and an ice core each have a ground, a palette and a texture.
- Borrow the best convention in the field: geologic map colours, the blue-to-red of a temperature anomaly, the false colour of a satellite band combination. People in the field read these without a key.
- Write `authority: subject` and list what you looked at under `borrowed`, the same as for a paper.
