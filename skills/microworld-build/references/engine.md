# Anatomy of a microworld

All three examples are one HTML file with the same parts in the same order. Learn the shape from `assets/examples/river.html`; it is the shortest.

## Contents
- The file, top to bottom
- The script's sections
- The state `S`
- `story(t)`: the story as a function of time
- `act(dt)` and `frame(now)`: time
- Explore mode
- Frozen mode
- URL parameters
- Changing a microworld without breaking it

## The file, top to bottom

```html
<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The line someone would search for</title>
<style> … about 60 lines: palette as CSS variables, the two-column frame, panels, the narrow layout … </style>

<canvas tabindex="-1" aria-label="What the world is. Drag to turn it, tap to release a drop of water."></canvas>
<main>
 <div id="words" aria-live="polite"><h1></h1><p></p></div>      <!-- the line and the smaller line -->
 <div id="stage">
  <div class="box off" id="…">…</div>                            <!-- one per panel; "off" hides it -->
  <div class="box off" id="dial"> <svg role="slider" tabindex="0" …> … </svg> <div id="facts"></div> </div>
 </div>
 <nav><button id="play">Pause</button><button id="fresh">New valley</button></nav>
</main>
<div id="label">An invented valley, made by math in your browser. …what is real…</div>   <!-- the small print -->
<div id="prog"></div>                                                                    <!-- progress line -->
<script>'use strict'; … </script>
</html>
```

There is no `<head>` or `<body>` tag (the parser supplies them), no framework and no module system. The whole script is one scope.

## The script's sections

Each begins with a banner comment. The numbers differ between examples because some have extra sections; the order does not.

| Section | In `river.html` | What it holds |
|---|---|---|
| helpers | top | `$`, `clamp`, `mix`, `ss` (smoothstep between two values), `url`, `frozen`, `still` |
| real records | (mine only: 0) | the packed data and its decoders |
| **THE LAND** | 1 | grid constants, typed arrays, seeded noise, `birth(seed)`, `route()`, `erode()`, measuring functions |
| what people do | (mine: 2, landforms: 2) | the model of the change: where, in what order, how much; conserving what is moved |
| **THE PICTURE** | 2 | WebGL2 programs, textures, `upload()`, `aim()` (camera), `pick()` (finger to cell), `draw()` |
| **DROPS** | 3 | `pour(cell)`, `run(dt)`: drops stepping cell to cell along the routing |
| **THE STORY** | 4 | `END`, `beats`, `shots`, `story(t)`, `rain(t)` |
| the diagrams | (mine: 6) | one `build…()` and one `…Draw(k)` per panel |
| **WORDS, DIAL, HANDS** | 5 | `say()`, `panel()`, `dial()`, `tell()`, `explore()`, pointer and key handlers |
| **TIME** | 6 | `begin(seed)`, `act(dt)`, `frame(now)`, and the frozen-mode block |

## The state `S`

One plain object holds everything that changes and that the picture needs. For example:

```js
const S = {lt: 2,            // log10 of the land (km²) that must drain to a spot before it is called a river
           fade: 0,          // how visible the river lines are
           fat: 0,           // how much line width shows drainage area
           move: 0,          // how fast the dial is moving (river tips glow while it moves)
           hl: -1, hlA: 0,   // a highlighted cell, and how strongly its basin is lit
           rip: [9, 9, 9]};  // where the viewer last tapped (x, z), and how long ago
```

Three kinds of thing may write to `S`:

- `story(t)`, while the story plays;
- `act(dt)`, easing `S` toward a `goal` that the dial set, in explore mode;
- nothing else.

`draw()` and the panel functions only read it. That is the whole discipline, and it is what lets the picture and the diagram never disagree.

When the world itself depends on the state (the land is mined to `S.mine`), keep the recomputation out of `draw()`. The mine example has a `dig()` step that notices `S.mine` has moved, recomputes heights and routing, and re-uploads, spread over frames if needed.

## `story(t)`: the story as a function of time

Three tables and one function.

```js
const END = 82;
const beats = [                 // [until (s), the line, the smaller line]
 [4.5, 'Running water carves a valley.', ''],
 [10,  'How long are its rivers?', 'It depends where you stop drawing.'],
 …
 [63,  () => (kmAt(.1)/kmAt(10)).toFixed(0) + ' times as much river.', 'Same land. Only the dial moved.'],
 [END, 'The rivers didn’t grow.', 'We moved the place where they begin.'],
 [1e9, 'Your turn.', 'Drag the dial. Tap the land.']];

const shots = [                 // [t, azimuth, elevation, distance, lean toward a place]
 [0, -.10, .50, 4.5, 0], [10, .18, .64, 4.15, 0], … , [END, .35, .74, 4.15, 0]];

function story(t){
 const s = beats.find(b => t < b[0]);  say(s[1], s[2]);          // words
 S.lt   = t < 40 ? mix(2, 1, ss(20.5, 26, t)) : …;               // state, from ramps
 S.fade = ss(19.5, 20.5, t) * …;
 panel(t < 19.5 ? '' : t > 64 && t < 74 ? 'world' : 'gauge');    // which panel is up
 …                                                               // draw-on progress for panels
 if (still) return;
 /* ease the camera between the two shots around t */
}
const rain = t => t > 10 && t < 17.5 ? 160 : …;                  // drops per second
```

