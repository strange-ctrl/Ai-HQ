---
type: spec
cssclasses:
  - hq-spec
project: world-geology
status: approved
updated: 2026-12-19
---

# P3 audits and satellite map plan

**Goal:** a pristine v4 landscape that is scientifically sound *and* looks natural (no straight creeks, grid-direction channels, seams or regular patterns), then a satellite-style render of it. Board card: P3 ([[world-geology.roadmap]]). Drafted 2026-12-16 from Rick's request in chat; approved 2026-12-17 ([[world-geology-D021-p3-s0-inputs]]).

## Order and why
1. **Science audit first.** Its fixes can move big things (faults, trench, drainage). Doing naturalness first would mean redoing it wherever a science fix lands.
2. **Uniformity (naturalness) audit second.** Its fixes are fine-scale: bending creeks, breaking regular patterns, roughening smooth zones.
3. **Science re-check of only what the uniformity fixes changed.** Bending a creek changes its gradient; roughening can make hollows or move a divide by a cell, which shifts catchments (lake 6,996 km², above B 44,016 km²). Run the probe and a short diff audit.
4. **Satellite render last**, on the approved landscape. True colour shows straight creeks and repeated texture far more than shaded relief does.

## Ground rules
- One stage per chat, as in [[world-geology-v4-rollout.spec]]. Each stage ends with `checkpoint`; Rick reviews at each ★.
- Audits are run by a separate agent that has not seen the build (Law 7: auditors never implement).
- The v4 files in `Mapping/current-v4/` are never edited. Fixes build **v4 rev 1** (then rev 2…) in `Mapping/drafts/v4r1/`; promoted only with Rick's approval.
- Reuse the v4 probe (`current-v4/scripts/probes/`) and render code. Render in the cloud workspace (8 GB, 2 cores), one map at a time, float32; heavy loops in C.
- Questions to Rick in chat, one at a time, with implications.

## Stages

