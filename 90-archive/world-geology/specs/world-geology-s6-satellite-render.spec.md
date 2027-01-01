---
type: spec
cssclasses:
  - hq-spec
project: world-geology
status: done
created: 2026-12-23
updated: 2026-12-24
---

# S6 plan: satellite render of the Vale

**Goal:** one straight-down, true-colour image of the pristine Vale that passes for a satellite mosaic. Plans S6 of [[world-geology-p3-audits-and-satellite.spec]]. Map: v4 rev 2 ([[world-geology-D038-v4r2-promoted]]). Read [[world-geology-known-map-issues.spec]] before starting.

## Settled with Rick (2026-12-23, in chat)
| Choice | Answer |
|---|---|
| View | Straight down, north up. No oblique |
| Vegetation | Natural, no people: map 6's rules. No "today" version |
| Season | Early dry season, a month or two after the rains |
| Extent | x 40–360, y 30–360 (320 × 330 km), same as map 9 |
| Ground without rainfall data | Carry the rainfall outward, then map 6's rules: 900 → 700 mm to the far SE corner, 500 → 350 mm to the far NW; the other strips keep the nearest value |
| Resolution | 50 m a pixel, 6,400 × 6,600. PNG master, JPEG preview |
| Sky | No clouds or cloud shadows; very light haze |
| Sun | From the NW, 40° up, as map 9 |
| Height | True height, no exaggeration *(proposed; Rick didn't object. Confirm with this plan)* |
| Colour | True colour, not enriched |

## Ground colours
Starting values, to be tuned on the previews.

| Cover | Colour | Notes |
|---|---|---|
| Montane forest | `#26371f` | Bamboo in the upper part: slightly lighter, patchy |
| Submontane and wetter floor forest | `#35482a` | |
| Dry montane forest | `#4a5236` | Juniper and olive, greyer |
| Gallery forest | `#22331f` | Darkest green on the floor |
| Dry floor forest | `#55603a` | Some leaves already dropped |
| Dry thicket and woodland | `#5f6440` | On the savanna: grassy openings `#94754f`, red soil showing |
| Lake-clay grassland | `#a3935f` | Turning gold; greener in the low, damp parts |
| Dry scrub and grassland | `#a08c6b` | NW plateau; darker along drainage lines |
| Heath / moorland and summit rock | `#5a5540` / `#8b8678` | No snow: the summits are below the snowline |
| Permanent swamp | `#2f4732` | Small dark pools in the main swamp |
| Seasonal marsh | `#66753f` | Damp, still green |
| Lake | `#2b4a55` shallow to `#10222f` deep | From the stored lake surface minus the bed |
| Bare rock | `#7d776c`; limestone `#b5ad9a` | Only the steepest ground and highest crests; limestone cliff band pale |

- **Edges:** belts blend over ~1 km with irregular boundaries, not map 6's hard lines. The classes themselves don't move.
- **Texture:** patchy variation inside each cover, at several sizes, with no repeats. It must not look like landforms.
- **Rivers:** the main river at its true width from the notes, 45–235 m, so 1–5 pixels; smaller streams show as greener lines. No drawn blue lines.
- **Haze:** a slight blue lift, strongest on low ground.

## Rules
- Never edit `Mapping/current-v4r2/`. Work in `Mapping/drafts/v4r2/s6/`.
- The outlet bed lies below the lake: draw water from the stored lake surface, never by filling the height map.
- The invented rainfall goes in its own file, `vale13_v4r2_rain_extended_assumed.npy`. Values inside the established data stay exactly as they are.
- Keep ground colour, water, shading and haze as separate layers, so a colour change doesn't mean starting again and P4 can reuse them.
- If a known flaw shows, tell Rick and offer the fix. No retouching without his yes.
- Files over 25 MB go to the Mac in parts; check the hash after joining.

## Render copy (Rick, 2026-12-23, in chat)
- **No more height map revisions.** v4 rev 2 stays as it is; fixes go into a copy of the ground used only for this image. Files: `Mapping/drafts/v4r2/s6/`.
- **Finished 2026-12-24.** Rick approved the E rim's look and the same treatment for the rest. Contents and how to rebuild: `README.txt` in that folder.
- **Changed:** E rim, NE corner, SE front and southern foothills re-carved; y 118 patch and cut spur rebuilt; straight valleys bent; main river re-drawn; W rim, E mountain foot and gorge funnel given bays and spurs; 45° lines cleared.
- **Checks in the frame:** straight reaches on rivers over 50 km² 186 → 21; foggy SE front 42 → 5 %; 45° lines 983 → 19 km at the last step. Main river's bend variety missed the audit's target (length 38 %, height 58 %; aim 40 and 75).
- In the copy, the catchment above B is ~620 km² smaller and the lake's ~470 km² smaller. This applies to the image only, never to the notes.
- Below ~30 km across, re-carved slopes look faceted. Keep views at 40 km or wider.

## Preview windows
Each 40 × 40 km at full resolution (800 × 800 pixels).

| # | Window (x, y) | Checks |
|---|---|---|
| 1 | 125–165, 98–138 | **The straight step at y 118** (UN-022), and the river drop at (148.5, 118) |
| 2 | 275–315, 155–195 | **The SE front:** hairline valleys (UN-020), foggy crests at (295, 180) (UN-021) |
| 3 | 230–270, 235–275 | Lake depth colours, delta, marshy plain, outlet; ridge beside the stream (SP-037) |
| 4 | 168–208, 180–220 | Main swamp, gallery forest, clay grassland; crinkled bumps (SP-032) |
| 5 | 305–345, 230–270 | The E rim's straight cut and square corner (UN-023) |
| 6 | 250–290, 315–355 | Highest crests: rock, moorland, heath, forest |
| 7 | 250–290, 95–135 | Join to the invented savanna |
| 8 | 75–115, 240–280 | Join to the invented NW plateau |

Plus the **whole view at 200 m a pixel** (1,600 × 1,650), where overall colour balance, joins and UN-023 would show. Claude also checks every other place in the known-issues table that lies inside the extent, and shows Rick only those where a flaw is visible.

## Stages
One stage per chat. Rick reviews at each ★.

### S6a. Layers and previews ★
- [x] Check the height map's decoded hash (`bbe5c0dc…499a23c`).
- [x] Rebuild the floor, wetland and river layers (`current-v4r2/scripts/layers.py`; line file in `drafts/v4r2/scripts/s5d/`).
- [x] Extend the rainfall; run map 6's rules over the whole extent.
- [x] Render the previews. Rick asked for four: whole view, lake, swamp, SE front. Approved 2026-12-24.
- **Done when:** the tests below pass and Rick has seen the previews, with any visible flaws named and fixes offered.

### S6b. Adjust, then full render ★
- [x] Make Rick's changes to colour, brightness, texture or haze; show the affected windows again. If the relief looks too flat, show 1.5× height beside true height.
- [x] Once Rick approves the previews, render the full image and its JPEG preview. Done 2026-12-24, accepted 2026-12-24.
- **Done when:** Rick accepts the full image.

### S6c. File it ★
- [x] With Rick's yes, copy the image, preview and scripts into `current-v4r2/`, and the extended rainfall, labelled assumed.
- [x] Add the image to [[Landscape Notes]] with a short caption: natural vegetation, early dry season, which edges are invented.
- [x] Decision file ([[world-geology-D039-satellite-image-accepted]]); tick S6 and P3; P4 is next.

## Tests
| Test | Pass |
|---|---|
| Size and position | 6,400 × 6,600; lines up with map 9 to the pixel |
| Rainfall inside the data | Unchanged, every cell |
| Cover classes inside the data | Same as map 6 before blending |
| Lake | 113.5 km², at 1,016 m |
| Joins to invented ground | Not visible on the whole view or windows 7 and 8 |
| Texture | No repeats, grid or straight lines on the whole view |

## Not included
Oblique views, clouds, a "today" version, labels, and any change to the height map.
