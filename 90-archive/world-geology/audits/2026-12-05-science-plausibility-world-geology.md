---
type: report
cssclasses:
  - hq-report
auditor: science-plausibility
target: world-geology
rubric_version: 1.0
audit: full
phase: pilot
score: 85
max_score: 100
date: 2026-12-05
open_findings: 0
---

## Summary
This is the first run, so it's a full audit. It covers `Landscape Notes.md` (v2, 2026-12-05), the six `vale13_v2_*` maps, the v2 DEM (a workspace copy, as approved in [[2026-11-22-world-geology-approve-full-dem-audit]]) and its README, all against [[HANDOVER]] §3. The v1 DEM isn't in the vault, so v1 was judged only where v2 reproduces it (inside the divide, the two are identical apart from 58 cells).

**Verdict: believable, with fixable texture problems.**
- The setting, the hydrology and the climate hold up.
- The weak points are geomorphic artefacts of the build: slopes clipped at the limits, low channel concavity in the v2 ranges, and no glacial landforms on peaks that should have carried ice. There are also four small inconsistencies with §3.
- No finding is impossible.

**Independence:** this run was in the same session that wrote the notes and maps under audit. Treat it as a careful self-check, not an independent review.

## Outcome (2026-12-05)
All nine findings were accepted and fixed in height map v3, revision 2 ([[world-geology-D006-glaciation-and-v3]]). Verified on v3:
- 001: Rick set §3 to ~365 × 140 km.
- 002: A–A′ SE side now −190 / +130 / −210 m (was −260 / −90 / −420).
- 003: trench 43 / 38 / 27 / 18 / 10 m at 2 / 40 / 60 / 80 / 100 km.
- 004: README, levees, rim figures and the 3,480 m point corrected.
- 005: outer median slopes 25.7–28.6°, no pile-up at the old limits. The divide band outside is 20° against 22° inside (v2: 28–31°). Cells steeper than 60° fell from 22,711 to ~3,300.
- 006: concavity θ 0.43–0.49 outside the vale and 0.42 in the SW block.
- 007: 6 cirques.
- 008: saddle-valley straightness 0.86.
- 009: six large tributaries run 10–28 km alongside the river.
- Catchment 44,023 km².

A `diff` audit on v3 would rescore.

## Scores by criterion
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Consistency with established facts | 4 low | 15 / 20 |
| 2 | Geology and tectonic setting | none | 20 / 20 |
| 3 | Geomorphology | 3 med, 1 low | 10 / 20 |
| 4 | Hydrology | 1 low | 20 / 20 |
| 5 | Climate | none | 20 / 20 |
| | **Total** | **9** | **85 / 100** |

## Findings
- [x] WG-SP-001 · low · Consistency · The size in §3 ("~290 km long by 70–90 km wide inside the divide", axis ~47°) matches no measure on the DEM. The catchment's principal axis is N41.5°E, ~365 km long and ~140 km wide (median). The floor north of y 120 is ~205 × ~90 km. Certainty: established (measured). → Owner question Q1. patch: state which measure §3 means, then quote that one in the notes.
- [x] WG-SP-002 · low · Consistency · Section A–A′ on the SE side is 300–860 m below the v7 drawn profile: median −260 m at 160–175 km and −423 m at 182–191 km (confirms §5.1). On section C the DEM river lies 7.8 km SE of the drawn river (71.8 km against 64.0 km along C), and the floor is ~16 m higher. Certainty: established. → patch: first check the A′ end of the section line in `secdef.py` (303, 123.2). If the line is right, raise SE-flank relief within ~15 km of A′ by ×1.2–1.3 through the existing residual field.
- [x] WG-SP-003 · low · Consistency · The trench is deeper and longer than §3 says. On the DEM it's ~42–54 m over the first 40 km above the gorge head, ~30–40 m at 60–100 km, and dies out at ~110–120 km. §3 has ~40 m, dying out by ~100 km. Certainty: established (measured to the lower, NW rim). → patch: in the floor model, cut trench depth by ~10 m and end the die-out at 100 km upstream of the gorge head.
- [x] WG-SP-004 · low · Consistency · Four small mismatches between the notes or README and the DEM. Certainty: established.
  - (a) The v2 README says no height outside the vale exceeds 4,000 m. The DEM has 4,352 m and 4,162 m within 3 km outside the divide, on the outer slopes of the NE-block summits.
  - (b) The notes give levees of 3–4 m; the build uses +2.5 m (§4).
  - (c) A point of 3,480 m at (75.4, 81.3), 4.9 km from the named 3,470 m summit, makes 3,470 m not the SW block's highest point.
  - (d) The notes call the lower southern rim "mostly ~1,500–2,300 m". The DEM divide there is 1,680–2,720 m (10th–90th percentile), median 2,140 m, maximum 3,025 m.
  - → patch: README: "…exceeds 4,000 m more than 3 km from the divide". Notes: levees 2–3 m and rim 1,700–2,700 m. Lower the 3,480 m point by ≥15 m, or see owner question Q2.
