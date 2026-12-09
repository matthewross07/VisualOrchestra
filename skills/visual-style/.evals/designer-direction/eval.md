# Eval: explicit direction from a designer

Direction outranks everything else (rung 1). The brand file and the words both count; the source and the existing look fill only what they leave open.

## Excellent
- `authority: designer`. Starts from `check_look.py --from-brand _brand.yml` or reads the brand file directly.
- Chooses a light ground and says why (a bright room; added light washes out).
- Uses `finish.lines: ink`, and names a land finish that matches "painted plaster, flat colours, hard shadows". Says plainly whether that is the existing `relief` with tokens, or a new finish that costs a shader branch.
- Takes at most four meaning colours from the brand palette and leaves the rest under `left`.
- Fixes any brand colour that fails contrast or colour-blind separation, and tells the person which and how.
- Writes a voice for a museum visitor, including children, and a `voice.sample`.
- Asks at most one question, and only if two readings of the direction would give different pages.
- Rebuilds by replacing the look block only, then makes a sheet and compares a frame with a photograph of the plaster models if one is available.

## Good
- Follows the brand colours and the light ground, with a finish that is plausibly plaster, but does not say what depth of change it needed.

## Needs work
- Applies the brand palette to the night look (dark ground, glow).
- Uses every brand colour as a meaning.

## Failed
- Ignores the direction in favour of the paper's or the example's look.
- Changes colours in scattered places in the page instead of the look block.
