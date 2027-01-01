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
phase: "v4 rev 2, before the S6 satellite render"
score: 65
max_score: 100
date: 2026-12-23
open_findings: 14
findings_high: 1
findings_med: 7
findings_low: 6
---

## Verdict
**Don't render yet.** Rick is right about the rivers: those draining more than ~50 km² run straight too often and too far. Small creeks are fine. The earlier audits missed this because their test counted all mountain valleys together, whatever the size of the river. Score 80 → 65: the map hasn't changed, the test is better. Two rebuild edges are also new to the list.

**Scope:** full audit of the render frame (x 40–360, y 30–360), decoded `bbe5c0dc…499a23c`: 8,915 creeks and rivers, ~56,900 km, plus every known issue inside it. Same measurements on five real tiles. **On Rick's instruction the hard limits were ignored**; each fix says which one it touches.

## Scores
| # | Criterion | Open findings | Score |
|---|---|---|---|
| 1 | Channel direction | 020 med | 15 / 20 |
| 2 | Channel planform | **027 high**, 028 med | 5 / 20 |
| 3 | Texture and roughness | 021 med; 005, 024, 030 low | 15 / 20 |
| 4 | Drainage network | none | 20 / 20 |
| 5 | Regularity and seams | 013, 022, 023, 029 med; 025, 026, 031 low | 10 / 20 |
| | **Total** | **14** | **65 / 100** |

![[uniformity-naturalism-fig01.jpg]]

## New findings
### WG-UN-027 · high · C2 · Rivers too straight
- **Where:** 268 straight reaches in the frame, each with its position, size and target bend in `Mapping/drafts/v4r2/work/vale13_v4r2_naturalism_reaches.csv`. **First:** 104 reaches, 1,264 km. **Second:** 82, 651 km. **Leave:** 82 on small creeks; real ground has as many.
- **Evidence (measured):** "ruler-straight" = 4 km or more within 2.5 % of a line, runs per 1,000 km of river.

| Ground | River drains | Vale | Real tiles, all together | Straightest tile |
|---|---|---|---|---|
| Inner slopes | 50–300 km² | 5.0 | 0 | 0 |
| Inner slopes | over 300 | 7.4 | 2.5 | 0* |
| Inner floor | over 300 | 3.0 | 0 | 0 |
| SE front | over 300 | 9.9 | 2.5 | 0* |
| Savanna | over 300 | 8.0 | 0 | 0 |
| Plateau, dry ranges | over 300 | 10.2 | 3.4 | 8.1 |
| Inner slopes | 2–10 (creeks) | 1.0 | 0.7 | 1.2 |

  \* The one real run is on a tile with under 150 km of such river, too little to rate alone.
- **Worst:** R001 (122, 206)–(146, 182), 34 km · R003 (215, 135)–(193, 154), 28 km · R004 (103, 77)–(121, 92), 24 km · R002 savanna (345, 108)–(363, 87), 28 km, 19 of it ruler-straight · High NE valleys R013 (300, 316)–(287, 302) and R017 (293, 288)–(280, 276), 18 km each.
- **Real terrain:** valleys this size swing 7–12 % of their length to the side (judgement).
- **Patch, mountains:** bend the land, not just the line: slide valley, spurs and side streams sideways together by 7–12 % of the reach's length, fading to nothing 1.3–4.5 km either side. Add a second, smaller swing. Measure again, then repeat once on what is left. Stop after two passes: a few straight valleys are natural.
- **Patch, floor and savanna:** don't bend the ground. Re-draw the river line with uneven bends, fill the old bed, and cut a new one that falls all the way.
- **Pass test:** no more ruler-straight runs than the straightest real tile, by ground and river size.
- **Limits touched:** sections A–F, the drawn valley lines. **science note:** re-check both catchments.

### WG-UN-028 · med · C2 · Main river: a zipper on a ruler
- **Where:** lake outlet to the trench, (246, 244) to (207, 173); worst (244, 234) to (208, 187).
- **Evidence (measured):** bend length varies by 24–39 % on the worst stretch (tiles: middle value 43 %); bend height by 17–76 %, mostly near 50 % (tiles 80–95 %). The belt itself runs nearly straight for 12 and 21 km (R045, R006). A smaller stream shadows it for 10 km near x 207.
- **Seen at:** 100 km.
- **Patch:** re-draw it. Swing the whole belt 1–2 km to either side over 10–25 km; mix tight loops, long lazy bends and short straights; add 6–10 cut-off loops of different ages; move the shadowing stream 2–4 km away or join it sooner.
- **Pass test:** bend length varies by 40 % or more, height by 75 % or more; no belt stretch over 10 km within 4 % of a line.
- **Limits touched:** the main river's course (§3).

### WG-UN-029 · med · C5 · Mountain spur sliced off at y 118
- **Where:** x 190–200, y 118. The same rebuild edge as 022.
- **Evidence (measured):** ground 11–12 times rougher just south of the line than just north; a flat, straight top edge.
- **Seen at:** 40 km.
- **Patch:** rebuild with 022: carry the spur 2–4 km north so it tapers into the floor.
- **Pass test:** no change in roughness over 4 times along any straight line of 3 km.

