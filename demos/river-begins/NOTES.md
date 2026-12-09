# Where does a river begin?

A two-minute silent explainer of Pierson & Mehrabi's WaterNet paper, read against Bernhard Lehner's global river maps. Told three ways.

| | File |
|---|---|
| Film, path-traced with sonicray | `where_does_a_river_begin_1080p.mp4` |
| Real valley, one HTML file | `html/real_valley.html` (double-click) |
| Invented valley, one HTML file | `html/microworld.html` (double-click) |

## How WaterNet compares with Lehner's maps

| | Lehner: HydroRIVERS v1 (2019) | Lehner: HydroSHEDS v2 (2026) | WaterNet (2024) |
|---|---|---|---|
| The question | Where must water go? | Same, with sharper radar | What looks like a stream? |
| Built from | Shuttle radar elevation, corrected by hand | TanDEM-X radar, corrected by hand and nudged to OpenStreetMap | Sentinel-2 images **and** elevation; a network trained only on US stream maps |
| A river begins | above 10 km² (or 0.1 m³/s) | above 1 km² | wherever the network learned to stop |
| World total | 36 million km | Americas only so far | 180 million km (55 of it is TDX-Hydro) |
| Knows the flow | Yes, modeled | Not yet | No |

They are not rivals so much as layers: WaterNet's files are organized by Lehner's HydroBASINS and its lakes are flagged with Lehner's HydroLAKES.

## The test behind the film (ours, not the paper's)

British Columbia mapped its streams by hand at 1:20,000. WaterNet never trained there. "Found" is the share of hand-mapped length within 50 m of a map's lines; "right" is the share of the map's own length within 50 m of a hand-mapped stream. "Gravity" is Lehner's v2 flow grid, drawn past its published 1 km² limit until it has as many km as WaterNet.

| | km, Stein Valley | Found | Right | Six valleys: found | right |
|---|---|---|---|---|---|
| HydroRIVERS v1 | 119 | 5% | 52% | 5% | 35% |
| HydroSHEDS v2 | 323 | 21% | 85% | 33% | 80% |
| WaterNet | 825 | 52% | 86% | 58% | 75% |
| Gravity, same length | 824 | 48% | 83% | 56% | 75% |
| WaterNet moved 580 m sideways (a chance baseline) | 825 | 19% | 36% | 16% | 23% |

Script: `code/ana.R`; results: `code/six_valleys.csv`.

### What to be careful about
- Six hand-picked, mostly mountainous valleys in one province. Gravity does well on steep land; flat land could differ.
- Gravity was told how long to be. WaterNet chose. That choice is a real part of what WaterNet offers: the matching threshold ran from 0.15 to 0.50 km² between valleys.
- The length match slightly favors WaterNet, because grid paths are stair-stepped and so measure about 11% long. Allowing for that, gravity finds about 52–53% in the Stein Valley: a dead heat.
- v2's OpenStreetMap nudging may carry some hand-mapped streams into it.
- HydroRIVERS' 5% is mostly its 500 m grid: at 100 m it is 9%.
- The hand map is not the whole truth, and wide rivers are excluded from its 1,491 km.
- "17% flow all year" is for the streams WaterNet added in the US (points matched to NHD), not worldwide.
- The paper is a preprint. The scanning squares are illustrative; everything else on the land is real data. River flows are modeled.

## Three ways to tell it

| | Film | Real-valley HTML | Microworld HTML |
|---|---|---|---|
| Size | 66 MB | 345 KB | 36 KB |
| AI cost at list price* | about $1–4 | $4.56 | $3.16 |
| Building time | about 5 min of writing, 19 min of rendering | 29 min | 27 min |
| Changing a word | 3 min | instant | instant |
| Changing the camera | 19 min | instant | instant |
| To watch | anything | a browser with WebGL2 | a browser with WebGL2 |
| Real place | yes | yes | no |
| Tells the Lehner comparison | all of it | all of it | no, only the dial |
| Viewer can turn the dial | no | yes | yes |

*Opus 5.5 list price. Film and HTML also share $3.84 of reading, data and storyboard. The film started with a pipeline from two earlier films; the HTML versions started cold. The film's range depends on how much of the checking is counted. Times include an overloaded computer.

## Sources
- Pierson & Mehrabi 2024, Mapping waterways worldwide with deep learning: https://arxiv.org/html/2412.00050v1
- WaterNet data (CC BY 4.0): https://source.coop/fika/waternet
- HydroRIVERS documentation: https://data.hydrosheds.org/file/technical-documentation/HydroRIVERS_TechDoc_v10.pdf
- HydroSHEDS v2 documentation: https://data.hydrosheds.org/file/technical-documentation/HydroSHEDS_TechDoc_v2_0_0.pdf and data (CC BY 4.0): https://geoservice.dlr.de/web/datasets/hydrosheds_v2
- BC Freshwater Atlas (Open Government Licence, British Columbia); Copernicus DEM GLO-30; Sentinel-2
