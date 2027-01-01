---
type: report
cssclasses:
  - hq-report
auditor: science-plausibility
target: world-geology
rubric_version: 1.0
audit: full
phase: v3.1 draft
score: 80
max_score: 100
date: 2026-12-12
open_findings: 12
---

## Summary
A full audit, at Rick's request (2026-12-12), of the **v3.1 draft**: `vale13_range_heightmap_v3.1_draft_metres.tif` (a workspace copy; decoded sha256 `500e08ef…5b4f`, matching its README) and README, [[vale13_v3.1_draft_notes]] (Summary to Rock types; Selected features), [[world-geology-D013-v3-1-draft]], [[world-geology-D015-v3-1-feature-set]], the feature maps and floor views, with [[Landscape Notes]] for v3 context. Everything is checked against [[HANDOVER]] §3, and §5's known weaknesses were re-run. The v3 rev 3 height map was loaded alongside for comparison. Vegetation is out of scope.

**Verdict: believable, but the new floor features are built as shapes rather than as the processes the notes describe.**
- The setting, the ranges, the climate and the lake history (a closed alkaline lake behind a landslide dam, then one breach flood ~15 ka) hold up well.
- The weak points are all on the edited floor:
  - The lake is a bowl in mid-plain, not a basin against a fault.
  - The "tilt" is a groove that follows the drawn route.
  - The new river is barely sinuous and has no levees.
  - The "stalled" trench has a steep knickzone of the kind an active one would have.
- Five small inconsistencies with §3 or between the notes are also listed.
- Nothing is impossible.
- Above ~1,150 m the height map is identical to v3 rev 3 (largest pre-edit height of any changed cell: 1,147 m). This run gives rev 3 its first audit there; it passes.

**Independence:** this run was a separate session from the v3.1 build and notes, but by the same model. Treat it as a careful self-check, not an independent review.

## Scores by criterion
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Consistency with established facts | 5 low | 15 / 20 |
| 2 | Geology and tectonic setting | 1 med | 15 / 20 |
| 3 | Geomorphology | 2 med, 1 low | 15 / 20 |
| 4 | Hydrology | 1 med, 2 low | 15 / 20 |
| 5 | Climate | none | 20 / 20 |
| | **Total** | **12** | **80 / 100** |

## Findings
- [ ] WG-SP-010 · low · Consistency · v3.1 departs from §3 in three places. Certainty: established (measured). → Owner questions Q1–Q3.
  - (a) §3 says the river runs down the floor's SE side. Across y 178–215 it now runs 53–73% of the way across the low ground from the NW edge (x 204–212), where v3 ran 78–83%.
  - (b) §3 has the river rising on the floor near (262, 278) and meandering between levees upstream. The head of the floor is now a 121.9 km² lake (bed down to ~806 m) with a delta.
  - (c) §3 has the trench dying out ~100 km above the gorge head. It now measures 33–42 m over the first 40 km, 27 m at 50 km, 13 m at 60 km and 5 m at 70 km, so it effectively ends at ~65–70 km.
  - patch: none in the height map. Update §3 once Rick answers Q1–Q3.
- [ ] WG-SP-011 · low · Consistency · The divide has a col at **1,506.4 m at (152.05, 70.05)**, 5.1 km east of the §3 saddle (1,510.0 m at (147.55, 67.75)), so the §3 saddle is no longer the lowest point. The col is identical in v3 rev 3, so it dates from the rev 3 rebuild of the lower southern rim. Certainty: established. → Owner question Q4. patch: raise the col by ≥5 m over a few cells, or move the saddle in §3.
- [ ] WG-SP-012 · low · Consistency · The old course doesn't behave as the notes and README say ("collects eastern tributaries… rejoins at the confluence"). Certainty: established (D8 routing).
  - The tilt and infill raised it by 5–13 m.
  - Its upper part (y ~203–226) now drains *north-east*. The 1,650–4,160 km² of eastern tributaries join the new course at (236.1, 225.8), ~4 km below the split.
  - Below y ~200 it carries ≤12 km² and is a chain of hollows.
  - Physically this is fine: tilting reverses floodplain drainage (*plausible*).
  - patch: reword it as "reversed in its upper reach; a dry chain of swamps below", or lower the old-course bed by ~10–13 m below y 200 if it should keep flowing SW.
