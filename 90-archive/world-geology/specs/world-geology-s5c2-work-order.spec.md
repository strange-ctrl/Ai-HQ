---
type: spec
project: world-geology
status: active
created: 2026-12-20
---

# S5c2 work order: the last rebuild of height map v4 rev 2

Scope and stopping rule: [[world-geology-D032-s5c2-scope-and-stopping-rule]]. Every accepted finding is in scope. Where this file differs from the reports or proposals, this file rules: it holds the auditors' later corrections. **Each chat reads only Common rules, Tracker and its own chat section.** Evidence, if needed: the finding's entry in [[2026-12-20-uniformity-world-geology]] (UN) or [[2026-12-20-science-plausibility-world-geology]] (SP). Better versions and reasons: [[2026-12-20-uniformity-s5c2-proposal]], [[2026-12-20-science-plausibility-s5c2-proposal]]. Coordinates are map km (x, y).

## Common rules
**Start of every chat:** stage the map named in the handover, check its decoded hash, then work. Files are in `Mapping/drafts/v4r2/`: `dem/`, `work/`, `scripts/`. The tests are in `scripts/s5d/`.

**Order of work decides the result.** Shapes, then erosion, then the grain filter, then small floor forms, then **one** drainage clean-up, then bed widening by lowering only. S5c cleaned drainage last, nine times: that cut the 45° grooves and left dead-level fills. If drainage must be checked mid-way, route on a copy and don't write the cuts back.

**Traps in the old scripts:** don't reuse `m_finish.py`, `o_rebend.py` or `bend.py` as they are: each repeats the clean-up. New joins between rebuilt and old ground are the likeliest new fault: after each stage run `seam.py`; no straight edge of 3 km or more except at the map edge.

**Running the tests:** for every new map, use a fresh folder with `hs.py` and `probe/route` (compile `route.c` from `Mapping/current-v4/scripts/probe/`) and run `prep.py <map.npy>`: it routes (4.5 GB, 1 minute), then finds river, lake and basin. From chat 4 on add `--lake-mask <stored lake mask>`, or it finds a 1,013 m lake, and check that the river still starts at (245.6, 244.9). Pass the map to the tests with `--dem` (uniformity) or as the first argument (science). Keep S5c's zones (`zone_s5c.npz`, unpack to `zone.npy`) throughout. Baselines on S5c are saved beside the scripts. Compare counts per 100,000 km² with the reference tiles. `--before` compares with an earlier map.

**Held facts, checked at the end of every chat**

| What | Margin |
|---|---|
| Six rim summits, saddle 1,510 m, lake surface 1,016 m, B's place and height (bed ~745 m) | exact |
| Catchment above B, 44,016 km² | ±0.3 % during the build, ±0.5 % final |
| Lake catchment, 6,996 km² | same; about ±35 km² final |
| Sections A–F, 3 km means against rev 1 | 150 m during the build, 200 m final; B already has single points to 435 m, add none |
| Floor mostly flat at ~995–1,050 m; savanna ~600 m mean, as now; trench ~30 m deep at the gorge head, gone ~70 km up | hold |
| Gorge head (178, 119.8), funnel, main river's general route, lake outlet at the south tip, outline apart from the delta | hold |

Anything else major goes to Rick first.

**Keep from S5a and S5b** (`work/vale13_v4r2_s5c_targets.json`, `targets_s5c.py`): old-surface patches (71, 110), (68, 121), which move with the divide, so check them at their new places; upland (118, 191); tributary trenches; strike ridges at the lodes (274, 289), (95, 108); crests cut sharp near (313, 332) and on the NW flank; SE aprons and river-exit fan; landslide scar x 178–182, y 65–72; rock island; limestone cliff band; rock avalanches and their lakes; low rises near y 165 and 229; shorelines; inselbergs; the notes' quartzite falls at (274, 289), (289, 303), (303, 318); six raised deltas: (135.7, 142.9), (264.6, 246.6), (264.2, 261.1), (239.8, 283.4), (129.7, 165.4), (266.4, 270.4).

