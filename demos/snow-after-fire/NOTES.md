# Snow after fire: why a burned forest loses its snow sooner

A silent explainer of one paper, Kampf et al. 2022, "Increasing wildfire impacts on snowpack in the western U.S." It runs 78 seconds. One invented mountain keeps a winter of snow; a blue wash shows where that snow lasts past 1 May; a fire climbs into that zone; the next winter the burn is the whitest ground on the mountain, and the first to go bare. A panel beside it follows one ringed spot, burned, against the same spot as if it had not burned. Then the page hands over: move the fire up and down the mountain, run the spring, tap any slope. The turn: fire has climbed into the forests that hold the deepest snow, and where it burns the snow is gone sooner the next spring.

Made on 2026-12-10 by running the paper through the six VisualOrchestra steps in one sitting, with no changes asked for along the way.

| File | What it is |
|---|---|
| `index.html` | the page: one file, no network |
| `STORYBOARD.md` | every beat, its time, its words |
| `look.yml` | the look, and where each choice came from |
| `src/template.html` | the page source (the same file; nothing is packed in) |

| Address | Shows |
|---|---|
| `index.html?t=47` | the story frozen at 47 s |
| `index.html?t=999` | "Your turn" |
| `index.html?t=999&fire=0.2&day=200` | "Your turn", with the fire lit low on the mountain, on day 200 after 1 October |
| `index.html?seed=3` | a different mountain and a different winter |

## What is real and what is invented

The mountain, its forest, its weather, its fire and every snow depth, date and count of days drawn from them are invented, and the page says so each time ("on this mountain", "the page's own model, not measurements"). The four dated statements in the smaller lines (70% of ecoregions; 2020 against 1984 to 2019; 18 to 24 days at Cameron Peak; 4 to 28 days elsewhere) are the paper's.

| | This page (first mountain shown) | The paper |
|---|---|---|
| Place | one valley, 187 km², in 50 m squares, 2,300 m at its mouth to 3,930 m; forest to about 3,450 m; heights drawn 1.9× | the western U.S. in 1 km squares; field sites in and near the Cameron Peak burn, Colorado |
| Late snow zone | squares whose snow, unburned, lasts to 1 May or later in the one invented winter: 79% of this valley | land whose mean snow-free date is 1 May or later |
| The fire | 20.7 km², 11% of the valley, spread by a rule from one spark | Cameron Peak and East Troublesome, about 800 km² each |
| Snow-free sooner after fire | 12 days at the ringed spot (11 May against 23 May); 12 days averaged over the burn; from 3 days later to 29 days sooner square by square. On four other seeds the ringed spot read 7, 12, 15 and 22 days | 18 days (late melt site) and 24 days (middle-late melt site) sooner than predicted; 4 to 28 days after other western fires |
| Peak snow at the spot | 262 mm of water unburned, 207 mm burned | 584 mm at the nearest unburned site against an estimated 484 mm burned |
| Winter | one invented winter per seed | winter 2020 to 2021, the first after the fire |

The snow model is a daily energy balance on every square, run twice (unburned, burned) when the page loads. Its constants are of textbook size and were then **chosen to look right**: so that the valley's snow leaves between April and June and a burn costs days to weeks. None was fitted to the paper's sites.

| Constant | Value | Stands for |
|---|---|---|
| Latitude | 40.5° N | height of the sun through the year |
| Air temperature | 8 °C yearly mean at the mouth, ±11 °C through the year, 6.5 °C cooler per km up | |
| Storms | a 28% chance on a winter day; 3.2 mm of water on average at the mouth, growing 2.4-fold over 1,500 m of height | |
| Rain or snow | all snow below 1 °C, all rain above 3 °C | |
| Canopy catch | a full canopy catches and loses 30% of snowfall; burned trunks catch none | interception |
| Shade | a full living canopy keeps 78% of sunlight off the snow; burned trunks 12% | |
| Longwave | open snow loses 48 W/m² to the sky; a living canopy makes up 85% of that, burned trunks 20% | |
| Snow albedo | 0.85 when new; ageing to 0.58 under forest over about 9 days, to 0.40 in a burn over about 5 | soot and litter on the snow |
| Warm air | 5 W/m² per °C above freezing (2 below); 1.25× in a burn | wind reaching the snow |
| Loss to the air | 0.3 mm a day from open snow | sublimation |
| Snow density | 0.3, fixed | turns water into the depth the panel plots |
| Fire | 11% of the valley; faster uphill and through dense forest | |

