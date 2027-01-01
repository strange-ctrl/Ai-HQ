---
type: handover
project: world-geology
status: used
created: 2026-12-13
---

**Goal:** v4 stage S4 of [[world-geology-v4-rollout.spec]]: map batch A, the overviews and bases (9 maps), with previews first.

**Known:** Height map v4 is approved ([[world-geology-D018-height-map-v4-approved]], [[vale13_v4s3_results]]). Decoded sha256 `e7ff91c9…ec7fea5`. Catchment above B is 44,016 km²; draw the v4 divide. The lake surface is 1,016.07 m; the probe's lake mask marks it. Kept swamps come from the 50 m mask. Styles, colours, extent and the v7 grid are unchanged from v3 (S0). Rainfall is the v3 field re-sampled at 50 m.

**Files:**
- `Mapping/drafts/v4/`: `dem/` TIFF, `work/vale13_v4s2_kept_swamps_mask_50m.tif` (convert to bool), `scripts/render.py`, and `scripts/probe/` for the river net, basin and lake mask
- Rainfall and vegetation: `~/Documents/Repos/vale13-audit-kit/mapset/` (`georain.py`, `rainkm.py`, `maps.py` …), then `Mapping/drafts/v3.1/scripts/` `rain31.py`, `veg31.py`, `veg31p.py`
- v3 styles to match: `Mapping/current-v3r3/maps/`

**First action:** stage the TIFF and mask. Run `probe.py` for the acc, basin and lake layers. Port the v3.1 rain and vegetation scripts to the 50 m grid, then render reduced previews of maps 1–9 for Rick.

**Done when:** Rick approves the 9 previews; full-resolution files are in `maps/`; `checkpoint` is done and the S5 handover is written.
