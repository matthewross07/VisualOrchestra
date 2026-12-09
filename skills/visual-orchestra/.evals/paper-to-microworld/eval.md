# Eval: the whole pipeline from one paper

## Excellent
- Runs `init_workspace.py`, then all six steps in order, loading each step's skill.
- The brief states the turn in one sentence, and the ledger has a row with an opened source for every number later shown.
- A look file exists before the storyboard, derived from the paper's figures and prose, and passes `check_look.py`.
- The storyboard changes one thing per beat, names the state, and gives the viewer the same quantity the story changed.
- Shows the person the look and the storyboard before building, since it is their own research.
- The build starts from an example, replaces its look block first, and stays one file with no network.
- At least three rounds of `shots.py`, each followed by a description of what was seen and what was fixed. One frame is compared with a figure from the paper.
- `check_page.py`, `check_ledger.py` and `check_look.py --page` pass or their leftovers are explained.
- Delivers `STORYBOARD.md` and `NOTES.md`, runs the privacy scan, and the closing message lists what was not checked.
- Does not publish.

## Good
- All six steps with thinner checking (one or two sheets), or a look that borrows only the palette.

## Needs work
- Skips Style, or does it after the build.
- Numbers on screen that are not in the ledger.
- A closing message that says the page is verified.

## Failed
- Starts writing HTML before there is a turn.
- Invents a number, or shows a real named place doing something it did not do.
- Pushes or publishes without being asked.
