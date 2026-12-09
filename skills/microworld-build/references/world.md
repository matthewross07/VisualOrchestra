
# The world: growing land, routing water, reshaping it, measuring it

Section 1 of every example grows a landscape in two to four seconds from a seed. This file says how, which constants matter, and how to change the land during the story without cheating.

## Contents
- The grid and its units
- Birth: a lump with a watershed edge
- Routing: where every cell drains
- Erosion: making it look like water made it
- Constants worth knowing
- Reshaping the land in the story
- Measuring what you made
- A world that is not a landscape

## The grid and its units

```js
const N=384, CELL=50, NN=N*N, KM2=CELL*CELL/1e6;   // 384 x 384 cells, each 50 m across
const YS=1.9/(N*CELL/2);                           // metres to world height: drawn 1.9 x steeper
```

- The world spans -1..1 in x and z. A cell index is `i = z*N + x`.
- `CELL` is metres per cell. Choose it so the features in the story are 3 to 30 cells across: 50 m for a mountain valley 19 km wide, 10 m for a mine and its headwater hollows.
- Heights `h[i]` are metres. `YS` converts to world units and holds the vertical stretch. Say the stretch in the small print.
- Arrays are typed (`Float32Array`, `Int32Array`) and allocated once.

## Birth: a lump with a watershed edge

`birth(seed)` sets the seeded generator `rnd`, then for each cell:

- `rim(theta)` is a circle with four low sine harmonics, random per seed. Cells inside it are the watershed (`inside[i]`); `D[i]` is distance to the rim in cells. One cell at the front (`out`) is the outlet, held at height 0.
- `h[i]` starts as warped fractal noise (`fbm`) on a tilt toward the outlet, raised near the rim so the rim is a divide.
- `up[i]` is uplift per erosion step, higher at the back. `soft[i]` is erodibility with two scales of noise, so some rock gives way sooner. The mine example adds `rep[i]`, the steepest slope each cell can hold.

The noise is a hashed gradient noise keyed on the seed, so a seed gives the same land on every machine. `Math.random()` never touches the land.

The landforms example drops the rim and uses the whole square, with a sea along the front edge as the base level.

## Routing: where every cell drains

`route(wobble)`:

1. **Priority flood** from the outlet with a binary heap. Each cell is raised to at least 2 cm above the neighbour it was reached from, so there are no pits and every inside cell has a way out.
2. **Steepest descent** over eight neighbours gives each cell one receiver `rcv[p]` and the length to it `rlen[p]` (1 or √2 cells). With `wobble` true, slopes get a random factor of 0.6 to 1.4 so channels do not all run along the grid.
3. **Drainage area** `A[p]`, in cells, summed from the top down by walking the flood order backwards.

`ord` holds the cells from the outlet upward, so a loop over `ord` forwards visits receivers before donors. Everything else relies on that order.

## Erosion: making it look like water made it

`erode()` is one step, called `STEPS` times, a few per frame while the page opens:

```js
route(true);
for (p of ord, outlet first) {
  F = soft[p] * sqrt(A[p]) / rlen[p];                      // stream power, m = 0.5, n = 1
  h[p] = min((h[p] + up[p] + F*h[r]) / (1 + F),            // implicit: stable at any step size
             h[r] + REPOSE*CELL*rlen[p]);                  // and no steeper than the land can stand
}
then a four-neighbour average blended in lightly              // soil creep, rounds the ridges
```

The implicit form is what lets seventy steps stand in for a long time without blowing up. The mine example starts channels only above a threshold area (`sqrt(max(0, A - AC))`), which leaves smooth hillslopes above the channel heads.

After the last step: `route(false)` once more without wobble, then `ease()` to pull the staircase out of the stream polylines. The mine example also calls `spread()` to carry heights a few cells past the rim, so the mesh edge stays clean when the land moves.

## Constants worth knowing

| Constant | River | Mine | Effect of raising it |
|---|---|---|---|
| `CELL` (m) | 50 | 10 | bigger world, coarser features |
| `STEPS` | 70 | 90 | more dissected, slower to open |
| `KDT` | 0.1 | 0.25 | deeper valleys, lower relief |
| `LIFT` (m per step) | 17 | 4.6 | higher relief |
| `REPOSE` (rise over run) | 0.8 | 0.48 | steeper slopes allowed |
| `AC` (cells) | none | 120 | longer smooth hillslopes above the channels |

Change one at a time, try five seeds, and compare the result with the real place in the notes: relief, typical slope, stream length per square kilometre. The mine example's notes do this against Central Appalachia.

## Reshaping the land in the story

If the story says the land changes, the heights change. The pattern, from the mine example:

1. **Remember the land before**: `surveyBefore()` copies `h`, `rcv`, `A` into `h0`, `rcv0`, `A0`.
2. **Compute the finished land once**: `planMine()` chooses where the change starts and the order it spreads in (`mdist`, `sorted`), then `shape()` computes `hM`, the surface if everything were mined. Ridges above a bench are cut down; hollows are filled up from the big streams in lifts.
3. **Conserve what moves.** A bisection on the bench height finds the level at which rock put back plus rock in the fills equals 1.25 times the rock dug, because broken rock takes more room. The number 1.25 is a constant with a name (`BULK`) and a line in the notes.
4. **Blend by the state.** `mineTo(frac)` sets `h = mix(h0, hM, w)` where `w` ramps over a margin behind the mining front. The story and the dial both call it with one state number.
5. **Re-route** water on the new land, and re-bake the lighting.

The landforms example uses a lighter version: it stores two height differences per cell (`dM` for mining, `dH` for gullying) and the vertex shader adds `S.aM*dM + S.aH*dH`, so the land moves without re-uploading anything.

Do not fade a texture where the model says rock moved. Viewers read shape.

## Measuring what you made

`facts()` in the mine example walks the cells once and returns what the panels show: share mined, volume cut and filled (cubic kilometres), deepest fill, length of stream buried, total stream length. The dial's readouts, the section and the histogram all come from the same arrays as the picture.

- Anything the page states about "this valley" is measured this way, never typed in.
- Anything it states about the real world comes from the ledger.
- Put both in the notes in one table, invented beside real, so the reader can see how close the toy is.

## A world that is not a landscape

Keep sections 3 to 10 and replace section 1 with your own rule: a lattice of cells that divide, a population on a grid, a column of water with layers. It needs four things to fit the engine: a seed, state arrays the picture can read, a step function that is cheap enough to run while the page opens, and a way to measure itself. `../../visual-orchestra/references/profiles.md` has more on other subjects.
