# A lake, read from space: how lakeSR works

A silent explainer of one book: the methods documentation for AquaMatch lakeSR and siteSR (ROSSyndicate, rendered December 14, 2026). It runs 2 minutes 42 seconds in eight chapters, then hands over. The story carries the main path through the book. A Details page for each chapter carries the rest: flags, rules, tables, files and code.

Made on 2026-12-17 with the six VisualOrchestra steps.

**The book was read from a pull request that had not been merged.** Its numbers may change before release. Check the table below against the final version.

| File | What it is |
|---|---|
| `index.html` | the page: one file, no network |
| `STORYBOARD.md` | every beat, its time, its words |
| `look.yml` | the look, and where each choice came from |
| `src/` | the page in parts; `sh src/build.sh` joins them |

| Address | Shows |
|---|---|
| `index.html?t=88` | the story frozen at 88 s |
| `index.html?t=999` | "Your turn" |
| `index.html?t=999&lake=3&own=1&band=3` | "Your turn" on the fourth-largest lake, near infrared, each satellite on its own scale |
| `index.html?seed=3` | a different lake district |

## What is real and what is invented

The land, lakes, lake names, weather, sampling sites and every reading are invented, and the page says so at all times. The counts of lakes, sites, records and pairs, the dates, the rules and the handoff lines are the book's.

| | This page (first district) | The book |
|---|---|---|
| Lakes | 201, from 1.1 hectares up | 1,102,446, from 1 hectare up |
| Sampling places | 1,057; 898 near visible water; 454 after sharing | 1,291,872; 421,075; 246,112 |
| Share that Landsat can see | 85%, because this is lake country | 33% |
| Day-apart pairs, Landsat 7 and 8 | 416 | 2,901,579 |
| Finding the point | exact distance to shore on the 30 m grid | polygon outlines, to 1 cm |
| Pixels in the circle | 49 | about 50 |
| Cloud, haze and glint | smooth noise, tuned so about 40% of the story lake's passes are kept | Landsat's own quality bands |
| Water test | distance from shore plus a little noise | DSWE, from the light itself |

**The jump at 2013 is put in by hand.** Each Landsat 8 and 9 reading is made by running lakeSR's own handoff line backwards, then adding noise; Landsat 5 readings are made the same way. So the page shows what the published offset does to a record. It is not evidence for the offset. The line drawn through the pairs is lakeSR's, not a fit to the dots. As a check, a Deming fit to the invented pairs gives 0.011 + 0.999x in blue against the published 0.011 + 0.989x. In the two SWIR bands it drifts (1.71 and 1.68 against 1.55 and 1.48), because the invented readings there are mostly noise.

**The story's lake was given clear, steady water**, so that the only step in its record is the satellite's. The other lakes drift and vary.

## Where the look came from

The look is called **lakemap**. Its authority is the book's own maps of grouped sites (Figs. 3.8 to 3.13) and its path-overlap diagram (section 8.2).

Borrowed: cream land, pale blue water and a dark blue shoreline; a diamond inside a dashed orange circle for the place that is read; burnt orange and the grey strip of the overlap diagram; purple for what is not yet joined; italic blue lake names; white plots with a thin frame and grey grid.

Left behind: one color per satellite (only one split matters here, on the common scale or not), and the viridis bars of the quality summaries.

## Every number on screen, and where it is from

Section numbers are the book's. "Computed" means summed or worked out here from the book's figures.

