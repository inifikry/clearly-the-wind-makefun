[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/inifikry/clearly-the-wind-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/inifikry/clearly-the-wind-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

# It Was Clearly the Wind

A program that draws one square picture (1024x1024 PNG) of a house cat
sitting calmly beside a knocked-over coffee mug, looking completely
innocent.

An orange tabby sits bolt upright on a kitchen table, front paws neatly
together, huge wide eyes glancing pointedly away from the evidence, a
slightly tilted halo floating over its head. Beside it lies a toppled
red mug, coffee spilled in a glossy puddle, steam still rising. A trail
of coffee paw-prints leads from the spill straight to the cat, and there
is a coffee smudge on one paw. The cat has no comment.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (1024x1024, well under 1 MiB). The scene is
drawn entirely with Pillow primitives at 3x supersampling and downscaled
with Lanczos filtering, so every run produces the identical file.
