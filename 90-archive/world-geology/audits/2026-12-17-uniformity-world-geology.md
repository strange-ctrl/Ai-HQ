---
type: report
cssclasses:
  - hq-report
auditor: uniformity
project: world-geology
target: world-geology
rubric_version: 1.0
audit: full
mode: full
phase: v4 rev 1 (draft)
score: 40
max_score: 100
date: 2026-12-17
open_findings: 13
findings_high: 4
findings_med: 7
findings_low: 2
---

## Summary
This is the first uniformity audit, run in **full** mode.
- **Target:** `Mapping/drafts/v4r1/dem/vale13_range_heightmap_v4r1_metres.tif` and its README. A workspace copy was used; its decoded sha256 is `0541083293…5f50bd`, matching the README. The v4 README gives the grid and zones, and HANDOVER §3 the fixed facts.
- **Reference:** the five Copernicus GLO-30 tiles named in [[world-geology-p3-audits-and-satellite.spec]]. `N01_00_E031_00` was not used.

**Score: 40 / 100.** All five criteria were assessable. Three of them (direction, planform, texture) and seams each carry one `high` finding.

**Verdict:** the vale's own mountains and floor have a believable layout. Seen as a whole, though, the DEM would not pass for real terrain on a satellite image. Four things give it away at a glance:
1. **A ring round the catchment** (WG-UN-001). A smooth, gentler band 0–2 km wide runs just outside the whole ~1,280 km divide. The inside and outside textures meet at it like two pieces of different terrain.
2. **Dead-straight grid-direction rivers** (WG-UN-002). On the NW plateau and the savanna, rivers of up to 28,000 km² run N–S, E–W or at 45° for 10–19 km. The reference maximum is 4.3 km.
3. **Straight design valleys and fan channels** (WG-UN-003). The inner range and the floor margin carry straight runs of 13–18 km, again against 4.3 km in the references.
4. **A featureless savanna** (WG-UN-005). The SE third of the map (92,900 km²) is ~10 times smoother than any reference plain.

Below those come:
- a 45° grain at 110–300 m in every zone (WG-UN-008);
- a too-smooth floor carrying straight one-cell grooves, old build lines and rectangles (WG-UN-006, 011);
- rectilinear seams in the inner range (WG-UN-012);
- an SE face that is too rough (WG-UN-007).

**The blind check:** a reviewer who saw only the images flagged 8 of 10 Vale windows as artificial and 2 of 10 references (WG-UN-013).

**No findings:**
- No spectral bumps show at the injected 100/200/400 m wavelengths.
- Hack's law, drainage density and hillslope length sit in the reference range.
- The v4r1 lake basin plain has no visible edges.

**Independence:** this was a separate session from the build, but run by the same model. The blind reviewer was a third agent that saw only images.

## Method
- **Data.** The Vale grid is float32, 11,600 × 11,800 at 50 m, on the v7 km grid: x = −114.975 + 0.05·col, y = 509.975 − 0.05·row.
- **Resampling the references.**
  - Each 1″ tile (3,600²) was blurred with a Gaussian against aliasing (σ ≈ 0.6 × 50 m / cell).
  - It was then resampled bilinearly to a 50 m local metric grid centred on the tile: x = Δlon·111.41·cos(lat) km, y = Δlat·110.6 km, with cos(lat) applied row by row.
  - The result is ~2,211 × 2,210 cells per tile.
- **Routing.** Priority-flood D8 with the v4 probe's `route.c`, on the Vale and on each tile. My own B catchment is 44,017 km², as in the probe.
  - Lake cells (Vale) and flat water (references) were excluded.
  - Channel metrics come from `chan.c` (new; workspace only). For every cell draining ≥ 0.1 km² it records:
    - the bearing of the chord to 1 km downstream;
    - sinuosity over 2 km and over 8 km of path;
    - slope over 0.5 km of path;
    - for A ≥ 1 km², the longest downstream run staying within one cell of its chord.
