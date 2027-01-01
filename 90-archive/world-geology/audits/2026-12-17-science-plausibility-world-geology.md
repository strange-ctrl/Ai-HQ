---
type: report
cssclasses:
  - hq-report
auditor: science-plausibility
target: world-geology
rubric_version: 1.0
audit: diff
phase: v4 (current)
score: 90
max_score: 100
date: 2026-12-17
open_findings: 4
---

## Summary
A **diff audit** ([[world-geology-D021-p3-s0-inputs]]) of what changed since the 2026-12-12 report:
- the v4 rewrite of [[Landscape Notes]];
- height map v4 in `Mapping/current-v4/dem/`, named in [[world-geology-D020-v4-promoted]]: `vale13_range_heightmap_v4_metres.tif`, a workspace copy (decoded sha256 `4faf59d7…4815f3b3`, matching its README), and the README;
- the v4 maps in `Mapping/current-v4/maps/`;
- [[HANDOVER]] §3 (Q1–Q3 wording and D017's trench note).

It also checks the status of WG-SP-010–021. Decisions D016–D021 were read for context. Build scripts were not audited. The existing probes (`probe.py`, `s3_extra.py`) were run on the copy.

**Verdict: all twelve earlier findings are fixed or settled. v4 is a believable landscape.**
- The lake now sits against its fault.
- The tilt is planar.
- The river meanders between levees.
- The trench profile is smooth.
- The pits are gone.
- What remains is one shape problem and three wording mismatches:
  - The lake's deepest part is a V at the fault foot, with no flat basin floor (WG-SP-025, med).
  - The trench is ~30 m deep at the gorge head, against §3's ~40 m (WG-SP-022).
  - The notes give the wrong lake size (WG-SP-023).
  - The notes give the wrong slope figures and the wrong A–A′ fit (WG-SP-024).
- Nothing is impossible.

**Independence:** this run was a separate session from the v4 build and notes, but by the same model. Treat it as a careful self-check, not an independent review.

## Scores by criterion
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Consistency with established facts | 3 low | 15 / 20 |
| 2 | Geology and tectonic setting | none | 20 / 20 |
| 3 | Geomorphology | 1 med | 15 / 20 |
| 4 | Hydrology | none | 20 / 20 |
| 5 | Climate | none | 20 / 20 |
| | **Total** | **4** | **90 / 100** |

## Status of earlier findings (2026-12-12, all accepted into v4 by [[world-geology-D016-v4-scope]])
| ID | Status on v4 | Evidence |
|---|---|---|
| WG-SP-010 | Resolved | §3 now has the Q1–Q3 wording. The river sits 56–64% of the way across at y 195–225, then 71% at y 187 and 88% at y 178. A residual §3 mismatch is in WG-SP-022 (trench depth). |
| WG-SP-011 | Resolved | The col reads 1,515.5 m at (152.1, 70.0). The saddle, 1,510.0 m at (147.6, 67.7), is lowest. |
| WG-SP-012 | Resolved | Above y ~179 the old course drains NE to the split (tracers from (240.6, 218.9) and (233.1, 203.1) join at (240.4, 228.7)). The notes reword it as agreed. |
| WG-SP-013 | Resolved | The notes say "shrinking as its delta grows, with subsidence slowing the loss". |
| WG-SP-014 | Resolved | (a) shorelines up to ~1,100 m; (b) the map 11 subtitle says "0.4 km from the lake fault"; (c) the breach is a landslide dam; (d) the notes are rewritten. |
| WG-SP-015 | Resolved in plan form | The deepest point, 215 m, lies 0.43 km from the ESE shore. The ESE wall has p90 25.2°; the WNW side p90 3.5°. The footwall stands 17–47 m above the lake within 1 km. Bed shape: WG-SP-025. |
| WG-SP-016 | Resolved | See "Floor" under the verdicts below. |
| WG-SP-017 | Resolved | Sinuosity 1.49 about an 8 km axis; λ 2.31 km (p10–p90 1.4–4.2 km); bend CV 0.54/0.55. |
| WG-SP-018 | Resolved | One unkept one-cell hollow, at (254.6, 265.3), accepted in D018. No trunk cells sit in pits. |
| WG-SP-019 | Settled by D017 | The bed is smooth and concave: 0.99, 0.86, 0.73, 0.60, 0.56, 0.48, 0.42, 0.23, then 0.07 m/km by 10 km band, with no step. The steepest 4 km reach is 1.08 m/km, at the lip. |
| WG-SP-020 | Resolved | Levees: near minus far 1.48 m, with 69% of samples over 0.5 m. Yazoo: 45% of floor tributary reaches run within 30° of parallel, 24% near perpendicular. |
| WG-SP-021 | Resolved | The notes say "cut through the dam in days; the lake fell ~70–100 m over weeks to months". |

Owner questions Q1–Q4 of 2026-12-12 were answered (D016 S0, D018) and applied to §3 (D020).

## Findings
- [ ] WG-SP-022 · low · Consistency · The trench is shallower than §3 says. Certainty: established (measured). → Owner question Q5.
  - §3 says "about 40 m deep at the gorge head". Height map v4 measures 30.2 m at 2 km, 33.2 m at 10 km and 26.6 m at 20 km above the gorge head.
  - It dies out at ~70 km (3.1 m), as §3 says.
  - Map 16 (section C–C′) shows the same gap. Read off the map: the v4 floor stands ~10–15 m above the v7 drawn floor, and the channel is ~25 m shallower than the drawn low.
  - The bed is pinned at the 954 m bedrock lip. Deepening the trench would mean raising the floor by ~7–10 m near the gorge head.
  - The notes (Open questions 6) and D020 already list it as open.
  - patch: change §3 to "about 30 m deep at the gorge head" (no height-map change). Or raise the floor surface by ~7–10 m over the lowest ~15 km, tapering out by ~30 km.
- [ ] WG-SP-023 · low · Consistency · The notes misstate the lake's size, and the feature maps still say "draft". Certainty: established (measured).
  - The notes say the lake is at "x ~245–274, y ~245–266, ~28 km long and up to ~10 km wide".
  - On v4 it spans x 244.6–259.5 and y 244.7–266.0. It is 23.9 km long along N41°E and at most 7.6 km wide.
  - Area (123.5 km²), depth and volume are right.
  - Maps 11, 12 and 13 (the full PNGs checked) are still subtitled "v4 draft — zoomed map. Not final: for review." This is a label, not a science matter.
  - patch: in the notes, write "x ~245–260, ~24 km long and up to ~7.5 km wide". Drop the draft line from the subtitles of maps 10–15 at the next render.
- [ ] WG-SP-024 · low · Consistency · The notes' slope figures and the A–A′ fit don't match v4. Certainty: established for slopes (measured); plausible for A–A′ (read off map 16).
  - **Rim slopes.** The notes say the rim's valley sides are "mostly 15–25°, reaching about 30° on the steepest ground".
    - Measured on the mountains inside the catchment (above 1,200 m), the median is 29.4° at 50 m (26.6° averaged to 100 m). The interquartile range is 20–35° (17–33° at 100 m), and p90 is 39°.
    - Only 20–23% of the ground lies at 15–25°.
  - **Along-strike ranges.** The notes say "mostly 25–27°". The median is 31° at 50 m (28° at 100 m).
  - **The slopes themselves are plausible.** Medians of ~27–31° sit at the threshold-hillslope range of steep, actively uplifting ranges.
  - **A–A′.** Open question 5 says A–A′'s SE side is "within about ±200 m" of the v7 drawing. Map 16 shows v4 roughly 500–850 m below the drawing at ~170–190 km along the section. That looks like the range front sitting ~4–5 km further SE (HANDOVER §5.1).
  - patch: in the notes, write "mostly 20–35°, median ~27–29°" for the rim and "~28–31°" along strike. For A–A′, write "up to ~500–800 m below the drawing at 170–190 km, largely a range-front offset" (or measure it from `data/prof_A.npy`).
- [ ] WG-SP-025 · med · Geomorphology · The lake bed is a straight ramp into a V-shaped deep at the fault foot, with no flat basin floor. Certainty: plausible.
  - **The profile.** Across the deepest point at (252.3, 255.6), the bed falls at a near-constant ~38 m/km (~2°) from the WNW shore to 801 m, then climbs the 25° wall to the shore.
  - **No flat floor.** The deepest 9.3 km² (more than 180 m deep) has slopes of p10 1.6° and p50 2.0°. Only 2.7 km² is deeper than 200 m, and 0.5 km² deeper than 210 m.
  - **Real lakes have one.** Sediment-fed half-graben lakes have a flat basin plain at the foot of the border fault. Gravity flows and settling mud pond in the deepest axis *(established)*. Examples are Lake Malawi and Lake Tanganyika (East Africa) and Lake Baikal (Russia).
  - **The inflow says so too.** The notes' own sediment input is 0.9–2.3 million m³ a year, ~14–35 km³ over 15,000 years. Even a few per cent of that reaching the axis would leave a fill tens of metres thick there.
  - **Conditions for the V.** Keeping a V for 15,000 years needs almost no sediment to reach the axis, or fault slip at the axis outpacing deep-water fill (≳ several mm a year).
  - patch: flatten the deepest axis into a basin plain 1–2 km wide at ~200 m depth, with the bed at ≤0.5° at the foot of the wall. Keep the 25° wall and the WNW ramp. The volume falls by well under 0.1 km³. Quote the maximum depth as ~200 m.

## Verdict per area
- **Floor:** fine.
  - The tilt is now planar. Across-floor profiles at u −18 to +6 km along the N41°E axis show the NW floor flat to slightly dished, at 1,008–1,012 m. It no longer rises 10–15 m towards the NW edge, and the SE side rises ~0.4 m/km to the fans.
  - Ground 4–7 km either side of the new course stands 4.1–6.0 m above its bed (v3.1: 8–11 m). That is a bankfull channel in its levee belt, not a groove.
  - A river left mid-floor on a cross-slope ~5 times its down-valley slope is perched and prone to avulsion NW. The notes say so, and §3 now fixes the course *(plausible)*.
  - The backswamp channels draining the tilted NW floor down-valley to the river fit a Yazoo pattern.
- **Remnant lake:**
  - The setting is right, a half-graben lake against its fault. Measured: 1,016.07 m surface, 123.5 km², 215.1 m deepest, 92 m mean depth, 11.37 km³. The lake catchment is 6,995.6 km².
  - Two eastern streams at y ~250–256 run SW along the footwall and bypass the lake (map 11). Back-tilted footwalls divert drainage this way *(plausible)*.
  - The bed shape is WG-SP-025.
- **Trench and gorge:**
  - The bed is smooth and concave down to the 954 m lip.
  - The lowest ~45 km run at 0.6–1.0 m/km at a stream power of ~20–30 W/m² (mean flow ~330 m³/s, width ~150 m, both assumed). They hold only if armoured or floored by bedrock within ~30 m of the floor. That is §3's wording now (D017). It fits the diatomite and granite exposures in the notes *(plausible)*.
  - Depth: WG-SP-022.
  - The funnel is unchanged.
- **High stand:**
  - Recomputed on v4: at 1,100 m the lake covers 14,229 km² and holds 1,173 km³ (mean 82 m); at 1,030 m, 10,269 km² and 284 km³. So ~890 km³ was released.
  - The notes' 14,200 km², ~1,140 km³ and ~900 km³ agree within 3%.
- **Vale mountain blocks (50 m detail pass):**
  - Concavity θ = 0.50 (A 1–300 km²).
  - Hack's law: h 0.48, c 2.67.
  - 6.3 km² of the catchment is steeper than 60° (cirque headwalls and cliffs).
  - The hypsometric integral of the whole catchment is 0.30, with 32% below 1,100 m (the sediment-filled floor).
  - All plausible *(plausible)*. Slope wording: WG-SP-024.
- **Summits and saddle:** all six summit heights are exact. The saddle is lowest by 5.5 m.
- **NW belt, along-strike ranges, SE face:** fine. They are unchanged in kind, with medians of 22.6°, 31.4° and 30.0° at 50 m.
- **Outlet gorge and dam site:** unchanged, and fine. Map 13 places the gravel ripples beyond the foothill-gorge exit, as recommended.
- **Drainage network:**
  - The catchment above B is 44,016.2 km² (the HANDOVER §5.10 range is 43,300–44,500).
  - The divide swaps of D018 are high headwater patches, with none near B, the saddle or the floor. They don't change a science verdict.
  - **Deferred to the uniformity audit** (none changes a verdict):
    - straight floor tributaries and backswamp channels (maps 3, 12, 19);
    - the E–W channel at y 220;
    - the polygonal outline of the NW dish;
    - parallel straight streams on the savanna.
- **Climate consistency:**
  - The rainfall field is unchanged. The rebuilt forced-uplift model (D019) gives 751 mm against the 1,442 mm mapped. The notes keep the 2026-12-05 convective explanation *(assumed)*.
  - The lake balance is as audited on 2026-12-12.
  - Fine.

## Geology and setting (criterion 2)
- The fault segments that switch sides now show in the terrain:
  - The NE segment's main fault is on the ESE side, with the lake hanging wall tilted towards it.
  - The middle segment tilts the floor NW.
  - Segmented rifts with alternating polarity are common in East Africa *(established)*.
- The 24 km lake fault, trending N41°E and down to the WNW, has a footwall standing 17–47 m above the lake. Some footwall uplift is expected on a fault with this throw *(plausible)*.
- Hot springs without geysers, silica-bearing springs from basement, and no volcanism all stand as on 2026-12-12.

## Assumptions
- Sediment yield is 200–500 t/km² a year, at 1.5 t/m³ (as on 2026-12-12).
- Mean flow in the trench is ~330 m³/s, with a bankfull width of ~150 m.
- Bedrock lies within ~30 m of the floor along the lowest ~45 km of trench. If it doesn't, those reaches would still be incising: a med finding, not fine.
- The setting is tropical, the range is still rising and older than the Last Glacial Maximum, and the bedrock is crystalline (unchanged).

## Questions for the owner (would change §3; not applied)
1. **Q5 (WG-SP-022).** Should §3 say the trench is about 30 m deep at the gorge head, or should the height map be raised to give ~40 m?

## Method (on a workspace copy; the original was unchanged)
- **Decoded hash:** checked against the README (`4faf59d7…`).
- **Probes:** `probe.py --cell 0.05 --keep` (the kept-swamps mask) and `s3_extra.py --cell 0.05`. Every number matches the README and S3 results.
- **Own checks:**
  - across-floor profiles in a N41°E frame;
  - lake bathymetry: profiles, depth–area and slope of the deepest cells, and planform extent;
  - lake volume and area at 1,030 and 1,100 m;
  - regional slope percentiles at 50 m and averaged to 100 m;
  - the catchment's hypsometric integral.
- **Maps checked by eye:**
  - 3, 11, 12, 13, 16 and 19 (full files);
  - 14 (preview).
- **Not done:**
  - Maps 1, 2, 4–10, 15, 17 and 18 were not inspected individually.
  - The 16-bit PNG in `dem/` was not decoded or compared with the TIFF.
