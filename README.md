# Cat Crime Scene: Wordless Comedy

[![make.fun bounty](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/dankurniaone/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/dankurniaone/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

Bounty: https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae

One picture, no words. A grey tabby sits up straight next to a flowerpot
that is very much on its side. The plant has flopped out, soil is spread
across the floor, and a trail of big muddy paw prints marches out of the
spill, across the foreground, and stops at the cat's feet. One paw is
still raised. There is a leaf on its head. The cat is looking at the
ceiling.

The scene is staged tight on purpose: the cat fills most of the frame
height and the pot is cropped in close beside it, so the joke still
reads when the picture is shrunk to a thumbnail. Big cat, big pot, dark
soil and paw prints on a pale floor, nothing else competing for
attention.

## How the image was made

This is a photo collage assembled locally with Pillow. It is not an
AI-generated image. The cat and the plant leaves are real photographs
from Wikimedia Commons, cut out and composited onto a painted room. The
overturned pot, soil spill, and paw-print trail were drawn and textured
in Pillow, using colour sampled from the plant photo.

Photo credits:

- Cat: "EUR cat transparent.png" by Heikki Siltala (catza.net), via
  Wikimedia Commons, CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:EUR_cat_transparent.png
- Plant leaves and terracotta colour: "Epipremnum aureum (Marble Queen)
  houseplant (cropped).png" by Spnq, via Wikimedia Commons, CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:Epipremnum_aureum_(Marble_Queen)_houseplant_(cropped).png

Both photos are used under CC BY-SA 4.0
(https://creativecommons.org/licenses/by-sa/4.0), and the collage that
contains them is shared under the same terms for those parts. The code
in this repo is MIT, see LICENSE.

## Running it

`main.py` uses only the Python standard library. It copies the committed
`entry.png` (1024 by 1024) to `entry.png` inside `MAKEFUN_OUTPUT_DIR`
when that variable is set, and also tries `/output` and `./output`.

```
python3 main.py
```
