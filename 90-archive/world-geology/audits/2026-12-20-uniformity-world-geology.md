---
type: report
cssclasses:
  - hq-report
auditor: uniformity
project: world-geology
target: world-geology
rubric_version: 1.0
audit: diff
mode: diff
phase: "v4 rev 2, stage S5c (draft)"
score: 65
max_score: 100
date: 2026-12-20
open_findings: 13
findings_high: 1
findings_med: 10
findings_low: 2
---

## Verdict
The map is much better than rev 1 (40 → 65). The ring round the divide, the long straight rivers and the straight seams are gone. It still would not pass on a satellite image: the blind reviewer flagged 9 of 10 Vale windows. What gives it away now is the box-shaped SW divide, then close-up marks left by the build.

## Scores
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Channel direction | 015 med | 15 / 20 |
| 2 | Channel planform | 016, 019 med | 15 / 20 |
| 3 | Texture and roughness | 005, 006, 008, 018 med; 007 low | 10 / 20 |
| 4 | Drainage network | 010 low | 20 / 20 |
| 5 | Regularity and seams | 014 high; 012, 013, 017 med | 5 / 20 |
| | **Total** | **13** | **65 / 100** |

## New findings
### WG-UN-014 · high · C5 · The SW divide is a box (needs Rick)
- **Where:** N–S from (66, 117) to (72, 68); E–W from (78, 57) to (124, 51).
- **Evidence (measured):** these sides run 49.6 and 46.6 km, each within 1.5 km of a straight line. They show on the whole-range view; my first audit missed them. No reference divide is this long, so "unnatural" is **judgement**.
- **Limit:** none.
- **Real terrain:** a divide swings 2–5 km either way every 5–15 km.
- **patch:** move the divide 2–4 km in and out, equal areas each way. Summits, sections and both catchments hold. Pass test: no 25 km stretch stays within 1.5 km of a straight line; catchment above B within the agreed margin.

![[uniformity-v4r2-fig01-box-divide.png]]

### WG-UN-018 · med · C3 · Blurred and combed slopes
- **Where:** the steep SE front, worst at x 349–365, y 328–347; x 335–346, y 315–341; x 79–93, y 15–31. Also the bent valley near (−60, −62).
- **Evidence (measured):** fine roughness is under 22% of coarse roughness on 4,325 km² (17%) of the steep SE front, against 0.1% on the plateau. Front median 0.28; reference fronts about 0.34. Likely cause (inference): the roughness cut for 007.
- **Limit:** none.
- **Real terrain:** gullies every 200–500 m, sharp ridges.
- **patch:** re-erode these patches. Pass test: under 5% of the front below 22%, with coarse roughness still 50–80 m.

### WG-UN-017 · med · C5 · Cut-out flats with scalloped edges
- **Where:** NW plateau, e.g. (−45, 350), (−90, 225), (127, 435).
- **Evidence (measured):** 1,137 level patches of 0.25 km² or more, 1,259 km² in all. 853 of them (1,035 km²) have no river from beyond to explain them; 94 km² is almost level (under 1 m/km). Edges are abrupt, lined with round bumps. The reviewer noticed the flats in w05 and w17.
- **Limit:** none.
- **Real terrain:** flats follow rivers, and rise 5–20 m to the sides before the slope begins.
- **patch:** grade the edges over 300–800 m, remove the bumps, shrink flats that have no river. Pass test: those total under 200 km².

### WG-UN-015 · med · C1 · One-cell grooves at exactly 45°
- **Where:** plateau 401, savanna 146, inner range 50; e.g. (277, 286), up to 117 m deep.
- **Evidence (measured on the heights):** 608 sharp straight grooves of 0.7 km or more, 575 km in all; 518 are diagonal. One-cell beds on rivers over 50 km²: 15% on plateau and savanna (reference floors, smaller streams: 3–9%).
- **Limit:** none.
- **Real terrain:** beds 2–8 cells wide, with sloping banks.
- **patch:** apply S5c's floor bank-widening to plateau, savanna and inner valleys. Pass test: under 100 such grooves; one-cell beds at 9% or less in every zone.

