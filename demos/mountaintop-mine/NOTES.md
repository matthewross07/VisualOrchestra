# What a mountaintop mine leaves behind

A four-minute silent explainer of the mountaintop mining work of Ross, Nippgen, McGlynn, Bernhardt and colleagues, as a microworld: an invented valley on the left, one diagram at a time on the right, then a dial to play with.

| | File |
|---|---|
| The microworld, one HTML file, 61 KB | `html/microworld.html` (double-click; needs WebGL 2) |
| Timed storyboard and narration | `STORYBOARD.md` |
| Source of the page | `code/template.html` + `code/build.py` (puts the stream records in) |
| The real stream records | `code/mud_river_wy2015.json` |

`?t=134` freezes the story at 134 s, for screenshots. `?t=300&mine=0.8&ovl=1&ghost=1` opens the dial at 80% mined with two layers on. `?seed=12` makes a different valley.

## What is real and what is invented

**Invented:** the valley. Uplift, stream incision and a steepest stable slope make a dissected plateau (relief 220 m, mean slope 26°). The mine cuts every ridge above a bench down to a rolling surface and fills the hollows below it, rising from the larger streams in 15 m lifts. The bench height is solved so that fill plus backfill is 1.25 times the rock dug, because broken rock swells.

| | This valley, 45% mined | Real |
|---|---|---|
| Mean slope of mined land | 26° → 12° | Laurel Branch 20.5° → 13.2°; Mud River 21.6° → 18.9° |
| Mean elevation of mined land | +1.7 m | Mud River +2 m; Laurel Branch +13 m; region +3 m |
| Deepest fill | 57 m | up to about 200 m |
| Rock in hollows | 21 million m³ on 7.5 km² | Laurel Branch 10–14 million m³ on 0.68 km² |

So the invented mine is shallower than a big real one. Real figures in the right-hand column are from the `mtm_baseflow` app's own text and Ross et al. 2016.

**Real:** the two streams. Daily rain, streamflow and specific conductance for water year 2015 were read out of the charts in https://cuahsi.shinyapps.io/mtm_baseflow/ (the data behind Nippgen et al. 2017) and packed two characters a day. Checksums in the JSON were verified after copying.

**In between:** the salt number on the dial. It mixes the two real streams in proportion to the share of the valley mined (58 and 1,500 µS/cm). Lindberg et al. 2011 found conductivity in the Mud River tracks share mined with R² = 0.93, so a straight line is fair, but it is a sketch, not a model.

## Every number on screen, and where it is from

| On screen | Source |
|---|---|
| Ridges cut and fills as deep as 200 m; soil a metre or two | Ross et al. 2016; Duke release |
| 1,944 km of stream approved for burial, 1992–2002 permits | EPA 2011, EPA/600/R-09/138F |
| Slopes peak near 28° before, near 2° and 20° after | Ross et al. 2016 |
| Fills hold about ten times the water (7 m against 0.8 m) | Ross et al. 2016 |
| Storms carry two thirds of forest flow, one third of mined flow | Nippgen et al. 2017 |
| May to October: 2.4 times more water (184 against 77 mm) | Nippgen et al. 2017 |
| 25 times saltier; means 58 and about 1,500 µS/cm | Nippgen et al. 2017 |
| 300 µS/cm benchmark | EPA 2011, EPA/600/R-10/023F (5% of invertebrate genera lost) |
| Up to 94% of Mud River flow from the 46% mined, in long dry spells | Nippgen et al. 2017 |
| 203 against 8,939 kg/ha/yr dissolved; 44 times; only the Waiho higher | Ross et al. 2018 |
| Rock carbon cancels 20–90% of plant uptake | Ross et al. 2018 |
| All 31 fills with selenium records exceeded 5 ppb at least once | Ross et al. 2016 |
| Canopy on fills gains 0.36 m a year; reference forest 23 m; about 64 years | Ross et al. 2021 |
| Salt 10–20 times reference with no decline as mines age | Ross et al. 2021 |
| Old mines still 68–74% baseflow against 35% | Ross et al. 2021 |
| 5,900 km² mined since 1976; land per ton about tripled between the 1980s and 2015 | Pericak et al. 2018 |
| Stream records run October 2014 to September 2015 (water year 2015) | Nippgen et al. 2017; the `mtm_baseflow` app |
| Mines compared from brand new to about 30 years old | Ross et al. 2021 (a 30-year record, 1985 to 2015) |
| 6.4 km³ in 1,544 fills, about Pinatubo 1991 | Ross et al. 2016 |

