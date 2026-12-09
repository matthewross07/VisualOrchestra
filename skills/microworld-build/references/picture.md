
# The picture: the look block, the renderer, finishes, lines and drops

Section 3 of every example draws the world with WebGL 2 and no libraries. This file maps it, and says where a look enters.

## Contents
- The look block
- Passes, in order
- The land shader
- Finishes
- Lines and drops
- The composite
- Panels
- Moving the look block into a page that lacks it
- Performance

## The look block

`river.html` and `landforms.html` begin their `<style>` with one block of tokens, and one more block per extra look:

```css
:root{                                   /* night */
 --bg:…; --ink:…; --ink2:…; --ink3:…; --track:…; --edge:…;
 --water:…;  --made:…;                   /* the meanings, named by the storyboard */
 --drop:…;
 --display:…; --display-weight:…; --text:…;
 --round:…; --bar-h:…; --bar-r:…;
 --finish:dusk;  --lines:glow;  --wall:strata;  --floor:none;
 color-scheme:dark}
html[data-look="paper"]{ … }
```

`python3 skills/visual-style/scripts/check_look.py work/look.yml --css` prints this block from the look file. The page's `<html data-look="…">` attribute picks the block; `?look=name` overrides it for a quick comparison.

The script reads the same tokens, once, before compiling shaders:

```js
const tok=k=>getComputedStyle(document.documentElement).getPropertyValue('--'+k).trim();
const rgb=k=>…, v3=k=>`vec3(…)`;                       // a token as a GLSL colour
const RELIEF=tok('finish')=='relief', INK=tok('lines')=='ink', SOLID=tok('wall')!='strata', SHADOW=tok('floor')=='shadow';
```

and writes them into the shared shader header as constants:

```glsl
const vec3 BG=…, WATER=…, MADE=…, DROP=…;
const bool RELIEF=…, INK=…, SOLID=…;
```

So a colour is defined in one place and used by the CSS, the inline SVG (through classes) and the shaders. The clear colour comes from `rgb('bg')`. Nothing else in the file names a colour, except the land's own materials inside the `dusk` finish.

## Passes, in order

| Pass | Program | Writes | When |
|---|---|---|---|
| Bake | `bake` | `texB` (2N × 2N): surface normal, sun shadow, sky openness | whenever the land changes |
| Floor | `floor_` | colour: the table and the block's soft shadow | each frame, if `--floor:shadow` |
| Sides | `wall` | colour: the cut sides of the block | each frame |
| Land | `land` | colour | each frame |
| Lines | `line` | a second colour attachment: one channel per meaning, one for drops | each frame, `MAX` blending |
| Show | `show` | the screen: land plus lines, composited | each frame |

The first three colour passes render into 4× multisampled renderbuffers, which are blitted to textures for the composite.

- `texH` (N × N, float) holds the heights and whatever else the vertex shader needs. The land mesh has no vertex buffer: positions come from `gl_VertexID` and `texelFetch`.
- The bake marches 48 to 64 steps toward the sun for a soft shadow, and looks along 10 to 12 directions for how much sky each point sees. It costs a few milliseconds, so it runs only when the land changes (keyed on the state numbers that move the land).

## The land shader

Every finish gets the same inputs:

| Name | What it is |
|---|---|
| `a` | albedo: the colour of the ground's material (forest, rock, field, spoil, marsh), built from slope, height and noise |
| `n`, `slope` | surface normal after fine bump, and 1 − n.y |
| `sun` | direct light, 0 to 1, including the baked cast shadow |
| `b.w` | sky openness, 0 in a slot canyon, 1 on a plain |
| `dist`, `v` | distance and direction from the eye |
| masks | per-example: `mn` mined, `cl` cleared, `k.b` marsh, `wet`, `snow`, `wood` |

Build `a` first, whatever the finish. It is the land's description of itself, and a finish is a way of drawing that description.

## Finishes

**`dusk`** lights `a` with a warm key (`vec3(1,.70,.40)*4.4`), a cool sky fill scaled by openness, adds mist toward a dark blue with a warm tint near the sun, and runs a filmic `tone()` curve. Keep albedos dark and muted; the light does the work.

