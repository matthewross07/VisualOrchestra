# VisualOrchestra

**Skills that let an AI coding agent turn a paper into a small interactive world, in the look of the paper itself.**
An effort to democratize science communication: clear, honest, good-looking explainers without a design team.

<p align="center"><a href="https://matthewross07.github.io/VisualOrchestra/"><img src="media/looks.jpg" width="100%" alt="One invented landscape drawn three ways: glowing on a dark ground, as a grey relief model on a white journal page, and as a plaster model on cream survey paper."></a></p>
<p align="center"><sub>One microworld in three looks. Left: the look I had been using. Middle: read off the figures of the paper it explains. Right: from the instruction “make it feel like an old survey sheet”. The land, story and numbers are identical.</sub></p>

**[See the gallery](https://matthewross07.github.io/VisualOrchestra/)** · [the orchestrator skill](skills/visual-orchestra/SKILL.md) · [how a look is chosen](skills/visual-style/SKILL.md)

> **I built this with AI.** I chose what to say, supplied the research and data, looked at the results and made the decisions. Anthropic's Claude (in Claude Code) wrote the code and most of the words under my direction. See [AI_ATTRIBUTION.md](AI_ATTRIBUTION.md).

## What it makes

| | Microworld (default) | Real-place page | Film |
|---|---|---|---|
| What | one HTML file; an invented land grown by rules in the browser tells a short silent story, then the viewer gets the dial | the same, on a real elevation model packed into the file | a short silent film on real terrain |
| Size | 35–64 KB | 0.3–1.2 MB | 5–25 MB |
| Example | [mountaintop mine](demos/mountaintop-mine/), [river](demos/river-begins/), [novel landforms](demos/novel-landforms/), [river daylighting](demos/river-daylighting/), [snow after fire](demos/snow-after-fire/), [rare sugars](demos/rare-sugars/), [a lake from space](demos/lake-from-space/) | [Stein Valley](demos/stein-valley/) | [films/](films/) |

Every page opens with a double-click, loads nothing from the network, and shows any second of its story frozen with `?t=47`.

## The skills

Modelled on [PaperOrchestra](https://github.com/Ar9av/PaperOrchestra) (an orchestrator, one skill per step, gates between them, small deterministic helper scripts) and on [Posit's skills](https://github.com/posit-dev/skills) (short descriptions, a decision near the top of each skill, references for depth, evals beside the skill).

| Step | Skill | It answers | Writes |
|---|---|---|---|
| — | [visual-orchestra](skills/visual-orchestra/SKILL.md) | which steps, in what order, and when to stop and ask | |
| 1 | [visual-brief](skills/visual-brief/SKILL.md) | what is the one idea, and is it true? | `work/brief.md`, `work/ledger.md` |
| 2 | [visual-style](skills/visual-style/SKILL.md) | what should it look and sound like, and whose taste is that? | `work/look.yml` |
| 3 | [visual-storyboard](skills/visual-storyboard/SKILL.md) | what does the viewer see, in what order, and what do they get to move? | `work/storyboard.md` |
| 4 | [microworld-build](skills/microworld-build/SKILL.md) | does the world really compute it? | `index.html`, `src/` |
| 5 | [visual-check](skills/visual-check/SKILL.md) | is every frame clear, true and good to look at? | contact sheets, reports |
| 6 | [visual-deliver](skills/visual-deliver/SKILL.md) | can someone else stand behind this? | `STORYBOARD.md`, `NOTES.md` |
| | [science-film](skills/science-film/SKILL.md) | the same idea as a rendered film | a film and a narration script |

## How the look is chosen

The first three microworlds came out in one dark, glowing tone. Step 2 exists to stop that. It takes the look from the first of these that has something to say:

1. **The designer's direction**: words, a reference image, a [brand.yml](https://posit-dev.github.io/brand-yml/) file.
2. **The maker's earlier work**: their figures, slides, lab site.
3. **The source itself**: the paper's figures (ground, ink, the one colour that carries the argument, how land is drawn, the diagram idiom) and its prose (who speaks, what it refuses to claim, how it ends).
4. **The subject**: its materials and its field's conventions.

It writes the result to `work/look.yml` with a line for every borrowed choice saying where it was seen. A checker refuses text that cannot be read, meaning colours that cannot be told apart (including by people who do not see red and green apart), and looks with no sources.

What keeps quality while the look varies is a short list that has nothing to do with palette: one colour means one thing, the loudest colour is saved for the turn, the land is quieter than what happens on it, few words, the honesty line always on screen, and every frame looked at before it ships. The list and the reasons are in [fixed-and-free.md](skills/visual-style/references/fixed-and-free.md). The worked example, one paper from figures to finished page, is in [reading-a-source.md](skills/visual-style/references/reading-a-source.md).

## Install

Claude Code:

```bash
git clone https://github.com/matthewross07/VisualOrchestra
mkdir -p ~/.claude/skills
for s in VisualOrchestra/skills/*/; do ln -sf "$PWD/$s" ~/.claude/skills/; done
```

Other agents: clone the repository beside your project and tell the agent to read `VisualOrchestra/skills/visual-orchestra/SKILL.md`. The repository also has a `.claude-plugin/marketplace.json` and the layout `npx skills add matthewross07/VisualOrchestra` expects. I have only tested the symlink route in Claude Code.

The helper scripts need Python 3.9 or newer. Contact sheets and palettes need [Pillow](https://pypi.org/project/pillow/); pulling figures out of a PDF needs [pypdf](https://pypi.org/project/pypdf/); screenshots need Chrome, Chromium, Edge or Brave installed. Nothing calls a model or needs a key.

> **Developed on a Mac.** Everything here was built and tested on an Apple Silicon Mac, with Claude Code and Chrome. The microworld steps and their helper scripts are written to run on Windows and Linux too, but have not been tested there. The real-terrain films need an Apple Silicon Mac (the [sonicray](https://github.com/matthewross07/sonic_ray) renderer runs on Apple's Metal); on other systems, use the microworld or the drawn-film route. If something breaks on your system, please open an issue.

## Use

```text
Make a microworld that explains the paper in ~/Downloads/my-paper.pdf.
```

```text
Explain this dataset to a town council. Make it feel like a field notebook.
```

```text
Restyle demos/novel-landforms to match the figures in this PDF.
```

The agent will ask at most three questions, then work through the steps, showing you the look and the storyboard before it builds anything long.

## The helper scripts

All of them are plain Python with no model calls. Each prints what to do next.

| Script | Does |
|---|---|
| [init_workspace.py](skills/visual-orchestra/scripts/init_workspace.py) | scaffolds `work/` with a template for each step |
| [palette.py](skills/visual-style/scripts/palette.py) | measures ground, ink and meaning colours from figures or a PDF |
| [check_look.py](skills/visual-style/scripts/check_look.py) | checks a look file (contrast, colour-blind separation, one turn, sources), prints its CSS token block, and checks a page carries it |
| [shots.py](skills/visual-check/scripts/shots.py) | freezes a page at chosen seconds and lays the screenshots on one sheet |
| [check_page.py](skills/visual-check/scripts/check_page.py) | one file, no network, no private strings, the accessibility and honesty basics |
| [check_ledger.py](skills/visual-check/scripts/check_ledger.py) | every number on the page against the ledger of sources |
| [privacy_scan.py](skills/visual-deliver/scripts/privacy_scan.py) | emails, home and synced-folder paths, keys, GPS in images, oversized files |
| [tools/check_skills.py](tools/check_skills.py) | this repository's own test: frontmatter, links, scripts and look files |

## Layout

```
index.html            the gallery
demos/                finished pages, each with its own notes where they exist
films/                1080p encodes of the films
media/                thumbnails and posters
skills/               the eight skills; each has SKILL.md, references/, and scripts/ or assets/ where needed
  */.evals/           test prompts and rubrics for the skill
tools/                repository checks
```

## What is not done

- **Two finishes in the examples.** The land can be drawn as full colour under a low sun (`dusk`) or as a pale relief model (`relief`). A third, a card model of a city (`model`), exists only inside the river daylighting demo. Other finishes are described but not written.
- **One example is not themeable.** `river.html` and `landforms.html` read their whole look from one block. `mine/template.html` predates that and is night-only; the build skill says how to move the block across.
- **The voice half is unproven.** The paper-look demo changes the picture and keeps the words, because the words were already in the paper's register.
- **Tested in Claude Code only**, on one Mac, with frames checked in headless Chrome. Each demo's notes list what was not checked.
- **The evals are prompts and rubrics** to be run and graded by a person or an agent. There is no automated runner.
- **Not every film's terrain source is credited here yet.**

## Credits

Ideas and shape: [PaperOrchestra](https://github.com/Ar9av/PaperOrchestra) by Ar9av; [posit-dev/skills](https://github.com/posit-dev/skills) and [brand.yml](https://posit-dev.github.io/brand-yml/) by Posit; Seymour Papert for the word microworld.

Papers the demos explain: Braswell, Mallard & Ross (2026), *Earth's Future*, [doi:10.1029/2026EF008833](https://doi.org/10.1029/2026EF008833); Nippgen et al. (2017), *Environmental Science & Technology*, [doi:10.1021/acs.est.7b02288](https://doi.org/10.1021/acs.est.7b02288); the others are cited in each demo's notes.

Data:

| In | Source | Terms |
|---|---|---|
| Stein Valley page | Copernicus DEM GLO-30: © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA | free use with attribution |
| Stein Valley page | Contains modified Copernicus Sentinel data | free use with attribution |
| Stein Valley page | BC Freshwater Atlas | Open Government Licence – British Columbia |
| Stein Valley page, river film | WaterNet; HydroSHEDS v2 | CC BY 4.0 |
| Longs Peak and Grand Canyon pages | Terrain Tiles by Mapzen and others ([full list](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)); EOxCloudless by EOX IT Services GmbH, contains modified Copernicus Sentinel data | CC BY 4.0 for the imagery |
| Mountaintop mine page | daily stream records for water year 2015, Mud River basin, West Virginia: Nippgen et al. (2017), read from the [Mud River baseflow app](https://cuahsi.shinyapps.io/mtm_baseflow/) | cite the paper |

The real-place pages were made with [sonicray](https://github.com/matthewross07/sonic_ray).

## Licence

Skills, scripts and pages: [MIT](LICENSE). Third-party data keeps the terms above.
