
# Real records and real places, inside one file

The page loads nothing, so real data travels as text inside the script. Two cases: a few time series (tens of bytes to a few KB), and a real place (hundreds of KB).

## Contents
- Time series: two characters a day
- The build step
- Showing real records honestly
- A real place
- Licences and credit

## Time series: two characters a day

The mine example carries a water year of daily rain, flow and saltiness for two streams: five series of 365 values, 3.7 KB in all.

Each value becomes a whole number from 0 to 1295 and is written as two base-36 characters:

| Series | Encode | Decode in the page |
|---|---|---|
| Rain, mm a day | `round(mm * 10)` | `c / 10` |
| Flow, mm a day (spans five orders of magnitude) | `round((log10(q) + 5) / 7 * 1295)` | `10 ** (c/1295*7 - 5)` |
| Conductivity, µS/cm | `round(v / 2)` | `c * 2` |

```js
const REAL=/*DATA*/{};                                   // build.py puts the records here
const dec=(s,f)=>Array.from({length:s.length/2},(_,i)=>f(parseInt(s.substr(i*2,2),36)));
const RAIN=dec(REAL.P,c=>c/10), QF=dec(REAL.RBq,c=>10**(c/1295*7-5));
```

Choose the encoding by the quantity: linear for things with a narrow range, logarithmic for flow. 1296 levels is finer than the width of a line on the chart. Say the encoding and its resolution in the data file's `about` field.

Missing days: reserve a code (0, or 1295) and draw a gap. Do not interpolate across a gap in a record you are presenting as real.

## The build step

`src/` holds `template.html` with the literal `/*DATA*/{}`, a JSON file, and `build.py`:

```
mud_river_wy2015.json
├── about      what, where, when, from which source, and the encoding
├── P, RBq, …  the packed strings
├── check      per series: [sum of codes, sum of code x day number]
└── stats_…    summary numbers computed from the unpacked series, for the ledger
```

`build.py` verifies each series against its two checksums, replaces `/*DATA*/{}` and writes `index.html`. The second checksum catches two days swapped. `check_page.py` fails a page that still contains `/*DATA*/{}`, unless it is told the file is a template.

Numbers you compute from the series (a share of flow at baseflow, a mean) go in the ledger as "computed from `<file>`", and the notes say the paper does not report them.

## Showing real records honestly

- Name the place, the dates and the source in the panel's caption, on screen.
- If the world is invented and the records are real, say so in the same breath: "An invented valley. The records are real: two streams in West Virginia, water year 2015."
- Label the axis in words and units. A log axis says so.
- Draw the record left to right as the story reaches it. Do not smooth it.
- If you drop suspect days, say which and why in the notes, and show the gap.

## A real place

When the place itself is the evidence, pack a real elevation model. The real-valley demo (`demos/stein-valley/`, 345 KB) does this:

| Layer | Packed as |
|---|---|
| Elevation, 512 × 512 | a 9/7 wavelet transform, coefficients quantised, written as variable-length integers, then deflate, then base64. The page inflates it with `DecompressionStream` |
| River lines | vertices quantised to the grid, delta-encoded, zigzag varints |
| A satellite image | one small WebP as a data URL |

Guidance:

- 512 × 512 is the ceiling. Resample the source to the grid the page will draw.
- Quantise heights to what the picture can show: a metre or two.
- Budget under 1 MB for the whole file. The image is usually the largest part; keep it under 150 KB.
- The page decodes while it opens. Show the title during the half second it takes.
- Sections 3 to 10 of the engine are unchanged. Section 1 becomes "unpack" instead of "grow", and routing still runs in the browser so drops follow the real valley.

A real place raises the bar on claims: every stream line and label is now a statement about somewhere. Check them against the source map, and say the date of the imagery.

## Licences and credit

Put the credit on the page, in the small print, and again in the notes.

| Source | Credit as | Licence |
|---|---|---|
| Copernicus DEM GLO-30 | © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA | free use with attribution |
| Sentinel-2 | Contains modified Copernicus Sentinel data, with the year | free use with attribution |
| HydroSHEDS v2, WaterNet | cite the papers | CC BY 4.0 |
| National and provincial stream networks | the agency and its open licence, for example the Open Government Licence – British Columbia | varies; read it |
| A colleague's monitoring data | ask them, and cite the paper and the data release | theirs to give |

If you cannot find the licence, do not pack the data. Say so in "Not found".
