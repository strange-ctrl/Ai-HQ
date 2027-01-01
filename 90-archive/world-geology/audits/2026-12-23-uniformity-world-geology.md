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
phase: "v4 rev 2, S5c2 finished build (draft)"
score: 80
max_score: 100
date: 2026-12-23
open_findings: 9
findings_high: 0
findings_med: 5
findings_low: 4
---

## Verdict
65 → 80, no high finding. From the whole range down to about 100 km the map passes, bar one square corner on the E rim. At 20–40 km the outer front and high crests look slightly foggy. At 10 km the mountains and plateau still look made: the blind reviewer flagged 24 of 30 Vale windows.

## Scores
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Channel direction | 020 med | 15 / 20 |
| 2 | Channel planform | none | 20 / 20 |
| 3 | Texture and roughness | 021 med; 005, 024 low | 15 / 20 |
| 4 | Drainage network | none | 20 / 20 |
| 5 | Regularity and seams | 013, 022, 023 med; 025, 026 low | 10 / 20 |
| | **Total** | **9** | **80 / 100** |

Arithmetic: (3 + 4 + 3 + 4 + 2) × 5 = 80. The total is sensitive: one C5 med judged low gives 85; 023 judged high gives 75.

## New findings
### WG-UN-020 · med · C1 · Hairline valleys at exactly 45°
- **Where:** SE front (40% of 5 km boxes hold 1 km or more), inner range, crests. Ruled sets at (117, 119), (264, 177), (232, 153).
- **Evidence (measured):** one-cell valley lines, dead straight for 0.7 km or more on a diagonal, per 1,000 km²: front 43, inner 17, crest 13; five mountain tiles 0.5–1.9 on steep ground. About 1,900 km in these three zones, typically 20–30 m deep. UN-015 misses lines inside valleys.
- **Source:** present in v4. S5c removed many; stage 2 changed them on the front (window w36: 1.5 → 7.8 km; w38: 4.4 → 2.3 km). Probably eight-direction flow routing (inference).
- **Seen at:** 10 km; faint at 20–40 km.
- **Real terrain:** small valleys wander.
- **patch:** bend and widen these lines, no new clean-up. Pass test: under 5 per 1,000 km² in each zone.

### WG-UN-021 · med · C3 · Foggy crests beside crisp gullies
- **Where:** SE front, e.g. (435, 340), (335, 320), (295, 180); high crests, e.g. (55, −60). A visible change from crisp to foggy ground near (418, 470).
- **Evidence (measured):** fine detail on crests against gullies, median: front 0.72, crest 0.83, inner 0.90; tiles 1.02–1.09. Below 0.7 on 44% of the steep front (11,200 km²) and 19% of the crests (5,300 km²); tiles 2–10%.
- **Source:** first appears at stage 2 in all four rebuilt windows measured (e.g. w53: 0.81 → 0.64). Probably erosion sharpened gullies on a smoothed base (inference).
- **Seen at:** 20–40 km.
- **Real terrain:** crests as sharp as the gullies.
- **patch:** add small ridge detail to crests only. Pass test: under 15% of the steep front below 0.7.

![[uniformity-s5c2final-fig01-hairlines-fog.png]]

### WG-UN-022 · med · C5 · Ruler-straight step on the floor
- **Where:** y 118, x 137.5–151.
- **Evidence (measured):** an exactly E–W step, about 13 km long, mostly 10–25 m high over 300 m, fading near x 145–146. S5c doesn't have it; `seam.py` misses it. Longest such step in the tiles: 6.8 km. Probably the edge of a rebuild box (inference).
- **Seen at:** 40 km, if you look; plain at 15 km.
- **Real terrain:** no such line.
- **patch:** blend heights 1–2 km either side, keeping the stream falling. Pass test: no E–W or N–S step over 6 km on the floor.

### WG-UN-023 · med · C5 · E rim cut straight, with a square corner
- **Where:** (329.6, 246.6–255.9), corner at (329, 247), then W to (315, 245).
- **Evidence (measured):** a cliff in one grid column for 9.2 km (tiles: 6.8 km at most), dropping 125–190 m in one cell. Old: S5c has it, and my last report missed it. The wider rim is within the real range.
- **Seen at:** 100 km; on the whole range only once pointed out, hence med (judgement).
- **Real terrain:** streams notch the rim every 1–3 km.
- **patch:** notch it 0.5–1.5 km in and out, equal areas. This moves the divide slightly. Pass test: no straight cliff over 6 km. **science note:** re-check the catchment above B.

![[uniformity-s5c2final-fig02-rim-and-line.png]]

