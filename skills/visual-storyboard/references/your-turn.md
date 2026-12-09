# "Your turn"

The story ends by handing over. This part is what makes the page a microworld and not a video, so design it as carefully as the beats.

## Leaving the story

- Any touch on the world, the dial or a slider leaves the story at once. There is no "skip" button because nothing is locked.
- When the story ends by itself, the words change to **Your turn.** with one instruction: *Drag the dial. Tap the land.*
- **Play the story** brings it back from the start. **New valley** grows another world from a new seed, in either mode.
- The dial starts where the story left it, so the first thing a hand does is continue the story.

## The dial

- It is the quantity the turn is about. If the story mined 45% of the valley, the dial runs from none to all of it.
- The world follows with a short ease, not a jump, and never takes more than about a tenth of a second to start answering. If recomputing the world is slow, do it in slices across frames and show the old world until the new one is ready.
- Extremes must be safe and interesting. Zero should look like the opening. The maximum should be something the story did not show.
- Two to four readouts, measured from the world as it is now, each with a unit and a plain label (the values here are only an example):

  > **21.4** million m³ of rock moved into hollows · **9.8** of 31 km of stream buried · **57** m deepest fill · **705** µS/cm salt leaving the valley, if it mixed like the two real streams

- A readout may change colour when it crosses a real threshold from the ledger (salt turns orange above the 300 µS/cm benchmark). Say in the notes where the threshold is from.
- If a readout blends real numbers with the invented world, word it as a sketch on the page ("if it mixed like…") and explain it under "in between" in the notes.

## A drop of your own

Tapping the world releases one drop from that spot, and one sentence says what happened to it. This is the most-used feature and the cheapest to build, because the world already knows the answer.

| World | The sentence |
|---|---|
| River maps | *Your drop runs 1.3 km before you call it a river.* (changes as the dial moves) |
| Mine, on forest | *Your drop lands on forest. It runs 2.1 km to the outlet, most of it in a stream.* |
| Mine, on a fill | *Your drop sinks into 31 m of broken rock. It will seep out at the toe of the fill, slowly, and salty.* |
| Mine, on a cut | *Your drop lands where 44 m of ridge used to be. It soaks into the rubble and drains toward a valley fill.* |
| Landforms | *Your drop runs 180 m to reach a channel. Before people, from this same spot: 420 m.* |

Rules for the sentence: second person, one measured number, one consequence, computed from the same arrays as the picture. It updates if the dial changes the answer.

Mark the spot (a small ripple) and make the viewer's drop a little brighter than rain.

## Layers

In explore mode, offer the overlays the story used as small toggle buttons under the dial: what was removed and added, the buried streams, rain, the reclaimed surface. Three or four at most. They start in whatever state the story left them.

## Hands

- Drag to turn the world, pinch or scroll to zoom, with a little momentum on release. Clamp the elevation so the viewer cannot get under the ground.
- The dial answers to drag, tap, arrow keys and Page Up/Down, and reports itself to screen readers in words ("45 percent mined, about 705 microsiemens per centimetre at the outlet").
- Space bar pauses and plays.
- Under `prefers-reduced-motion`, skip the story and open straight into explore mode with the world built.

## What the play should teach

Before building, write down one thing a viewer could discover by playing that the story did not say. If you cannot, the dial is decoration.

- River maps: *there is no natural place to stop.* The network keeps growing smoothly as the threshold falls.
- Mine: *on mined land, no drop reaches a stream on the surface.* Every one sinks.

Put that discovery within reach (a readout that shows it, a toggle that reveals it), and do not announce it.
