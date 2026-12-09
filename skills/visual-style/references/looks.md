
# Looks that exist, and looks that could

Three looks are built and can be switched on in the example pages by adding `?look=name` to the address. Their files are in [../assets/looks/](../assets/looks/), and a frame of each is beside them.

## Contents
- Night
- Paper
- Survey
- The same world three ways
- Looks nobody has built yet
- Adding a finish

## Night

![night](../assets/looks/night.jpg)

`authority: maker`. A lit block of land floating in near-black, under a low warm sun with a cool sky fill. Water is a glowing blue line; the turn is orange. One sans serif. The camera never stops.

- **Suits:** a screen in a dim room, a phone, anything meant to feel like a film. Mechanisms where the path of water or light is the story.
- **Strains:** a projector in a lit lecture hall, print, a page that sits inside a white website.
- **Finish:** `dusk`, `glow`, `strata`, no floor.

## Paper

![paper](../assets/looks/paper.jpg)

`authority: source`. A white journal page. The land is a pale grey relief model with charcoal sides, casting a soft shadow, as in the paper's own 3D figures. Channels are inked on in deep blue; red marks only what people made. Sans-serif lines over a serif body, square bars.

- **Suits:** explaining a paper to people who will also read the paper; a lit room; a page embedded in a journal, a lab site or a report.
- **Strains:** long stories that need mood; subjects where the colour of the ground matters (forest loss, snow).
- **Finish:** `relief`, `ink`, a solid block, a floor shadow.

## Survey

![survey](../assets/looks/survey.jpg)

`authority: designer`, from the instruction "make it feel like an old survey sheet". Cream paper, sepia ink, a plaster model with tan sides, river blue and vermilion. A book serif throughout, bars as thin as a scale bar.

- **Suits:** history, land surveys, anything about measuring; audiences who like maps.
- **Strains:** data-heavy panels, which want a crisper type.
- **Finish:** the same as paper. Only tokens differ, which is why it took ten minutes.

## The same world three ways

`demos/novel-landforms/` is the night look, `demos/novel-landforms-paper/` is the paper look, and adding `?look=survey` to either gives the third. The land, the story, the sliders and the numbers are identical. Only the look block at the top of the file changed.

What changed between night and paper, by depth:

| Depth | Change |
|---|---|
| Tokens | ground, three text colours, two meanings, drop colour, two type stacks, corner radius, bar shape |
| Finish | a `relief` branch in the land shader (about ten lines), an `ink` branch in the composite (three lines), a solid wall colour, a floor quad for the shadow (six lines) |
| Form | none: the panels kept their layout |
| Voice | none: the lines were already in the paper's register |

## Looks nobody has built yet

These are sketches to show the range. Each would need the work in the last column, and none has been tested.

| Look | Where it would come from | Ground and ink | Land | Needs |
|---|---|---|---|---|
| **Blueprint** | an engineering source; dam, mine or road design | deep blue, white line | contours and section lines only, no shading | a `contour` finish |
| **Field notebook** | a maker who sketches; ecology, geology field courses | off-white, pencil grey, one watercolour wash per meaning | soft hatching by slope | a `hatch` finish; a hand-set serif italic for the smaller line |
| **Satellite** | remote-sensing papers | black | false-colour composite: vegetation red, water black, bare ground cyan | a `falsecolour` finish; meanings chosen to avoid the composite's hues |
| **Museum model** | outreach for children; a visitor centre | warm grey wall, black label text | painted plaster with flat colours and a hard shadow | tokens and a flatter `relief` |
| **Newsprint** | a story for a newspaper's site | newsprint off-white, black | halftone dots by shade | a `halftone` finish; a condensed headline face |
| **Lab bench** | cell biology, chemistry (not a landscape at all) | white or black by the microscope mode | the subject's own imaging convention: phase contrast, fluorescence | a different world as well as a finish; see `../../visual-orchestra/references/profiles.md` |

## Adding a finish

A finish is how the land shader turns a surface (its kind, slope, sun and sky openness) into a colour, plus how the composite lays lines over it. The engine gives every finish the same inputs: the albedo `a` that says what kind of ground it is, the baked sun term and sky openness, the line channels. The steps are in `../../microworld-build/references/picture.md` under "Finishes". Budget an hour, and three rounds of `shots.py`.

Two rules for a new finish: it must work from any camera angle the story uses, and the story colours must still be the loudest thing in the frame.
