---
type: handover
project: world-geology
status: open
created: 2026-12-16
---

**Goal:** v4 stage S6 of [[world-geology-v4-rollout.spec]]: render maps 16–19, previews first.

**Maps** (scales from D016; style from the v3 / v3.1 versions):
- 16 cross-sections A–F, at twice the v3 resolution. Style: `current-v3r3/maps/vale13_v3_sections.png`. Code: `sections()` in the audit kit's `mapset/maps.py`, with `scripts/secdef.py` (lines A–F) and the v7 drawn profiles `data/prof_A–F.npy`.
- 17 views from the floor, at twice the resolution. Style: `drafts/v3.1/vale13_v3.1_draft_floor_views.jpg`. Code: `drafts/v3.1/scripts/features/vprep.py`, `vs.c`, `vsheet.py`.
- 18 rainfall model check (4.8 px/km). Style: `current-v3r3/maps/vale13_v3_rainfall_model_check.png`. The model is a linear orographic rain model (Smith & Barstad 2004) with upwind depletion, wind 170°, run on a 1 km copy of the height map. Its script is not in the vault, so rebuild it from the method in [[2026-12-05-landscape-consultant-vale-rainfall]] and check that it reproduces the v3 numbers on v3 rev 3 before running it on v4.
- 19 before/after of the floor, v3.1 → v4 (window x ~180–280, y 150–285 km, 19 px/km). Style: `current-v3r3/maps/vale13_v3r3_mouth_before_after.png` (audit kit `v3r3/compare.py`).

**Known:**
- Height map v4 is fixed and approved: decoded sha256 `4faf59d7…4815f3b3`, lake catchment 6,996 km² ([[world-geology-D018-height-map-v4-approved]]).
- Maps 1–15 are done in `Mapping/drafts/v4/maps/` (S5: [[vale13_v4s5_placement]]). The marsh layer now includes the gap fill (294.3 km²). The old course and oxbows are drawn as in v3.1 (Rick).
- The rainfall grid `rain_km.npy` is not saved. Rebuild it with the audit kit's `mapset/` (prep_layers, catch, georain, digrain, rainkm, swgrade) on v3 rev 3. It needs `scripts/hyd.py`, `hydro.c` (as `libhydro.so`), a `grid.py` copied from `scripts/`, and `source/vale13_rainfall.png` in `/root/vale/in/`. Check: catchment mean 1,442 mm.
- Rick flagged nothing open. Dead-straight streams on the SE floor are in the v4 height map (S2's burnt channel net), shown on maps 9 and 12, and left as they are.

**Files:**
- `Mapping/drafts/v4/dem/` TIFF (stage takes 3–5 min; check the decoded hash). `Mapping/drafts/v3.1/vale13_range_heightmap_v3.1_draft_metres.tif` for map 19.
- `Mapping/drafts/v4/scripts/` (`probe/`, `shade32.py`, `s4_*`, `s5/`), with run notes in the README.

**First action:**
1. Stage the v4 and v3.1 TIFFs and the scripts for map 19; render its preview (quick, and it sets the floor window).
2. Port `sections()` to 50 m (map 16), then the floor views (map 17).
3. Rebuild the rain model and check it against v3 before running it on v4 (map 18).

**Watch out:**
- 8 GB of memory: render one map at a time and use float32 throughout.
- Files over 25 MB go through zips with SendUserFile. `.claude/` can't be written remotely, so zips land in `drafts/v4/work/` and need Rick's approval to delete.
- Files sent directly can gain metadata: check decoded pixels, not file hashes.
- Ask Rick conversationally, don't assume, and discuss what each choice implies.

**Done when:** Rick approves the 4 previews; the full-resolution files are in `maps/`; spec S6 ticked, log written, and the S7 handover written.