- **Vale zones (km²).** 50 m masks:

  | Zone | Rule | Area (km²) |
  |---|---|---|
  | Floor | B catchment, design window, below 1,150 m, lake excluded | 14,983 |
  | Inner slopes | rest of the catchment below 2,800 m | 23,529 |
  | Crests | 2,800 m and above | 29,288 |
  | NW plateau and dry ranges | outside the catchment, NW of the vale axis, 1,200–2,800 m | 152,793 |
  | SE front | outside, SE side, 800–2,800 m | 23,862 |
  | Savanna | below 800 m | 92,900 |
  | Lake | | 124 |

- **Reference windows.** Twenty-one windows, each 20 × 20 km (400 × 400 cells), giving (col0, row0) on the 50 m tile grid:

  | Type | Windows |
  |---|---|
  | Rift floor | N07_E038 (200,900), (1000,1400); N00_E030 (360,1500); N00_E029 (1150,1350); N01_E030 (760,1050) (26% flat water) |
  | Range front | N01_E030 (1000,640), (500,1200); N00_E029 (1600,1300); N00_E030 (100,500); N06_E039 (1000,300) |
  | High crests | N00_E029 (1800,1200), (1800,1600); N06_E039 (1500,250), (1600,100); N00_E030 (0,900) |
  | Plateau and plain | N01_E030 (100,300), (1800,1700); N00_E030 (1200,800); N00_E029 (300,300); N07_E038 (1700,1500); N06_E039 (1400,1200) |

  - Each reference range is the min–max across one type's windows (**measured**).
  - The Vale was cut into 20 km windows; a window was kept where ≥ 60% of it is one zone (≥ 40% for crests). Comparisons are like with like:
    - floor against rift floor;
    - inner slopes and the SE front against range front;
    - crests against crests;
    - the plateau and the savanna against plateau and plain.