- [ ] WG-SP-013 · low · Consistency · The sources disagree on how the lake stays deep. Certainty: plausible (the yields are assumed).
  - D013 and the README say "kept deep by subsidence keeping pace with infill". D015 says "larger at the breach, shrinking as its delta grows".
  - The numbers favour D015. At 200–500 t/km² a year from 6,987 km², the lake receives 0.9–2.3 million m³ a year. Over 15,000 years that is 14–35 km³, 1.5–3.7 times today's volume (9.6 km³).
  - Subsidence alone would need 8–19 mm a year over the lake. Rift border faults typically move ~1–5 mm a year (*plausible*), so that would be possible but unlikely.
  - The D015 version implies a lake of roughly 25–45 km³ at the breach, and a thick delta wedge north of today's shore.
  - patch: reword D013 #1 and the README assumption to "shrinking as its delta grows, with subsidence slowing the loss".
- [ ] WG-SP-014 · low · Consistency · The notes and maps disagree with each other in places. Certainty: established.
  - (a) The catalogue gives old shorelines "up to ~1,510 m". The selected features put them at ~1,100 m.
  - (b) The lake zoom map's subtitle says "deepest 210 m against the NE fault", but the map draws that fault 7–20 km east of the shore (see WG-SP-015). Lake-floor springs are placed "along the NE fault".
  - (c) Rock types says limestone solution "may have weakened the rim first". D015 makes the breach a landslide-dam failure. Both can hold, but the notes should say which caused the breach.
  - (d) [[Landscape Notes]] (v3) still has a 1,510 m lake ~490 m deep, a trench "still working back from the breach", and the river rising at (262, 278). This is expected while v3.1 is a draft. Listed so the update catches it.
  - patch: fix (a)–(c) in the notes. Hold (d) for the approved v3.1.
- [ ] WG-SP-015 · med · Geology · The lake isn't a fault-angle basin as built. Certainty: plausible.
  - The bed is a near-symmetric bowl: median bed slope 3.5°, 99th percentile 7°. The deepest point, 210 m at (252.7, 259.9), lies 3–6 km from both shores.
  - East of the lake, 5–17 km of flat floor and fan separate the shore from ground above 1,100 m, and 16–29 km from ground above 1,500 m.
  - Real half-graben lakes are deepest against the border fault, which rises as a steep wall from the lake bed (*established*). Lake Tanganyika (East Africa) and Lake Malawi (East Africa) are examples.
  - A hole in mid-plain with dry hanging-wall floor between it and the fault is possible but unlikely. It would need an intra-basin fault at the lake's east shore.
  - patch: name an intra-floor fault along the ESE shore, and move the deep axis to within ~1 km of it with a 15–30° wall (west side kept at 2–4°). Put the lake-floor and hot springs on that fault.
- [ ] WG-SP-016 · med · Geomorphology · The "NW tilt" is a groove that follows the drawn route. Certainty: established (from the build and the DEM).
  - The build lowers a Gaussian band (up to 6 m, σ 5 km) along the curving route and raises the east floor by up to 7 m. The floor west of the route is unchanged.
  - Cross-sections at y 187–215 show a ~10 km-wide trough with the new channel 8–11 m below the ground 4–7 km to *either* side. Ground on the NW side rises 10–15 m towards the NW edge.
  - Tectonic tilting is a broad, planar warp aligned with the faults (here ~N41°E). It can't follow a river's planform (*established*).
  - The river also ends up mid-floor rather than on the NW-tilted side.
  - patch: replace the band with a planar tilt about a N41°E hinge, ~0.3–0.6 m/km down to the NW between y ~165 and ~229, tapered at both ends. Then let the channel find the low side, or cut it there.
