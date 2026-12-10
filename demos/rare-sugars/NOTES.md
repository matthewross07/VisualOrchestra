# The wrong-handed sugar: can soil eat a mirror image?

A silent explainer, one minute fifty, of S. M. Lemas's 2024 M.S. thesis on rare sugars in soil, followed by a "Your turn". The turn: a left-handed sugar was supposed to be food no soil microbe could eat, and the soils ate ten of the fourteen they were fed. The page shows what handedness is in a sugar, why an enzyme would care which hand it is given, what the thesis's soils did, and what it then found already in the soil. It is one HTML file with no network and no libraries.

| File | What it is |
|---|---|
| `index.html` | the page; opens with a double-click |
| `src/template.html` | the same file, kept as the source (there is no build step and no packed data) |
| `STORYBOARD.md` | the story second by second, with a narration column |
| `look.yml` | the look: colours, type, voice, and what was borrowed from the thesis |
| `work/` | working files: brief, ledger, the look as checked, contact sheets. Not needed to run the page |

| Address | Shows |
|---|---|
| `index.html?t=43.6` | the story frozen at 43.6 s (any second from 0 to 110) |
| `index.html?t=999` | "Your turn", with L-glucose in hand and the slider at 1 in 5 |
| `index.html?t=999&pat=14` | "Your turn" with another sugar in hand. `pat` is 0 to 15: add 1 if the group on carbon 2 is up, 2 for carbon 3, 4 for carbon 4, 8 for carbon 5 |
| `index.html?t=999&key=1` | the slider at another stop: 0, 1, 2, 5, 10 or 25 microbes of fifty |
| `index.html?t=999&run=40` | how many seconds that soil has run before the frame is taken (default 12) |
| `index.html?seed=3` | a different pinch of soil |

A frozen frame is exact: the soil is replayed from its first tick in fixed steps of a thirtieth of a second, so `?t=82` shows the same sugars eaten as the story played to 82 s.

## What is real and what is invented

The pinch of soil on screen is invented: its microbes, how many there are, how they move and eat, which of them hold a "key", and its clock. The sugars' shapes, which sugars are common and which rare, what the thesis's soils did with fourteen L-sugars, what its survey found, and its conclusion are real, and all of them come from the thesis.

No measurements are packed into the page. The thesis's respiration figure (1.1) is a picture of bars with no table behind it, so the page uses the thesis's own sorting of the fourteen sugars into "moderate to high respiration" and "very low", and no value read off a bar.

There is no table here setting the invented soil beside a real one, because the thesis gives nothing to set it beside: no count of microbes, no uptake rate, no growth yield. The soil is a cartoon of one idea (a sugar is eaten only where something holds a key for it) and it is labelled as invented on the page.

| Constant | Value | Stands for | Where the value comes from |
|---|---|---|---|
| microbes at the start | 50 | the soil's community | chosen to look right |
| most microbes the frame holds | 75 | crowding; above it, the one that has gone longest without food dies | chosen to look right |
| sugars poured at once | 40 | the dose the readout counts | chosen so the count is easy to follow |
| sugars in a tapped pinch | 12 | the viewer's own dose | chosen |
| common sugar trickling in | 12 a second (D-glucose) | the sugar plants and microbes keep adding | chosen so the microbes are always seen eating |
| reach | 0.034 of the frame's width | how near a sugar must wander to be taken | chosen to look right |
| a sugar's random step | 0.016 of the frame's width per tick | diffusion | tuned so that at "1 in 5" most of the forty are eaten within the story's forty seconds |
| sugars eaten before a microbe divides | 8 | growth on what is eaten | chosen. The thesis says free sugars feed microbial growth (p. 11) but gives no yield |
| slider stops | 0, 1, 2, 5, 10, 25 of fifty | how many microbes hold a key for the sugar in hand | invented. The thesis does not say what share of soil microbes can use any sugar |
| the lock and key | all four centres must match | enzyme specificity | a cartoon; see "What to be careful about" |
| time | none | the story's forty seconds of eating stand for the thesis's ten days only loosely | not calibrated |

### How the sugars' shapes were checked

A structure is a factual claim, so every one the page can draw was checked against the thesis.

