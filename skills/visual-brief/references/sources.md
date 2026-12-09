# Sources: what to trust, and how to get at them

## An order of trust

1. **The paper's tables and results text.** The number, its unit, its period, and what it was compared with.
2. **The paper's abstract.** Usually right; sometimes rounded differently from the body. If they disagree, do not use the number.
3. **Agency reports and datasets** (EPA, USGS, national statistics). Cite the report number.
4. **The authors' own data apps and supplements.** Good for records. Their summary text can differ slightly from the paper (a mean of 1,461 in an app against 1,504 in the paper). Say "about".
5. **University press releases.** Useful for finding the story the authors wanted told. Not a source for numbers.
6. **News coverage.** Tells you which image stuck and which claim got exaggerated. Not a source for numbers.
7. **Search-result snippets and your own memory.** Never a source.

## What goes wrong

| It looked fine | What was wrong | Rule |
|---|---|---|
| "40% flatter" in every news story | A press-office figure, corrected once already, and not in the paper | Trace every figure to the paper |
| An area "from 1985 to 2015" | The total was for 1976 onward; the shorter period was half of it | Copy the period with the number |
| A per-hectare carbon figure | The abstract and the body differed tenfold | If two parts of a source disagree, leave it out and note why |
| "Over a decade of rainfall" | The paper said one year | Re-read the sentence the number came from |
| A tidy number from a snippet | A neighbouring figure in the same abstract was garbled | Open the page |
| A paper's author list from memory | Wrong order, a missing author | Copy it from the paper |
| A site said to be "99% mined" in the app | The paper's table says 95% | Prefer the paper; say "about" |

## When a page will not open

- **Paywall or login:** stop. Record it under "Could not find". Ask the person for the PDF if the number matters.
- **CAPTCHA or bot wall:** do not try to get round it. Record it.
- **Moved or gone:** look for the DOI, the publisher's page, a repository copy, or an archive. If none, record it.
- A paywalled article's headline and date can be cited as existing. Its contents cannot be characterised.

## Getting real records

A microworld is far more convincing with one real time series in it than with ten quoted statistics.

- **Repositories first**: the paper's data availability statement, then the usual archives for the field.
- **Public data apps** (Shiny, Observable, dashboards) hold the data in the page. Read it from the page's own data objects with the browser tools you have, instead of scraping pixels. Select the site through the app's own inputs.
- **Record exactly what you took**: site names, variables, units, dates, and the URL, in the packed file's `about` field.
- **Keep it small**: daily values for a year are 365 numbers. See `microworld-build/references/real-data.md` for packing them in two characters each with a checksum.
- **Look at the series before using it.** A week where conductivity collapses while flow also drops a hundredfold is a sensor out of water, not a result. Draw suspect stretches as a gap, say so in the notes, and offer to show them if the person prefers.
- **Check the licence**, and carry the attribution into NOTES.md.

## Measuring the invented world against the real one

Before the storyboard, collect the real magnitudes the invented world should be compared with: typical slopes, depths, areas, rates. They go in a table in the notes ("this valley" against "real"), and they tell you whether your invented world is mild, typical or extreme.
