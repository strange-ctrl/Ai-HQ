---
type: handover
project: world-geology
status: used
created: 2026-12-19
---

**Goal:** a one-off age audit asking: **does each part of the landscape look its own age?** Rick is concerned that, built all at once, it all looks recently formed. The output is a report for Rick only. He decides later what goes into the next map run.

**Known:** the yardstick is the timeline in [[world-geology-D029-landscape-timeline]]. Height map v4 rev 1 is the latest. The fixes in [[world-geology-D028-missing-features-accepted]] and [[world-geology-D025-s4-uniformity-triage]] are accepted but **not built**.

**Files:** D029 · D028 · [[Landscape Notes]] · `Mapping/audit-kit/HANDOVER.md` §3 · [[2026-12-19-missing-features-audit-world-geology]] · feature maps 10–15 · `Mapping/drafts/v4r1/dem/` (README; DEM copy only).

**First action:** from D029 and HANDOVER §3 only, write what each area should look like at its age (step 1 below), before opening the notes, maps or DEM.

**Done when:** the report is in this project's `reports/` and summarised in chat in ≤10 lines. Nothing else changes.

## Detail

### Scope
- **In:** the natural landscape before people. Cover the NW plateau and dry ranges, crests, NE and SW blocks, inner slopes, fans, floor, lake and delta, river courses, trench, gorge, outer SE face and savanna.
- **Out:** people and their effects, story, build scripts, and missing features already covered by GAP-01 to 16.
- Not a run of the science-plausibility or uniformity inquisitor: no score, no `WG-SP`/`WG-UN` IDs, no charter change.

### Method
1. **Expected look, made blind.** Area by area: its age, and what that age should show in shape, wear, valley form, soil and weathering depth, sediment and vegetation. Save it in the report first.
2. **Test the timeline itself.** Check that D029's dates and order agree with each other, §3 and the notes. Two checks are required:
   - **The lake.** Could it stay below its ~1,100 m crest from ~70,000 to ~15,000 years ago? Use a water balance: lake area by level from the DEM (~14,200 km² at the crest), rain on the lake, evaporation 1.5–2.0 m a year *(assumed)*, and inflow at a range of glacial climates against today's ~600 m³/s. Say how dry it had to be, whether one wet spell would have overtopped the dam, and what that does to the lake level, clay and shorelines.
   - **Uplift, erosion and fill.** Do the uplift, the rock worn off the ranges, the surviving limestone in the SW and the 2–4 km of fill add up?
3. **Order of events.** Where features meet, does the younger one cut, bury or sit on the older one? For example: old surface and valleys; fans and the 1,100 m shore; trench and lake clay; old and new river courses; moraines and outwash; scar and gorge wall.
4. **Measure apparent age on the height map** (on a copy), by area: how rounded the crests are, slope, share of old gentle ground, valley-floor width, how cut up the surfaces are, channel steps, and fan channel depth. Then ask whether areas of different age differ at all. Compare with the reference tiles in `Repos/vale13-reference-dem/`.
5. **Check soils and weathering** in the notes: deep old soils on old ground, thin young ones on fresh ground.
6. **Judge against the plan.** For each mismatch, say whether D025 or D028 already fixes it, fixes it in part, or leaves it.
7. **Try to disprove each finding.** Drop it, or lower its class, if the Vale's own conditions explain it.

### Classes
- **A. Wrong age:** can't be the age D029 gives, or the order of events is impossible.
- **B. Looks the wrong age:** possible, but reads as clearly older or younger than it is.
- **C. Missed chance:** nothing wrong, but a small touch would show age better. Keep this list short.
- **D. Timeline problem:** D029 itself needs changing. Give the options; don't choose.

### Each finding gives
ID (`AGE-01` on) · class · area and km grid · age by D029 · what it looks like now, measured where possible · what it should look like · certainty · real analogue, only if sure · smallest fix (notes only, map symbol, or height map) · any HANDOVER §3 fact it touches · overlap with D025 and D028.

### Rules
- Report only: change no notes, maps, height maps, HANDOVER, specs, decisions or state. Create no inbox item. A log line is fine, and mark this handover used.
- **Not everything should look old.** In a rising range, steep slopes, sharp valleys and fresh fault scarps are right. Don't recommend smoothing the mountains to make them look old.
- D029 marks each date *agreed*, *default* or *notes*. Defaults may be questioned freely; question an agreed date only with evidence, as class D.
- HANDOVER §3 facts are fixed.
- A short list is a good result. Include a section on areas that already look their age, and one on what couldn't be checked.
- The DEM may be loaded as a copy for this audit (as in the missing-features audit, 2026-12-19); never change the original.
- Write for an informed amateur: explain technical terms briefly; metric only.

### Already measured (missing-features audit; don't redo)
- NW plateau: no ground under 5° mean slope over 1 km; real tiles 25–79%.
- Fans: channels typically 2–4 m deep; slope smooth through 1,100 m, so no sign of two ages.
- Mountain valley floors: median 0.09 km wide, against 0.16–0.18 km in real tiles.
- Small channels show no preference for the rock bands (26%, against 25% by chance).
- Gentle high ground (under 5°): ~12 km² near (71, 110) and ~5 km² near (68, 121), both ~3,390 m; the dead-level table near (118, 191), ~3,057 m, is an error already due to be reshaped.

### Practical
- The DEM is 327 MB. The first staging call may time out; call it again for the same path. Analyse in the cloud workspace: the device shell has no scipy. Check the decoded hash against the README.
- Grid: x = −114.975 + 0.05·col, y = 509.975 − 0.05·row.

### Report
`20-projects/world-geology/reports/YYYY-MM-DD-age-audit-world-geology.md`, with frontmatter like the other reports there. Order: verdict in 3–5 lines, summary table, the timeline check, findings by class, areas that look their age, limits, then the blind list as an appendix. Images go in `Claude outputs/YYYY-MM-DD-age-audit-world-geology/`, embedded in the report.
