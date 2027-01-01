---
type: handover
project: world-geology
status: used
created: 2026-12-20
---

**Goal:** S5c2 chat 2 of 6: build the mountains and gorge on height map **v4 rev 2**, along the lines Rick accepted.

**Known:** chat 1 is done: tests frozen, lines accepted ([[world-geology-D033-s5c2-lines-and-frozen-tests]]). No height map has changed since S5c.

**Files:** [[world-geology-s5c2-work-order.spec]] as saved now: read **Common rules, Tracker, the "Chat 1 done" note and Chat 2 only** · `Mapping/drafts/v4r2/scripts/s5d/lines_s5c2.json` and the tests beside it · sheets `Mapping/drafts/v4r2/work/vale13_v4r2_s5c2_lines_1` to `_3`.

**First action:** stage `vale13_range_heightmap_v4r2_s5c_metres.tif`, check its decoded hash (`8e76c376f96c2efe7b3c1bd78198bea2c46686875c6424c855ef04769b2dac47`), run `prep.py` in a fresh folder, then move the ground to the divide, foot and valley lines before any erosion.

**Done when:** every chat 2 test passes, the held facts are within the build margins, and the patch is rebuilt on the Mac as `..._s5c2_stage2_*` with its hash checked.

## Detail
- Check section A first at the SE edge, (239, 179), and section D at the NW foot: least room there.
- Move ground with a smooth warp, so slopes and side streams travel with the line; don't cut new walls.
- Run the valley test with `--from-km 14`; the fans and plain below wait for chat 4.
- `ln1.py` and `lines_s5c2.py` hold helpers (trace up or down a river, straight-run test). To re-run the lines: `geo.py` first, in a folder with `ln/`.
- A blind-check window on the SE front looked faceted at 45° in chat 1; look at that texture when re-eroding.
- Staging the TIFF may time out once; call it again. Routing takes 4.5 GB.
- Ask Rick one thing at a time, in chat. End: tracker, short handover, log, state.