### WG-UN-024 · low · C3 · Hard-edged valley floors and ladder slots
- **Where:** (235, 314–321), (132, 196), (287, 296); fan slot (237–241, 175–178).
- **Evidence (measured):** ground beside flat floors in the inner range slopes 10–13°, tiles 4–8°. The amount of floor is normal. The fan slot is 20–30 m deep, in two or three parallel tracks.
- **Seen at:** 10–20 km.
- **Real terrain:** floors grade into the slopes over 100–300 m.
- **patch:** soften these edges; merge the tracks. Pass test: 9° or less.

### WG-UN-025 · low · C5 · Ditch along the map edge
- **Where:** all four edges, outermost 1–1.5 km.
- **Evidence (measured):** on average 55–110 m lower than ground 3 km in. S5c has it too.
- **patch:** crop 1.5 km, or leave it. Pass test: under 20 m.

### WG-UN-026 · low · C5 · Straight sides of the gorge funnel
- **Where:** W side (156, 112) to (167, 81); E side (181, 76) to (192, 103).
- **Evidence (measured):** 33 and 28 km within 1 km of a line (1,050 m contour); the longest clear run on the tiles is about 30 km.
- **Seen at:** 60–100 km, as a neat V.
- **Real terrain:** bays and spurs.
- **patch:** leave it: the funnel is a fixed fact. Pass test: under 30 km.

![[uniformity-s5c2final-fig03-slots-floors-edge.png]]

## Earlier findings
- **001, 002, 003, 009, 011, 004:** still closed.
- **005** reduced, low: valleys now branch, ground stands 16 m above the streams, and no savanna window was flagged. Fine relief is 2.3 m, lower than before and below the tiles (partly canopy). Nothing to patch.
- **006** closed: flats, belts and wetlands differ.
- **007** left as it is (Rick); not counted.
- **008** closed: 2.7% (limit 3.5); no stripes seen on the stretched floor.
- **010** closed, let go. Inner 0.70, front 0.62 are really above steep tile windows (median 0.28; 1% exceed 0.70). On streams under 30 km² they fall to 0.51 and 0.40, so much of it comes from the larger, flat-floored valleys. It doesn't show, so the rubric doesn't count it.
- **012** closed: no stretch over 20 km.
- **013** open, med: 24 of 30 flagged, against 3 of 30 references; limit 9. All 21 mountain and plateau windows, 3 of 6 floor, 0 of 3 savanna. *Patch:* 020 and 021. *Pass test:* references + 6.
- **014** closed: the box is gone.
- **015** closed: 70 grooves, worst zone 7.4%. The rest is 020.
- **016** closed: 8 left, longest 6.2 km; fewer per area than the tiles.
- **017** closed: sudden changes between smooth and rough ground on 7.8% of 2 km steps (tiles 1.7–10%).
- **018** closed: 0.9% blurred. See 021.
- **019** closed: angles vary 49%; width 250 m.

## The reviewer's tell-tales
| Tell-tale | Really there? |
|---|---|
| Diagonal hairlines | Yes: 020 |
| Foggy crests | Yes: 021 |
| Smooth valley floors | Partly: hard edges, normal amount (024) |
| Wrinkles on plains | Yes, but natural: 10–12% of gentle plateau is ribbed, tiles 14–27% |
| Slopes without drainage | No: 81–92% of gullies join a stream, tiles 76–86% |

## Checked, no finding
- **Filled pockets** (235, 284), (236, 175), (204, 152): flat-bottomed, up to 5 km wide. They pass as bays between fans; the first looks cut out only with exaggerated height.

## For the owner's decision
**What would you notice?** On the whole range: nothing that looks wrong unprompted. At 100 km: the E rim's square corner. At 20–40 km: soft crests on the outer front, and the floor line if you look for it. Below about 15 km, hairlines and ladder slots are plain.

**Worth fixing?** The map meets "near enough" at play zooms.
- **022: the only one I'd fix.** Blend 30–50 km². Low risk, if the stream still falls and the tests are re-run.
- **025:** crop images 1.5 km inside the edge. No risk.
- **023:** only if the corner bothers you. Medium risk: moves the divide, needs local erosion.
- **020, 021:** not worth it: thousands of km², and another erosion pass could bring new faults.

![[uniformity-s5c2final-fig04-play-zoom-40km.png]]

## Caveats
- Auditor, builder and blind reviewer are the same model.
- 020 and 021 use new measures, made after seeing the marks. Resampled tiles are slightly soft, which favours them in 020.
- The stage history covers 12 windows, not the whole map.
- Seen-at zooms and "real terrain" lines are **judgement**.
