# AI attribution

**What this is.** I built VisualOrchestra with AI. I chose the subjects, supplied the research, data and earlier films, said what I wanted and what was wrong, and made the decisions. Claude wrote the code, the skills and most of the words under my direction, and checked its own frames.

| | |
|---|---|
| Model | Anthropic **Claude Fable 5.2** (`claude-fable-5-2`) for the skills, the gallery, the look system, the paper and survey looks, the mining microworld and the river daylighting microworld. The river and Novel landforms pages, the sonicray pages and the films were made in other sessions with Claude; where they have their own repository or notes, those say which model. |
| Tool | Claude Code (desktop app), running locally with file, shell and browser tools |
| Period | December 2026 |
| Git | Commits that Claude wrote carry a `Co-Authored-By:` trailer naming the model |

**What was checked, and how.** Each microworld was frozen at many moments with `shots.py` and the frames were looked at by the model, in headless Chrome on one Mac, at 1600 × 900. `check_page.py`, `check_ledger.py`, `check_look.py`, `privacy_scan.py` and `tools/check_skills.py` were run on the repository. The numbers in the mining and river pages were traced to their sources in each page's `NOTES.md`.

**What was not checked.** Other browsers and real phones. The pages played at speed by a person, start to finish. Whether the skills produce good work in agents other than Claude Code, or with other models. Whether a second paper, read cold, yields a look as good as the one worked example. The evals have not been run as a set.

**Whose it is.** The science, the choice of what to show and the responsibility for mistakes are mine. If you find one, please open an issue.

Matthew Ross
