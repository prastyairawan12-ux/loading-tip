# loading-tip

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/prastyairawan12-ux/loading-tip/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/prastyairawan12-ux/loading-tip/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

> Tip: your inbox refills overnight, so answer the oldest email first and let the new ones learn patience.

## Run it

```bash
python3 main.py
```

This writes the entry line to `/output/entry.txt`.

## About this entry

A loading-screen tip for real life, written in the voice of a game that
knows exactly how your morning goes. The inbox is the one progress bar
that refills while you sleep, so the tip treats it like a queue in a
game: clear the oldest quest first, and let the fresh arrivals wait
their turn instead of jumping the line. It is practical advice wearing
a loading-screen costume — oldest first is genuinely the fastest way to
stop an inbox from feeling infinite.

## Output details

- `main.py` uses only the Python standard library.
- It creates `/output` if needed and writes the entry line plus a single
  trailing newline to `/output/entry.txt` as UTF-8 (105 bytes total).
- The file is chmodded to `0644`, then read back and verified byte for
  byte; the program fails loudly if the content or mode does not match.
- The entry line is 104 characters, inside the 1-160 character gate.

Bounty: https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb
