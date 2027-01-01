---
type: handover
project: world-geology
status: used
created: 2026-12-21
---

**Goal:** S5c2 chat 4a (chat 4 split in two, Rick 2026-12-21): lake surface file, river (SP-027), trench (SP-026), fans (SP-031) on height map **v4 rev 2**.

**Known:** chat 3 is done; plateau, savanna and grain pass, trial blind check passed (3 of 10). Results: `dem/vale13_range_heightmap_v4r2_s5c2_stage3_README.txt`.

**Files:** [[world-geology-s5c2-work-order.spec]]: read **Common rules, Tracker, Chat 4 only** (its split line says what is 4a) · `scripts/s5c2_stage3/README_BUILD.txt` (set-up, base/, tests) · `scripts/s5d/`.

**First action:** stage `vale13_range_heightmap_v4r2_s5c2_stage3_metres.tif`, check its decoded hash (`a16577c46742f774be5f1d28021c6318c47d6b347aeaf7783dfb260facad32e6`), run `prep.py` with `--lake-mask` in a fresh folder.

**Done when:** the SP-026, 027 and 031 tests and the valley test pass, SP-030 still passes, held facts within the build margins, map rebuilt on the Mac as `..._s5c2_stage4a_*` with its hash checked, and a handover written for chat 4b.

## Detail
- UN-004 got worse in chat 3 (5 → 10 straight floor streams, longest 6.7 km), after the small-tile grain pass (`gr2.py`).
- Keep the grain: re-check UN-008 with `q8.py` after floor work; don't refilter (chat 5 repeats the test only).
- Savanna river bed: `bedpit.py` holds it to the line; re-run SP-033 if anything near it moves.
- Map edge: savanna streams fall 10–85 m in their last 2 km (worst (369.4, −80)). Rick, 2026-12-21: leave it; no work.
- Rebuild on the Mac in the foreground (about 1 min): background jobs die with the call. One heavy step at a time in the workspace (memory).
- Ask Rick one thing at a time, in chat. End: tracker, short handover, log, state.
