---
type: spec
cssclasses:
  - hq-spec
project: world-geology
status: approved
updated: 2026-12-12
---

# v4 rollout plan

**Goal:** height map v4 at 50 m and all 19 v4 maps. v4 = the v3.1 draft changes plus every fix from the 2026-12-12 audit ([[world-geology-D016-v4-scope]], [[2026-12-12-science-plausibility-world-geology]]). Board card: P2.

## Ground rules (for efficiency)
- **One stage per chat.** Each stage starts from a `handover:` written at the end of the stage before, and ends with `checkpoint`. Rick reviews at each ★.
- **Settle the design at 100 m, then build at 50 m.** Every floor fix is tried on the 100 m grid, where each try costs a quarter as much. The 50 m build runs once, from settled inputs.
- **Write everything to the vault.** A new chat starts with an empty workspace. Each stage commits its outputs and scripts to `Mapping/drafts/v4/` (`dem/`, `maps/`, `scripts/`, `work/`), and the next stage stages only what it needs. `work/` holds intermediate files and is deleted at promotion (with approval).
- **Write once, reuse.** One probe script (the audit checks) and one render module (frame, grid, scale bar, legend, a px/km setting) are written once and reused in every later stage.
- **Fit the workspace.** It has 8 GB of memory and 2 cores. A 50 m grid is 11,600 × 11,800 cells, about 0.55 GB per layer. Heavy steps run in C, in tiles of ≤10 minutes, and save their progress so a cut-off run resumes.
- **Previews first.** Each map is shown to Rick at reduced size; the full-resolution file is rendered once, after he approves.
- **Transfers.** Large files go to and from the vault as deflate TIFFs or 16-bit PNGs, one at a time. Staging a ~120 MB file can take a few minutes.

## Stages

### S0. Settle the inputs ★ (done 2026-12-12)
- [x] Q1–Q4 answered (Rick, 2026-12-12). The §3 wording below is applied to HANDOVER in S7, once v4 is approved, since v3 rev 3 stays current until then:
  - **Q1, main river:** "…runs SW down the floor's SE side to a gorge, except between y ≈ 165 and 229, where a fault segment tilts the floor NW and the river runs mid-floor towards the NW side before returning to the SE side."
  - **Q2, head of the floor:** "The main river enters a remnant lake at the NE end of the floor (surface 1,016 m) through a delta, and leaves it at its south tip near (246, 246)." This replaces "rises at the NE end of the floor near (262, 278)".
  - **Q3, trench:** "…about 40 m deep at the gorge head and dies out about 70 km upstream." This replaces 100 km.
  - **Q4, saddle:** unchanged, 1,510 m at (147.5, 67.7). The 1,506 m col at (152.1, 70.1) is raised by ≥5 m in S1.
- [x] Map 19: before/after of the edited floor, v3.1 → v4 (window ~x 180–280, y 150–285 km, 19 px/km).
- [x] Map 10: both one full file and a 2 × 2 set of tiles.
- [x] Carried over unchanged: map styles and colours; the extent (x −115 to 465 km, y −80 to 510 km) and v7 km grid; the 16-bit PNG height scale (560–4,360 m); the v3 rainfall field, re-sampled at 50 m.
- **Done:** spec approved 2026-12-12.

### S1. Floor fixes on the 100 m design grid ★ (done; approved by Rick 2026-12-13)
Start from the v3.1 draft and apply the fixes in this order:
- [x] Planar NW tilt about a N41°E hinge (016).
- [x] Lake against an intra-floor fault on its ESE shore, with a 15–30° wall (015).
- [x] Infill ramp from ~20 to ~100 km, with no step (019).
- [x] New course: meanders of 1.5–2.5 km wavelength, sinuosity 1.4–1.8 (017), with 2.5–3 m levees and backswamp channels (020).
- [x] Old course behaviour, as worded or lowered (012).
- [x] Raise the 1,506 m col at (152.1, 70.1) by ≥5 m (011, Q4).
- [x] Fill every depression except the lake and the named backswamps (018).
- [x] Run the probe script. Make a reduced-size relief-and-rivers preview and the floor cross-sections.
- **Out:** design grid, channel and fault lines as vector files, probe results. **Rick checks** the preview and the sections.
- **Done:** all fixes applied; probes show each finding resolved ([[vale13_v4s1_results]]). Rick chose (2026-12-12): trench dies out at ~70 km with a smooth concave bed steepest at the lip (~1.0 m/km); old course reversed above y ~179 ([[world-geology-D017-s1-trench-old-course]]). Rev 2 (2026-12-13): irregular meander belt with two oxbows. Rick approved the preview, the sections and all flagged points (lowered NW floor, oblique backswamp channels, kept swamps, lower-reach belt depth, lake volume) on 2026-12-13.