## What to be careful about

- **"40% flatter" is not in the film.** It is from the Duke press release (corrected there from 60%), not the paper. The film uses the paper's 28° → 2°.
- **5,900 km² is the total since 1976.** 1985–2015 alone is 2,900 km².
- **Laurel Branch is "about 95% mined" on screen** (Nippgen's Table 1). The Shiny app says 99%.
- **Eight days of Laurel Branch conductivity are left as a gap.** In early July 2015 the record in the app falls to 36–576 µS/cm while flow also falls a hundredfold. The paper gives the range as 660–1,977, so those days look like a sensor out of water. Drawn as a gap, not as data. Say if you would rather show them.
- **The app's Laurel Branch mean is 1,461 µS/cm; the paper's is 1,504.** The film says "about 1,500".
- **Two figures I computed from the app's data are not used on screen** because the paper does not report them: 77% of Laurel Branch's salt left at baseflow, and Rich's Branch ran below 0.01 mm a day for 70 days against 3.
- **"Rain runs off within hours"** is a fair reading of the hydrograph, not a quoted result.
- **The carbon total for the region is left out.** The paper's abstract and body differ tenfold on the extra carbon per hectare, so only the 20–90% offset is used.
- **Underground drops are a picture, not hydrology.** They creep along the buried valley floor at a fixed speed and turn orange over six seconds.
- **Streams are not drawn on top of fills,** because water sinks into them. A real fill has ditches.

## Not found

- **The Atlantic and the New York Times pieces** could not be opened from here (The Atlantic was not found at all; the Times editorial of 16 Feb 2016, "How the Coal Industry Flattened the Mountains of Appalachia", is paywalled). Coverage that was read: Duke Today, ThinkProgress, Grist, Charleston Gazette-Mail, Scientific American / PBS NewsHour, Inside Climate News, ScienceDaily.
- **The AGU data visualization video** was not found online. AGU's page for the 2016 entry now redirects; its description (Landsat mining extent 1972–2016, then a lidar morph of single watersheds) is the only trace.
- **Google Scholar** blocked automated reading.

## Not checked

- Smoothness on a real screen. The preview pane was throttled, so playback was stepped through frame by frame (no errors over the full story) but frame rate was not measured.
- Safari and Firefox.

## Sources

- Ross, McGlynn & Bernhardt 2016, Deep Impact, ES&T 50:2064. doi:10.1021/acs.est.5b04532
- Nippgen, Ross, Bernhardt & McGlynn 2017, Creating a Perennial Problem, ES&T 51:8324. doi:10.1021/acs.est.7b02288
- Ross, Nippgen, Hassett, McGlynn & Bernhardt 2018, Pyrite Oxidation Drives Exceptionally High Weathering Rates, GBC 32:1182. doi:10.1029/2017GB005798
- Ross, Nippgen, McGlynn, Thomas, Brooks, Shriver, Moore & Bernhardt 2021, Mountaintop mining legacies, ERL 16:075004. doi:10.1088/1748-9326/ac09ac
- Pericak et al. 2018, PLoS ONE 13:e0197758
- Lindberg et al. 2011, PNAS 108:20929; Bernhardt et al. 2012, ES&T 46:8115
- US EPA 2011, EPA/600/R-09/138F and EPA/600/R-10/023F
- Stream records: https://cuahsi.shinyapps.io/mtm_baseflow/ (Ross & Nippgen, NSF EAR)
