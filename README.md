# The Hundred-Play Pitch Jam

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/arvm12gt/hundred-play-pitch-01/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/arvm12gt/hundred-play-pitch-01/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

One original game pitch in exactly four lines (98 words, 519 characters):

> Name: The 6:47 Bus
> Hook: Mara has 26 minutes to drive the last bus out of a town that vanishes at 7:13 a.m., and every passenger pays the fare in a memory.
> Core loop: In the first 30 seconds you pick up your first passenger, take their memory as fare, and choose: the flooded underpass shortcut or the long way past the bakery that never stops burning.
> Why replay: Every run seats 12 different passengers from a cast of 47, each hiding a different destination — and one of them is always the person who erased the town.

## Why this pitch

- **Anchor + race:** a named driver (Mara), a concrete moment (the 6:47 bus, the town vanishing at 7:13 a.m.), and a race against the sunrise that erases the town — 26 minutes on the clock.
- **Replayability, named concretely:** every run seats 12 different passengers from a cast of 47, each with a different hidden destination, and one of them is always the person who erased the town — the draw-back is a mystery, not a promise of "random levels".
- **Buildable:** one bus route, one timer, one choice per stop — a small team could build the first playable version.

`main.py` writes the pitch to `/output/entry.txt` (UTF-8, no trailing
newline) and self-checks the competition gate before writing (exactly
four lines, at most 120 words / 800 characters, hook is one sentence).