## Where the look came from

The look is called **snowfield**. Its authority is the source: Kampf et al. 2022, figures 1, 3 and 4.

Borrowed:

- the pale grey ground under the maps, so that white can mean snow (Fig. 1 A and B);
- dark red for the 2020 fires against a pale orange for 1984 to 2019 (Fig. 1 B legend). The orange measured #f6c5b0 and is darkened here to #c8643a so that it can be seen on the grey ground;
- one strong blue for late-melt snow (Fig. 3 A to C, measured #0762ac);
- red for burned sites (Fig. 4);
- burned as a thick solid line, unburned as a dashed one (Fig. 3 B);
- months written 02 to 06 along the time axis, bold sans axis titles, a thin panel frame and a grey grid (Fig. 3);
- white kept for snow alone, on a ground that is never white (Fig. 1 A);
- the paper's we-voice and its hedges, and ending on what has still to be measured (abstract, significance statement, last paragraph of the Discussion).

Left behind:

- the five-colour snow-zone ramp of Fig. 1 A: height on the mountain carries it instead;
- cyan for the middle-late zone: the page follows one burn;
- the red-to-blue trend maps of Fig. 2: red there means "rising", which would collide with red for "burned";
- box plots (Fig. 3 C and D): the panel shows one line per case;
- the paper draws its burned line in blue; here burned is red, as in Fig. 4, because it is the turn.

One thing is new and not from the paper: the land's finish, named `field` in `look.yml`. The framework's existing finishes draw bare land pale, which would have looked like snow, so this page shades the mountain in quiet tan, green and char and keeps white for snow.

## Every number on screen, and where it is from

All from Kampf, McGrath, Sears, Fassnacht, Kiewiet and Hammond 2022 (doi:10.1073/pnas.2200333119), read in the publisher's PDF.

| On screen | Value | Where in the paper |
|---|---|---|
| "Where it lasts past 1 May is called the late snow zone." | mean snow-free date 1 May or later | Results, first paragraph |
| "Since 1984 it has grown in the late snow zone of 70% of western ecoregions." | 1984 to 2020; 70% of ecoregions with a significant rise in burned area in the late snow zone | Abstract; Discussion, first paragraph |
| "In the Southern Rockies, more late-zone land burned that year than from 1984 to 2019 together." | 2020 against the previous 36 years combined | Abstract; Introduction |
| "At one Colorado fire: 18 to 24 days sooner. Cameron Peak, the first winter after." | snow-free 18 days (late melt site) and 24 days (middle-late melt site) sooner than predicted, winter 2020 to 2021 | Results; Fig. 4 |
| "Other western fires: 4 to 28 days." | advance in snow-free date after fire in other studies | Discussion, citing its refs 13, 17, 25 and 29 |

The page's own numbers, read off the invented mountain and labelled as such on screen:

| On screen | What it is |
|---|---|
| "{N} days sooner" at the ringed spot, and "{N} days on average" across the burn | the square's snow-free day unburned, less its snow-free day burned; snow-free is the first bare day after the snow last stood above 15 mm of water |
| "{N}% of it is in this mountain's late snow zone" | share of burned squares whose unburned snow lasts to 1 May or later |
| the panel's lines, 0 to 100 cm | snow water at the ringed spot divided by a density of 0.3; stored to the nearest 5 days for the map, daily for the panel |
| "Sunlight the snow there takes in today", in W/m² | sunlight absorbed that day by the snow at the ringed spot, under forest and in the burn |
| the date, and the dates in the tapped sentence | the day of the invented winter, counted from 1 October |
| "Where the fire starts", in m; heights in the tapped sentence | to the nearest 10 m |
| "187 km² in 50 m squares, 2,300 to 3,930 m" | the valley's area, the grid, its mouth and its summit; changes with the seed |
| "heights drawn 1.9×" | the vertical stretch of the picture |

## What to be careful about

- **The page's days are not the paper's days.** The model's burn loses its snow 12 days sooner on the first mountain; the paper measured 18 and 24. The model was not fitted, and the beat that states the paper's figures names the fire they came from. A viewer could still read the panel's "12 days" under the line "18 to 24 days sooner" as a contradiction. It is two different things: one invented spot, and two measured sites.
- **"18 to 24 days sooner" is shorter than the truth.** In the paper these are days sooner than a regression on unburned sites predicted, at two sites, in one winter. At the late melt site the observed date sat just inside the prediction's 95% interval. The page's "At one Colorado fire" and "the first winter after" carry part of that; the notes carry the rest.
- **"More reaches the ground" is the model's doing and the literature's, not this paper's measurement.** The paper estimated a lower peak at its burned late-zone site (484 mm against 584 mm), and so does the model at the ringed spot (207 against 262 mm). The line is true of the model through midwinter and of interception in general; by the peak, melt in the burn has already taken it back.
- **"Since 1984 it has grown…" compresses a trend test.** The paper found a significant increase in burned area in the late snow zone in 70% of ecoregions over 1984 to 2020.
- **"More … than from 1984 to 2019 together" is the Southern Rockies' late snow zone only**, as the smaller line says.
- **The two earlier fires are drawings.** They are outlines with a wash, low on the mountain, and they fade before the winter starts. The model does not burn them, so the snow inside them behaves as unburned forest.
- **Fire perimeters hold unburned patches.** The page burns every forested square inside its line to the same degree.
- **What the model leaves out:** shadows cast by other ridges, wind moving snow, snow density changing with age, tree regrowth, how severe the burn was, clouds varying with height. Longwave from trunks, soot and shade are each one constant.
- **Soot on the map follows the last storm everywhere at once**; in the model it ages square by square.
- **The late snow zone covers most of this mountain** (79% on the first seed), because the valley starts at 2,300 m. On a real range it is a narrower band.
- **Forest covers nearly all the land below treeline**, more evenly than on a real mountain.
- **Heights are drawn 1.9×**, and the small print says so.
- **Red and orange are close for red-green colour-blind viewers.** The earlier fires are told apart by position (low), by a wash instead of char, and by leaving before the snow comes.

## Not found

- The paper's SI Appendix and its HydroShare data were not opened (downloading them needed a go-ahead that was not asked for).
- Its references 13, 17, 25 and 29, the source of "4 to 28 days", were not opened; the range is as the paper reports it.
- The paper's "over 2 million km², 13% of the land area in the West" inside fire perimeters was not used: the two figures do not fit each other, and the source of the mismatch was not traced.

## Not checked

Checked as frozen frames in headless Chrome at 1600 × 900, 1280 × 720, 1120 × 630, 500 × 900 and 500 × 690, on five seeds, and with the controls driven by script in one Chromium browser (fire slider over its range, date slider, Run the spring, taps on forest, burn and summit, New mountain). One frame was looked at in grey and one beside the paper's Fig. 3.

Not checked: the story played through at speed by eye (the preview was throttled; a frame costs about 3 ms and the two winters about 0.3 s on this laptop); Safari, Firefox, a real phone, any width under 500 px, a projector, an old laptop's frame rate; reduced-motion mode, beyond reading its code path; a screen reader.

## Sources

- Kampf, S. K., McGrath, D., Sears, M. G., Fassnacht, S. R., Kiewiet, L., and Hammond, J. C. (2022). Increasing wildfire impacts on snowpack in the western U.S. *Proceedings of the National Academy of Sciences* 119(39), e2200333119. https://doi.org/10.1073/pnas.2200333119

Made by Matthew Ross with Claude (Anthropic) reading the paper and writing the page. The choice of what to show followed the VisualOrchestra instructions without review along the way; errors in it should be reported to the repository.