### WG-UN-016 · med · C2 · Straight mountain valleys left over
- **Where:** (351, 350) to (346, 344.5), 8 km at 45°, river draining 1,300 km². Others: (198, 142), (218, 165), (373, 344), (310, 192), 6–8 km each.
- **Evidence (measured):** 28 channels in the inner range and SE front stay within 150 m of a line for 5 km or more. The usual test allows only 50 m, so small kinks hide them. No reference value at 150 m.
- **Limit:** 4.
- **Real terrain:** bends 0.5–2 km to the side every 2–6 km, around spurs.
- **patch:** bend these valleys with their slopes, then re-erode. Pass test: at most 5 such channels, none over 6 km.

### WG-UN-019 · med · C2 · The savanna river repeats one bend
- **Where:** main river from y 24 to the map edge.
- **Evidence (measured):** each bend is about 2.2 km long; turning angles vary by 18% (39% on the floor). The bed is a steady 100 m wide, against 200 m upstream on the floor.
- **Limit:** 2.
- **Real terrain:** 200–350 m wide; bends of 1–6 km with cut-offs, in a floodplain belt.
- **patch:** redraw the course with varied bends and add the belt. Pass test: angle variation 35% or more; median width at least the floor's.

![[uniformity-v4r2-fig02-closeups.png]]

## Earlier findings
- **001** closed (builder's script re-run: 25.3 and 27.3 m outside the divide, against 25.5 and 26.8).
- **002** closed.
- **003** closed on the floor; the remainder is 016.
- **004** closed; re-measure on the rebuilt floor.
- **005** reduced, med: the savanna is rougher (3.4 m), but references are 12–25 m, part of it canopy. Rises are lumpy, with no gullies; ground 1 km from big rivers is only 2–3 m above them. Inselbergs: no even spacing or stamping. *Limit:* none. *Real terrain:* branching valleys 10–30 m deep. *patch:* let streams carve the rises. *Pass test:* median 5–8 m.
- **006** reduced, med: see the floor section.
- **007** reduced, low: front closed. Inner slopes are 84 m against 80 m; let it go.
- **008** reduced, med: gone on steep ground, but 45° stripes and ladders of 0.1 m and up remain on flats and fans, very roughly 16,000 km². *Limit:* none. *patch:* run the grain filter on gentle ground last, after drainage. *Pass test:* under 2,000 km².
- **009** closed.
- **010** open, low: the builder's files lack it. Mine (12 windows a zone): inner 0.75, unchanged; front 0.71, was 0.45; crest 0.48, plateau 0.41. Re-measure after 018.
- **011** closed.
- **012** reduced, med: the east mountain foot still runs N–S at x ~267, y 217–271, two stretches of 31 and 23 km within 1 km of a line; the NW foot runs 29 km at 45° from (195, 265). *Limit:* 3 and 4. *Real terrain:* bays 2–5 km deep at valley mouths, spurs between. *patch:* bend foot and fans together. *Pass test:* no 15 km stretch within 1 km of a line. Crest edge at (117, 186.5): let it go.
- **013** open, med: 9 of 10 Vale windows flagged (8 last time), 3 of 10 references (2). Confidence-3 calls fell from 6 to 4. Pass test: no more Vale windows flagged than references, plus 2.

![[uniformity-v4r2-fig04-blind-check.png]]

## What the rebuilt floor should look like
- **Now:** one blotch pattern everywhere, 1.6 m rough; it looks like noise when stretched. *Limit:* 1.
- **Plain:** long smooth flats, with 3–6 m relief in belts: levees, old channels 1–3 km wide, beach ridges tens of km long.
- **Wetlands:** stretched along the levees, with ragged edges.
- **Lake:** lobed delta shore in place of the near-circular arc NW of it. A changed outline is major and needs Rick.
- **Fans:** different sizes, overlapping.
- **Pass test:** roughness 3–6 m at the median.

![[uniformity-v4r2-fig03-savanna-floor.png]]

S5a and S5b landforms: old surfaces, SE aprons, trenches and strike ridges look natural at 20–40 km, apart from the marks in 008, 015 and 017.

## Spot-checks
| Number | Builder | Mine |
|---|---|---|
| Savanna roughness, 0.5 km | 3.3 m | 3.4 m |
| SE front roughness, 0.5 km | 81 m | 86 m (windows shifted) |
| Floor one-cell grooves | 4.5% | 5.4% |

## Caveats
- Auditor, builder and blind reviewer are the same model.
- No reference tiles here: those values come from the builder's file and my last report. "Real terrain" numbers are **judgement**.
- The routing tool favours diagonals even on random ground, so I dropped a diagonal-flow count and measured 015 on the heights.
- With ten new windows, 8 → 9 is no real change.
