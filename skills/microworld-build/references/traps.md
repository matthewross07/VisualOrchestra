
# Traps

Each of these cost real time in the builds this pack came from. Skim before you start; search here when something is wrong.

## Contents
- Shaders
- Time and the story
- The world
- The look
- The page
- Checking

## Shaders

| Trap | What happens | Do |
|---|---|---|
| A GLSL reserved word as a variable (`patch`, `sample`, `filter`, `input`, `output`, `common`, `active`) | The shader fails to compile; the canvas is the clear colour; the only clue is in the console | `prog()` logs the compile error. Open the console first when the canvas is blank |
| A JavaScript name reused for a helper and a variable (`look` the function, `look` the loop variable) | A blank page and one line in the console | Keep helper names short and odd (`tok`, `v3`) |
| Adding two glowing colours | Where they cross, white | One channel per meaning, `MAX` blending, mix colours in the composite |
| Additive glow on a light ground | The lines disappear | `--lines:ink` |
| Float textures filtered without the extension | Blocky land on some phones | Ask for `OES_texture_float_linear`; fall back to `NEAREST` and the mesh still works |
| A baked texture keyed on nothing | Lighting from the old land after the dial moves | Key the bake on the state numbers that move the land |
| Integer and float mixed in GLSL ES 3 (`float x = 1;`) | Compile error on some drivers only | Write `1.` everywhere |

## Time and the story

| Trap | What happens | Do |
|---|---|---|
| `story(t)` accumulates (`S.x += …`) | Frozen frames differ from the played story | Every state number is an expression in `t` |
| A long first frame after a hidden tab | The story jumps ahead | Clamp `dt` to 50 ms in `frame()` |
| `requestAnimationFrame` stalls in a hidden pane or headless browser | Screenshots of an unbuilt world | Frozen mode builds the world synchronously before the first draw |
| Words and motion start together | Nobody reads the words | Change the line, wait a second, start the motion |
| A beat's time edited in one place | The camera arrives late, the panel early | Search the file for the old second; `shots`, `beats`, `panels`, `rain` and the ramps all hold times |
| CSS transitions in frozen mode | Screenshots catch panels half faded | `html.frozen *{transition:none!important}` |
| The story clock starts before the world is ready | The first words play over a lump | Hold `t` at 0 until `ready`, or make the building the opening shot |

## The world

| Trap | What happens | Do |
|---|---|---|
| `Math.random()` in the land | A different valley on every load; numbers in the notes are wrong | Seeded `rnd` only |
| One seed tested | Seed 7 is lovely and seed 8 has the outlet on a cliff | Try five |
| Pits after reshaping | Drops stop in the middle of a slope | Re-run the priority flood after any change to heights |
| Rivers along the grid | Stair-steps and 45° reaches | Wobble the slopes while eroding; ease the polylines afterwards |
| Land moved without counting volume | The fill is bigger than the cut and an expert notices | Conserve it, with a named bulking factor |
| A number typed into a panel | It stops matching the land on the next seed | Measure it from the arrays |

## The look

| Trap | What happens | Do |
|---|---|---|
| Starting from an example and keeping its look | Every page is dark blue | Step 1 of the build is replacing the look block |
| A colour written into an SVG attribute or a shader | The look changes and one bar stays orange | Tokens only; search for `rgb(` and `#` outside the look block |
| A light ground with the `dusk` finish | Dark, heavy land on white, like a hole in the page | Light grounds want `relief` or a finish of their own |
| A relief shaded like a photograph | Mid-grey smudge | Lift the floor of the shading; let only cast shadows go dark |
| Land louder than the story | The eye stays on a bright field | Squint at a frame; quieten the land |
| A font named that the machine lacks | Fallback metrics break a line in two | End every stack with a generic family, and check the frame on a machine without the first font if you can |

## The page

| Trap | What happens | Do |
|---|---|---|
| `100vh` on a phone | The buttons sit under the browser bar | `height:100vh; height:100dvh` |
| A canvas with `touch-action` unset | The page scrolls when the viewer turns the land | `touch-action:none` on the canvas and the dial |
| A dial that only works with a mouse | Unusable by keyboard and on some phones | Pointer events, arrow keys, `role="slider"` with `aria-valuetext` |
| The small print overlaps the buttons at 375 px | The honesty line is unreadable | Check the narrow layout every time the words change |
| `/*DATA*/{}` shipped | An empty chart | `check_page.py` fails it; run `build.py` |

## Checking

| Trap | What happens | Do |
|---|---|---|
| Checking only the start of each beat | The middle of a camera move puts the subject under the words | Sample the middles: `shots.py` at the midpoint of every move |
| Trusting the code | "It should be orange" | Look at the frame |
| A sheet from before the last edit | You approve a page that no longer exists | Re-run `shots.py` after every change |
| Reading a number off the page and trusting it because it is on the page | It was a placeholder | `check_ledger.py` |
