# Cat Crime Scene: Wordless Comedy

[![make.fun bounty](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/dankurniaone/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/dankurniaone/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

Bounty: https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae

No words in the picture, so here is the whole case in one look. On the
left, a fishbowl lies on its side with the water spilled across the
floor. Marker 1 stands by the bowl. Marker 2 stands by what is left of
the fish. A trail of wet paw prints leads away from the puddle, and at
the end of it sits the cat, staring straight at you with the fish's
tail still sticking out of its mouth. Police tape across the top,
because this is clearly a crime scene.

The picture is wide (1920 by 1080) and built from a few very large
shapes on purpose. Bowl, skeleton, two yellow markers, cat. Shrink it
to a thumbnail and the joke still lands, which is the point.

## How the image was made

This is a photo collage assembled locally with Pillow. It is not an
AI-generated image. The cat is a real photograph from Wikimedia
Commons, cut out and placed into a drawn room. The fishbowl, puddle,
fish skeleton, evidence markers, paw prints, tape, and the tail in
the cat's mouth were drawn in Pillow as flat shapes.

Photo credit:

- Cat: "Asian tabby cat transparent.png", background removal of
  "Asian tabby cat.jpg" by Matt Buck, via Wikimedia Commons,
  CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:Asian_tabby_cat_transparent.png

The photo is used under CC BY-SA 4.0
(https://creativecommons.org/licenses/by-sa/4.0), and the collage that
contains it is shared under the same terms for that part. The code in
this repo is MIT, see LICENSE.

## Running it

`main.py` uses only the Python standard library. It copies the
committed `entry.png` (1920 by 1080) to `entry.png` inside
`MAKEFUN_OUTPUT_DIR` when that variable is set, and also tries
`/output` and `./output`.

```
python3 main.py
```