| Claim | Value | Where in the book | Opened? |
|---|---|---|---|
| Waterbodies in lakeSR | 1,102,446; 416,721 outside the conterminous US | 3.1 | yes |
| Smallest lake | at least 1 hectare (0.01 km2); 4 hectares if intermittent | 3.1 | yes |
| NHD feature types kept | 390 lake/pond, 436 reservoir | 3.1 | yes |
| LimnoSat-US | 56,792 lakes, 10 hectares or larger, 1984 to 2020 | 1 gives the 10 ha; the count is on LimnoSat-US's Zenodo record (search summary, record page not opened). The book credits 56,792 to "the original AquaSat product" | as cited |
| Wisconsin | 2,694 in LimnoSat-US, 14,884 in lakeSR, more than 15,000 lakes | 3.1.5 | yes |
| Missions used | Landsat 4, 5, 7, 8, 9; Landsat 6 did not achieve orbit | 2, 5.2 | yes |
| Landsat 4 | 1982-07-16 to 1993-12-14 | 5.2 table | yes |
| Landsat 5 | 1984-03-01 to 2011-11-18 | 5.2 table | yes |
| Landsat 7 | 1999-05-28 to 2019-12-31; scanline error from May 31, 2003; drift from 2017 | 5.2 | yes |
| Landsat 8 | 2013-02-11 to 2026-10-15 | 5.2 table | yes |
| Landsat 9 | 2021-09-27 to 2026-10-15 | 5.2 table | yes |
| Pixel | 30 m; thermal native 120, 60, 100 m | 5.2.2 | yes |
| Shades per band | 256 (8-bit), 4,096 (12-bit), 16,384 (14-bit) | 5.2.2 | yes |
| Rounding | 3, 4, 5 decimals; thermal 2 | 5.2.2, 7.2.1 | yes |
| lakeSR circle | 120 m radius | 3 | yes |
| Pixels in a 120 m circle | about 50 | pi x 120^2 / 30^2 = 50.3, computed here | computed |
| Shoreline flags | shore nearer than 150 m optical; 240, 180, 220 m thermal | 3.1.4: 120 + 30, + 120, + 60, + 100, computed here | computed |
| siteSR sites | 1,291,872; 1,099,364 from WQP, 192,508 from NWIS | 3.2 | yes |
| Visible sites | 421,075 (67.4% lost); water at least 80% of the time, 38 years, within 200 m | 3.2.3 | yes |
| Sites sent after grouping | 246,112 (41.6% fewer) | 3.2.4.1 | yes |
| Grouping | 200 m circles, 75% overlap, about 79 m, same NHD feature | 3.2.4 | yes |
| Largest group | 166 stream sites; 138 lake sites; 53.7% share exact coordinates | 3.2.4.1 | yes |
| Sites by type, RS-visible | Lake/Reservoir 176,762; Stream 128,092; Estuary 105,121; Other 7,589; Ditch/Canal 2,442; Pond 1,069 | Table 3.1 | yes |
| DSWE classes | 0, 1, 2, 3, 4; DSWE1a green above 0.05 and red below 0.04 | 6.3.2 | yes |
| Opacity mask | above 0.3 | 6.3.1 | yes |
| Realistic mask | below -0.01 | 6.3.1 | yes |
| Glint mask | 0.2 or more; infrared flag 0.1 | 6.3.1 | yes |
| Hill shadow reach | 100 pixels, about 3 kilometers | 6.3.2 | yes |
| Record filters | image quality 8 or more of 9; at least 8 pixels; NIR or both SWIR below 0.1 | 7.2 | yes |
| Temperature flags | below 273.15 K; 313.15 K (40 C) or more | 7.2 | yes |
| lakeSR records, Landsat 4 | 1,049,754 to 446,517 | 7.2.2 figure | yes, read off the figure's labels |
| lakeSR records, Landsat 5 | 108,753,485 to 53,914,881 | 7.2.3 figure | yes, figure |
| lakeSR records, Landsat 7 | 101,469,754 to 50,725,065 | 7.2.4 figure | yes, figure |
| lakeSR records, Landsat 8 | 61,182,898 to 29,225,529 | 7.2.5 figure | yes, figure |
| lakeSR records, Landsat 9 | 21,555,781 to 10,260,806 | 7.2.6 figure | yes, figure |
| All five | 294.0 million to 144.6 million (294,011,672 to 144,572,798; 49%) | summed here | computed |
| Day-apart pairs | 2,901,579 (7 and 8); 5,305,194 (5 and 7) | Table 8.1 | yes |
| Deming fit sample | 10,000 matches | 8.2 | yes |
| Handoff, 8 to 7 | blue +0.011, x 0.989; all bands in the repository's handoff csv | Table 8.2 and csv | yes |
| Handoff, 7 to 8, 5 to 7 | in the same csv | Tables 8.2, 8.3 | yes |
| Filters before fitting | no cloud in the circle, scene cloud 50% or less, temperature flags 0, shoreline flag 0 | 8.1 | yes |
| Gardner method | 75% of overlap years; 1st to 99th percentile; second-order polynomial | 8.3 | yes |
| Neenoshe Reservoir | 1,597 rows to 1,384; 12.817 km2 | Table 8.7, 8.8, summed here | yes |
| Earth Engine run | 780 path-rows, about a month; siteSR 688 path-rows, about four days; chunks of 5,000 | 2.1.1, 2.2.1, 6.5 | yes |
| Versions | before v2026-10-29 Landsat 8 and 9 and all handoffs should not be used | 1 | yes |
| Handoffs to Landsat 7, from 5 | -0.001 + 1.021x; -0.003 + 0.987x; -0.004 + 1.028x; -0.004 + 0.974x; 0.000 + 0.916x; 0.000 + 0.969x; 1.229 + 0.996x | 8.2 and the handoff csv, rounded to 3 places | yes |
| Handoffs to Landsat 7, from 8 | 0.011 + 0.989x; 0.009 + 0.947x; 0.007 + 0.980x; 0.008 + 1.217x; 0.000 + 1.554x; -0.001 + 1.483x; 10.318 + 0.961x | 8.2 and the handoff csv, rounded to 3 places | yes |
| Stream sites lost | 882,529 stream sites, 128,092 visible: 754,437 of the 870,797 lost (87%) | 3.2 figure and Table 3.1, computed here | computed |
| Waterbody flag distances | 0 inside, 1 within 200 m, 2 within 500 m, 3 farther, 4 not assigned | 3.2.2 | yes |
| Example id | 1102_955 | Table 8.7 | yes |
| Lower 48 states | 48 | common knowledge | - |
| One hectare is about two football fields | a US field with end zones is 0.53 hectare, so 1.9 | arithmetic | computed |
| Most of the rest had fewer than 8 good pixels | 7.0 million dropped for scene quality, 142.4 million for pixel count | 7.2 figures, summed here | computed |