- [ ] WG-SP-017 · med · Geomorphology · The new course is barely meandering: sinuosity 1.13 about its line, wavelength ~4 km, amplitude ~0.5 km. Certainty: plausible.
  - The reach carries a mean flow of roughly 100–330 m³/s on a bed falling only ~0.08 m/km through lake silts and clays.
  - Meander wavelengths are ~10–14 channel widths (*established*). Bankfull widths of ~80–150 m for these flows (*plausible*) give ~1–2 km.
  - A fine-grained, low-gradient river like this is usually strongly sinuous (≥1.5), as §5.3 and the Landscape Notes ("highly sinuous") expect.
  - Low sinuosity is fine only if the avulsion is young (centuries to ~1,000 years) and its meanders haven't grown yet.
  - patch: wavelength 1.5–2.5 km and amplitude 0.6–1.0 km (sinuosity ~1.4–1.8), or state in the notes that the avulsion is young.
- [ ] WG-SP-018 · low · Geomorphology · The floor edits left many closed pits, where v3 had none.
  - Apart from the lake there are 1,177 closed depressions covering 91.5 km²: 227 deeper than 0.5 m, and 14 larger than 1 km² (55 km², the named backswamps). 89.8 km² are in the tilt band.
  - About 5 km of the main river sits in pits. They include a 1.2 km², 2.5 m-deep pit and a 4 km dead-flat bed at 954.0 m just above the gorge-head lip, at (177.6, 121.5).
  - The README lists only the lake and ~56 km² of backswamps.
  - Certainty: established.
  - patch: fill every depression except the lake and the named backswamps (priority flood with a small gradient), and keep the lip's bed falling.
- [ ] WG-SP-019 · med · Hydrology · The "stalled" trench has the long profile of an active one. Certainty: plausible.
  - About 48–64 km above the gorge head (y ~150–158), the bed rises 21 m in 16 km (1.3 m/km). That is ~3× the trench reach below (0.47 m/km) and ~15× the new course above (0.08 m/km), at almost the same drainage area (~23,200–23,600 km²).
  - Stream power on that step is ~25–30 W/m², against ~2 W/m² above (assuming a mean flow of ~330 m³/s and a width of ~150 m).
  - In weak lake sediments a step like this is a knickzone that keeps working upstream. That contradicts D013 #2 ("no longer deepening").
  - An aggrading fill would taper gently. It wouldn't end in a step.
  - The step is the toe of the infill ramp, which goes from no fill at 45 km to about half its full depth at 60 km.
  - patch: spread the infill so the bed slope falls steadily upstream with no reach above ~0.5 m/km (e.g. start the ramp at ~20 km and end it at ~100 km). Alternatively, say in D013 that a knickzone ~50–65 km up is still retreating.
- [ ] WG-SP-020 · low · Hydrology · The new course has no levees, and the Yazoo pattern is lost there. Certainty: established (measured).
  - Only 7% of bank samples are higher within 1 km of the channel than 2–4 km out.
  - Of the floor channels within 12 km of the new reach, 24% run within 30° of parallel to the river and 40% within 30° of perpendicular. v3 had 40% and 29% on the same y-range, and v2 had 35% and 25%.
  - §3 wants levees, backswamps and tributaries running alongside the river on the upper floor.
  - patch: add 2.5–3 m levees along the new course, and backswamp channels for the last 10–30 km above each large western tributary, as WG-SP-009 did in v3.
