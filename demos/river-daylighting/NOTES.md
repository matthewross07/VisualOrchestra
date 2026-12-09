# Taking the lid off: river daylighting in about a minute

A silent explainer of river daylighting: taking buried city streams out of their pipes. It runs 64 seconds. One camera starts over a whole invented city whose streams are mostly dashed lines under the streets, goes down to one block for a storm before and after the lid comes off, then goes back up while it is still raining, so the rest of the city is seen flooding around the one dry block. Then stretch after stretch reopens and some stay under. It ends on what the 2011 review it starts from found: the benefits are plausible and few projects were measured. Then the viewer gets a slider and a storm, at any zoom.

Made on 2026-12-09 in three passes. The first showed one block. The second added the city as a separate model and switched between the two, which never looked right. The third, this one, draws the block inside the city and moves one camera, so nothing is switched.

| File | What it is |
|---|---|
| `index.html` | the page: one file, no network |
| `STORYBOARD.md` | every beat, its time, its words |
| `look.yml` | the look, and where each choice came from |

| Address | Shows |
|---|---|
| `index.html?t=20` | the story frozen at 20 s |
| `index.html?t=999` | "Your turn", over the city with every openable stream open |
| `index.html?t=999&far=1&open=40&storm` | the city with 40% of its openable streams open, at the storm's peak |
| `index.html?t=999&far=0&open=40&storm` | the block with 40% of its stream open, at the storm's peak |
| `index.html?seed=11` | a different city |
| `index.html?t=5.5` | the camera on its way down, the city paling round the block |
| `index.html?t=37` | the camera on its way back up, in the storm |

## What is real and what is invented

The city, the street, the buildings, the boxes and the flood are invented. The words on screen that name a real place are sourced below.

| | This page | Real ones |
|---|---|---|
| City | 3 km across, in 8 m squares; stream corridors about 3× too wide so they can be seen; heights drawn 4× from far off, easing to 1.5× as the camera comes down | — |
| Its streams | up to six that branch as they climb, about 13 to 23 km in all depending on the seed (21.5 km in the first one shown) | — |
| Their fates | by number of stretches: a third never buried, a fifth built over, the rest in boxes under streets. In the first city that is 6.3 km open at the start, 17.3 km once every lid that can come off is off, and 4.2 km that stays under | invented; the starting share was chosen to sit near Baltimore's two-thirds |
| Block | 288 m across, in 0.75 m squares; heights drawn 1.5× close to. It is one block of the city, drawn in place at sixteen times the grain: its stream follows the city's line through that block, smoothed. Its buildings are finer than its neighbours' | — |
| Street | 20 m wide, falling 6 mm per metre | Cheonggyecheon ran under a road and an elevated motorway |
| Culvert | concrete box 3 m wide, 1.8 m high, 1.2 m under the paving | sizes vary widely; this one is made up |
| Open channel | 22 m wide at the top, 3 m deep, a low bank 1 m above the bed | Cheonggyecheon is wider and has walls, not slopes |
| Everyday flow, storm peak | 0.4 and 40 m³/s | invented; chosen so the storm is about twice what the box carries |

The flood is a small steady-flow model, not a record:

- Manning's equation gives what the box carries when full (21.9 m³/s, roughness 0.013) and how deep the storm runs in the open channel (1.84 m, roughness 0.035).
- Whatever the box cannot carry runs down the street as a sheet (roughness 0.015), 0.35 m deep at the peak, and spreads to any ground lower than its surface.
- Where the lid is off, all the flow is in the channel.
- In the city, every stream gets the same box, the same channel and the same storm, whatever its size, and each stretch floods or not by itself. With nothing reopened the first city has 69 ha of street under water at the peak; with only the block's stream open, 68 ha, which is the moment the story shows on the way back up; with every openable stretch open, 13 ha, all of it over the stretches that were built on.

## Where the look came from

Look: `daylight`. Authority: `subject`. The review was not readable in full and its figures were not seen, so the look was taken from a real project's own picture, as asked.

Borrowed:
- pale hazy ground, cream buildings, one blue ribbon with green beside it: the "After" image on the Landscape Performance Series page for Cheonggyecheon
- the high three-quarter view down a stream between buildings: the same image
- a heavy grotesque headline over plain small text: the title and body of that page
- before and after of one place as the whole argument: the Before/After pair on that page
- benefits stated, then "the evidence for these impacts is sparse": the abstract of Wild et al. 2011

Left out:
- the yellow rule and olive logo of the Landscape Performance Series page: their brand, not the subject
- the saturated shop signs and traffic of the "Before" photograph: the page has one loud colour and it is the water
- the palette script's numbers for the after-view: the picture is small and hazy, so the colours were chosen by eye and strengthened to pass contrast

New for this page: a third way of drawing the land, `model` (flat card surfaces, a high sun, soft cast shadows). It exists only in this file, not yet in the skill's examples.

## Every number on screen, and where it is from