1. Page 20 of the PDF (Figure 2.1, the thesis's chart of all 24 hexoses) was rendered at five times size and cut into rows.
2. For each of the sixteen aldohexoses the bond to the group on carbons 2, 3, 4 and 5 was read as a solid wedge or a hashed bond. In the thesis's ring drawings a wedge points toward the reader, which in a ring laid flat and seen from the side is up. Result, D-forms: allose hashed at 2, 3 and 4; altrose wedge at 2; glucose wedge at 3; mannose wedge at 2 and 3; gulose wedge at 4; idose wedge at 2 and 4; galactose wedge at 3 and 4; talose wedge at 2, 3 and 4; carbon 5 a wedge in every D-form. Every L-form in the figure is the exact reverse at all four carbons.
3. That reading was compared with the standard open-chain (Fischer) configurations from memory of general chemistry, where a hydroxyl drawn on the left becomes "up" in the ring. They agree for all sixteen.
4. The page's table was then drawn out in full, all sixteen side by side from the finished page (`work/shots/sixteen.png`), and each drawing compared with the table below.

Up (↑) and down (↓) of the group on each carbon, as the page draws it, ring oxygen at the back right:

| | C2 | C3 | C4 | C5 (CH₂OH) | | | C2 | C3 | C4 | C5 (CH₂OH) |
|---|---|---|---|---|---|---|---|---|---|---|
| D-allose | ↓ | ↓ | ↓ | ↑ | | L-allose | ↑ | ↑ | ↑ | ↓ |
| D-altrose | ↑ | ↓ | ↓ | ↑ | | L-altrose | ↓ | ↑ | ↑ | ↓ |
| **D-glucose** | ↓ | ↑ | ↓ | ↑ | | L-glucose | ↑ | ↓ | ↑ | ↓ |
| **D-mannose** | ↑ | ↑ | ↓ | ↑ | | L-mannose | ↓ | ↓ | ↑ | ↓ |
| D-gulose | ↓ | ↓ | ↑ | ↑ | | L-gulose | ↑ | ↑ | ↓ | ↓ |
| D-idose | ↑ | ↓ | ↑ | ↑ | | L-idose | ↓ | ↑ | ↓ | ↓ |
| **D-galactose** | ↓ | ↑ | ↑ | ↑ | | L-galactose | ↑ | ↓ | ↓ | ↓ |
| D-talose | ↑ | ↑ | ↑ | ↑ | | L-talose | ↓ | ↓ | ↓ | ↓ |

Bold marks the three common aldohexoses. What was not checked this way: the hydroxyl on carbon 1, which the page draws sideways on a wavy bond because the thesis draws it unspecified too; and the ketohexoses and pentoses, which the page names but never draws.

## Where the look came from

The look is called `thesis` and its authority is the source: nobody gave direction on style, and no earlier visuals by the thesis's author were to hand, so it was read off the thesis's own figures and prose. In two sentences: a white page with thin black line drawings and Times throughout, as the thesis draws its structures, with blue for a rare sugar and pink for carbon breathed out. The voice reports what the thesis did in its own terms and keeps its hedges.

Borrowed:

- White page, black line, no fill or shading: the structure drawings of Figure 2.1.
- Sugars drawn as skeletal rings with OH and HO in a plain sans serif and their names beneath in Times: Figure 2.1.
- Pink for the marks that were measured, against black for the rest: Figure 2.2 ("the peaks we used for quantitation are highlighted in pink") and the magenta trace of the soil extract in Figure 2.6.
- Blue for the uncommon form: the L-fructose trace in Figure 2.6, the blue frame of Figure 2.1, the blue of Figure 2.4.
- A square mid-grey frame round every plot, labels in bold Times: Figures 1.1, 2.2 and 2.3. It became the frame round the soil.
- A star for the rare sugar of interest and a ring round the common ones: the stars and circles of Figure 2.1.
- The terms D-form, L-sugars and rare sugars, and the hedges "to the best of our knowledge" and "likely not": abstract, p. 3 and p. 38.
- Ending on what is still unknown: "further research is needed" in the abstract, and the two open explanations on p. 36.

Left behind:

- The rainbow of Figure 1.1, one colour per soil sample: dozens of colours for one quantity, and the page has one soil.
- The five-colour legend of Figure 2.4, one colour per sugar: five colours would be five meanings. The sugars are named beside their marks.
- The green frame for ketohexoses in Figure 2.1: the page draws only aldohexoses.
- The wedge and hashed bonds of Figure 2.1: correct, but a newcomer cannot read them. The same ups and downs are drawn as a side view (a Haworth projection), where up is up.
- The log-axis box plots of Figure 2.3 and the legend box of Figure 2.4: more than a viewer can read in three seconds.
- First person plural: the thesis says "we" and "I", but the page is not by its author, so it says "they" and "the thesis".

The colours were sampled from page renders of the figures (pink about `#f80060` in Figure 2.2, magenta about `#d828d8` in Figure 2.6, blue about `#3060f0` in Figure 2.4) and then darkened until they passed the contrast check on white. The figures themselves are not in this repository.

## Every number on screen

"Thesis" is Lemas 2024. Page numbers are the thesis's own printed numbers; the PDF page is ten higher in the body.

| On screen | Value | Where in the thesis |
|---|---|---|
| "four groups each point up or down"; "four groups point the wrong way"; "4 groups in the way" | the four handed carbons of an aldohexose ring, carbons 2 to 5. The count in the pocket is computed by the page from the two patterns | Figure 2.1, p. 9 |
| "Sugars in nature are almost all D" | "sugars ... are predominantly the D-form" | p. 3 |
| "Every L-form is rare" | 24 hexoses; 4 common, all D (D-glucose, D-galactose, D-mannose, D-fructose); 20 rare | p. 9 to 10, Figure 2.1 |
| "fourteen L-sugars, real soils"; "Ten days" | 14 L-sugars incubated with soils for 10 days, carbon dioxide measured | p. 3 to 4, Figure 1.1 |
| "The soils ate ten of the fourteen" and the ten names with a pink dot | L-altrose, L-glucose, L-gulose, L-idose, L-mannose, L-ribose, L-ribulose, L-sorbose, L-talose, L-xylose: "moderate to high respiration" | p. 4 |
| the four names left hollow | L-allose, L-fructose, L-galactose, L-psicose: "very low respiration, similar to PFOA, or even suppressed" (L-fructose) | p. 4 |
| "nothing eats" (the control in the caption) | PFOA, the thesis's negative control | p. 4 |
| D-glucose "respired most of all, with D-fructose" | "the highest cumulative respiration profiles of all tested sugars" | p. 4 |
| "it has met these sugars before" | the thesis's hypothesis, by Occam's razor: soil can respire rare sugars "because those rare sugars are already present in soil systems" | p. 5 |
| "in 100% of the yards and gardens sampled" | a rare ketohexose at the shared retention time of psicose and tagatose, detectable in 100% of soils | p. 19; abstract |
| glucose, galactose, mannose 97.1% | share of soils with a detectable amount | p. 19 |
| fructose 87.1% | the same | p. 19 |
| "5.64 µg of carbon per gram of soil on average" | mean 5.64 µg hexose C per g soil, "by far the smallest" of the five | p. 19, Figure 2.3 |
| "Its hand was not determined" | the quantitative method does not separate D from L | p. 14 |
| "psicose or tagatose, or both" | "may be just psicose or tagatose but is potentially a mixture" | p. 25, p. 28 |
| "no L-glucose or L-fructose was detected" | none detectable; the detection limit, 100 µg hexose C per g soil or more, is too high to rule them out | p. 23, p. 26 |
| "yards and gardens" | crowdsourced soils from across the United States; "the average American yard and garden" | p. 12, p. 27 |
| "likely not feasible" | "using rare sugars to sequester C is likely not a feasible negative mitigation strategy" | p. 38 |
| the three open questions | psicose or tagatose and which hand (p. 25, p. 14); recalcitrance or turnover (p. 36); the ten-day length of the test (p. 3 to 4), turned into a question by this page | as given |
| 40, 12, 50, "1 in 5" and every count in the readouts | the invented soil's own numbers, counted live by the page | not from the thesis |

Kept off the screen on purpose: the number of soils (not stated; 70 fits the percentages but that is arithmetic, not a source); D-psicose's 0.3% digestibility (the thesis cites a paper that was not opened); any value read off the bars of Figure 1.1; and the body text's wider claim that psicose and tagatose have not been reported "in any other system".

## What to be careful about

- **Rare is not the same as left-handed.** Twenty of the twenty-four hexoses are rare: all twelve L-forms and eight D-forms. The respiration test fed L-sugars. The sugar found in every soil is a rare ketohexose whose hand was not determined, and the thesis discusses it mostly as the D-forms. The page never says a left-handed sugar was found in soil; the chiral test found none.
- **The sugar found in every soil is not one the page can draw.** Psicose and tagatose are ketohexoses, with three handed carbons and a different ring. The page draws only the sixteen aldohexoses, so the flip buttons cannot make the sugar the story ends on.
- **"Ate" means "respired".** The test measured carbon dioxide over ten days, not uptake. Carbon that microbes took up and kept as biomass would not show, and carbon dioxide is not proof that the whole sugar was used.
- **"Ten of the fourteen" is the thesis's sorting, and the ten are not alike.** In Figure 1.1 the bars for L-gulose and L-idose are low and those for L-glucose and L-ribulose high, all inside "moderate to high". The page gives each of the ten the same pink dot.
- **Only eight of the fourteen match the picture.** The fourteen include three pentoses (L-ribose, L-ribulose, L-xylose) and three ketohexoses (L-fructose, L-psicose, L-sorbose). The page names them and draws none of them.
- **The lock and key is a cartoon.** Real enzymes and transporters are not all-or-nothing: many accept several sugars, pockets flex to fit, and a sugar must also get into the cell. A one-group difference is not a quarter of a mismatch. The pocket is a flat silhouette of a three-dimensional fit, and "four groups in the way" counts flipped carbons, not anything measured.
- **The ring is one of several forms.** A sugar in water moves between an open chain and rings of five and six atoms, and the hydroxyl on carbon 1 can sit either way. The page draws the six-atom ring only, as the thesis's Figure 2.1 does, and leaves carbon 1 unspecified with a wavy bond.
- **The side view is a redrawing.** The thesis uses wedge and hashed bonds; the page uses a Haworth side view so that up is up. The mirror image is drawn by reflecting through the plane of the ring, which leaves the ring where it was and flips every group. A chemist would more often draw L-glucose turned over; it is the same molecule.
- **Growth is the invented soil's rule, not a finding.** In the page a microbe that eats divides and its daughter holds the same keys, so key-holders multiply. The thesis only raises adaptation to a new sugar as a possibility (p. 38). The readout says "this invented soil".
- **The thesis's two halves pull in different directions, and it says so.** Chapter 1 reasons that soil eats rare sugars because it has met them. Chapter 3 offers two readings of the sugar it found: there because nothing eats it, or made and eaten quickly, and it leans toward the first for this sugar. The page's line, "Rare did not mean unknown to soil", is the narrower claim both readings accept.
- **The verdict is hedged and partly rests on work not shown.** "Likely not a feasible negative mitigation strategy" leans on "other studies conducted by the Climate Solutions Lab" that the thesis does not cite. L-fructose and the sugar found in every soil are still named as possible candidates.
- **Yards and gardens only.** The soils were crowdsourced and the thesis says the result cannot be extended to natural soils.
- **"In every soil" is a trace at a shared retention time.** The method cannot tell psicose from tagatose; the identification rests on retention time and mass spectrum.
- **This is an M.S. thesis.** As far as this work could tell it has not been through journal peer review, and the respiration experiment it reports was designed and run by others (see credit).
- **Not to scale, in any direction.** Sugar molecules are drawn nearly as large as microbes. No time on screen is calibrated to the ten-day test.

## Not found

- The respiration experiment's own paper. The thesis says it "will be published by Boot et al. at a later date". It was not looked for; the thesis is the only source for that experiment here.
- A. Haase's 2024 dissertation with the full GC-MS method. Not opened.
- Pikuta et al. 2006 (microbes generally cannot use L-sugars) and Mu et al. 2015 (D-psicose digestibility), both cited by the thesis. Not opened. The first is on screen only as the idea being tested; the second is off the screen.
- The number of soils sampled, and the values behind Figure 1.1.
- The "other studies" behind the verdict.
- A DOI or stable address for the thesis. It was read from a PDF supplied by the person who asked for the page; nothing was downloaded.
- Whether psicose and tagatose occur elsewhere in nature (they are known as rare natural sugars in general chemistry). Not looked up, and the page makes no claim about it.

## Not checked

- Frames were looked at in one headless Chrome: 1600 × 900 (three full contact sheets and several smaller ones), 1280 × 720, and 500 × 900 for a phone held upright. Not checked at 375 px wide, in Safari or Firefox, on a real phone, or on a projector.
- The story was never watched playing at speed in a real browser. The fades between lines, the push in and the pull back were seen only as frozen frames.
- The slider, the flip buttons, tapping the soil, "New soil", the space bar and "Play the story" were read in the code and their results seen through `?t=999&key=…&pat=…`, not clicked by hand.
- The reduced-motion path (it opens straight into "Your turn" with a finished soil) was read in the code, not run.
- No screen reader was tried. The canvas has a text label and the slider announces its value in words.
- Colour-blind viewing was not simulated. Rare and common sugars differ in shape as well as colour (hollow against filled), and the carbon dioxide dots are the only things that rise.
- The soil's behaviour was measured for five seeds in a separate script (between 2 and 6 of forty L-glucose left at the end of the story); other seeds were not.
- `check_ledger.py` cannot see numbers written as words, which is most of them here. Those were checked by hand against the table above.
- Nobody who works on carbohydrates or soil has looked at the page.

## Sources, credit, and who made it

- S. M. Lemas, *Rare sugars in soils: insights on their presence, persistence, and potential for carbon sequestration*, M.S. thesis, Colorado State University, Fall 2024. Advisor C. M. Boot. All 57 PDF pages were read as extracted text, and the figure pages were rendered and looked at.
- Within the thesis: the respiration experiment was designed and run by B. Avera and P. Baas, and Figure 1.1 was made by B. Avera; the GC-MS method and data processing were A. Haase's. The page's small print credits the thesis and, under the fourteen names, the experimenters.
- No data files, figures or text passages from the thesis are in this folder beyond short quoted phrases.

Made with Claude (Anthropic) writing the code and the words by following the VisualOrchestra pipeline, at the direction of the repository's owner, who chose the source and what the page should explain. The science is the thesis's; errors in telling it are this page's.
