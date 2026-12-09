# Path-traced terrain (Apple Silicon Macs)

For a real watershed, mountain or coastline as a lit, cut-out block. Uses the [sonicray](https://github.com/matthewross07/sonic_ray) R package, which traces a 1080p frame in about half a second on a recent Mac. Needs R ≥ 4.3, Xcode Command Line Tools and ffmpeg. Ask before installing anything, then run `sonicray::sr_doctor()`.

No such Mac? Render the block with rayshader, Blender or three.js, or draw it with `filmkit.Camera`. The film matters more than the renderer.

## The complete example
[assets/watershed_example](../assets/watershed_example) made a finished film. Copy it, then change:

| File | What it does | Change |
|---|---|---|
| `00_fetch.sh` | USGS elevation, US only | the bounding box and UTM zone |
| `01_flow.py` | routes water, finds basins | the published areas and outlet elevations |
| `02_scene.py` | cuts the block, places trees | `OUTLET`, and `U` (metres per unit; aim for a block about 60 units long) |
| `timeline.py` | **every time and state value** | the whole story |
| `03_render.R` | traces the frames | colours, trees, sun |
| `grade.py`, `04_compose.py` | particles, equation, labels | the diagram |
| `sheet.sh`, `render_film.sh` | quick look, full film | |

Paths point at `~/.cache/hb_film`; rename that for a new project. Keep caches out of synced folders: a minute of raw frames can pass 60 GB if the compositor falls behind.

## How it works
1. Each frame, R rebuilds the mesh and texture from `frames.csv` and traces it twice: soft sky light, then sun.
2. It saves nine channels: sky, sun, coverage, and two masks for things that glow.
3. Python tints and combines them, then adds bloom, particles and the diagram. Because the light is saved separately, recolouring costs nothing.

Useful tricks:
- **One texture, two halves:** ground on the left, tree colours on the right, a thin strip for the rock walls.
- **Check the basin against published numbers** (area, outlet and ridge elevation) before building on it.
- **Crop the edges of a reprojected elevation model** first; blank borders break flow routing.
- Project particles with the same camera as the render, or they slide.

## Traps
- **Check every render worker is advancing** a minute in. One sometimes hangs at startup with an empty log.
- **A cancelled render leaves helpers behind** that can delete the next run's frames. Give every run its own folder.
- Don't wait with `pgrep` on a name that appears in your own command; it finds itself.
- Look at the sheet (`sheet.sh`, about 10 s) many times before the full film (about 10–15 min).