- [x] WG-SP-005 · med · Geomorphology · Hillslope angles pile up at the build's slope limits, leaving a texture seam at the divide. Certainty: plausible.
  - Outside the vale, the 95th percentile is 42–44°, and slopes of 41–43° are 2.0× (SE face), 1.6× (SW ranges) and 1.3× (NE ranges) as common as 39–41°.
  - The SE face and foothills have a median slope of 35.7°.
  - Inside the vale, the 95th percentile is capped at 36–37°. So within 10 km of the divide, the outer slopes average 28–31° against 21–24° inside.
  - In real ranges, slope frequency falls off smoothly above ~35° (*established*: threshold hillslopes). A whole face with a median of ~36° needs strong crystalline rock and fast uplift (as in the Himalayan front, Nepal).
  - → patch: replace the hard 42° clip with a soft taper above 35° (diffuse the cells above 35°). Aim for an outer-range median of ~25–28° and an SE-face median of ≤30°.
- [x] WG-SP-006 · med · Geomorphology · Channel concavity in the v2 ranges is low. The slope–area index θ is 0.14–0.20 (NW belt 0.14, NE 0.18, SW 0.20, SE face 0.19), against 0.35–0.6 typical of eroding ranges (*established*). The vale gives 0.35, but the SW block only 0.27. The likely cause is the relief rescaling, the added noise and the model not reaching steady state (§4 v2). Certainty: plausible, because slope–area on a 100 m D8 grid biases θ low. → patch: limit the rescale ratio to 0.8–1.25 (now 0.35–2.5), run `lem.py` for ≥200 steps, and leave noise off channels draining >1 km².
- [x] WG-SP-007 · med · Geomorphology · There are no glacial landforms, yet ~230 km² of the vale (1,000 km² of the map) lies above 3,800 m. A tropical range reaching 4,360 m would very likely have carried glaciers at the Last Glacial Maximum, with the snowline then at ~3,500–4,000 m. Analogue: the Bale Mountains (Ethiopia, 4,377 m) held an ice cap at the LGM. Certainty: plausible. Assumption: a tropical setting and a range older than ~30,000 years. **If glacial times were arid here, the verdict becomes fine.** → patch: carve 5–10 cirques of 1–2 km into the valley heads above ~3,700 m on the NE block and the highest NW-flank summits, or give the reason in the notes (owner question Q3).
- [x] WG-SP-008 · low · Geomorphology · The valley carved to the 1,510 m saddle is too straight. On the vale side, its first 8 km have a straightness ratio of 0.90–0.94 (hand-carved, §5.5); the other valleys show no such runs (D8 straight runs ≥3 km are ≤1% of mountain channels). Certainty: uncertain, since real headwater straightness varies. → patch: add 1–2 bends of ~0.5–1 km amplitude to the carved axis.
- [x] WG-SP-009 · low · Hydrology · The Yazoo pattern in §3 is only partly realised. Of the floor channels draining 10–1,000 km², 35% run within 30° of parallel to the main river and 25% within 30° of perpendicular. Many tributaries cut straight across to it, which the levees should prevent. Certainty: plausible. → patch: raise the levees to 3 m and carve a backswamp channel parallel to the river for the last 10–30 km above each large tributary's junction.

