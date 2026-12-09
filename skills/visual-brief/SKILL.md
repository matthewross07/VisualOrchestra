---
name: visual-brief
description: Step 1 of the visual-orchestra pipeline. Read the sources, find the turn - the one sentence a science visual will serve - and build a ledger with an opened source for every number that may appear on screen. Use when starting any explainer from a paper, dataset or topic, or when asked what the one idea of a piece of research is.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# Brief (Step 1)

Most of the quality of a microworld is decided here, before any code. You are looking for one sentence, and making sure it is true.

## Your task

Write two files:

- `work/brief.md`: the turn, the audience, the chain, what is real and what will be invented, what is disputed, what you could not find.
- `work/ledger.md`: one row per number or claim that may reach the screen, each with a source you opened.

Formats are in `../visual-orchestra/references/io-contract.md`.

## How to do it

### 1. Borrow the maker's eye

The person asking knows things you need: their audience, what they find beautiful, which shortcuts make their field wince. Look before you ask. In their folder and past work, find:

- **Their best earlier visual.** Open it. Its colours, pace and amount of text are your style guide.
- **A real place, record or specimen** they have or love. Real data beats generic every time, and a year of daily measurements fits in a kilobyte or two.
- **House rules**: style guides, agent instruction files, earlier corrections.

Then ask only what you could not find, three questions at most. "Which thing you've made are you proudest of?" is the most useful one.

### 2. Read the real sources

Read the papers, not the summaries of them. If your host runs sub-agents, split the reading:

- one for the primary papers (methods, tables, the exact wording of each result);
- one for how it was covered and taught (press, explainers, the person's own talks) and what experts argue about;
- one to pull any real records (a data repository, a supplement, a public app).

Give each a narrow question and ask for numbers **with the sentence they came from**. Read [references/sources.md](references/sources.md) for what to trust, what to do when a page is blocked, and how to get data out of an app.

### 3. Find the turn

The turn is the moment the idea goes from description to surprise. Try each of the questions in [references/finding-the-turn.md](references/finding-the-turn.md) on your topic; usually one clicks. Write the turn as one sentence. Say it out loud. If it has "and" in it, you may have two pages.

For a story longer than two minutes, also write **the chain**: three to five links, each one raising the question the next answers. The chain is what stops a long story from becoming a list.

### 4. Build the ledger

Every number you might show gets a row, with the source and where in it. Mark **Opened? yes** only for numbers you read in the source itself during this work. Then go through it once more as a sceptic:

- Does the press release agree with the paper? (One widely quoted figure for mining was a press-office number, later corrected, and never in the paper.)
- Is the period right? ("Since 1976" and "1985–2015" gave totals a factor of two apart.)
- Is the unit a person would understand, and is the comparison fair?
- Do the abstract and the body agree? If they differ, use neither on screen.

Keep rejected numbers in the ledger, marked **no**, with the reason.

### 5. Decide what is real and what is invented

By default the world is invented and the numbers are real. Write down, now, what the small print on the page will say. If real records will be packed in, name the sites and dates.

## Hard rules

- **One turn.** Not a list of findings.
- **No number without an opened source.** If you cannot open it, it does not go on screen. Say so in "Could not find".
- **Do not fill gaps from memory.** A blocked page is reported, not reconstructed.
- **If the premise is disputed**, do not quietly animate one side and do not refuse. Find the narrower claim both sides accept, make the page about that, and put the argument in the brief for the notes.
- **Credit carefully.** Check who did the work; the popular version is often wrong. Use the paper's author list, in order.
- **Do not work around a wall.** If a site asks for a login or a CAPTCHA, stop and report it.

## Gate

Before Step 2 (Style): the turn is one sentence; every number you intend to use is in the ledger with **Opened? yes**; "Could not find" is filled in honestly.

## Resources

- `references/finding-the-turn.md` — seven questions that find a turn, and worked examples
- `references/sources.md` — what to trust, blocked pages, getting records out of apps and supplements
- `../visual-orchestra/references/io-contract.md` — the format of `brief.md` and `ledger.md`
