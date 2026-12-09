---
name: visual-storyboard
description: Step 3 of the visual-orchestra pipeline. Turn a brief and a look file into a one-page storyboard - the world, the few state numbers that change, timed beats with the words on screen in the look's voice, the right-hand panels, and the dial the viewer gets at the end. Use when planning a microworld, a real-place page or a short science film before anything is built.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# Storyboard (Step 3)

One page that says, second by second, what the world does, what the words say, and what the viewer will be allowed to move. It is written before any code because it is the cheapest place to be wrong.

## Your task

Read `work/brief.md` and `work/ledger.md`. Write `work/storyboard.md` in the format in `../visual-orchestra/references/io-contract.md`.

## How to do it

### 1. Name the world
One subject, on the left, for the whole page. Say what it is, how big it is in real units, and which rules grow it ("an invented Appalachian valley, 3.8 km across in 10 m squares, made by uplift, stream incision and a steepest stable slope"). Choose a world whose own physics will produce the turn. See `../visual-orchestra/references/profiles.md` if the subject is not a landscape.

### 2. Write down the state
List the few numbers that change over the page, each with a name, a meaning and a range. Three to six is typical.

```
mine   = share of the valley mined, 0 to 0.45 in the story, 0 to 1 on the dial
ovl    = how visible the cut-and-fill overlay is, 0 to 1
grass  = how far reclamation has gone, 0 to 1
```

Everything on screen, both sides, must be computable from these and the clock. If a beat needs something that is not in the state, add it to the state or cut the beat.

### 3. Choose the dial
One state variable becomes the viewer's. It should be the quantity the turn is about (the brief's last section). Give it two to four readouts that the world measures as the dial moves, and decide what a tapped drop will report. Read [references/your-turn.md](references/your-turn.md).

### 4. Lay out the beats
Read [references/beats.md](references/beats.md) for the structure at one, two and four minutes. Then fill the table, one row per beat:

| Column | What goes in it |
|---|---|
| Time | start–end in seconds. Beats run 5–12 s. |
| In the world | what the land, water and camera do. One change. |
| Panel | which right-hand panel is up, and what it draws during this beat. |
| Line | at most about eight words. Must stand alone. |
| Smaller line | the number, the place, or the "which means". May be empty. |
| Say | the narration, at about 2.5 words a second. |

Write the words *with* the beats. Every line you cannot fit is a thing to cut from the story, not a reason to shrink the type.

### 5. Assign colours
Take the meanings from `work/look.yml`: their names, what each means, and which one is the turn. Write them as "salt = the turn" style pairs. If the story needs a meaning the look file lacks, add it there first and re-run `check_look.py`. Check that the same colour means the same thing in the world and in every panel.

### 6. Pick the panels
One at a time on the right. For each, say what it is computed from: the world's own arrays, or real records, or figures from the ledger. Read [references/panels.md](references/panels.md).

### 7. Walk it through, three times
- **Sound off, as a newcomer.** Read only the Line column top to bottom. Is it a story? Could you say after each row what just changed?
- **As the fussiest expert.** Read every number against the ledger. Is each one true *as worded*, with its period and unit? Is anything said about the invented world that is only true of the real one, or the other way round?
- **As the maker.** Is there a moment with nothing to look at? A beat with two new things? A panel that appears before the world has shown what it measures?

## Hard rules

- **One new thing per beat.** If two things appear together the viewer sees neither.
- **The picture leads, the panel confirms.** Rain falls, *then* the hydrograph draws.
- **Every number in a Line or Smaller line is in the ledger**, or is measured by the world and worded as belonging to "this valley".
- **No beat shorter than four seconds** with words in it. People read slower than you think.
- **The last line is the turn**, and it holds for ten seconds or more.
- **The story must be skippable.** Any touch goes to explore mode, so no fact may exist only in a moment the viewer could skip past without the notes also carrying it.
- **Words that describe the invented world say so**: "this valley", "here". Words about the real world name the place or the study.

## Gate

Before Step 4: the state is a named list; every beat changes one thing; the dial is a state variable; a reader of the Line column alone gets the story. If the story is over two minutes, or is about the person's own research, show them the storyboard now and wait for their read.

## Resources

- `references/beats.md` — beat structures for 1, 2 and 4 minutes; chapters; pacing
- `references/panels.md` — the right-hand panels, what each is for, and what each must be computed from
- `references/your-turn.md` — designing the dial, the readouts, the tapped drop and the layer toggles
- `references/example-storyboard.md` — a finished 4-minute storyboard, with comments on why it is built that way
