---
type: handover
project: world-geology
status: used
created: 2026-12-20
---

**Paused 2026-12-20 23:00, half done:** read `Mapping/drafts/v4r2/scripts/s5c2_stage3/RESUME_S5C2_STAGE3.txt` first; it replaces the first action below.

**Goal:** S5c2 chat 3 of 6: plateau, savanna and grain on height map **v4 rev 2**.

**Known:** chat 2 is done. Mountains and gorge are built and pass; results in `dem/vale13_range_heightmap_v4r2_s5c2_stage2_README.txt`.

**Files:** [[world-geology-s5c2-work-order.spec]]: read **Common rules, Tracker, Chat 3 only** · `scripts/s5d/` (tests, `lines_s5c2.json`) · `scripts/s5c2_stage2/`, its README_BUILD first.

**First action:** stage `vale13_range_heightmap_v4r2_s5c2_stage2_metres.tif`, check its decoded hash (`2b80f04d59987c5abb7ec74b81dd2e179f73b9202b3e80550472e0e2f97066e8`), run `prep.py` in a fresh folder.

**Done when:** every chat 3 test and the trial blind check pass, the held facts are within the build margins, and the map is rebuilt on the Mac as `..._s5c2_stage3_*` with its hash checked.

## Detail
- Erode with `lem3.c`: its gullies don't follow the grid. `lem.c` and `lem2.c` cut 45° ones.
- Lock a whole valley floor, not only the bed line, or the stream cuts a slot beside it.
- Windows over ~70 million cells, or two at once, run out of memory.
- `chk.sh` and `hold_chk.sh` run every test and the held facts; `hold_chk.sh` needs `base/` (rev 1 probe and hold).
- The valley test's ratio prints 0.0 FAIL with `--from-km 14`: a script fault, see the stage 2 README. Chat 4 runs the whole profile, which doesn't hit it.
- UN-014 and UN-012 print 0 when the stretch isn't among the 12 longest; `lruns` in `lines_s5c2.py` gives the figure.
- Ask Rick one thing at a time, in chat. End: tracker, short handover, log, state.
