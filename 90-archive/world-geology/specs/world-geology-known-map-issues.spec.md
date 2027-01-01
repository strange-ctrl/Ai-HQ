---
type: spec
project: world-geology
status: active
created: 2026-12-23
updated: 2026-12-26
---

# Known issues: height map v4 rev 2 (S5c2, finished build)

**Read this before any new render, redrawn map or height-map rebuild.** Rick, 2026-12-23: leave everything as it is for now; future renders should catch these. None is approved as a fix. Map, in `Mapping/current-v4r2/dem/`: `vale13_range_heightmap_v4r2_s5c2_*`, decoded `bbe5c0dc…499a23c`. Evidence: [[2026-12-23-uniformity-world-geology]] (UN), [[2026-12-23-science-plausibility-world-geology]] (SP). Coordinates are map km (x, y).

## For a render or redrawn map (height map unchanged)
1. Look at each place in the table on a preview first. If one shows, tell Rick and offer the fix below. Don't retouch or change the height map without his yes.
2. Crop 1.5 km inside every map edge (UN-025).
3. Keep views at 40 km across or wider where possible. Below about 15 km the mountains and plateau look made. Low sun and exaggerated height bring the marks out sooner.
4. A satellite render shows texture more than shaded relief does: check UN-020 and UN-021 on a preview window of the SE front before the full render.

## For a rebuild
- Fix the first row first. Then see which others Rick wants.
- `seam.py` missed the straight step, so a pass from it proves nothing about steps in height. Add a test: no E–W or N–S step over 3 m high and 3 km long on the floor.
- UN-015's groove test skips lines inside valleys, so it misses UN-020. Count those too, with the auditor's measure (`work/vale13_v4r2_s5c2_audit_scripts.tgz`).
- Look for straight edges wherever a script worked inside a box: chat 4a's fan script stopped at y 118.
- Repeat the blind check, 30 + 30 windows with a new seed (601 is used).

## The issues
Order: most worth fixing first.

| ID | What and where | Seen at | Recommendation | Smallest fix | Pass test |
|---|---|---|---|---|---|
| UN-022 = SP-036, med | Ruler-straight step on the floor, y 118, x 138–152, ~13 km long, mostly 10–25 m high. The 3,700 km² river beside it runs level for 8 km, then drops 22 m at (148.5, 118). New in this rebuild (chat 4a) | 40 km; faint at 100 km | **Fix** at the next rebuild. Low risk | Fade the ~30 m raise out southwards over 3–4 km (x 136–153, y 113–124); grade the river evenly from ~972 to 944 m. Check section E and the river's course | No straight step over 3 m high and 3 km long; no river drop over 5 m in 0.5 km |
| No ID (found 2026-12-26 in simulation stage 3, not audited) | Second ruler-straight step on y 118, x ~194.5–198, ~3.5 km long at the mountain foot: smooth ground to the north, ~20–110 m lower and rugged to the south. Probably the same cause as UN-022. It cuts the simulated coffee land off in a straight line | 40 km close-up, as the straight edge of the coffee land | **Fix** with UN-022 at the next rebuild *(Claude, not approved)* | Blend the two sides over 3–4 km, as for UN-022 | As UN-022 |
| UN-023, med | E rim cut straight for 9.2 km, (329.6, 246.6–255.9), square corner at (329, 247). Old | 100 km | Leave, unless the corner bothers Rick. Medium risk: moves the divide | Notch it 0.5–1.5 km in and out, equal areas; re-check the catchment above B | No straight cliff over 6 km |
| UN-020, med | Hairline valleys at exactly 45°, 20–30 m deep, ~1,900 km in all: SE front, inner range, crests; e.g. (117, 119), (264, 177), (232, 153). From v4 | 10 km; faint at 20–40 km | Leave, unless the mountains are rebuilt anyway | Bend and widen the lines; no new clean-up | Under 5 km per 1,000 km² in each zone |
| UN-021, med | Foggy crests beside crisp gullies: 44 % of the steep SE front, 19 % of the crests; e.g. (435, 340), (335, 320), (295, 180), (55, −60). First seen in chat 2's map | 20–40 km | Leave, unless the mountains are rebuilt anyway | Add fine ridge detail to crests only | Under 15 % of the steep front below 0.7 (crest detail over gully detail) |
| UN-013, med | Blind check failed: 24 of 30 Vale windows flagged, 3 of 30 real ones. All 21 mountain and plateau windows, 3 of 6 floor, 0 of 3 savanna | 10 km | Follows UN-020 and UN-021 | As those two | References + 6 |
| SP-037, med | Narrow ridges beside streams: 12.5 km long and 15–30 m high, (254.4, 256.8) to (248.6, 246.1); shorter at (214, 174), (219, 179), (187, 135). Old | close up | Optional. Keep ~1,025 m of ground between the lake and the stream beside it | Cut them down to the plain | No ridge over 8 m high and 2 km long on the floor, fans excepted |
| SP-038, med | Rivers that run level, then drop: (238, 280); (139.5, 106–112); (172.2, 109.8), 23 m in 0.4 km; (178.7, 25.8), 8 m; level at (161–165, 77–80) | hard to see | Optional. Side streams may move | Regrade each bed evenly, lowering only | No reach over 3 km under 0.15 m/km with over 2.5 m/km on both sides |
| UN-024, low | Hard-edged valley floors, (235, 314–321), (132, 196), (287, 296); parallel tracks in the fan slot (237–241, 175–178) | 10–20 km | Leave | Soften the edges; merge the tracks | Ground beside the floors 9° or less |
| UN-025, low | Ditch along the outer 1–1.5 km of all four map edges, 55–110 m low on average. Old | any view of the edge | **Crop it** in every picture | None on the height map | Under 20 m |
| UN-026, low | Straight sides of the gorge funnel, 33 and 28 km | 60–100 km | Leave: the funnel is a fixed fact | None | Under 30 km |
| UN-005, low | Savanna's fine relief is low (2.3 m) | not noticeable | Leave | None | None |
| SP-032, low | Floor: 30 % of 3 km boxes are flat, aim was half; old crinkled bumps at x 180–190, y 194–204 and x 222–234, y 204–222 | close up | Leave | Smooth the bumps' edges | By eye |
| SP-039, low | The savanna's second river (27,200 km²) leaves the map by itself at (259, −80), 40 m below the main river | not a visual fault | **One sentence in the notes** (S5e): it drains to a lower basin further south | None | The note exists |

Also for the notes (S5e): the ground steepens below ~1,150 m along ~30 % of the mountain foot. An old lake shore can explain it.
