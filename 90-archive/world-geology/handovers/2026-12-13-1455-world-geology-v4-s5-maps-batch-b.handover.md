---
type: handover
project: world-geology
status: open
created: 2026-12-13
---

**Goal:** v4 stage S5 of [[world-geology-v4-rollout.spec]]: re-run feature placement on height map v4, then render the 6 feature maps, previews first.

**Maps** (px/km; style from the v3.1 feature maps):
- 10 features main (40; one full file plus 2 × 2 tiles)
- 11 lake, delta and wetland (120)
- 12 old course and new river (90)
- 13 gorge, dam and flood plain (60)
- 14 High NE block (56)
- 15 SW limestone (40)

Maps 10–15 are partly enlarged (2–6×) beyond the grid's 20 px/km (D016). Draw symbols and lines sharp at full scale.

**Known:**
- Height map v4 is fixed and approved: decoded sha256 `4faf59d7…4815f3b3`. Lake 1,016.07 m; lake catchment 6,996 km²; the east river enters the lake ([[world-geology-D018-height-map-v4-approved]], [[vale13_v4s3_results]]).
- Maps 1–9 are done. Map 9 (`maps/vale13_v4_relief_rivers_unlabelled.png`, 20 px/km) is the base style.
- Placement uses the v3.1 terrain rules and seed ([[world-geology-D015-v3-1-feature-set]]) and adds the lake fault and its springs. Report what moved from v3.1 and why. Ask Rick about any feature tied to the old river course rather than deciding.
- Draw passes P1–P8 as on the route key (map 7). Their moves and meanings are still open in the inbox.

**Files:**
- `Mapping/drafts/v4/dem/` TIFF
- `Mapping/drafts/v4/work/`: `vale13_v4s2_kept_swamps_mask_50m.tif` (convert to bool), `vale13_v4s1_*.geojson` (lake fault, course and levees, oxbows), `vale13_v4s4_saddles.json`
- `Mapping/drafts/v4/scripts/`: `probe/`, `s4_layers.py`, `s4_rasters.py`, `shade32.py`. Their paths are the S4 workspace's (`/home/claude/s3/`, `/home/claude/s4/`); edit them.
- `s4_layers.py` also needs `r_floor.npy` from `~/Documents/Repos/vale13-audit-kit/data/`, and `markup10.npz`. Rebuild the npz from `Mapping/drafts/v3.1/source/vale13_v3_relief_rivers_unlabelled_DRAFT_REVISION.png` diffed against `Mapping/current-v3r3/maps/vale13_v3_relief_rivers_unlabelled.png`, using the red, green and blue rules of `features/wet.py`.
- `Mapping/drafts/v3.1/scripts/features/` (`feat.py`, `render_main.py`, `render_zoom.py`, `compose.py`, `sym.py`, README) and the v3.1 feature maps in `Mapping/drafts/v3.1/` as references.

**First action:**
1. Stage the TIFF, mask and both script folders (the TIFF takes ~5 min).
2. Run `probe.py` with `--cell 0.05` and the boolean keep mask, then check that `lake_catchment_km2` is 6,996.
3. Run `s4_layers.py`.
4. Port `feat.py` to 50 m and compare the placements with v3.1 before any rendering.

**Watch out:**
- 8 GB of memory: shade with `shade32.py` and render maps one at a time.
- Files over 25 MB reach the vault through a SendUserFile zip, unpacked on the device. Delete the zips afterwards, with approval.

**Done when:** Rick approves the 6 previews; the full-resolution files are in `maps/`; `checkpoint` is done (spec S5 ticked, P2 card, log) and the S6 handover is written.
