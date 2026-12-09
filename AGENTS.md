# For agents working in this repository

This repository holds eight skills and the pages they made. If you were asked to *use* the skills, start at `skills/visual-orchestra/SKILL.md`. If you were asked to *change* the repository, read on.

## Layout

```
skills/<name>/SKILL.md        the skill: frontmatter, then instructions under 500 lines
skills/<name>/references/     depth, loaded when the skill points to it
skills/<name>/scripts/        small Python helpers: standard library first, no model calls, no keys
skills/<name>/assets/         examples and images the skill tells you to look at
skills/<name>/.evals/<case>/  prompt.md and eval.md
demos/<name>/index.html       finished pages; do not restyle these in place
index.html                    the gallery
tools/check_skills.py         run this before you finish
```

## Rules for skills

- Frontmatter: `name` (matches the folder), `description` (what it does and when to use it, in under about 100 words), `metadata` (author, version), `license`.
- Put the decision the reader has to make near the top: a table or a small tree.
- SKILL.md says what to do and in what order. Reasons and long examples go in `references/`, one level deep, each with a contents list if it is long.
- No README inside a skill folder.
- Scripts print what they found and what to do next. They exit 1 on a real failure. They never fetch anything.
- Write in plain words. Say what was not tested.

## Rules for pages

- One file, no network, no libraries.
- Every colour, typeface and finish comes from the look block at the top of the `<style>`. Search for `rgb(` and `#` outside it before you finish.
- `?t=` must freeze the story exactly.
- A new demo gets its own folder under `demos/` with `index.html`, and `NOTES.md` and `STORYBOARD.md` if it was made through the pipeline.

## Before you finish

```bash
python3 tools/check_skills.py
python3 skills/visual-deliver/scripts/privacy_scan.py .
python3 skills/visual-check/scripts/check_page.py demos/<changed>/index.html
```

Make a contact sheet of anything visual you changed and look at it.

## Do not

- Commit, push, make the repository public or change its Pages settings unless the person asked for exactly that.
- Put an email address, a home-folder path or a synced-drive path in any file. Synced-drive folder names often contain an email address.
- Add a number to a page without a row in its notes.
- Add a dependency.