## Verdict per area
- **Floor:** fine. The lake plain sits at 995–1,050 m (65% of the floor north of y 120 is below 1,050 m). Fan toes and a spring line are consistent. Down-valley the floor slopes ~0.4 m/km; along the channel it is 0.11 m/km in the upper reach, 0.34 in the middle and 0.49 in the lower reach. That convex-up profile is what knickpoint retreat from the breach should give *(plausible)*.
- **Trench and gorge:** fine physically. The trench is deeper and longer than §3 (WG-SP-003). The funnel falls ~3.2–3.3 m/km over ~50 km straight-line, 955 → 745 m. A 600 m³/s river on that gradient gives a stream power of roughly 100 W/m² for a ~200 m channel, which suits a bedrock reach *(plausible)*.
- **Vale mountain blocks:** fine in form. Hypsometric integrals are 0.37–0.53, Hack exponents 0.52–0.54, and the valley-spacing ratio W/S is ~2.4–2.7 (NW) and ~2.2–2.8 (SE), against Hovius's ~2 *(plausible)*. Concavity is 0.35 (WG-SP-006 for the SW block). Slopes are capped at 36° (WG-SP-005).
- **Summits and saddle:** heights and positions match §3 exactly (4,360 / 4,080 / 3,950 / 3,920 / 3,490 / 3,470 m; saddle 1,510 m at (147.55, 67.75)). Five of the six summits stand 90–510 m above everything 4–8 km away (the 3,470 m summit doesn't; see WG-SP-004c) and are anisotropic (ring spread 190–450 m at 3 km), so they aren't obvious cones. See WG-SP-004c and WG-SP-008.
- **NW belt and plateau:** fine. Median elevation 1,576 m, hypsometric integral 0.21, low slopes. Concavity is low (WG-SP-006).
- **Along-strike ranges:** plausible in setting. The 95th-percentile slopes of 42–43° are capped (WG-SP-005) and concavity is low (WG-SP-006). More than 3 km from the divide, nothing exceeds 4,000 m.
- **SE face, foothills and savanna:** in setting, a 10–20 km fault-bounded face dropping ~2,800 m is plausible (Sierra Nevada east face above Owens Valley, California, USA). In texture it's too steep (WG-SP-005). The SE savanna is at ~585–600 m (10th–90th percentile).
- **Outlet gorge:** fine. It falls 745 → 650 m over ~21–26 km below B (~4 m/km). A river crossing a foothill belt needs to be antecedent or superimposed (older than the foothills, or let down onto them), which is plausible for a range still rising *(plausible)*.
- **Drainage network:** fine. The DEM catchment above B is 44,008 km² against 45,000 km² drawn, with an overlap (IoU) of 0.978. The largest mismatches are 75–126 km² slivers along the divide. Nothing outside drains in. D8 straight runs are ≤2–3% even on the floor and savanna. The river runs on the SE side of the floor throughout, as §3 says. See WG-SP-009.
- **Climate consistency:** fine.
  - The floor rain shadow (850–1,250 mm) and the wetter NW inner slopes fit southerlies crossing a 3,400–3,900 m SE crest, with some air coming in through the gorge funnel.
  - The runoff ratio of 0.28 fits a Budyko balance with catchment potential evaporation of ~1,300 mm, a dryness ratio of ~0.9 and the Fu parameter ω ≈ 3. Analogue: the upper Blue Nile in Ethiopia, at ~0.2 *(plausible)*.
  - The outer faces' 200–300 m³/s needs a runoff ratio of 0.4–0.6 on ~7,400 km² at ~2,100 mm, which is plausible for steep, wet slopes.
  - Re-check for v2 (§5.9): the new ranges lie along strike and NW, not across the moist southerly path to the vale or the gorge, so the rainfall map still holds *(plausible)*.

## Geology and setting (criterion 2, no findings)
- An enclosed rift basin inside an uplifted belt, drained through a gorge at one end, with a former lake that overflowed, has a close real analogue. The San Luis Valley (Rio Grande rift, Colorado, USA) is an intermontane rift basin ~200 km long and up to ~80 km wide. The Sangre de Cristo Range (to ~4,370 m) rises on one side. Its former Lake Alamosa overtopped and drained south through a gorge *(established)*.
- Rift-floor relief of ~3,300 m is high but has real precedent: the Rwenzori (Uganda/DR Congo, 5,109 m) rises beside the Albertine rift floor at ~600–700 m.
- The NW–SE asymmetry, a 1,500–2,000 m plateau against 600–700 m savanna, fits a regionally tilted surface *(plausible)*.
- The bend along the vale fits a change in fault trend, or a releasing bend *(plausible)*.

## Assumptions
- The setting is extensional (a rift) inside a range that is still rising. If instead the range were old and tectonically dead, the gorge's antecedence and the glacial question (WG-SP-007) would change in kind.
- Latitude is in the tropics, with an Earth-like monsoon (from the notes).
- The bedrock is crystalline or hard enough to stand steep. Weak sediments would make WG-SP-005 more serious.
- The range is older than the Last Glacial Maximum (~20,000 years).
- Potential evaporation is ~1,600–1,800 mm a year on the floor and ~1,000–1,200 mm in the mountains (assumed for the water balance).

## Questions for the owner (would change §3; not applied)
1. **Q1 (WG-SP-001).** What does "290 × 70–90 km inside the divide" measure? Should §3 read ~365 × 140 km (ridge to ridge) or ~205 × 90 km (floor)?
2. **Q2 (WG-SP-004c).** Should the 3,470 m summit stay the SW block's highest point (lower the nearby 3,480 m point), or move to (75.4, 81.3) at 3,480 m?
3. **Q3 (WG-SP-007).** Was the region glaciated in colder times? Yes means adding cirques; no needs a stated reason, such as arid glacial periods.
4. **Q4 (WG-SP-003).** Should the trench figures in §3 be ~50 m at the gorge head, dying out at ~115 km, to match the DEM, or should the DEM be cut back to ~40 m and ~100 km?

## Method (probes run on a workspace copy of the v2 DEM; original unchanged)
Catchment above B by D8 routing and its overlap with the drawn mask; long profile of the main river; trench depth measured to the lower (NW) rim; section A–F differences from the digitised v7 profiles; slope histograms by region; hypsometric integrals; median slope against binned drainage area (channels draining 1–500 km²) for concavity; Hack's law fit over 1–5,000 km²; valley outlets at the floor edge for the spacing ratio; D8 straight runs ≥3 km; ring profiles around the summits; straightness of the saddle valleys; area above set heights; the outer-face water balance from the redrawn rainfall field.