**`relief`** throws away most of the darkness of `a` and keeps a little of its hue:

```glsl
if(RELIEF){
  float l=dot(a,vec3(.3,.6,.1));
  vec3 pa=clamp(mix(vec3(1.),a/max(l,.004),.09),0.,1.08)*(.90+.35*l)      // nearly white, faintly tinted by material
          *mix(vec3(1.),BG/max(BG.r,max(BG.g,BG.b)),.6);                  // and by the page it sits on
  …material accents: mined ground a flat grey, marsh a green, gullies tinted with MADE…
  vec3 c=pa*(.60+.44*sun)*(.78+.22*b.w);                                   // even light: cast shadows read, nothing goes black
  o=vec4(c,1);return;}                                                     // no tone curve
```

**To add a finish**, say `contour`:

1. Name it in the look file (`finish.land: contour`) and add `const bool CONTOUR=${tok('finish')=='contour'}` beside `RELIEF`.
2. Add a branch after `a`, `sun` and the masks are computed. Return before the dusk lighting.
3. Decide what the sides and the floor do (`--wall`, `--floor`).
4. Decide the line mode. On a light ground it is `ink`.
5. Make frames at three times and from the lowest camera angle the story uses. Finishes that look fine from above often fail at a grazing angle.
6. Squint. The meaning colours must still be the loudest things in the frame.

## Lines and drops

Streams are instanced quads, one per segment of the eased network: endpoints, width from drainage area, a distance along the stream for pulses, and a kind. The fragment shader writes coverage into one channel of the second colour attachment per meaning (`R` for what water made, `G` for what people made in landforms; `B` for drops). Blending is `MAX`, so overlapping lines do not add up to white.

Drops (`pour`, `run`, `tails`) follow `rcv` from cell to cell at `14 + 9·log2(A)` cells a second, and are drawn as tapered tails of the last 14 to 18 cells. Cap them at 600 to 900.

If a meaning's lines must show through the land (buried streams, water in rubble), draw them a second time with the depth test off at a fraction of the strength.

## The composite

`show` takes the land colour and the line channels with a mip chain of the latter.

- **`glow`**: darken the land a little under the lines, mix each meaning's colour in by its channel, then add blurred copies from the mips as a halo.
- **`ink`**: mix toward a pale casing where the blurred channels are non-zero, then mix each meaning's colour in by its sharp channel. No addition, so it holds on white.

Each meaning has its own channel and its own colour constant, so two meanings crossing give one colour over the other, never a third colour.

## Panels

Panels are HTML and inline SVG in `<div class="box off" id="…">`, drawn by a build function (once) and a draw function taking progress 0 to 1. Style them through classes that use the tokens (`fill:var(--made)`, `stroke:var(--ink3)`). Do not write colours into SVG attributes: the mine example does, which is why it cannot change look without edits.

## Moving the look block into a page that lacks it

For `mine/template.html` or an older page:

1. Replace the `:root{…}` line with the block from `river.html`, with your look's values. Point `body` at `var(--bg)` and `var(--text)`, `h1` and numbers at `var(--display)`.
2. Replace every colour in CSS and inline SVG with a token (search for `rgb(` and `#`).
3. Add the `tok`, `rgb`, `v3` helpers and the four flags after the `url` line.
4. In the shader header, replace `BG=vec3(7,11,20)/255.` with `BG=${v3('bg')}` and add a constant per meaning.
5. In `show`, replace the literal line colours with the constants, and add the `INK` branch.
6. In `draw()`, clear to `[...rgb('bg'),1]`.
7. If the look is not `dusk`: add the finish branch in `land`, the `SOLID` branch in `wall`, and the `floor_` program and its draw call.

`check_look.py work/look.yml --page index.html` then confirms the tokens match the look file.

## Performance

- Frame budget 16 ms. The page averages 60 frame times and drops canvas resolution to 85%, then lower, if the average passes 21 ms.
- The bake is the expensive pass. Key it on the state so it runs only when the land moves, and during a slow land change let it run every frame: 384² is fine.
- Line instances are static buffers. Only the drop buffer is rewritten each frame.
- Do not read pixels back. `pick()` finds the cell under a finger by marching a ray over the height array in JavaScript.