| On screen | Value in the source | Source | Opened? |
|---|---|---|---|
| "In Baltimore, two-thirds of the streams are underground." | 66% of all streams within Baltimore City were buried | Elmore & Kaushal 2008, abstract | yes |
| "Seoul reopened 5.8 km in 2005." | 3.6 miles (5.84 km); completed 2005 | Robinson & Hopton 2011 | yes |
| "Zürich has reopened over 20 km of brooks since 1988." | first implementation in 1988; "over 21 km of daylighted brooks" | Khirfan, Peck & Mohtat 2020 | yes |
| "In Seoul, fish went from 4 species to 25. Counted before the work, and three years after." | fish species from 4 to 25 between 2003 and the end of 2008 | Robinson & Hopton 2011 | yes |
| "A 2011 review called the evidence for the benefits sparse." | "the evidence for these impacts is sparse" | Wild et al. 2011, abstract | abstract only |
| "three metres wide", m² and hectares of street under water, metres and kilometres of stream in daylight, "288 m block", "3 km city", "1.5×", "3×", "4×" | this page's own street and city | — | — |
| "Some stay under. In this city, the ones with buildings on top." | a rule of the invented city, not a sourced claim | — | — |

## What to be careful about

- **The review says less than this page shows.** Wild et al. conclude that daylighting "can indeed" reduce flood risk and that the evidence is sparse. The page shows a flood disappearing completely. That is this model's answer for this street, not a finding.
- **The flood model is generous to daylighting.** Real culverts fail at their inlets, from debris and from water backing up, and an opened reach can move a flood downstream instead of removing it. None of that is here. With part of the stream open, the page simply floods the part that is still boxed.
- **The city is not a drainage network.** Streams are drawn as lines that branch, but no water is passed from one stretch to the next. A real box downstream of an opened reach still backs water up; here it does not. Every stream also carries the same storm, so a headwater floods as much street as a main stem.
- **The zoom is real; two things in it are drawn, not modelled.** The block is the same model at every distance. As the camera comes down, the city round it pales, flattens and sinks to become the page, so that the block's cut sides can be seen; cities do not do that. And from far off the block's open stream is painted as wide as the city's exaggerated ones, then narrows to its true 22 m.
- **"Every dashed line is a box that cannot carry it" is true of this model only.** Every box here is the same size and gets the same storm. Real culverts differ, and many carry their storms.
- **Why some streams stay under is invented.** The page says the ones with buildings on top stay buried, and makes that one stretch in five. That is a reasonable guess at one common obstacle, not a number from any city. Cost, land ownership, sewage in the pipe and steep ground are not modelled.
- **The city opens with about 70% of its stream length buried**, close to the Baltimore figure on screen at that moment. The match is deliberate and the city is not Baltimore.
- **Cheonggyecheon is an unusual example.** Its everyday flow is pumped, it replaced a motorway, and it cost several hundred million dollars. The page uses it for its length, date and fish count only.
- **The fish count** is from the Landscape Architecture Foundation's brief. Who did the counting was not checked, because the brief's methods file would not open in the browser used.
- **"Two-thirds of the streams"** is Baltimore City, as mapped by one study. It is not a figure for cities in general.
- **Zürich's total** is given as 15, 21 or 25 km by different sources. "Over 20" follows the one that was opened.
- **Blue and green look alike without blue cones.** The green is never used alone: it is always sloping ground beside the water.

## Not found

- The full text of Wild, Bernet, Westling & Lerner 2011. The publisher's page is behind a bot check and the open copies returned errors. Only the abstract was read, from OpenAlex. No count of case studies from the paper is used.
- The paper's figures, so nothing of its look could be taken from them.
- Flood or fish numbers for Porter Brook in Sheffield or the Saw Mill River in Yonkers.
- A second study was seen in a search summary only and is not used: nitrate travelling 18 times farther in buried streams (Beaulieu et al. 2015).

## Not checked

Frames were looked at in headless Chrome at 1600 × 900 for twelve moments of the story and, closely spaced, for the way down and the way up (sixteen moments between 4.8 s and 7.6 s and between 35.3 s and 38 s), for five cities (seeds 3, 7, 11, 42 and 99), for three frozen "Your turn" states, and at 500 × 900 for four moments (headless Chrome will not go narrower). The whole story was stepped through by script in a second browser with no errors, as were the button that flies between city and street, the slider at both distances, the storm button, "New city", replay, and the sentence the page writes after a storm. Not checked: the story watched through at full speed, so the pace of the camera has been judged from still frames only (the test browser ran it slowly); the frame rate on a real graphics card now that two models are drawn at once; other browsers; a real phone; a screen reader; or the opinion of anyone who has built one of these.

## Sources

- Wild, T. C., Bernet, J. F., Westling, E. L. & Lerner, D. N. (2011). Deculverting: reviewing the evidence on the 'daylighting' and restoration of culverted rivers. *Water and Environment Journal* 25, 412–421. [doi:10.1111/j.1747-6593.2010.00236.x](https://doi.org/10.1111/j.1747-6593.2010.00236.x)
- Elmore, A. J. & Kaushal, S. S. (2008). Disappearing headwaters: patterns of stream burial due to urbanization. *Frontiers in Ecology and the Environment* 6, 308–312. [Abstract](https://ian.umces.edu/publications/disappearing-headwaters-patterns-of-stream-burial-due-to-urbanization/)
- Robinson, A. & Hopton, M. (2011). Cheonggyecheon Stream Restoration Project. Landscape Performance Series, Landscape Architecture Foundation. [doi:10.31353/cs0140](https://doi.org/10.31353/cs0140)
- Khirfan, L., Peck, M. & Mohtat, N. (2020). Systematic content analysis: a combined method to analyze the literature on the daylighting (de-culverting) of urban streams. *MethodsX* 7, 100984. [doi:10.1016/j.mex.2020.100984](https://doi.org/10.1016/j.mex.2020.100984)
