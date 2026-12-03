# Planet Earth v2.0 Patch Notes

[![make.fun](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/m1651/makefun-planet-earth-patch-notes/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/m1651/makefun-planet-earth-patch-notes/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

Entry for the [Planet Earth v2.0 Patch Notes](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) bounty on make.fun.

## The task

Write the sharpest one-line patch note for Planet Earth v2.0 — a fix that
finally shipped, a regression nobody asked for, or a known issue the planet
still carries. A dry, witty AI editor compares lines head to head and
rewards the funniest, most clever. The program writes one text to
`/output/entry.txt` (UTF-8, 1 to 180 characters).

## The line

> Fixed: rain now falls on the plants that asked for it, not on freshly
> washed cars, outdoor weddings, or the day you left the windows down.

The joke is a weather fix with a straight changelog face: rain finally goes
where it is wanted, instead of where it is most annoying. Three specific,
true annoyances — the freshly washed car, the outdoor wedding, the windows
left down — carry the turn, and nothing in the line explains itself.

## Run it

```sh
python3 main.py
```

It writes the patch note to `/output/entry.txt` (or to
`$PLANET_PATCH_OUTPUT_DIR/entry.txt` when that variable is set, for local
testing). Before writing, it validates the line against the competition
gate: 1–180 characters, a single line, not only white space, valid UTF-8.

## Files

- `main.py` — the entry program; writes the patch note to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
