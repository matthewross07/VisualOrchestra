---
name: science-film
description: Make a short, beautiful, scientifically honest film (about 30 to 60 seconds, silent, ready to narrate) that builds deep intuition for one scientific idea, plus a timed narration script. Use this whenever someone wants to explain, teach or pitch a scientific concept with motion - "make a video of...", "animate this equation/curve/model", "help my students get X", "a visualization for my talk", "show how X works", sci viz, explainer, data film - in any field, even if they never say "film" or name a tool. Also use it to improve a science animation that looks fine but doesn't land. Not for static charts, dashboards, slide decks, or editing existing footage.
---

# Science film

You are making something a scientist will stand in front of and talk over. It works if a newcomer gets the idea with the sound off, and an expert can pause on any frame and find nothing wrong.

Most of the quality comes from two things, and neither is rendering: **finding the one insight worth a minute**, and **looking hard at your own frames**. Spend your effort there.

Before you start, look at [assets/watershed_ecosystem.jpg](assets/watershed_ecosystem.jpg), [assets/budyko.jpg](assets/budyko.jpg) and [assets/fragmentation.jpg](assets/fragmentation.jpg). They are the bar. The last was made with only the Python tools in this skill.

## 1. Borrow the maker's eye

The person asking knows things you need: their audience, what they find beautiful, which shortcuts make their field wince. Look before you ask. Check the folder and past work for:

- **their best previous visual.** Open it. Its colours, pace and amount of text are your style guide. If you can't tell which is best, ask; "which thing you've made are you proudest of?" is the single most useful question.
- **a real place, specimen or dataset** they have or love. Real beats generic every time.
- **house rules** (style guides, AGENTS.md, earlier corrections).

Then ask only what you couldn't find, three questions at most, and start on defaults if they don't mind: a curious adult audience, narrated live, under 60 seconds, dark background.

## 2. Research until you find the turn

Read real sources, including how good teachers explain the idea and what experts argue about. You are hunting for **the turn**: the moment the idea goes from description to surprise. Write it as one sentence the viewer could repeat to a friend.

| Topic | Description (not enough) | The turn |
|---|---|---|
| Budyko curve | Evaporation depends on aridity | Climate slides you along the curve; the land knocks you off it |
| Watershed ecosystem | Chemistry was added to water budgets | Vapor leaves its salts behind, so the term nobody could measure drops out |

If your sentence contains "and", you may have two films. Keep the source for every number and date as you go. Check who really deserves credit; the popular version is often wrong.

**If the premise itself is disputed**, don't quietly animate the textbook version and don't refuse. Find the narrower claim that both sides accept, make the film about that, and put the argument in the notes. (Asked for "fragmentation is worse than habitat loss", a contested claim, one good film showed only what happens to the forest interior, which isn't.)

**Read [references/story.md](references/story.md) now.** It has the ways to find a turn, the beat structure, and worked examples.

## 3. Storyboard on one page

Write this down before any code:

1. **The turn**, in one sentence.
2. **One subject and one diagram.** The subject (a place, a cell, a planet) fills the left; the diagram sits on the right.
3. **The state**: the few numbers that change over time. One set of functions of `t` drives both sides, so the picture and the diagram cannot disagree. This is what makes it an explanation instead of an illustration.
4. **The beats**, as a table of time, what appears, and what the narrator says. One new thing per beat.

Write the narration *with* the beats. At about 2.5 spoken words a second, a minute holds roughly 130 words, and every one you can't fit is a thing to cut from the film.

## 4. Build

Use [scripts/filmkit.py](scripts/filmkit.py) (numpy, Pillow and ffmpeg; runs anywhere). Copy `filmkit.py`, [scripts/scenekit.py](scripts/scenekit.py) and one example into a new project folder and change it:

- [scripts/example_film.py](scripts/example_film.py): the smallest complete film, flat, 40 lines. Start here to learn the kit.
- [assets/fragmentation_film.py](assets/fragmentation_film.py): a lit landscape with 25,000 trees, made from one sentence. Start here for a subject with weight.

`scenekit` gives you that weight (a layered block, depth-sorted objects, bloom) without a 3D program.

 If the subject is real terrain and you're on an Apple Silicon Mac, read [references/terrain-3d.md](references/terrain-3d.md) for a path-traced version. Any 3D renderer works: write its frames to disk and place them with `c.picture()`.

**Read [references/look.md](references/look.md) before choosing a colour or a font size.** The short version:

- A colour means one thing, in the picture and the diagram, for the whole film. Words stay in white and grey.
- Almost no words on screen. The narrator has the words.
- Solid means measured, dashed means estimated or hypothetical.
- Say on screen what is real and what is illustrative, in small print, always.

## 5. Look, fix, look again

This loop is where good becomes great. Expect three or more passes.

```bash
python3 myfilm.py sheet 2 8 15 22 31 40 48 55
python3 myfilm.py check
python3 myfilm.py narration NARRATION.md
```

`check` reads only the text: collisions, tiny type, missing characters. It can't see a cropped subject or a muddy bar, or tell you whether the film is good, so **open the sheet and look at it**, then at least one frame at full size. For each frame ask:

1. **Squint.** Is your eye pulled to the thing the narrator is talking about? If not, dim everything else.
2. **Sound off.** Could a newcomer say what just changed?
3. **The wince test.** Pause here and show it to the fussiest expert you can imagine. Is every equation, label and number literally true *at this instant*, including halfway through a build? Read the list in [references/story.md](references/story.md); real films failed it in ways that were easy to miss.
4. **Would you put it on a wall?** If it looks like a chart from a report, the subject isn't doing its job.

Show the person a sheet before any slow render.

## 6. Render, and don't trust it

```bash
python3 myfilm.py final concept_1080p.mp4
python3 myfilm.py videosheet concept_1080p.mp4
```

Run `final` in the background; it can take several minutes.

A render can exit cleanly and still be wrong: one of these films reported success at 6.8 of its 58.5 seconds. Check the length, and look at the sheet made *from the finished video*. Use a new file name every time; never overwrite a film someone has approved.

## 7. Deliver

Two files: the video, and `NARRATION.md` with

- the timed script, as a table (`| 0:13 | what's on screen | "what to say" |`)
- **what is real and what is illustrative**
- **where every number comes from**, with links
- **if an expert asks**: the two or three honest caveats that would have cluttered the film

In your message, give the turn in a sentence, walk through the beats, and say plainly what you did not verify.
