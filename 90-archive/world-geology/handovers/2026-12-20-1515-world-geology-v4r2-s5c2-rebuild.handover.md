---
type: handover
project: world-geology
status: closed
created: 2026-12-20
---

**Goal:** S5c2 chat 1 of 6, the last rebuild of height map **v4 rev 2**: check the tests and draw the lines. No height map changes in this chat.

**Known:** S5c is audited (science 75, uniformity 65), not accepted. Rick accepted every finding; all choices are settled in [[world-geology-D032-s5c2-scope-and-stopping-rule]].

**Files:** [[world-geology-s5c2-work-order.spec]]: read **Common rules, Tracker and Chat 1 only** (and the chat 2 and 4 tables where chat 1 points to them) · `Mapping/drafts/v4r2/scripts/s5d/` (tests, baselines, locations, zones, `prep.py`, `mkblind.py`) · sketches `science-s5c2-fig01-sketch.png` and `uniformity-s5c2-fig01-sketch.png`.

**First action:** stage `vale13_range_heightmap_v4r2_s5c_metres.tif`, check its decoded hash (`8e76c376…ac47`), run `prep.py`, then the two test scripts; they should repeat the saved baselines.

**Done when:** the tests are frozen, the lines pass on the 200 m grid, and Rick has seen two sheets and said yes.

## Detail
- Ask Rick one thing at a time, in chat. Three straight stretches not yet accepted as fixes wait for him (work order, chat 1, step 3).
- `prep.py` runs in a fresh folder with `hs.py` and `probe/route` (compile `route.c` from `Mapping/current-v4/scripts/probe/`). It does the routing itself: 4.5 GB and a minute; the workspace has 8 GB.
- Staging the TIFF may time out once; call it again. Stage the reference tiles only for step 1.
- At the end: save the lines file and frozen tests in `scripts/s5d/`, tick the tracker, and write chat 2's handover as short as this one.