Conventions:

- **Times in `story` are absolute seconds** and match the storyboard. To retime a beat, change its row and the ramps that mention those seconds.
- **A line may be a function**, so the world's own measurement can be written into the words. It runs only once the world is ready.
- **`ss(a, b, t)`** rises smoothly from 0 at `t = a` to 1 at `t = b`. A pulse is `ss(a, b, t) - ss(c, d, t)`. Nearly every state number is one or two of these.
- **`say(a, b)`** fades the words out, swaps them, and fades in; it does nothing if they have not changed. In frozen mode it swaps at once.
- **`panel(id)`** toggles the `off` class so that only one `.box` shows.
- **The camera** is a smoothstep between neighbouring `shots`, so it eases at every key and never cuts. A fifth value can name a place to lean toward (the headwaters, the mine, the toe of a fill), looked up from positions the world computed, so shots stay right on every seed.
- For stories with chapters, add `chapters = [['Mountain', 0], ['Mine', 28], …]` and a `panels = [[until, id], …]` table, as the mine does.

## `act(dt)` and `frame(now)`: time

```js
function act(dt){                                // one moment
 if (mode == 'story') { if (playing && (ready || t < 4)) t += dt;  story(t);  if (t >= END && !frozen) { t = END; explore() } }
 else                 { /* ease S toward goal; spin down the camera's momentum */ }
 /* rain: add drops at rain(t) per second;  run(dt): move every drop */
}
function frame(now){
 requestAnimationFrame(frame);
 const dt = clamp((now - last) / 1e3, .001, .05);           // never step more than 50 ms
 if (!ready) { erode(); upload(); }                          // the world builds across the first frames
 else        { /* measure frame time; lower canvas resolution if slow */ }
 last = now;  act(dt);  dial();  draw(now / 1e3);
}
```

- The world builds one erosion step every frame or two, so the opening shows it forming. In the mine and landforms examples the story clock waits at a few seconds until the world is ready, so a slow machine does not miss the start. Do the same.
- `dt` is clamped. A tab that was hidden does not jump the story forward.

## Explore mode

`explore()` sets `mode = 'explore'`, stops the clock, shows the dial panel, sets `goal` to the current state and changes the words to "Your turn." It is called when the story ends and by every pointer or key handler on the world and the dial. It must be safe to call at any `t`, including before the world is ready.

In explore mode `act()` moves the state toward `goal` with an exponential ease (`S.x += (goal - S.x) * (1 - exp(-dt * k))`), and `tell()` rewrites the sentence about the viewer's drop whenever the answer changes.

`#play` returns to the story from the start (growing the world again if the story's first seconds show it forming). `#fresh` calls `begin()` with a random seed.

## Frozen mode

The last dozen lines of the script:

```js
begin(+url.get('seed') || 7);
if (frozen) {
 t = +url.get('t');  playing = false;
 while (!ready) erode();  upload();                       // build the world now, not across frames
 const T = t;
 if (t > END) { t = END; story(t); explore(); }           // ?t= past the end opens explore mode
 else for (let i = 240; i >= 0; i--) { t = T - i/60; act(1/60); }   // run the last 4 s, so drops are in flight
 t = T;  story(t);
 const again = () => { dial(); draw(5); requestAnimationFrame(again); };  again();
} else requestAnimationFrame(frame);
```

This is what makes checking possible, so protect it:

- everything visible at second `T` must follow from `story(T)` plus the last four seconds of drops;
- `draw()` is passed a fixed time, so nothing shimmers between two screenshots;
- extra parameters set explore-mode state directly, so any dial position can be frozen too.

## URL parameters

| Parameter | Meaning | Every page |
|---|---|---|
| `?t=47` | freeze the story at 47 s | yes |
| `?t=<more than END>` | open in explore mode | yes |
| `?seed=12` | a different world | yes |
| `&mine=0.8`, `&ovl=1`, … | explore-mode state, for freezing a dial position | as the page needs; list them in NOTES.md |

## Changing a microworld without breaking it

- **A word:** edit `beats`. Check the line still fits on a phone.
- **Timing:** edit the beat's `until`, then every ramp in `story(t)` that uses the old seconds, then `shots`, `rain`, `panels`. Search for the number.
- **A new panel:** one `<div class="box off" id="new">`, one build function, one draw function taking progress 0–1, one row in `panels`, one call in `story(t)`.
- **A new state number:** add it to `S`, set it in `story(t)`, read it in `draw()` (as a uniform) or in a panel, and give it a `goal` if the viewer can change it.
- **The world's rules:** change them in section 1 or 2, then try five seeds and re-measure everything the notes quote.
- **The look:** edit the look block at the top of the `<style>`, and nothing else. `references/picture.md` explains how the script and shaders read it.
- After any of these, make a new sheet (Step 5). Changes to timing break frames you were not looking at.