**Saving:** never edit `current-v4/` or an earlier stage. Each chat ships one patch (parts under 25 MB), rebuilds on the Mac as `vale13_range_heightmap_v4r2_s5c2_stageN_*`, and checks the hash there. A fault goes back to the stage that made it; no late patches.

**If an item fails its test twice:** put that area back to S5c, tick it as a known flaw and tell Rick. UN-014, 015, 018 and SP-026 can't be skipped: ask Rick.

**End of every chat:** tick the tracker, write the next short handover (map name, hash, what's open), log, state. Keep chats short: read scripts by need, one image check per stage, no extra agents before chat 6.

## Tracker
Tick `built` when its test passes; chat 6 confirms.

| Finding | Subject | Chat | Built |
|---|---|---|---|
| UN-014 | Box-shaped SW divide | 1, 2 | [x] |
| UN-016 | Straight mountain valleys | 1, 2 | [x] |
| UN-012 | Straight mountain foot, E, NW and SE floor edge (Rick, 2026-12-20 19:00) | 1, 2, 4 (closed by the audit) | [x] |
| UN-018 | Blurred SE front | 2 | [x] |
| SP-028 | Wall at B, falls below it | 2 | [x] |
| SP-034 | Level hollows, comb gullies | 2 | [x] |
| Rick, 15:10 | Valley above the lake | 1, 2, 4 | [x] |
| UN-017 | Plateau flats | 3 | [x] |
| UN-005 | Savanna relief | 3 | [x] |
| UN-019, SP-033 | Savanna river, floodplain, rises | 1, 3 | [x] |
| UN-008 | 45° stripes | 3 | [x] |
| SP-026 | Trench banks | 4 | [x] |
| SP-027 | River bed, lake to y 190; bends | 1, 4 | [x] |
| SP-029 | Delta, bowl, marshy plain | 1, 4 | [x] |
| SP-030 | Swamps and saucers | 1, 4 | [x] |
| SP-031 | Fans, springs | 1, 4 | [x] |
| SP-032, UN-006 | Floor relief | 4 | [x] |
| UN-004 | Straight floor streams, re-measure | 4, 5 (passed: 2, longest 4.7 km) | [x] |
| UN-015 | One-cell grooves | 5 | [x] |
| UN-010 | Concavity, re-measure | 6 (inner 0.70, front 0.62; let go by the audit) | [x] |
| UN-013 | Blind check | 3 (trial, passed: 3 of 10), 6 (**failed**: 24 of 30, limit 9; left as it is, D036) | [ ] |

**Settled, no work:** UN-001, 002, 003, 009, 011 closed (re-test only). UN-007 left as it is (Rick, 2026-12-20). UN-012's crest edge (117, 186.5) let go by the audit. SP-035 done in HANDOVER §3. SP-022, 025 resolved. SP-023, 024 dismissed by Rick (D022).

## Chat 1: tests and lines (no height map changed)
1. **Tests.** With the scripts from `scripts/s5d/`, run `tests_uniformity.py map .` and `tests_science.py s5c.npy r_ r_river.npz` on S5c (baselines are saved) and the uniformity ones on the reference tiles in `Repos/vale13-reference-dem/`, resampled first with `scripts/s5c/refs.py`: `tests_uniformity.py ref ref_E038.npy --tag E038`, and so on for each tile. Real terrain must pass; correct any test that real terrain fails. Start with 008, 015, 016, 017 and 018: these have never been run on real ground. Check the limits the auditor set himself (dish width, wall share, bend tolerance, saucer shape, flat-box share). The wall test for SP-028 is weak: look at the spot too. Then freeze them. Extend `mkblind.py` to cut 30 new reference windows from the tiles (it reuses ten old crops now), shaded and resampled like the Vale's. Vale mix of 30: 6 floor, 6 inner, 6 crest, 6 plateau, 3 front, 3 savanna. Keep the key away from the reviewer.
2. **Lines,** on a 200 m grid, saved as a file later chats read:
   - **SW divide:** N–S (66, 117) to (72, 68), E–W (78, 57) to (124, 51). Swings 2–3 km either way every 5–15 km, equal areas. Try several and pick one that passes: no 25 km stretch of these two sides within 1.5 km of a line. Net area change under 0.25 %.
   - **Mountain foot, with the fans' outer edge as a second line** swinging 3–8 km in and out (chat 4). Foot: E foot x ~267, y 217–271; NW foot (195, 265) to (175, 244.5), small shifts at the (195, 265) end, because section D starts 4.5 km from it. The test line is the 1,150 m contour. Bays 2–4 km at valley mouths, spurs between; shifts under 1 km south of y 220 on the E side. No 15 km stretch within 1 km of a line.
   - **Straight valleys:** the 28 in `s5d/uniformity_locations.json`. Bend the 10 longest first, then at least 13 more, e.g. (351, 350)–(346, 344.5), (198, 142), (218, 165), (373, 344), (310, 192); 0.5–2 km sideways every 2–6 km. (The list gives (351, 350) as 5.2 km because the test breaks at kinks; it is ~8 km, so it is one of the ten.) *Test:* at most 5 left over 5 km, none over 6 km.
   - **Valley above the lake:** course and bed profile (chat 2 table).
   - **River:** lake to trench (chat 4 table); savanna course from y 24 to (213.1, −80.0).
   - **Delta, marshy plain, swamps, saucers, fans** (chat 4).
3. **Rick looks** at one whole-range sheet and one floor sheet, marked "not built". Stop until he says yes. Ask him then about three straight stretches the first reports left out, not yet accepted as fixes: the N rim, 35 km, (247, 326) to (212, 330); and the SE floor edge, 24 and 23 km, near (242, 181) and (216, 163).

**Chat 1 done, 2026-12-20** ([[world-geology-D033-s5c2-lines-and-frozen-tests]]). Lines accepted by Rick: `scripts/s5d/lines_s5c2.json`, drawn by `lines_s5c2.py`; sheets `work/vale13_v4r2_s5c2_lines_1` to `_3`. Where a line and a number in this file differ, the line rules.
- **Keys:** `divide_new`, `old_surface_new`, `foot_new` (E, NW, SE), `foot_whole`, `valley_new`, `valley_lake_new`, `side_rivers`, `gorge_bed` (chat 2) · `savanna_river_new`, `savanna_belt`, `savanna_cutoffs` (chat 3) · `river_new`, `fans`, `fan_edge`, `springs`, `delta`, `delta_channels`, `marshy_plain`, `swamp_dry`, `swamp_mean`, `swamp_barrier`, `reedswamp`, `saucers` (chat 4). `pts` are map km; `bed` is [km, m]. Keys ending `_s5c` show today's line.
- **Bed tables** run along the smoothed lines, so distances are shorter than the cell-by-cell km in this file (42 against 50 km, shore to (284, 288)). Match by place, not by km.
- **Tests are frozen.** Limits that changed are at the top of each script; new baselines end in `_frozen.json`.

## Chat 2: mountains and gorge
- **UN-014 divide:** shift ground sideways 1.5–2 km at most; let streams cut 0.5–1.5 km through the crest, some in, some out. Don't raise a new crest: ground 3 km outside is ~700 m (W) and ~1,100 m (S) lower. Move the limestone patches and their hollows with it.
- **UN-016 valleys:** bend with their slopes, then re-erode.
- **UN-012 foot:** move the rock edge to the chat 1 line: E foot, NW foot and the SE floor edge, (207, 154) to (252, 191). Section A crosses the SE edge at (239, 179), where rock climbs ~260 m/km: the line shifts up to 0.65 km there, so check A first. The frozen script doesn't measure the SE edge; use `lruns` in `lines_s5c2.py` (drawn line 11.3 km, aim under 15). The N rim, (247, 326) to (212, 330), stays as it is (Rick).
- **UN-018 SE front:** restore S5b's detail, then re-erode the whole front: gullies every 200–500 m, sharp ridges. S5b's front is also too rough (104 m) and has the 45° grain, so erosion must bring it to 50–80 m; run the grain filter on the front after eroding. Never scale detail down: that made the blur. Worst at x 349–365, y 328–347; x 335–346, y 315–341; x 79–93, y 15–31; and the bent valley near (−60, −62), with the faint grooves from (−68, −74) to (−48, −50). *Test:* fine roughness under 22 % of coarse on less than 5 % of the front; coarse 50–80 m; `met.py` diagonal value 1.13 or less in the inner, crest, plateau and front zones (floor and savanna: the stripe test, chats 3 and 5). The test can't see the smear near (−60, −62): judge it by eye.
- **SP-028 gorge:** remove the straight wall at y 66.2–66.4 and its slot, keeping the landslide scar beside it. Grade the bed from ~745 m at B to ~650 m near y 47, ~4.2 m/km on average over ~22 km, in uneven rapids; change +16 to −37 m; course held. *Test:* no 1 km reach over 12 m/km.
- **SP-034:** slope the level hollows (88.5, 106.1) 2.5 km², (96.5, 114.7) 1.2 km², (277, 297), and the four others the test finds, (95.6, 100.8), (272.2, 292.2), (276.7, 296.7), (304.9, 310.7), at 10 m/km or more; make the comb gullies beside the funnel river, y 72–98, branch. *Test:* no unexplained valley floor over 0.3 km² under 0.6°.
- **Valley above the lake, rock part** (km upstream of the shore, S5c). End it at ~1,060 m at km 14 (S5c 1,031 m); chat 4 builds the fan and plain up to it, filling up to ~30 m. Until then run the valley test with `--from-km 14`; chat 4 runs the whole profile:

| Km | Place | Bed, m | Now |
|---|---|---|---|
| 0–14 | (257, 266) to (264, 270) | 1,016–1,031 | nearly level (chat 4) |
| 14–21 | to (270, 271) | 1,031–1,204 | ~170 m in 7 km, far too steep for 4,200 km² |
| 21–33 | to (277, 275) | 1,204–1,226 | level shelf |
| 33–34 | (278, 276) | to ~1,300 | both rivers drop ~75 m where they meet |
| 34–50 | to (284, 288) | 1,306–1,368 | stepped |

  One smooth bed steepening upstream: ~1 m/km on the delta plain, ~4–10 on the fan, at most 10 wherever the bed lies between 1,045 and 1,120 m, at most ~15 in rock above that. No shelf, step or falls at the junction. That averages ~9 m/km from km 15 to 50 and means cuts of up to ~85 m near km 21 and ~80 m just above the junction. Side rivers lowered to meet it; valley sides opened with the bed, no slot. The old raised delta at (266.4, 270.4) may be cut through; leave its flanks. *Test:* no 2 km reach over 15 m/km, no drop over 5 m between neighbouring cells, slope never easing upstream by more than a third over 4 km (the script's slope ratio, 0.67 or more).
- **Second steep river (SP-031):** the ~1,300 km² river near (261, 275) falls at ~54 m/km. Regrade it to at most 10 m/km up to 1,120 m and 15 above: cuts up to ~90 m (accepted by Rick), meeting S5c's bed again ~10 km upstream, near (264, 283). End it at ~1,075 m at (260.8, 274.8) (S5c 1,055 m); chat 4 builds its fan.

**Chat 2 done, 2026-12-20.** Look accepted by Rick, 21:23. Map `vale13_range_heightmap_v4r2_s5c2_stage2_*`; results and hashes in its README, scripts in `scripts/s5c2_stage2/`. UN-012 is built at the foot; its box waits for the fans' outer edge (chat 4). The valley above the lake is built from (264, 270) up; its box also waits for chat 4. Eight extra valleys were bent before erosion and three after it, because new straight runs showed up: 8 are left over 5 km (aim was 5, limit 14).

## Chat 3: plateau, savanna, grain
- **UN-017 plateau flats:** 853 level patches without a river, 1,035 km², e.g. (−45, 350), (−90, 225), (127, 435). Shrink the flats that have no river and give their edges cross-slope, rising 5–20 m to the sides. Grading along the valley alone won't pass: the test counts ground under 0.5° as level. Grade edges over 300–800 m; remove the round bumps; drain by eroding outlets, not filling. Keep real river plains. S5a's `d_rivers.py` may have made some of the flats (not proven). *Test:* flats without a through river and with an abrupt edge (ground 200–450 m outside steeper than 1.5°) under 200 km² (S5c 967). Real gentle ground has many flats, but they fade out.
- **UN-005, SP-033 savanna:** streams carve branching valleys 10–30 m deep, 2–6 km apart; broad convex rises 20–50 m; no crinkled edges. Mean height as now. Aim for the look, not a roughness figure. *Test (guide):* ground 1–2 km from streams stands 10–30 m above them (S5c 5.8 m).
- **UN-019, SP-033 savanna river,** y 24 to the map edge (worst below y −20: a 50 m slot with ground 10–13 m above the bed): 165–235 m wide, bankfull 6–8 m, slope 0.16–0.3 m/km; bends mostly 1.8–2.6 km but mixed with straighter reaches and cut-offs; floodplain belt 2–5 km wide. *Tests:* turning angles vary 35 % or more; median width 150 m or more at 2 m above the bed (uniformity script) and 165–350 m at 3 m above it (science script); ground within 1 km is at most 8 m above the bed on most of the reach; bed falls all the way; same exit.
- **UN-008 grain filter, last in this chat, on all gentle ground including the floor.** *Test:* the striped share of gentle windows no higher than the references' (S5c 16.5 %; frozen limit 3.5 %). Repeat the test, not the filter, in chat 5. After filtering, re-run SP-030: the main swamp (x 170–205, y 185–215) must keep its low ground and its exit at (207, 190).
- **Trial blind check:** 10 + 10 windows; at most 5 Vale windows flagged. If more, fix the cause before chat 4.

## Chat 4: floor, lake and water
Order: river, trench, fans, delta, wetlands, flats, small forms.
**Split (Rick, 2026-12-21):** chat 4a: lake surface file, SP-027 river, SP-026 trench, SP-031 fans (with the joins above the lake and the valley test) → stage 4a map. Chat 4b: SP-029/030 delta, plain and wetlands, SP-032/UN-006 floor relief, UN-004 → stage 4 map; Rick's image look at the end of 4b.

- **SP-027 river:**

| Reach | Width, m | Bankfull depth, m | Slope, m/km | Bends, km |
|---|---|---|---|---|
| Lake to junction (240, 229) | draw 100 (real 45–70) | 4–5 | 0.06 | 0.9–1.2 |
| To y 190 | 90–135 | 6–7 | 0.06 | 1.0–1.5 |
| To trench | 110–160 | 6–8 | 0.06 | 1.2–1.8 |
| Trench | 120–170 | 3.5–5 | 0.4–1.1 | as now |

  Outlet bed ~1,013.0 m, junction ~1,011.0, back on today's bed near y 190. Up to 2.9 m lower than S5c. Mean water depth 3.1 m at the outlet, 3.4 below the junction, 3.9 by y 190 (mean flow assumed: 95, 220, 325 m³/s; 600 at B). Levees ~1.5 m, banks ~6 m; bends irregular, radius mostly 2–3 channel widths. **Store the lake's water surface (1,016 m) in its own file** and make the probe read it, or the lake will measure 1,013 m (`prep.py` too: use the stored surface for area, depth and volume, and see Running the tests). *Test:* bed plus mean water depth falls steadily from 1,016.0 m.
- **SP-026 trench:** the banks stand 17–30 m above the plain on both sides for ~40 km of river, y 135–163. Cut them down to the plain; never raise an edge. Keep the bed smooth and steepening downstream, 0.4 to 1.06 m/km. Narrow the dish at y 120–133. Width 0.4 km at y 160 to 1–1.5 km at the gorge head; walls 15–35° with slumps; gullies 0.5–3 km; ~30 m deep at y 120, ~5 m at y 163. *Test:* ground 0.2–0.6 km from the river at most 2 m above the plain at 1 km, fans excepted.
- **SP-031 fans:** separate cones, no two alike, starting at the mountain foot. Their outer edge and the spring line swing 3–8 km in and out, more than the foot does, with floor clay reaching within 1–2 km of the mountains between them. Catchment under 20 km²: 1–3 km long, 30–80 m/km; 20–200: 3–7 km, 12–30; over 200: 4–10 m/km, no forced length. Start below the raised deltas; only 4–6 km of room east of the lake. Springs where gravel meets clay, 2–6 km apart. **Joins above the lake:** chat 2 leaves the main valley at ~1,060 m at (264, 270) and the ~1,300 km² river at ~1,075 m at (260.8, 274.8). Build fans at 4–10 m/km down from both, the second meeting the main inflow near (258, 270) at ~1,020 m, then the delta plain at 0.5–1 m/km to the shore at 1,016 m; filling up to ~30 m. Then run the whole valley test. *Test:* slope against catchment, exponent −0.2 to −0.4.
- **SP-029, 030 lake end and wetlands** (all accepted by Rick):

| Where | What it becomes | Height map | Maps 6 and 10 (S5e) |
|---|---|---|---|
| Delta, (257, 266) | Lobed, ragged, ~3 km into the lake, ~12 km², 1–3 m above water, 2–4 old channels, underwater front 3–10° | build | reedbeds, channels |
| Plain behind it, to y ~276 | Marshy river plain, 30–60 km²; bowl rim gone; rises 0.5–1 m/km for the first ~5 km, then fans up to the valleys chat 2 left (below) | build | seasonal marsh |
| Main swamp, x 170–205, y 185–215 | ~150 km² dry season (below ~1,008.6 m), ~300–350 at mean flow, 0.5–2 m deep | keep low; exit stays at (207, 190); raise the low point in the southern barrier, (191.4, 181.3), from 1,010.3 to 1,011 m or more (if it opens, under 30 km² stays wet) | permanent swamp, seasonal edge |
| Old river course, y 205–228 | Reedswamp 1–3 km wide | keep level, ~1,013 m; grade only the last 2–3 km down to the junction (1,011 m), so the swamp doesn't drain | reedswamp |
| Three troughs, x 218–240, y 188–225 | Broad, shallow saucers, ragged edges | reshape | wetland |
| Below fan-edge springs | Strips 0.2–1 km wide, none beside the trench | none | strips |

  *Tests:* inflow bed rises steadily from the shore; delta bulge 2 km or more; permanent wetland lies below the nearest river water level; 120–180 km² of the main swamp below 1,008.6 m; each saucer's area over its greatest width squared at most 5 (S5c 22.8, 6.6, 2.8). Flats, fans, the grain filter and bed widening must not fill the swamp, open its barrier or move its exit: re-run SP-030 after each. Don't let the ~400 km² stream ~1.5 km east of the lake break in. Lake bed and 181.5 m depth stay.
- **SP-032, UN-006 floor relief:** flats first, varying at most 1 m over 3–6 km on about half the floor. Then belts: beach ridges 1–3 m (to 5 on exposed shores), drawn 150–250 m wide, 5–40 km long, each along one old level; old river ridges 2–4 m, 1–4 km wide; abandoned channels 1–4 m deep, 100–150 m wide; streams cut in 2–8 m within ~10 km of the trench. No blotches. *Test:* half of 3 km boxes off the fans vary under 1.5 m, tilt removed; belt forms 3–6 m **high** in places; roughness of 1 km boxes: smoothest quarter 0.5 m or less, roughest tenth 1.0 m or more.
- **UN-004 floor streams:** at most 3 straight for over 4.4 km, none over 5.5 km (real ground has a few; S5c has 10, small).
- **Rick looks** at plain and stretched images of the floor, the lake with the valley above it, and the gorge.

## Chat 5: clean-up, widening, packing
1. Run the clean-up (`breach2.c`) on a throwaway copy and list its grooves with the UN-015 test, e.g. (277, 286). On the real map, bend those stream lines 1–3 cells **before** the clean-up.
2. Drain hollows **once**, with a keep mask for the lake, saucers, limestone hollows and avalanche lakes. List cuts over 4 m. *Test:* new flats under 50 km².
3. **UN-015:** widen every bed to 2–5 cells in every zone, by lowering only. The lake-to-junction reach is exempt from the width test. *Test:* under 100 sharp straight grooves (S5c 608); one-cell beds 9 % or less per zone; no new hollows.
4. Run every test, held fact and kept landform, and the closed findings: 001 and 012 seams with `seam.py`; 002, 003, 009 with `met.py`, no worse than S5c; 011 with `grooves.py`, 7 % or less on the floor. If the stripe test fails now, go back; filtering here would wipe the small forms. Fix by going back a stage, not here.
5. Ship `vale13_range_heightmap_v4r2_s5c2_*` (TIFF, PNG, README, keep mask, water-surface file, images).

## Chat 6: final audits
Separate agents, both charters, diff mode, frozen tests, all tracker items and the closed findings; re-measure concavity (UN-010, guide: 0.25–0.65; S5c inner 0.73, front 0.62); blind check (UN-013) with 30 + 30 new windows (pass: references plus 6). Target 80+ from each audit, no high finding. **Rick looks at the map** and decides. Under 80, or an old flaw found late: ask Rick; no automatic rebuild.

**Audits done, 2026-12-23:** uniformity 80 ([[2026-12-23-uniformity-world-geology]]), science 90 ([[2026-12-23-science-plausibility-world-geology]]), no high finding. New: a straight step at y 118, x 138–152 (UN-022 = SP-036), made in this rebuild. Rick, 19:37: leave the map as it is ([[world-geology-D036-s5c2-map-kept-as-it-is]]); issues and recommendations are in [[world-geology-known-map-issues.spec]].

## After it: S5e
**Done, 2026-12-23** ([[world-geology-D037-lake-shrinking-remnant]], [[world-geology-D038-v4r2-promoted]]).
**First read [[world-geology-known-map-issues.spec]]**: places to check on each redrawn map, and two lines for the notes.
Spec steps 6 and 7, plus from today:
- Maps 6 and 10: the wetlands table above. Maps 1 and 9 redrawn on the new ground.
- Notes: river bed, widths and bends, delta and lake size, wetlands, swamp sizes by season, gorge grade, fans, valley above the lake.
- Say in the notes that swamp size and river depth rest on assumed flow, not a flood model: 0.5 m of depth shifts the low ground at the swamp by ~80 km².
- Notes: the gentler upper valleys above the two regraded rivers are still waiting for the new cutting to reach them.
- **Open question for Rick:** at D029's sediment rates, rivers bring 14–35 km³ into the lake in 15,000 years, more than its ~11 km³. A 181 m deep lake needs a reason, e.g. a floor still sinking.
- HANDOVER §3: new lake area, depth and volume.
- At promotion, the PNG scale quoted for the current map becomes m = 480.0 + value × 0.059205 ([[world-geology-D035-png-base-height-480]]).
- Rainfall data along the moved divide, if it shifts; not its map.
