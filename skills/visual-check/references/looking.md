
# How to look at a frame

Code review will not find a dull frame, a subject hidden under the words, or a half-finished state that makes a false claim. Looking does. This file is a way to look on purpose.

## Contents
- Three passes
- The wince test
- The squint, the grey and the neighbour
- What past sheets turned up
- When you cannot see images

## Three passes

One question per pass. Mixing them is how things get missed.

**Clear.**
- Cover the right-hand side. What is the picture about? Does it match the line?
- Is there exactly one new thing since the previous frame?
- Where does the eye land first? Is that the subject?
- Is the subject inside the left 60% of the frame, clear of the words and the small print?
- Is the panel readable in three seconds: what is plotted, which way is more, what each colour is?

**True.**
- Could the world be in this state? A mine half spread, a river half drawn, a slider halfway: each is a claim.
- Does every number on screen match the ledger, with its unit and its "about"?
- Does the picture exaggerate? If heights are doubled or ditches drawn large, does the small print say so?
- If real records are shown, are the place, the dates and the source on screen?
- Is the line something the source would sign? Check the hedges survived.

**Good to look at, and in its look.**
- Is the loudest colour the turn, and only the turn?
- Is the land quieter than the lines on it?
- Is there empty ground around the world and the words?
- Does the type hold: no widows, no line broken after one word, numbers aligned?
- Does the frame match `work/look.yml`: the ground, the finish, the line mode, the diagram idiom, the voice of the line?

## The wince test

Imagine the frame projected behind the maker while a room of their colleagues looks at it. Go through the frame element by element and ask what the most sceptical person in the room would say.

- "That is not what that looks like." A valley fill that rises above the ridge. A river flowing uphill at the edge of the grid.
- "Where is that number from?" Anything not in the ledger.
- "You are implying something we did not show." A line that upgrades "is associated with" to "causes".
- "That is not our stream." Real records under an invented world with no label.
- "Why is it that colour?" A meaning colour used for decoration.

Every wince is fixed on the page or written into the notes under "What to be careful about". There is no third place for it.

## The squint, the grey and the neighbour

- **Squint** until the words blur. What is left should be the subject and the turn colour.
- **Grey.** Remove colour. The meanings must still differ by shape, position or motion.
- **The neighbour.** Put the frame beside the source figure or the designer's reference. If the look's authority is `source`, a reader of the paper should recognise it.

## What past sheets turned up

| Seen on a sheet | Cause | Fix |
|---|---|---|
| The mine half covered by the headline at the end of a camera move | only the start of the move had been checked | sample the middle and end of every move |
| Mined land the brightest thing on screen | albedo too light | darken the material; the story colour must win |
| Two orange things that meant different things | a decorative use of the turn colour | one of them changed to a text colour |
| A chart nobody could read in three seconds | log axis to 10⁻⁵, a legend box, gridlines | floor the axis, label lines directly, shade the season the words mention |
| A world still building under the first line | story clock started before the land was ready | hold the clock until `ready` |
| Panels faint in every screenshot | CSS fades caught mid-way in frozen mode | no transitions in frozen mode |
| A pale relief that looked dirty beside the paper's figure | shading floor too low | lift it; let only cast shadows go dark |
| A drop sentence that claimed more than the model computes | words written before the code | rewrite the sentence from what `tell()` can know |

## When you cannot see images

Say so, at once and in the final message. Then do what can be done blind:

- run the three check scripts;
- evaluate `story(t)` at each beat and print the state, the line and the active panel as a table;
- ask the person to open the sheet and answer the three passes for you, frame by frame.

Do not describe a frame you have not seen.