- [ ] WG-SP-021 · low · Hydrology · The breach flood can't have drained the lake "in days". Certainty: plausible.
  - Measured on the DEM, the lake at the ~1,100 m crest covers ~14,200 km² (~1,140 km³, mean 80 m over today's floor). Falling to ~1,030 m releases ~900 km³.
  - Through a breach no wider than the gorge (~1.2 km at 1,100 m), weir flow with ≤100–150 m of head gives peaks of order 0.3–1 million m³/s. The fall would take weeks to months, with the last metres slower.
  - Analogue: Lake Bonneville's flood (Utah and Idaho, USA, ~4,700 km³, peak ~1 million m³/s) lasted weeks to months.
  - Cutting the dam itself in days is fine. Giant gravel ripples are most likely where the flow expands at the foothill-gorge exit. Further out on the savanna they are *uncertain*.
  - patch: write "cut through the dam in days; the lake fell ~70–100 m over weeks to months".

## Verdict per area
- **Floor:** fine apart from the edits. Away from the tilt band the lake plain is unchanged from v3. The delta grades 1,017–1,040 m over ~9 km into the fan, which is reasonable. The "tilt" and channel are not tectonic in form (WG-SP-016, 017, 020), and the edits leave pits (WG-SP-018).
- **Remnant lake:** plausible as a remnant of the old lake. It has 121.9 km², a surface of 1,016.0 m, its deepest point at 210 m and a mean depth of 79 m, holding 9.6 km³. Its single outlet at (246.2, 246.3) is the only shore cell below 1,016.5 m. The water balance (inflow ~100 m³/s, net evaporation 2–4%) makes it fresh and always overflowing *(plausible)*. Its form needs a fault (WG-SP-015), and the story of how it stays deep needs one wording (WG-SP-013).
- **Trench and gorge:** the trench is 33–42 m over its first 40 km, and the lip holds at ~954 m. The funnel is unchanged from v3: 954 → 745 m over ~74 km of channel (~2.8 m/km along the bed) *(plausible)*. The profile reads as an active knickzone (WG-SP-019).
- **Vale mountain blocks:**
  - Median slope 27.7°, with a 95th percentile of 36.9° (the old 36° cap now shows only as a percentile edge, with no pile-up).
  - Hack's exponent is 0.53 over 1–5,000 km².
  - SW-block concavity θ = 0.54. Whole-vale θ is high (0.6–0.9) because the sediment-filled valley mouths enter the sample. That is a method effect, not a defect *(uncertain)*.
- **Lower southern rim (rev 3, first audit):** median slope 24.9°, 95th percentile 36.1° *(plausible)*. The new col is WG-SP-011.
- **Summits and saddle:** all six summit heights are exact. Their peaks sit 0.1–2.9 km from the §3 points, within the precision of positions read off the v7 map *(established)*. The saddle is WG-SP-011.
- **NW belt and plateau; along-strike ranges; SE face:**
  - θ = 0.45 (NW), 0.48 (NE), 0.46 (SW) and 0.49 (SE face); Hack's exponent outside the vale is 0.57.
  - Median slopes are 14.3° (NW belt, plateau included), 25.5° (NE), 19.8° (SW) and 30.5° (SE face and foothills).
  - On the SE face, slopes of 41–43° are 0.64 times as common as 39–41°, so there's no pile-up at the old limit.
  - All fine *(plausible)*, and unchanged from v3 rev 3.
- **Outlet gorge and dam site:** fine. The narrowest point is at (173.9, 69.0): bed 752 m, 1.3 km wide at 1,100 m, 0.9 km at 1,000 m. A landslide dam ~350 m high there is large but has real precedent: the Usoi dam (Tajikistan, 1911) is ~550–600 m high and still holds Lake Sarez *(established)*. Its volume, roughly 0.5–1 km³, is plausible. Behind it, the 1,100 m lake had no other way out, since the lowest divide is ~1,506 m.
- **Drainage network:** the catchment above B is 44,016 km² at the trunk cell at (174.95, 67.05). The README's 44,027.5 km² is the same within the choice of outlet cell. Areas are 6,995 km² at the lake outlet, 7,022 km² at the split and 21,616 km² at the rejoin, all as the README says. The old course and the Yazoo pattern are WG-SP-012 and WG-SP-020.
- **Climate consistency:** fine.
  - The rainfall field is unchanged and the lake's balance checks out.
  - *Closed phase:* at 1,100 m a lake of ~14,200 km² would lose a net 7–14 km³ a year (E − P of 0.5–1.0 m) against today's ~19 km³ outflow. So today's climate overflows it, and closure needs land runoff cut by roughly 25–60%. That fits a dry glacial phase *(plausible)*. Analogue: Lake Victoria (East Africa) stopped overflowing and largely dried late in the last glacial, then refilled about 15,000 years ago, when the African humid period began *(plausible; well documented)*.
  - *Chemistry:* tufa towers where calcium-rich limestone springs met an alkaline closed lake are what Mono Lake (California, USA) shows *(established)*. Placing them below the SW limestone is right.

## Geology and setting (criterion 2)
- The rift-in-a-range setting, the asymmetry and the bend stand as in the 2026-12-05 report.
- The locked rocks fit:
  - Basement is exposed where uplift is greatest.
  - Sandstone and limestone cover survives on the less-uplifted SW block and lower southern rim.
  - A cover band that dips away from the rift fits footwall tilting on the shoulders *(plausible)*.
- Diatomite needs dissolved silica. Weathering granite and gneiss supplies it, with no volcanic source needed *(plausible)*.
- With no volcanism, hot springs without geysers is the right call *(established)*.
- A segmented rift whose main fault switches sides between segments is common (East African rift basins) *(established)*. Only its expression in the DEM is at issue (WG-SP-016).

## Assumptions
- Sediment yield is 200–500 t/km² a year (D015's low end), at a bulk density of 1.5 t/m³. Yields at the notes' upper end (2,000) would make WG-SP-013 sharper, not different in kind.
- Typical rift border-fault slip is ~1–5 mm a year.
- Lake evaporation is 1.5–2.0 m a year, and rainfall on a large glacial-age lake ~1.0 m.
- Bankfull flow is 1–3 times the mean, and channel width scales roughly with the square root of discharge.
- The locked rock types and the lake history are owner decisions (D013, D015), not §3 facts. They were treated as the design being audited.
- The setting is tropical, the range is still rising and older than the Last Glacial Maximum, and the bedrock is crystalline (as in the 2026-12-05 report).

## Questions for the owner (would change §3; not applied)
1. **Q1 (WG-SP-010a).** Should §3 say the river runs down the middle of the floor between y ~165 and ~229, and returns to the SE side below?
2. **Q2 (WG-SP-010b).** Should §3 say the main river enters a remnant lake (surface 1,016 m) and leaves it at the south tip at ~(246, 246), in place of "rises near (262, 278)"?
3. **Q3 (WG-SP-010c, 019).** Should §3's trench die out at ~65–70 km (as built), or should the DEM keep a shallow trench to ~100 km?
4. **Q4 (WG-SP-011).** Should the lowest saddle stay at 1,510 m at (147.5, 67.7), with the 1,506 m col raised, or move to (152.1, 70.1)?

## Method (probes run on a workspace copy of the v3.1 draft and of v3 rev 3; originals unchanged)
- **Changes and routing:** a cell-by-cell diff against v3 rev 3, then priority-flood D8 routing (the build's `pf.c`) with filled surfaces.
- **Catchment and river:** the catchment above B; the trunk long profile, traced by maximum drainage area; trench depth to the lower rim, 4–7 km either side.
- **Floor:** row cross-sections at y 170–225; the old course traced downstream by D8.
- **Lake:** bathymetry, shore and outlet; the lake's volume and area against level (1,030–1,100 m); gorge widths at 900–1,200 m around the dam site.
- **Depressions:** closed depressions, by priority-flood fill.
- **Channels and slopes:**
  - Levee test: ground 0.3–1 km from the channel against 2–4 km out.
  - Tributary angles to the trunk, from 10-step D8 displacement.
  - Slope histograms by region; slope–area concavity (D8 receiver slope, channels draining 1–500 km²); Hack's law from the D8 longest upstream path.
- **Summits and maps:** summit maxima within 3 km; divide cols below 1,560 m. The feature maps and floor views were checked by eye against the DEM.
