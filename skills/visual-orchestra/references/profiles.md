# Four forms

The brief and the storyboard are the same for all of them. What changes is what you build and what the viewer can do.

## Microworld (default)

An invented world grown in the browser, a story, then a dial. One file of tens of KB.

Choose it when the idea is a **mechanism**: how something works, what follows from what, what one choice changes. Most "explain my paper" requests are this.

Follow the pipeline in `SKILL.md` as written.

### When the world is not a landscape

The examples are all valleys because the people who made them study water. The method is not about terrain. A microworld needs a subject that:

1. **can be grown from a seed by a rule** you can write in a page (erosion, growth, diffusion, a random walk, a lattice, orbits, a population on a grid);
2. **has a quantity the viewer can turn** that the rule responds to honestly;
3. **looks like something** when lit. A forest of 25,000 trees, a tissue of cells, a planet with a terminator, a reef. If the honest subject is a table of numbers, it is a chart, and a chart is not a microworld.

Keep the engine's shape (`microworld-build/references/engine.md`): a state `S`, a `story(t)` that sets it, a world that is recomputed from it, a picture drawn from the world, and frozen mode. Replace section 1 (the land) with your own rule. A 2D canvas is fine if the subject is flat; the lighting advice in `look.md` still applies as shading.

## Real-place page

A real elevation model, real mapped rivers and a satellite image, packed into one file of a few hundred KB, with the same story-then-dial behaviour.

Choose it when **the place is the evidence**: the story compares maps of a real valley, or the viewer needs to recognise where they are.

What changes:
- Step 4 builds from data instead of rules. `build.py` reads the rasters and vectors, quantises them (16-bit heights, a small JPEG or WebP image as a data URL, line vertices as deltas) and writes them into the template. See `microworld-build/references/real-data.md`.
- The page cannot invent a change to a real place. The dial reveals or thresholds real layers; it does not reshape the land.
- NOTES.md must carry the data licences and attributions, and they belong in the small print too.
- On an Apple Silicon Mac with R, `sonicray::sr_world()` makes a lit, turnable page of any place on Earth in one call, with path-traced shadows baked in. Use it when the place only needs to be seen, not explained: <https://github.com/matthewross07/sonic_ray>.

## Film

A rendered video, 30–120 s, silent, with a timed narration script.

Choose it when it must play **anywhere** (a talk on someone else's laptop, a social feed), or when the light itself is the point.

Load `skills/science-film/SKILL.md` after Step 3. It has its own build and check loop, and reads `work/look.yml` for palette, type and voice. Renders top out at 2560 × 1440; do not render 4K unless asked for by name.

## Game

A longer, player-paced piece (about fifteen minutes) where the viewer predicts, then tests, then finds out.

Choose it when the audience **already has an opinion** and the turn overturns it. People hold on to a wrong idea until they have bet on it.

What changes:
- Every reveal is preceded by a guess the player commits to.
- Nothing advances on a timer. Every line waits for the player.
- There is optional depth to find, and the ending opens questions and links to the fuller source instead of summarising.
- Slow is a feature. A two-minute game that tells the answer on its title card teaches nothing.

The engine in this pack is not built for games; use the principles and the look, and write the interaction to fit.

## Choosing, in one table

| If… | then |
|---|---|
| the idea is how something works | microworld |
| the viewer must recognise the place | real-place page |
| the place only needs to be seen | `sr_world()` |
| there is no browser, or no hands | film |
| the audience believes the opposite | game |
| the person asks for "a figure" | make the microworld, then freeze the best frame with `?t=` and give them both |