### S0. Settle the inputs ★ (done 2026-12-17)
Ask in chat, one at a time:
- [x] **Q1, science scope:** diff audit (charter default: only what changed since the 12 Dec report) or full audit of v4 (roadmap P3 wording says "full")? **Answer (2026-12-17): diff audit** (only what changed since the 12 Dec report).
- [x] **Q2, overlap:** the science rubric's geomorphology criterion already covers "straight valleys, D8 paths, seams". Leave those to the uniformity audit, or have both check them? **Answer (2026-12-17): uniformity audit owns them;** science auditor raises one only when it changes a science verdict (e.g. creek ignoring a fault, misplaced divide).
- [x] **Q3, science charter update (Law 8):** it names the v3 DEM as the one to load; change to `vale13_range_heightmap_v4_metres.tif`. **Answer (2026-12-17): approved, as "height map named in the latest promotion decision" (now D020, v4).** Charter edited.
- [x] **Q4, uniformity auditor:** approve a new charter and rubric (`40-order/inquisitors/uniformity.charter.md`, `uniformity.rubric.md`), drafted in S3 (Law 8). **Answer (2026-12-17): approved to draft in S3; `targets: [world-geology]` only** (keep the Order small). Text approved separately in S3.
- [x] **Q5, reference terrain:** will Rick fetch the Copernicus tiles (see [[#Detail]])? Without them, the look-based checks rest on published values and judgement. **Answer (2026-12-17): yes;** Rick fetches them before S3 ([[2026-12-17-world-geology-fetch-reference-tiles]]).
- **Done when:** Q1–Q5 answered; spec `status: approved`.

### S1. Science audit ★ (done 2026-12-17, D022)
- [x] Separate agent runs the [[science-plausibility.charter]] in the mode chosen in Q1 on v4: notes, maps, DEM copy. Report `40-order/reports/2026-12-xx-science-plausibility-world-geology.md` plus one review inbox item.
- [x] Rick triages findings (accept / dismiss / later).

### S2. Science fixes ★ (done 2026-12-17, D023)
- [x] Settle each accepted fix on the 100 m design grid, then build v4 rev 1 at 50 m (as v4 S1–S2). (2026-12-17: 1 km filled basin plain, [[world-geology-D023-v4r1-lake-floor-approved]])
- [x] Probe; Rick approves the height map. Maps are **not** redrawn yet (that waits for S5). (approved 2026-12-17, D023)

### S3. Uniformity auditor setup ★ (done 2026-12-17, D024)
- [x] Draft the charter and rubric (2026-12-17). Persona: a terrain artist and geomorphologist who asks "would this pass for real terrain on a satellite image?" Scope: the DEM and the drainage it implies; not the science verdicts.
- [x] Reference tiles placed in a connected folder (if Q5 = yes); checked by reading them. (2026-12-17)
- [x] Rick approves the charter and rubric. (2026-12-17, D024)

### S4. Uniformity audit ★ (done 2026-12-17, report 40/100; triage pending)
Separate agent, on the current height map (v4 or rev 1). Measured checks, against reference tiles where available, otherwise published values:
- [x] **Channel direction:** histogram of stream bearings by drainage-area class; peaks at 0/45/90° = grid routing.
- [x] **Straightness:** sinuosity against drainage area; the longest straight runs; their locations.
- [x] **Roughness spectrum:** power spectrum of elevation by zone; bumps at the injected 100/200/400 m wavelengths; smooth zones (floor, valleys ≥ 50 km², summit and saddle buffers) and their edges.
- [x] **Drainage laws:** Hack's law, slope against area (concavity), drainage density, valley spacing, by zone. (Valley-spacing ratio along a range front not done; hillslope length used.)
- [x] **Regularity:** repeated or stamped shapes, evenly spaced fans and spurs, burnt-in design channels showing as grooves, tile or zone seams. (Stamped shapes checked by eye only; no template search.)
- [x] **Visual:** matched windows of the Vale and reference tiles at the same scale and hillshade; a blind reviewer flags what looks artificial.
- **Out:** report with located findings and map images; one review inbox item.

### S5. Naturalness fixes and re-check ★
- [ ] Apply accepted fixes as the next rev, smallest change first, for example: re-route straight runs with bends matched to real sinuosity; replace grid-direction channel paths with curving ones; multi-scale detail matched to the reference spectrum; feather zone edges.
- [ ] Build the accepted missing features and the two height-map errors ([[world-geology-D028-missing-features-accepted]]); work list and order in [[#S5 work list: missing features (D028) and age fixes (D030)]].
- [ ] Re-run the probe (catchments, summits, saddle, lake, trench); short science diff audit of the changed areas, including all D028 and D030 terrain.
- [ ] Passes: leave routes and passes P1–P8 off every map; map 7 (route key) is not redrawn ([[world-geology-D027-passes-removed-for-now]]).
- [x] Feature maps (map 10 only): replace the four old quartz-vein sites with the deposits in [[world-geology-D026-metals-and-gems]] when the maps are redrawn (NE lode near (274, 289), SW lode near (95, 108), D031).
- [x] (2026-12-23, [[world-geology-D038-v4r2-promoted]]) Rick approves → promote, redraw the four S5e maps (step 6 of the S5 work list), decision file freezing the pristine baseline (P3 done).

### S6. Satellite render ★
- **Start from** `Mapping/current-v4r2/dem/` (D038).
- [x] First read [[world-geology-known-map-issues.spec]] and check those places on the preview windows (D036).
Ask in chat, one at a time: view (straight down or oblique) · vegetation (natural, fitting the pristine baseline, or today) · season (wet or dry) · extent and resolution · clouds, the 2,000–3,000 m cloud belt, dry-season haze. Then:
- [x] Ground colours from the vegetation classes, plus rock on steep slopes, water depth from the lake bed; texture; sun shading; atmosphere.
- [x] Preview windows first; full render once Rick approves. Accepted 2026-12-24 ([[world-geology-D039-satellite-image-accepted]]).

## Detail

### S5 work list: missing features (D028) and age fixes (D030)
Locations, measurements and limits for each item are in [[2026-12-19-missing-features-audit-world-geology]] (GAP) and [[2026-12-19-age-audit-world-geology]] (AGE); choices and defaults in [[world-geology-D030-age-audit-accepted]]. Build large landforms first and fine texture last, so the uniformity fixes run over the new terrain and nothing is smoothed twice.

1. **Before building:** age audit against the D029 timeline (done 2026-12-19, accepted in D030). All other choices are settled ([[world-geology-D031-s5-choices-settled]]).
   - **Split, one chat each:** **S5a** steps 2 and 3 (errors, large landforms) · **S5b** step 4 (smaller landforms) · **S5c** step 5 (uniformity fixes, probe) · **S5d** science and uniformity re-checks by separate agents, then Rick's approval of rev 2 · **S5e** steps 6 and 7 (maps, notes, promotion).
   - **Order changed by Rick, 2026-12-20 11:59, in chat:** S5c is built (`_s5c` files) and audited as it stands, not yet accepted. **S5d** audits it (both charters) and Rick triages. **S5c2** is then one rebuild holding the accepted findings and the limits he loosened on 2026-12-20 (see Hold); it starts with a floor, river, lake and wetland preview. A final audit of the rebuilt map then checks it is within acceptable margins of error (Rick, 2026-12-20 12:46; margins to be agreed at the S5d triage, before the rebuild). **S5e** follows with the maps. Keep every chat as token-efficient as possible.
   - **S5d done, 2026-12-20. S5c2's scope, margins and stopping rule are in [[world-geology-D032-s5c2-scope-and-stopping-rule]];** where it differs from this spec's work list or Hold paragraph, D032 rules. S5c2 runs over six chats from [[world-geology-s5c2-work-order.spec]], which also adds to S5e (its last section).
2. **Errors:**
   - [x] Level table near (118, 191): reshape as a rolling old upland with shallow valleys and ragged edges ([[world-geology-D029-landscape-timeline]]).
   - [x] Raised strip below B, (181, 45) to (195, 20): lower to the savanna beside it. Re-check the river below B.
3. **Large landforms (height map):**
   - [x] GAP-03: level ground (the old pre-rift surface, D029), river plains and gravel aprons on the NW plateau and dry ranges (with WG-UN-002, 009).
   - [x] Old-surface patches on the SW limestone rim, near (71, 110) and (68, 121) (D029): gently rolling, with closed hollows and dry valleys, no streams (AGE-03).
   - [x] AGE-05: cut the gentle flats on the High NE block into sharp ridges, starting with (313, 332), ~6.5 km²; also the NW-flank flats at (143, 267), (160, 270), (117, 212) and (194, 301). Hold the 4,360 m summit and the catchment. Build with WG-UN-001, then check (313, 332).
   - [x] GAP-02: fans along the outer SE foot and at the river's exit (with WG-UN-005; its patch must not fade to zero at the foot).
   - [x] GAP-01: trenches on the NW-floor and SW-block tributaries. With it, blend out the straight step at y ≈ 118, x 144–155 (WG-UN-011): a build seam, not a landform (Rick, 2026-12-19, in chat). Leave the real gorge head at (178, 119.8) alone.
   - [x] GAP-08: strike ridges and valleys, lined up with the gold lodes near (274, 289) and (95, 108) (D031) · GAP-06: wider valley floors (both with WG-UN-003).
   - [ ] (S5a, 2026-12-19: bent above ~1,170 m; the straight runs over the floor-margin fans are left for S5c) WG-UN-003, inner design valleys: bend them by up to 1 km either side of Rick's traced v7 lines, keeping each valley's start, end and river; main river excluded (Rick, 2026-12-19, in chat). Re-measure the lake and B catchments. (1 km limit loosened by Rick, 2026-12-20; see Hold.)
4. **Smaller landforms (height map):**
   - [x] GAP-14 with AGE-04: raised deltas on the larger rivers only; faint ~1,100 m benches, stronger ones at ~1,020–1,065 m (with WG-UN-006).
   - [x] GAP-05 with AGE-07: cut fan heads; young fans as small, thin lobes set into or beyond older, cut-up fans. Hold the toes and spring line.
   - [x] GAP-04: landslide scar, east gorge wall, softened and gullied to look ~70,000 years old (AGE-06) · GAP-15: rock island · GAP-16: limestone cliff band, rock avalanches and their lakes · GAP-11: low rises near y 165 and y 229.
5. **Then** the uniformity fixes (D025), probe and re-checks. Every accepted finding must be closed, with its `patch:` note in [[2026-12-17-uniformity-world-geology]]; first measure what S5a and S5b already fixed:
   - [ ] WG-UN-001 divide band · 011 floor build lines and grooves · 012 (seams)
   - [ ] WG-UN-002 plateau and savanna rivers · 003 fan channels · 004 floor flow (straight and grid-direction channels)
   - [ ] WG-UN-007 SE outer face and inner slopes too rough · 008 45° grain · 009 NW plateau texture
   - [ ] WG-UN-010 and 013: no patch; re-measured in S5d (D025).
   New landforms included (Rick, 2026-12-19, in chat):
   - [ ] WG-UN-005, savanna: scattered inselbergs (tens of metres high, a few over 100 m), low rises and shallow valleys. Mean height stays 600–700 m.
   - [ ] WG-UN-006, floor: faint old shorelines at ~1,020–1,050 m and abandoned channels, 1–3 m high or deep. (1–3 m cap lifted by Rick, 2026-12-20; see Hold.) Floor stays at ~995–1,050 m.
6. **Scope (Rick, 2026-12-19, in chat): S5e redraws four maps only:** 1 (relief, whole range), 6 (natural vegetation), 9 (relief and rivers, unlabelled) and 10 (main features). Don't draw any other without asking Rick. In the notes, label the older maps still shown as "v4, before the 2026-12 changes". If the new terrain shifts the rainfall field, update the data, not its map.
   **Maps:** new symbols for GAP-02, 04, 05, 07 and 13; AGE-04: move most tufa symbols to ~1,020–1,065 m, keep raised-delta symbols on the larger rivers only, draw the old shore ~14 m lower (NW) and higher (SE) where the floor tilted (y ~165–229); redraw map 10 on rev 2.
7. **Notes, at promotion:** GAP-02 to 12, the D029 timeline, and any figure the new terrain changes. GAP-09, 10 and 12 are notes only. From D030: the lake's history (AGE-01: a leaking dam, 10–25% less rain than today throughout, a less alkaline lake with less tufa), the funnel's origin (AGE-02), the limestone's original thickness (AGE-03), where tufa and shores lie (AGE-04), fan ages (AGE-07), soil depth by ground age, with GAP-09 (AGE-08), and the savanna as old surface left low, with deep red soils, crusts, rocky hills and a younger apron at the foot (with GAP-02, 09).

**Hold:** every HANDOVER §3 fact; the B and lake catchments; the main river's course and trench; the fan toes and spring line. **Added by Rick, 2026-12-19, in chat:** the six §3 rim summits keep their exact height and position; sections A–F stay within ~200 m of their present (v4 rev 1) heights, judged on overall shape, so a valley may shift sideways a little. Anything beyond that goes back to Rick. Add both to the probe. **Changed by Rick, 2026-12-19 23:44, in chat:** the main river's course may change below the gorge, on the savanna (south of the foothill exit, y ≈ 45), so WG-UN-002's straight reach near (174, 18) can be bent. Outlet B, the river above it and the foothill gorge still hold; the river must keep falling downstream. **Loosened by Rick, 2026-12-20 11:52, in chat:** (1) floor relief is no longer capped at 1–3 m: it follows what a real former lake floor looks like; (2) *(widened 11:54)* the main river, the lake and the wetlands may change freely to be as realistic and natural as possible, but **any major change to them goes to Rick first**; the lake may become deeper by lowering its bed; its surface stays at 1,016 m, and if the science shows it has to rise, that is discussed with Rick before anything is built *(11:56)*; (3) the fan toes and spring line may move so they look natural; (4) valleys and the mountain front may bend further than 1 km where that looks natural. Sections A–F stay within ~200 m, as before. *Claude's reading, put to Rick in the same chat:* the floor stays mostly flat at ~995–1,050 m, with 3–6 m forms in places; summits, saddle, B and both catchments still hold; moving the lake outlet, gorge head, trench, funnel or the river's general route, or changing the lake's surface or outline noticeably, counts as major. **S5a accepted by Rick, 2026-12-19, in chat,** including section B's sideways valley shifts (single points up to 435 m, 3 km means ≤178 m). S5b starts from `Mapping/drafts/v4r2/`. **S5b accepted by Rick, 2026-12-19, in chat,** as built (no raised delta on the SW-block tributary: no room; lake volume 10.87 km³ with the island). S5c starts from the S5b map, `vale13_range_heightmap_v4r2_s5b_*`.

### Reference tiles (Q5)
Copernicus DEM GLO-30 (30 m, free, no account), each 1° × 1°, 20–60 MB. Download in a browser; this workspace and the device shell cannot reach the host. Put them in a new folder `~/Documents/Repos/vale13-reference-dem/` (reference data, not part of the world). Pattern:
`https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_<TILE>_DEM/Copernicus_DSM_COG_10_<TILE>_DEM.tif`

| Tile `<TILE>` | Area | Compare with |
|---|---|---|
| `N06_00_E039_00` | Bale Mountains, Ethiopia | High NE block, cirques, old glaciation |
| `N07_00_E038_00` | Main Ethiopian Rift lakes (Ziway, Langano, Abijata) | floor, fault walls, lake plain |
| `N00_00_E029_00` | Rwenzori, Uganda/DR Congo | high crests, steep range front |
| `N01_00_E030_00` | Lake Albert (west), Uganda/DR Congo | deep fault-bounded rift lake |
| `N00_00_E030_00` | Rwenzori east, Lakes George and Edward | full range front, rift floor (added 2026-12-17) |
| ~~`N01_00_E031_00`~~ | Lake Albert east | dropped 2026-12-17: mostly plateau; the escarpment is in `N01_00_E030_00` |

Note: lakes are flat water surfaces (no bed), so the tiles cannot check lake floors. Copernicus is a surface model (it includes tree canopy), so forested ground reads slightly rougher than bare earth.
