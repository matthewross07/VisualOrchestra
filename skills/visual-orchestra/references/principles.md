# Why microworlds work

These are the ideas behind the rules in `SKILL.md`. Each one was learned by making something that did not work first. When a rule seems to get in the way, read its reason here before bending it.

## Contents
- What a microworld is
- One turn
- One state drives the picture and the diagram
- Invented land, real numbers
- The physics is the explanation
- A story, then a dial
- Small enough to last
- Freezable, so you can look
- Honesty is part of the design
- Cheap enough to give away

## What a microworld is

The word is Seymour Papert's. In *Mindstorms* (1980) a microworld is a small computational place, simple enough to understand completely, where the thing you want to learn is the way the place works. You do not get told the rule. You live somewhere the rule is true.

Ours are smaller than Papert's and come with a guide. A microworld here is one HTML file that grows a world from a seed (a valley eroded by rain, say), tells a short silent story in it, and then hands the viewer the one control the story was about. The mountaintop-mining world lets you mine anywhere from none to all of an invented Appalachian valley and watch the ridges come down, the hollows fill, and the stream turn salty. Nobody has to believe the narrator. They can turn it up and see.

## One turn

A topic is not an idea. "Mountaintop mining harms streams" is a topic. "The mine doesn't just remove a mountain, it builds a sponge of broken rock that never stops leaking salt" is a turn: the moment the subject goes from description to surprise.

Find it before anything else, write it as one sentence, and cut what does not serve it. If the sentence needs "and", there may be two pages. A long story (four minutes, several papers) still has one turn; it is told as a chain where each chapter raises the question the next one answers. The mining story runs shape → water → salt → time: the new shape holds water, held water dissolves rock, dissolved rock takes decades to run out.

## One state drives the picture and the diagram

Write down the handful of numbers that change: share mined, where a river begins, how dry the climate is. Everything the viewer sees is computed from those numbers, on both sides of the screen. The land on the left and the diagram on the right are two views of one state.

This is what separates an explanation from an illustration. When the dial reads 45% mined, 45% of the cells really are mined, the slope histogram is measured from those cells, and the volume of fill is counted from the heights. Nothing is keyframed to look right. A diagram that is drawn by hand next to a simulation will drift from it, and an expert will see where.

It also means the story and the play are the same machine. The story is a function that sets the state from the clock; the dial sets the same state from a hand.

## Invented land, real numbers

Grow the world. Take the numbers from the literature. Say which is which.

An invented valley is better than a real one for explaining a mechanism:

- It is a few dozen kilobytes of rules instead of megabytes of elevation data.
- It has no licence, no coordinate system and no blank edges.
- It claims nothing about a real place. You can mine it, burn it or drown it without saying that Laurel Branch did that.
- "New valley" makes another one, which shows the result is not a lucky seed.

But an invented world must be honest about its size. Measure it and print the comparison in the notes: the invented mine's deepest fill is 57 m where real ones reach about 200. When the invented world is milder or wilder than reality, say so.

Real evidence then enters two ways. Figures from papers go in the words, each traced to a source. And real records can be packed into the page (a year of daily streamflow from two streams is 1.5 KB) and drawn as they are, in a diagram that says where they were measured.

A line of small print stays on screen the whole time: *An invented valley, made by math in your browser. The stream records and the numbers in the text are real.*

## The physics is the explanation

Make the world compute the thing you are explaining, at whatever fidelity fits in a page.

- Drops move cell to cell down the steepest path because drainage was actually routed.
- Channels start where enough land drains to a spot, so moving that threshold really does grow or shrink the river network.
- Rock dug from the ridges is counted and put in the hollows, swollen by a quarter because broken rock takes more room.

Then the surprising part of the story happens on its own, and the viewer can poke it. When you need something the model does not compute (underground water creeping through a valley fill), draw it plainly as a picture and say so in the notes.

The test: could the viewer learn something true by playing that you did not script? In the river world, a viewer who taps a hillside finds that their drop runs a kilometre or more before the map calls it a river.

## A story, then a dial

A bare simulation asks too much of a newcomer: they do not know what to look for. A film asks too little: they cannot test it. So do both, in that order.

**The story** is one to five minutes, silent, with one line and one smaller line on screen at a time. It moves the dial for the viewer and shows them what to watch.

**Then "Your turn."** The same dial is theirs. Dragging the land, the dial, or tapping anywhere leaves the story at once; nothing is locked. Tap the land and a drop of water runs from that spot, and one sentence says what happened to it: *Your drop sinks into 31 m of broken rock. It will seep out at the toe of the fill, slowly, and salty.* A personal drop is worth more than a paragraph.

Play works best when the viewer has a guess to check. End the story on a line that invites one, and give the dial readouts that answer it. For anything longer and more game-like, let people predict before each reveal, keep every step at their pace, and end on questions that are still open.

## Small enough to last

One file. No libraries, no fonts, no images, no requests. It opens by double-click from a laptop with no internet, can be emailed, and will still run when today's frameworks are gone.

The constraint also helps the work. With no engine to lean on, the whole world has to be a page of code you understand, which is the same property that makes it a good explanation.

## Freezable, so you can look

Because the story is a function of time and randomness is seeded, `?t=134` can rebuild second 134 exactly. That one feature is what makes quality possible: you can screenshot a dozen moments, lay them side by side, and look at what you made. Most of the difference between a good microworld and a great one is in that loop, not in the code.

Look for three things in every frame. Does the eye go where the words point? Could a newcomer say what just changed? Would the fussiest expert you can imagine find a claim that is not literally true at this instant?

## Honesty is part of the design

The people who use these are scientists standing in front of other scientists. One wrong number costs them more than the page is worth.

- Every figure on screen has a row in a ledger with a source someone opened. Press releases get checked against the paper; they are often wrong, and corrected later.
- If the premise is disputed, tell the narrower story both sides accept and put the dispute in the notes.
- Solid means measured, dashed or outlined means estimated or "before".
- The notes say what is real, what is invented, what is in between, what was left out and why, what could not be found, and what was not checked.

## Cheap enough to give away

The first microworld took about half an hour and a few dollars of model time, and changing a word in it takes seconds. A path-traced film of the same story needs nineteen minutes of rendering every time the camera moves.

That is the reason for this skill. When a clear, honest, beautiful explanation costs a few dollars and an afternoon, it stops being something only a well-funded lab with a media office can have. A graduate student can make one for their thesis chapter. A watershed group can make one for a public meeting. The work that is left is the part that was always the real work: knowing the science well enough to find the turn, and caring enough to check the frames.