### WG-UN-030 · low · C3 · Rebuild edge on the east floor
- **Where:** x 261, y ~224–243. Ground 2.7 times rougher east of a N–S line. Under 1 m high; shows only with stretched height.
- **Patch:** blend the texture over 2 km. **Pass test:** ratio under 1.5.

### WG-UN-031 · low · C5 · Straight E–W cut in the southern foothills
- **Where:** y 48.8, x 143.7–149.6, 5.9 km. Under the tiles' longest (6.8 km), but it shows at 80 km.
- **Patch:** notch it as for 023.

![[uniformity-naturalism-fig03.jpg]]

## The flagged issues, re-checked
| ID | Still there? | For the render |
|---|---|---|
| 022 step, y 118, **med** | Yes: ~15 km, 10–60 m. **Bigger than logged:** the whole patch x 135–158, y 108–128 looks pasted in, with an arc-shaped ridge, ring-shaped dents at (138, 121–127) and a square W edge | **Rebuild the whole patch.** Blending the step alone was tried and still shows |
| 023 E rim corner, **med** | Yes, 9.2 km | Notch it 0.5–1 km in and out. Tried: works. Moves the rim line there |
| 020 45° hairlines, **med** | Yes: 674 km in the frame; 13–14 km per 1,000 km² on the front, inner slopes and crests, real steep ground 0.8–1.7 | Wobble the ground 50–100 m around them, re-cut the beds. One pass halved them; needs two or three |
| 021 foggy crests, **med** | Yes: 44 % of the steep SE front, 19 % of crests; tiles 2–10 % | **Strip the fuzzy detail and re-run stream erosion there.** Sharpening passed on paper (19 % and 8 %) but still looks foggy |
| 013 blind check, **med** | Not repeated: same map | Repeat after the fixes |
| 024 hard-edged valley floors, low | Yes | Soften while bending the valleys |
| 026 funnel sides, low | Yes: 27 and 25 km | With limits off: push 3–5 spurs and bays of 1–2 km into each side |
| 025 map-edge ditch, low | Outside the frame | Nothing |
| 005 savanna detail, low | Yes | Nothing |
| SP-037 ridges beside streams | Yes: (214, 174), (219, 179) read as drawn lines | Cut down to the plain when those streams are re-drawn |
| SP-038 level then drop | Frequency is **natural**: 2.1 per 1,000 km, tiles 2.1–9.8 | Only (148.5, 118), with 022 |

## How to fix it, in order
1. **Patch at y 118 and the cut spur** (022, 029).
2. **Floor and savanna rivers** re-drawn, main river first (027, 028, SP-037).
3. **Mountain valleys** bent, two passes (027, 024).
4. **E rim, funnel, southern cut** notched (023, 026, 031).
5. **SE front** re-eroded (021), then **hairlines** (020), so nothing smooths the new detail.
6. **Clean-up:** re-cut any bed that no longer falls; blend x 261 (030).
7. **Tests:** all pass tests above, the old gates, both catchments, a new blind check.

## What the trial showed
All fixes were tried on a throwaway copy, now discarded. Nothing in the vault changed.

![[uniformity-naturalism-fig02.jpg]]

| | Before | After | Real tiles |
|---|---|---|---|
| Ruler-straight runs, inner rivers 50–300 / over 300 km² | 5.0 / 7.4 | 0.4 / 3.1 | 0 / 2.5 |
| Same, savanna over 300 | 8.0 | 0.5 | 0 |
| Catchment above B, km² | 44,040 | 44,038 | |
| Lake catchment, km² | 7,101 | 7,080 | |

- **Works:** bending mountain valleys; notching the rim. Bent ground moved 0.4 km typically, 3 km at most.
- **Didn't work:** bending the whole map gently (no straighter runs removed); bending floor rivers (it left the old-course river ponded and straight); random wobble on the main river (still too even).
- **Side effect:** gullies between bent valleys can look combed one way, e.g. (110, 185). Re-cut the small gullies there afterwards.
- **Not tried:** re-drawing rivers, rebuilding the patch, re-eroding the front, funnel spurs.

## For the owner's decision
- **These are height-map fixes.** Painting over them in the image would leave shadows and forest following the old straight lines.
- **New height map or render-only copy?** Recommended: a new rev 3 that replaces rev 2, with maps 1, 6, 9 and 10 redrawn. A render-only copy is less work, but the satellite image would then disagree with every other map.
- **If you want less:** steps 1–4 deal with what shows at 40 km and wider. Step 5 is the largest job and matters mostly below ~40 km.

## Caveats
- Run in the chat that planned the render, by the same model as the builder. It took no part in the build.
- The tiles hold little big-river length (~400 km steep, ~280 km flat), so "0" means rare, not never. Bend height and "seen at" are partly **judgement**.
- Catchments were re-routed for this audit, so they differ slightly from the README.
- Scripts: `Mapping/drafts/v4r2/work/vale13_v4r2_naturalism_audit_scripts.tgz`.