## Where the book disagrees with itself

Found while reading; nothing in the book was changed.

- **56,792 lakes.** Section 3.1 gives this as the count in "the original AquaSat product". A search summary of LimnoSat-US's Zenodo record (10.5281/zenodo.4139695) gives 56,792 as its count. The page credits LimnoSat-US.
- **siteSR quality figures (section 7.2).** The captions and the figures give different record counts for all five satellites. The page uses neither.
- **First year.** Section 2 says the record starts in 1984; the table in section 5.2 starts Landsat 4 on 1982-07-16. The page follows the table.

## What to be careful about

- **"In 2013 the lake seems to turn darker"** is blue light on one invented lake. The offset differs by band, and in SWIR it is mostly a stretch, not a shift.
- **"About half of all readings are kept"** is lakeSR with the DSWE1 water test only.
- **"A satellite can see water at 421,075 of them"** means one pixel within 200 m that held water at least 80% of the time. It does not promise a good reading.
- **The chart of two lake counts compares different areas:** LimnoSat-US is the lower 48 states; lakeSR adds Alaska, Hawaii and the territories. The labels say so.
- **The satellite's swath is a drawing.** A real one covers about 185 km, many times this district.
- **Relief is lit from the north-west, as maps are,** while the hill shadow on the lake falls away from a southern sun.
- **Heights are drawn 2.5 times too steep.**

## Not checked

Checked as frozen frames at 1600 × 900, 1120 × 630 and 500 × 900, on two seeds, with the model run on twelve; and live in one Chromium browser with every control driven by script, no errors, about 120 frames a second.

Not checked: the story watched through at speed by eye; Safari, Firefox, a real phone or a projector; a screen reader; reduced-motion mode beyond its code path.

## Sources

- ROSSyndicate (2026). *AquaMatch: Lake Surface Reflectance (lakeSR) and Site Surface Reflectance (siteSR).* Documentation, rendered 2026-12-14. https://github.com/AquaSat/AquaMatch_lakeSR
- Roy, D. P., and others (2016). Characterization of Landsat-7 to Landsat-8 reflective wavelength and normalized difference vegetation index continuity. *Remote Sensing of Environment.* As cited in the book; not opened.
- Topp, S., Pavelsky, T., Yang, X., Gardner, J., and Ross, M. R. V. (2020). LimnoSat-US. https://doi.org/10.5281/zenodo.4139695

Made by Matthew Ross with Claude (Anthropic) reading the book and writing the page. Matthew Ross leads the group that wrote the book; they had not reviewed this page when it was made.
