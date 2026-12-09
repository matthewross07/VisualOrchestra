
# What is fixed, and what is free

Quality and sameness are different things. The pages in this pack are good because of a short list of habits that have nothing to do with their colours, and because every one was looked at frame by frame. Hold on to the list and to the looking, and the rest can vary a great deal.

## Contents
- Fixed: what holds in every look
- Free: what a look may choose
- Five ways a varied look goes bad
- A test for a new look

## Fixed: what holds in every look

| Rule | Why | How it is checked |
|---|---|---|
| **One colour, one meaning**, in the world and in the diagram, for the whole page | The viewer learns the key once, in the first seconds, and never looks at a legend | Storyboard names each meaning; you look for strays in the frames |
| **The loudest colour is the turn**, and nothing else may wear it | The eye goes to the loudest thing. It should find the point of the page there | `check_look.py` needs exactly one `turn: true` and warns if another meaning is much louder |
| **At most four meanings** | A fifth is a second page | `check_look.py` |
| **Colour is never the only difference** | About one man in twelve, and far fewer women, does not see red and green apart | every meaning has a `backup`; `check_look.py` simulates three kinds of colour blindness |
| **Text can be read**: main text at contrast 7 or more on its ground, small print at 4.5 | Small print carries the honesty of the page | `check_look.py` |
| **The land is quieter than what happens on it** | Bright land competes with the lines and drops that carry the story | you, looking at a frame: squint, and the story colour should be what is left |
| **Few words**: one line and one smaller line at a time | The picture is the explanation | Storyboard |
| **What is invented and what is real is on screen the whole time**, small | Viewers screenshot the middle of things | `check_page.py` looks for the small print |
| **System fonts, no downloads** | One file, no network, still opens in ten years | `check_page.py`, `check_look.py` |
| **Motion eases, and can be turned off** | A pop reads as an error; some viewers cannot watch motion | `check_page.py` looks for `prefers-reduced-motion` |
| **Every frame can be frozen** with `?t=` | You cannot fix a frame you cannot see | `check_page.py`, `shots.py` |

None of these says dark, blue, glowing, sans serif or slow.

## Free: what a look may choose

| Choice | Range seen or sensible | Decide from |
|---|---|---|
| **Ground** | near-black, white, cream, a deep field colour, blueprint blue | where it will be shown (a projector in a lit room wants a light ground), and the source |
| **Ink** | cool white, pure black, sepia, a dark tint of the ground's hue | the ground, then contrast |
| **Meaning colours** | any hues that pass the checks | the source's argument colour first; the field's conventions second |
| **How land is drawn** | full colour under low sun (`dusk`); a pale shaded-relief model (`relief`); to be written: contours, a woodcut, a satellite false colour, a blueprint | how the source or the maker draws land |
| **How lines are drawn** | added light with a halo (`glow`); drawn on with a pale casing (`ink`) | follows the ground: glow needs dark, ink needs light |
| **The object** | floating in the dark; sitting on the page with a shadow; filling the frame edge to edge | the source's figures |
| **Type** | one sans; a serif body under sans labels; a serif throughout; a monospace for numbers | the source, the brand, the field |
| **Corners and weights** | pills, small radii, square; hairlines to heavy rules | the diagram idiom |
| **Diagram idiom** | thin bars and direct labels; framed panels with letters; a loop; a ruled table; a hand-drawn sketch | the source's own diagrams |
| **Camera** | always drifting; long holds with slow turns; a few fixed views | the subject's scale, the voice's energy |
| **Pace** | 8 to 14 seconds for a big change is the tested range; a quick look can halve it | the audience and how long they will give it |
| **Voice** | a calm narrator; the authors' "we"; a field notebook; a question-and-answer | the source's prose, the designer's audience |
| **Layout** | world left and words right is the tested default; words below on a phone | change it only with a reason, and check it at 375 px wide |

## Five ways a varied look goes bad

1. **Decoration that means nothing.** A paper texture, a grid, a vignette. If it is on screen it should be the ground, the subject or a meaning.
2. **A light ground with glowing lines.** Added light disappears on white. Light grounds need ink.
3. **A source palette taken whole.** Six brand colours become six meanings. Take the ground, the ink and two or three; leave the rest.
4. **The voice forgotten.** The page looks like the paper and talks like an advertisement.
5. **A look nobody looked at.** Tokens pass the checker and the frame is still dull, or the land is louder than the story. The checker measures; it cannot see.

## A test for a new look

Make frames at three times with `shots.py` and ask, in this order:

1. With your eyes half closed, what is the brightest or most saturated thing? Is it the turn?
2. In grey (`convert -colorspace Gray`, or your image viewer), can you still tell the meanings apart?
3. Can you read the small print without leaning in?
4. Put a frame beside the source figure, or the designer's reference. Same hand?
5. Would the maker put this on a slide in their own talk without changing it?

If the fourth answer is no, the look file is wrong. If the first is no, the land is too loud. Fix those before anything else.