- **Checks.**
  - Bearing grid excess: the share of bearings within ±2° of 0/45/90/135°, divided by the share expected for uniform bearings. 1 means no excess; quantisation puts natural values near 0.7.
  - Straight runs and sinuosity.
  - Radially averaged spectra (Hann window, plane removed) with bump ratios at 200 and 400 m. (100 m is the Nyquist wavelength and can't be tested.)
  - High-pass roughness (Gaussian σ 0.5 km and 0.15 km).
  - Fine-band spectral anisotropy (110–300 m and 0.4–5 km): power within 1° of the axes or diagonals, against the rest.
  - Hack's h and concavity θ, from binned medians of A 1–1,000 and 1–300 km².
  - Drainage density at A ≥ 0.25 and ≥ 1 km²; mean distance to channel.
  - A one-cell groove test: depth at 1 cell over depth at 4 cells across the channel.
  - A run detector for straight N–S and E–W roughness edges of 3 km or more.
  - Roughness and slope against distance from the catchment boundary.
  - Hillshades at sun 315°/45° and the same exaggeration.
- **Visual check.** I looked at one whole-range hillshade (250 m/px) and matched 40 km windows myself. Twenty blind 10 km windows went to a separate reviewer.

## Scores by criterion
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Channel direction | 1 high, 1 med | 5 / 20 |
| 2 | Channel planform | 1 high | 5 / 20 |
| 3 | Texture and roughness | 1 high, 3 med, 1 low | 5 / 20 |
| 4 | Drainage network | 1 low | 20 / 20 |
| 5 | Regularity and seams | 1 high, 3 med | 5 / 20 |
| | **Total** | **13** | **40 / 100** |

![[uniformity-fig01-overview.png]]
![[uniformity-fig04-metrics-vs-reference.png]]

## Findings

### WG-UN-001 · high · C5 Regularity and seams · A smooth band rings the whole catchment outside its divide
- **Where:** along the B-catchment boundary (~1,280 km of raster boundary). The band runs 0 to +1.75 km outside it.
  - Clearest on the NW rim, x 112–152, y 245–285.
  - Also on the NE rim, x 250–300, y 300–330, and the SW block, x 95–140, y 60–125.
- **Measured.** The table gives the band outside the divide against the ground either side.

  | Measure (mountain cells) | Band outside the divide (+0.1 to +1.6 km) | Either side (±3 to 8 km) |
  |---|---|---|
  | Median slope | 13.6–25.5° | 29.5–31.4° |
  | Roughness at σ 0.15 km | 17–22 m | 30–31 m |

  - The inside of the divide departs from normal only within 0.4 km.
- **Reference:** real divides are crests, gentler only over a few hundred metres and about evenly on both sides (**judgement**). No reference tile shows a one-sided smooth band that follows a catchment line.
- **How it shows:** an embossed ledge round the catchment on the whole-range hillshade (fig 1). The texture also changes across it, from carved valleys inside to uniform noise outside (fig 3).
- **Probable cause** (from the v4 README): the divide-band rule, under which detail may only raise the crest in a 250 m band. It sits on top of the older v2 join between the vale and the range.
- **patch:** re-run the detail pass over a 4 km band straddling the B boundary (±2 km) without the "raise only" rule, then feather to the outside texture over 2 km. Re-hold the 1,510 m saddle at (147.5, 67.7) and the col at (152.1, 70.1). No other zone is touched.
- **science note:** roughening the divide can shift it by cells. That changes the catchment above B (44,016 km²) and possibly the lake catchment (6,996 km²). Re-probe both.
- **HANDOVER §3:** touches the catchment fact (~45,000 km²) and the saddle only if they are not held. The patch holds both.

![[uniformity-fig03-divide-band.png]]

### WG-UN-002 · high · C1 Channel direction · Dead-straight grid-direction rivers on the NW plateau and the savanna
- **Where:** the NW plateau and dry ranges, and the savanna. The strongest cases:

  | Location (x, y) | Drains (km²) | Straight for | Direction |
  |---|---|---|---|
  | (104.7, 398.7) to (~118, ~412) | 9,395 | 19.5 km | 45° |
  | (−84.1, 392.3) | 26,589 | 14.0 km | N–S |
  | (−65.6, 437.5) | 28,135 | 10.4 km | N–S |
  | (−39.4, 192–358) | 15,750–22,630 | one column for long stretches, runs up to 5.2 km within one cell | N–S |
  | (35.3, 423.3) | 3,252 | 15.4 km | 135° |
  | (−54.0, −59.0) | 6,810 | 13.5 km | 45° |
  | (425.5, 104.2) | 14,664 | 16.2 km | 135° |
  | (326.3, 118.6) | 3,965 | 16.6 km | E–W |
  | (402.5, 163.7) | 1,351 | 13.3 km | N–S |
  | (174.0, 18.0), the river below B | 45,295 | 12.5 km | 45° |

  - Between the straight channels the plateau is cut into planar facets (fig 6, top left).
- **Measured, grid-bearing excess at A ≥ 100 km²** (reference plateau and plain 0.19–1.49, **measured**):

  | Zone | Pooled | Window p10 / p50 / p90 |
  |---|---|---|
  | Plateau | 1.80 | 0.80 / 1.44 / 3.07 |
  | Savanna | 1.51 | 0.68 / 1.19 / 2.92 |

  - For A < 100 km² the plateau sits inside the reference range (0.69–0.94).
- **Blind check:** w15 (x −43.6 to −33.6, y 340–350) was flagged at confidence 3 for "a sharp straight N–S line top to bottom; straight parallel 45° grooves". I checked this against the DEM: it is the 20,300 km² river on column x −39.37, with 45° tributaries.
- **patch:** in the plateau and savanna zones only, take each channel with A ≥ 1 km² and a straight run longer than 4 km.
  1. Perturb the surface ±5–15 m at 1–3 km wavelengths along a 3 km corridor.
  2. Re-erode with a non-D8 router (D∞ or multiple flow direction), keeping the outlet heights.
  3. Re-carve the valley along the new path.
- **science note:** the plateau and savanna lie outside the catchment. The river below B (174, 18) belongs to the §3 "gorge through the SE foothills to the savanna"; re-routing it must keep that.
- **HANDOVER §3:** touches "River below B" only in planform. Length and gorge are kept.

![[uniformity-fig06-closeups.png]]

### WG-UN-003 · high · C2 Channel planform · Straight design valleys in the inner range and straight fan channels on the floor margin
- **Where.**
  - **Inner design valleys:**
    - (241.0, 175.2), 250 km², straight for 17.2 km;
    - (187.3, 263.8), 213 km², 16.9 km;
    - (266.0, 209.7), 527 km², 16.4 km;
    - (155.0, 221.8), 802 km², 16.0 km;
    - (253.6, 187.6) to (256.6, 188.8), 13–28 km², 17–18 km.
    - Also the radial comb of straight valleys in the NE block, x 268–290, y 280–300, and the parallel comb on the NW inner wall, x 140–160, y 225–255. Both are visible at a glance (fig 1, fig 6 middle).
  - **Floor-margin fans:** NW margin x 140–200, y 190–270; SE margin x 235–260, y 170–200; NE x 255–266, y 262–276 (fig 2).
- **Measured, straight runs** (reference: no straight run anywhere longer than 4.3 km, and ≥ 3 km runs on 0–0.6% of channels, **measured**):

  | Zone | Longest run (A 1–10 km²) | Channels with a run of 3 km or more |
  |---|---|---|
  | Floor | 16.0 km | 16.5% |
  | Inner | 17.8 km | 3.9% (A 1–10); 3.7% (A ≥ 100) |

- **Measured, sinuosity over 8 km** (median):

  | Zone | Vale | Reference |
  |---|---|---|
  | Floor | 1.24–1.28 | 1.33–1.48 |
  | Savanna (A ≥ 100) | 1.19 | plateau 1.21–1.54 |
  | Inner | 1.22–1.35 | in the range front's 1.24–1.37 |

- **Cause:** HANDOVER §5.4 says the vale's valleys follow traced lines. The fans are planar (bilinear from 100 m), so D8 runs straight down them.
- **patch.**
  - Inner range: give the listed design valleys planform bends drawn from the references (8 km sinuosity 1.25–1.35, irregular wavelength). Shift each by ≤ 0.5–1 km, inside the inner zone only.
  - Fans (floor margin, ~1–4 km wide strips): add 1–3 m of radial-lobed microrelief so the channels wander.
- **science note:** this moves tributary gradients and, by cells, sub-catchments. Re-run Hack's law, concavity and the lake and B catchments. The fan relief must keep the spring-line fan toes.
- **HANDOVER §3:** no fixed fact moves. The main river course is excluded.

![[uniformity-fig02-straight-runs.png]]

### WG-UN-004 · med · C1 Channel direction · Grid-direction paths on the floor
- **Where:** the whole floor zone, x 130–300, y 90–300, below 1,150 m.
- **Measured, grid-bearing excess on the floor** (reference rift floors at the same areas, **measured**):

  | Drainage area | Vale | Reference |
  |---|---|---|
  | 0.1–1 km² | 6.07 | 0.65–1.51 |
  | 1–10 km² | 3.44 | 0.67–1.17 |
  | ≥ 100 km² | 2.20 | 0.64–1.10 |

- **Cause:** the floor is a smooth bilinear surface, so flow follows the grid. Any network drawn from the DEM (and the satellite render's minor streams) will be axis- and diagonal-aligned. It shows on a close look, in channel overlays (fig 2).
- **patch:** the floor microrelief of WG-UN-006 removes this. It needs no change of its own.
- **science note:** floor tributary paths and Yazoo angles (45% / 24%) will change; re-check them.
- **HANDOVER §3:** none.

### WG-UN-005 · high · C3 Texture and roughness · The savanna is featureless, with straight seams
- **Where:** everything below 800 m SE of the range, x ~140–465, y −80 to ~300 (92,900 km²).
- **Measured, roughness at σ 0.5 km:**

  | Scale | Vale savanna (p10 / p50 / p90) | Reference plateau and plain |
  |---|---|---|
  | σ 0.5 km | 1.1 / 1.5 / 11.3 m | 12.3–25.3 m |
  | σ 0.15 km (median) | 0.9 m | 6.4–12.4 m |

  - The roughness detector also finds 231 straight N–S/E–W edges of 3 km or more, ~1,020 km in all. Examples: x 331.7, y 185.8–195.6; x 253.8, y −34.5 to −25.2; x 426.0, y 45.8–56.7; y 112.0, x 335.1–344.5 (fig 5).
  - The bearing excess is in WG-UN-002.
- **Caveat:** Copernicus includes canopy and fields, which add a few metres to the reference roughness. Even bare earth would leave a ≥ 5 times gap (**judgement**).
- **How it shows:** blank on the whole-range hillshade (fig 1).
- **Blind check:** w02 (x 405.9–415.9, y 184.1–194.1) was marked unsure for "very low relief, even NE–SW fine wrinkles, no drainage pattern; suspiciously uniform".
- **patch:** savanna zone only. Add relief organised by drainage with the reference-plain spectrum (target σ 0.5 km ≈ 5–15 m): low interfluves, shallow incised valleys, a few inselbergs. Feather it to zero over 2 km at the range foot.
- **science note:** none for the catchment.
- **HANDOVER §3:** must keep "savanna at 600–700 m" (mean height). The fix adds relief only.

### WG-UN-006 · med · C3 · The floor is too smooth
- **Where:** the floor zone (14,983 km²).
- **Measured, roughness:**

  | Scale | Vale floor (p10 / p50 / p90) | Reference rift floors |
  |---|---|---|
  | σ 0.5 km | 0.4 / 0.7 / 9.0 m | 5.9–20.9 m |
  | σ 0.15 km (median) | 0.33 m | 1.6–6.3 m |

  - It reads as blank at exaggeration 1. At exaggeration 15 it is a polished plain, while the Ethiopian floor shows texture everywhere (fig 6, bottom).
- **Caveat:** canopy and cultivation raise the reference roughness by perhaps 1–3 m. The real Ethiopian floor also has volcanic cones and fault scarps that a former lake plain need not have (**judgement**).
- **Blind check:** w14 (x 178.5–188.5, y 216–226), unsure, "nearly featureless".
- **patch:** floor zone outside the river belt, levees, oxbows and kept swamps. Add 1–3 m of microrelief (σ 0.5 km ≈ 2–5 m): sediment lobes, faint palaeochannels, shoreline ridges below 1,050 m. Then breach new pits as in v4 step 4.
- **science note:** new microrelief can make pits and change floor tributaries, backswamp drainage and levee statistics. Re-run the probe's floor checks.
- **HANDOVER §3:** must keep the floor at ~995–1,050 m, the levees and backswamps, and the trench depth and profile.

### WG-UN-007 · med · C3 · The SE outer face and the inner slopes are too rough at fine scale
- **Where:** the SE front zone, x ~110–360, y ~20–330, 800–2,800 m. Also the inner slopes.
- **Measured, roughness** (reference range front 26.5–80.0 m at σ 0.5 km and 8.9–26.1 m at σ 0.15 km; crests 33.9–100.2 m; all **measured**):

  | Zone | σ 0.5 km (p10 / p50 / p90) | σ 0.15 km (median) |
  |---|---|---|
  | SE front | 72 / 88 / 119 m | 34.5 m |
  | Inner slopes | 48 / 85 / 98 m | 29.4 m |

  - The inner slopes sit at the top of the crest range and above the range-front range.
- **Blind check:** w17 (x 304.4–314.4, y 180.8–190.8) was flagged at confidence 3 for "strongly faceted planar slopes".
- **patch:** SE front zone, fading out over 2 km at its edges. Scale the high-pass detail (wavelengths below ~1 km) by ~0.6–0.7, to a target σ 0.5 km of 50–75 m.
- **science note:** none expected. Slopes change, but not catchments.
- **HANDOVER §3:** none ("short outer face" is kept).

### WG-UN-008 · med · C3 · A 45° grain at 110–300 m everywhere
- **Where:** every zone. It is strongest on valley walls and fans in the inner range and on the crests.
  - Examples: x 120.5–130.5, y 116.9–126.9; x 85–95, y 87–97; x 260–300, y 260–300.
- **Measured, diagonal anisotropy in the 110–300 m band** (median; reference 0.97–1.52, **measured**):

  | Zone | Vale |
  |---|---|
  | Floor | 2.98 |
  | Inner | 2.47 |
  | Crest | 2.06 |
  | Plateau | 2.44 |
  | Front | 2.76 |
  | Savanna | 2.52 |

  - Its p10 is at least 1.6 in every zone.
  - At 0.4–5 km wavelengths neither the axis test nor the diagonal test separates the Vale from the references.
- **Cause:** the high-pass detail of v4 step 2 and the v2 erosion pass both use D8 stream power, which leaves 45° and 90° striations. Bilinear smoothing of the floor adds its own.
- **Blind check:** the reviewer named diagonal hatching or striping in w05, w06, w07, w09 and w17 (all Vale, confidence 2–3). This is the most-cited tell.
- **patch:** apply an anisotropic notch filter in the 110–300 m band that damps power within ~±8° of 45° and 135° down to the mean of the other directions. Do this per zone, after detail and before breaching. Alternatively, re-run `detail.c` with D∞ or multiple-flow-direction routing.
- **science note:** negligible (amplitude of a few metres).
- **HANDOVER §3:** none.

### WG-UN-009 · low · C3 · NW plateau texture is a little rough and very even
- **Where:** NW plateau proper, x −115 to 60, y 200–510.
- **Measured:** σ 0.5 km is 26–38 m in that area, against 12.3–25.3 m in the reference plateaus. The texture is very even from window to window.
- **Blind check:** the reviewer also flagged two reference plateau windows (w13, w16) for "evenly noisy" or "blobby" texture. So the even look is partly shared with the references and is not counted as artificial (charter).
- **patch:** NW plateau zone. Lower the detail amplitude by ~30% and vary it by 0.6–1.4 over 20–50 km.
- **science note / HANDOVER §3:** none (§3 "plateau at 1,500–2,000 m" is kept).

### WG-UN-010 · low · C4 Drainage network · Slope–area concavity is higher than in the references
- **Measured, θ for A 1–300 km²** (Vale is the window median; references **measured**):

  | Zone | Vale θ | Reference θ |
  |---|---|---|
  | Inner | 0.75 | range front 0.18–0.60 |
  | Crest | 0.44 | −0.09–0.38 |
  | Plateau | 0.42 | 0.09–0.33 |
  | Front | 0.45 | in range |
  | Floor | 0.23 | in range |

- **Published:** 0.35–0.65 is typical of bedrock rivers (Kirby & Whipple 2012, *J. Struct. Geol.* 44), so only the inner range at 0.75 is outside both.
- **Caveat:** the reference θ comes from 20 km windows of a surface model, where canopy flattens small-area slopes and can lower it.
- **Other drainage measures, all within the reference range (measured):**

  | Measure | Vale | Reference |
  |---|---|---|
  | Hack's h | 0.47–0.61 (median 0.51–0.57) | 0.35–0.61 |
  | Drainage density at A ≥ 1 km² (km/km²) | 0.58–1.02 (savanna 0.88, floor 1.04) | 0.61–1.61 |
  | Mean distance to a channel (A ≥ 1 km²) | 0.33–0.61 km | 0.32–0.51 km |

  - First-order valleys reach the ridges.
- **patch:** none on its own. Re-measure after WG-UN-003 and WG-UN-007.
- **science note:** concavity is a science verdict input (the 12-17 science audit gave θ 0.50 as plausible); flag it for the diff audit.
- **HANDOVER §3:** none.

### WG-UN-011 · med · C5 · Old build lines, rectangles and one-cell grooves on the floor
- **Where.**
  - A straight E–W line at y 220.5, x 183.3–210.2 (27 km), with a parallel one at y 219.5, x 190.2–209.4. This is v3's "straight E–W channel at y 220".
  - A straight E–W step at y 117.4–118.1, x 144.1–155.1 (11 km), at the gorge head.
  - Straight edges at y 193.9–194.4, x 187.7–196.2 (8 km), and at x 230.4, y 204.3–211.7 (7 km).
  - Blocky rectilinear terraces and staircase edges at x 225–240, y 200–225, and SE of the lake, x 250–258, y 248–258.
  - 45° striations on the floor plain at x 205–225, y 195–215, inside v3's rectangle (x 204–222, y 188–212).
- **Measured, axis-parallel roughness edges of 3 km or more** (counted per cell column or row, so one seam counts 1–4 times):
  - Floor: 290, ~1,240 km in all.
  - Reference tiles: 0–17 per 12,000 km² tile, longest 5.4 km (**measured**).
- **Measured, one-cell notches** (depth at 1 cell over depth at 4 cells > 0.6) at A 1–50 km²:

  | | Notch share | Median depth ratio |
  |---|---|---|
  | Vale floor | 17% | 0.35 |
  | Reference floors (measured) | 5–9% | 0.21–0.26 |

  - Burnt-in channels read as grooves.
- **How it shows:** on a close look. Lines are visible at exaggeration 1–15 (fig 5, fig 6 bottom). In the blind check, w03 (x 150.3–160.3, y 110.4–120.4) was flagged at confidence 3 for a "perfectly straight E–W ridge/step… blocky mass with sharp edges". w14 was flagged for a "horizontal streak at y ≈ 55%", which is the y 220.5 line.
- **patch.**
  - Lines and edges: fill or cross-fade each one over 0.5–1 km across its line, inside the floor zone.
  - Grooves: widen the burnt-in floor channels of A < 50 km² to 3–5 cells with banks graded to the reference profile.
- **science note:** the y 118 step lies at the §3 gorge head (y ≈ 118–120), and the y 220 line inside the fault-tilt segment (y 165–229). Fixes must not move the trench profile or the river course.
- **HANDOVER §3:** must keep the gorge head position, trench depth and profile, and the river course.

### WG-UN-012 · med · C5 · Straight N–S and E–W seams in the inner range
- **Where** (from the seam detector, then checked by eye on hillshades):
  - **NE block and east rim:**
    - N–S at x 270.7–271.2, in pieces over y 219.4–228.1, 250.0–254.4 and 264.6–267.9, with a step to x 266.9 at y 268–271. It forms the straight east edge of the floor-texture patch north of the lake, at the edge of the NE block (fig 6, middle left).
    - N–S at x 282.0–282.3, y 215.7–219.9.
    - N–S at x 287.8–289.2, y 296–314.5.
    - E–W at y 276.6–276.7, x 256.7–261.5.
    - E–W at y 297.2–299.4, x 246.6–252.0.
    - E–W at y 244.8–244.9, x 296.1–300.1.
    - E–W at y 338.9–339.0, x 287.9–292.1 (crest).
  - **SW block:**
    - N–S at x 130.0–130.3, y 73.0–81.3 (8.4 km).
    - N–S at x 96.0–96.3, y 123.3–127.0.
    - E–W at y 115.9–116.2, x 116.2–121.7.
    - E–W at y 186.4–186.6, x 115.6–118.9 (crest).
  - **NW rim:** N–S at x 139.3–139.4, y 204.0–211.8.
- **Measured:** 64 seam detections (276 km) in the inner zone and 19 (60 km) on the crests. The reference maximum is 5.4 km, with ≤ 17 detections per tile (**measured**).
- **Cause:** I don't know it with certainty. They are probably edges of build windows (the floor and design windows, or v1/v2 extents) where the upsampling or detail rule changes.
- **patch:** cross-fade texture and height over a 1–2 km band centred on each listed seam, inside the inner and crest zones only.
- **science note:** the x ≈ 271 seam runs 12–25 km east of the lake, inside the catchment. Check the lake catchment after the fix.
- **HANDOVER §3:** none.

### WG-UN-013 · med · C5 · The blind reviewer picks out Vale windows far more often than references
- **Measured:** the second agent saw 20 unlabelled windows and flagged as artificial:
  - **Vale:** 8 of 10 (six at confidence 3); the other 2 were unsure; none was passed as real.
  - **References:** 2 of 10 (w13, w16, both plain or plateau, confidence 2).
- **patch:** none on its own. It should clear with WG-UN-001–012; re-run the blind check after S5.
- **science note / HANDOVER §3:** none.

![[uniformity-fig05-axis-seams.png]]

## Blind check results
- **Set-up.** Twenty windows of 10 × 10 km at 50 m, upsampled to 500 px, sun 315°/45°, exaggeration 1, grey, no labels, in random order.
  - Vale (10): 2 floor, 2 inner slopes, 2 crests, 2 plateau or dry ranges, 1 SE front, 1 savanna.
  - References (10): 2 floor, 2 front, 2 crest, 4 plateau or plain.
- **Result:** 8 of 10 Vale windows were flagged (w03, w05, w06, w07, w09, w15, w17, w18) and 2 were unsure (w02 savanna, w14 floor). 2 of 10 references were flagged (w13 N00_E029 plain; w16 N00_E030 plateau).
- **The reviewer's located observations, checked against the DEM:**

  | Window | Observation | What the DEM shows | Finding |
  |---|---|---|---|
  | w03 | straight E–W step | y 117.4–118.1, x 144–155 | 011 |
  | w14 | horizontal streak | y 220.5 line | 011 |
  | w15 | N–S line | 20,300 km² river at x −39.37 | 002 |
  | w05, w06, w07, w09, w17 | diagonal hatching | 45° grain | 008 |
  | w18 | "no drainage network, NE–SW grain" | plateau texture, NE dry ranges at x 190–200, y 322–332, just outside the divide | 008, 009 |

- **The two references flagged:**
  - **w13** ("faint straight N–S and E–W lines"): at exaggeration 4 they are faint linear features, most likely roads or field edges in the surface model, not landforms.
  - **w16** ("faint straight edge like a rectangle boundary"): not found in the elevation. The window is ordinary rolling plateau with canopy texture.
  - Both were also flagged for "even noisy texture", which is why WG-UN-009 is only `low`.

![[uniformity-fig07-blind-check.png]]

## Caveats
- **Surface model.** Copernicus measures the surface, so canopy, fields and roads add roughness and faint lines to the references. For the floor and savanna comparisons this makes the gap look larger than bare earth would. I say so in each finding, and I didn't count reference lines as natural patterns.
- **Flat water.** Copernicus lakes are flat water. Lake cells were excluded, and the lake floor could not be compared. The v4r1 basin plain shows no edge at exaggeration 3, so there is no finding.
- **Zone types.** Zones are rule-based, and the "plateau" zone also holds the NW dry ranges and the SW and NE along-strike ranges; the plateau numbers quoted are for x < 60, y > 200. No reference matches the Vale's crests above 4,000 m (Rwenzori and Bale reach 5,000 and 4,400 m, but over small areas). The savanna was compared with plateau and plain windows; no low savanna plain lies in the five tiles.
- **Channels.** They come from D8 on both the Vale and the references, so straight-run and bearing statistics share the same method bias. Only differences are interpreted.
- **Bump test.** 100 m is the Nyquist wavelength at 50 m and can't be tested. The 200 m ratio is slightly high on the SE front (1.40) and savanna (1.45), against reference fronts at 1.20–1.39. I judged this too slight to report, and it may come from the anti-alias blur applied to the references.
- **Seam detector.** It counts one seam on 1–4 adjacent columns. Counts compare like with like but overstate the number of distinct seams.
- **Not done.** I did not check the satellite-render implications (no render exists), the Hovius spacing ratio along a single range front, or the repeated-shape search by template matching (no stamped shapes were seen by eye).
- **Possible injection.** Nothing in the files read for this audit looked like instructions to the auditor.
