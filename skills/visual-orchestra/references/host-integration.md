# Using these skills in your agent

The skills are plain instruction files plus a few small Python helpers that use only the standard library (plus Pillow for contact sheets and palettes, and pypdf if you want figures pulled out of a PDF). There are no API keys and no calls to any model. Your coding agent does the reading, the writing and the looking with its own tools.

## What the agent needs

| Need | For | If it is missing |
|---|---|---|
| Read and write files | everything | — |
| Web search or page fetch | Step 1, reading sources | the person supplies PDFs or text |
| A way to see images | Steps 2 and 5, looking at figures and frames | the person looks at the sheet and reports back; quality drops |
| Python 3.9+ | the helper scripts | do the checks by hand from each script's docstring |
| Chrome, Chromium or Edge installed | `shots.py`, frozen frames | use the agent's own browser tool, or the person takes screenshots |

These skills were developed and tested on an Apple Silicon Mac. On Windows or Linux the microworld steps should work but are untested: say so to the person at the start, and if a helper script fails, do its check by hand from its docstring. The sonicray terrain films are Mac-only; do not attempt them elsewhere.

## Claude Code

```bash
git clone https://github.com/matthewross07/VisualOrchestra
mkdir -p ~/.claude/skills
for s in visual-orchestra visual-brief visual-style visual-storyboard microworld-build visual-check visual-deliver science-film; do
  ln -sf "$PWD/VisualOrchestra/skills/$s" ~/.claude/skills/$s
done
```

Put them in a project's `.claude/skills/` instead to share them with a team. Then ask in plain words: *"Make a microworld that explains my paper"* and point at the PDF. To steer the look, say so in the same breath: *"…and make it feel like a field notebook"*. If you say nothing, the look comes from the paper's own figures.

The repository also carries a `.claude-plugin/marketplace.json`, so it can be added as a plugin marketplace: `/plugin marketplace add matthewross07/VisualOrchestra`. We have not tested that route.

The step skills refer to each other and to the scripts by paths that start with `skills/`. If your skills live somewhere else, read `skills/` as "the folder that holds these eight skill folders".

## Other agents (Cursor, Antigravity, Cline, Aider, OpenCode, Codex and the rest)

Anything that can read a file can follow these. Clone the repository next to your project and say:

> Read `VisualOrchestra/skills/visual-orchestra/SKILL.md` and follow it to make a microworld about <topic>. Load each step's `SKILL.md` when you reach it.

If your agent has its own skills or rules folder, link or copy the eight folders there. The `skills` command-line tool (`npx skills add matthewross07/VisualOrchestra`) is meant to do that for many agents; we have not tested it against this repository.

## Handing the build to a cheaper model

The brief, the look and the storyboard need the strongest model you have, real reading, and eyes on the figures. The build can go to a cheaper one, if it is given the storyboard, the look file and an example to start from. Keep the job small and staged, so each stage can be opened and judged. A prompt in this shape:

```text
You are building one HTML file. No libraries, no network requests, no build step.

Read these first, in full:
- skills/microworld-build/SKILL.md and its references/engine.md
- skills/visual-orchestra/references/look.md
- work/storyboard.md   (the story you are building; do not change its words or numbers)
- work/look.yml         (what it looks like; add no colour or font that is not in it)

Start by copying skills/microworld-build/assets/examples/river.html to src/template.html.
Work in stages. After each stage the page must open and run:
 0. Run `python3 skills/visual-style/scripts/check_look.py work/look.yml --css` and paste its output over the first :root block.
 1. The world builds and can be turned. Nothing else.
 2. story(t) sets the state for every beat in the storyboard; the words change on time.
 3. The right-hand panels.
 4. The dial and "Your turn".
 5. ?t= frozen mode shows the same frame every time.

After each stage run:
  python3 skills/visual-check/scripts/check_page.py src/template.html
Stop and report if a stage cannot be made to work. Do not invent numbers.
```

Then do Step 5 (the looking) yourself, or with the strong model. A cheaper model will build what the storyboard says; it will not notice that the frame is dull.
