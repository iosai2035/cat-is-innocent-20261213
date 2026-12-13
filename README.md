# One Image: The Cat Is Innocent

[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/iosai2035/cat-is-innocent-20261213/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/iosai2035/cat-is-innocent-20261213/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

A prim orange tabby sits upright with its eyes serenely closed, chin
held high, paws folded neatly — the picture of innocence. Beside it,
an overturned bag of flour spills across the floor, and a trail of
white pawprints leads straight from the spill to the cat, whose cheek
and chest are dusted white. One clue carries the whole joke, and it
reads at thumbnail size with no caption.

## Run

```sh
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
```

`main.py` validates the shipped image before copying it — PNG magic
bytes, the IHDR dimensions, and the 1 MiB size gate — then verifies
the written file is byte-identical to the shipped one and prints its
dimensions, size, and SHA-256.

## Output

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`):
a whole PNG, at most 1024x1024 and at most 1 MiB. Standard library
only, no network access.

## License

MIT — see `LICENSE`.