### S2. 50 m build (done 2026-12-13)
- [x] **Mountains:** upsample the 100 m design grid, then run a tiled 50 m stream-power and hillslope-diffusion detail pass (C, resumable). This adds 50–100 m detail (valley heads, ridge crests, hillslope texture) without moving summits, the divide or the drainage.
- [x] **Floor:** rebuild the channels, levees, meanders, lake bed and delta natively at 50 m from the S1 vector lines.
- [x] Hold the fixed points: summits, the saddle and B. Recheck the catchment.
- [x] Export `vale13_range_heightmap_v4_metres.tif` (float32, deflate), the 16-bit PNG, and a README with file and decoded-data hashes.
- **Done:** `Mapping/drafts/v4/dem/` (decoded sha256 `e7ff91c9…ec7fea5`); probe at 50 m matches S1 on every check (README table). The detail pass ran as 6 resumable whole-grid iterations rather than tiles, so drainage areas stay global.

### S3. Verify the height map ★ (gate before the maps) (done; approved by Rick 2026-12-13)
- [x] Run the probe script on the 50 m grid: catchment and its overlap with v3, §3 facts, summits and saddle, slopes, concavity, Hack's law, depressions, lake, long profile and trench.
- [x] Note any shifts caused by the cell size (slopes read steeper on finer cells).
- [ ] If Rick asks: a science-plausibility diff audit (board card P3), run by a separate agent so it is independent.
- **Rick approves height map v4** before any map is drawn.
- **Done:** probe at 50 m identical to S2; catchment keeps 99.9 % of v3; slopes, concavity (0.50), Hack's law (h 0.48) and cell-size shifts in [[vale13_v4s3_results]]. Diff audit not requested. Rick approved height map v4 with the divide swaps, the 1,515.5 m col and the lake-shore pocket as they are ([[world-geology-D018-height-map-v4-approved]]).

### S4. Maps, batch A: overviews and bases (9 maps) ★ (done; approved by Rick 2026-12-13)
- [x] 1 range relief (5 px/km) · 2 vale relief, contours and sections (9) · 3 rivers and catchment (10) · 4 rainfall (9) · 5 vegetation, present day (10.6) · 6 vegetation, natural (10.6) · 7 routes and passes key (10) · 8 relief, unlabelled (20) · 9 relief and rivers, unlabelled (20).
- [x] Rainfall and vegetation are re-derived on the v4 height map. The rainfall field is the v3 field, re-sampled at 50 m (S0).
- **Done:** 9 maps in `Mapping/drafts/v4/maps/` (`vale13_v4_*`), each at twice its v3/v3.1 resolution; scripts `s4_layers.py`, `s4_maps.py`, `s4_rasters.py`. Found during S4: at 50 m the ~950 km² east tributary bypassed the lake. Rick approved a fix to the height map (59 cells, ≤ 1.55 m; lake catchment 6,996 km²; [[world-geology-D018-height-map-v4-approved]]). Rick approved the previews; route moves (P1/P3/P5/P7) are still open.

### S5. Maps, batch B: features (6 maps) ★
- [x] Re-run feature placement on the v4 height map (seeded, terrain rules as in v3.1), including the new lake fault and the springs on it.
- [x] 10 features main (40 px/km; one full file plus 2 × 2 tiles) · 11 lake, delta and wetland (120) · 12 old course and new river (90) · 13 gorge, dam and flood plain (60) · 14 High NE block (56) · 15 SW limestone (40).

- **Done (2026-12-16):** v3.1 sites kept where still valid on v4 (seeded rules; self-test 311/311); lake fault added with 4 lake-floor springs on its foot; moves in [[vale13_v4s5_placement]]. Marsh gap fill applied everywhere (Rick; +17.6 km², maps 5, 6, 7 and 9 re-rendered; S4 originals in `drafts/v4/work/s4-superseded/`). Old course and oxbows kept as v3.1 (Rick). Rick approved the previews; full files in `maps/`, checked (md5, or decoded pixels for the two sent directly). Scripts `scripts/s5/`.

### S6. Maps, batch C: other views (4) ★
- [x] 16 cross-sections A–F (twice the resolution) · 17 views from the floor (twice the resolution) · 18 rainfall model check (4.8 px/km) · 19 before/after of the floor, v3.1 → v4 (19 px/km).

- **Done (2026-12-16):** Rick approved the previews and the choices in [[world-geology-D019-s6-map-choices]]: map 19 widened to x 150–275, y 120–280 in a floor-tuned style; no v3.1 line on map 16; map 17 without wetland; map 18 compared with the v4 rainfall map. The rain model was rebuilt and accepted as verified (catchment 750 mm on v3 rev 3, 751 on v4). Full files in `maps/` (`vale13_v4_sections`, `_floor_views`, `_rainfall_model_check`, `_floor_before_after`), checked by decoded pixels. Scripts `scripts/s6/`.

### S7. Promote ★ (done 2026-12-16)
- [x] Rewrite Landscape Notes for v4. Apply the S0 wording to HANDOVER §3.
- [x] Archive v3 rev 3 and the v3.1 draft under [[archive-sweep]] (approval needed: Law 3). Move v4 into `Mapping/current-v4/`.
- [x] ~~Delete `drafts/v4/work/`~~: kept (Rick, 2026-12-16; [[world-geology-D020-v4-promoted]]).
- [x] Board P2 to Done. Write the state file and a decision.

## Map scales (from D016)
At the doubled scales, maps 1–9 are fully supported by the 50 m grid (20 px/km). Maps 10–15 are partly enlarged images (2–6×).
