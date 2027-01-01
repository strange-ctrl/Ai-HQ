---
type: roadmap
project: world-geology
status: approved
updated: 2026-12-19T15:06
approved: 2026-12-08
---

# world-geology roadmap to completion

**Complete means:** the Vale's geology and layout are settled and final, the final maps are generated, and the landscape is working and scientifically sound, so Rick can start building the adventure inside it (Rick, 2026-12-08).
**Shape (Rick, 2026-12-08):** pristine landscape first → human impacts over the centuries → Red Hand to Red Maw conversion → repeated audits → final maps. Changes are expected in every phase; each phase may reopen earlier maps.
**Estimate:** 11–15 sessions.

## Progress
- [x] P1 v4 workshop (2026-12-08): held; drafts archived, v3 rev 3 kept ([[world-geology-D012-archive-v4-draft]]). P1/P2 to be reworked.
- [ ] P2 v4 full rebuild
- [x] P3 Pristine landscape: audit and rework until approved (2026-12-24, [[world-geology-D039-satellite-image-accepted]])
- [ ] P4 Human impacts over the centuries
- [ ] P5 Red Hand → Red Maw conversion analysis
- [ ] P6 Final audits (accuracy and adventure balance)
- [ ] P7 Final maps and close

## P1. v4 workshop (1 session, 2026-12-08)
Model the **pre-drought** landscape (D010 §1 set aside for now).
- Floor +25%; thornwaste moved to the NE; much larger NE range; bigger lake and marsh; an extra pass.
- Settle the floor-widening question: do the ranges push outward, or does the floor eat into them?
- Settle Q4 (lake) and Q5 (far pass) from [[2026-12-06-world-geology-adaptation-open-choices]]; Q1–Q3 wait for P5.
- Rough maps in `Mapping/archive/v4-draft-2026-12-08/`; review with Rick.
**Done when:** Rick approves the v4 draft direction, recorded as a decision (D012). Replaces the planned v3 rev 4 ([[conversion-adaptation-height-map-changes]]).

## P2. v4 full rebuild (1–2 sessions)
- Height map v4 (16-bit PNG + metres TIFF) with a README (scale, base, changes from v3).
- Redraw all six maps as `vale13_v4_*`; move v3 maps and DEM to `Mapping/archive/`.
- Update `Landscape Notes.md` to v4 (one version).
**Done when:** the v4 DEM, six maps, README and notes are in `Mapping/`, and v3 is archived.

## P3. Pristine landscape (2–3 sessions)
The natural Vale, before people.
- Science-plausibility diff audit on v4 (changes since the 12 Dec report; D021), then a uniformity (naturalness) audit, science re-check, satellite render ([[world-geology-p3-audits-and-satellite.spec]]); fix findings as v4 rev N; redraw affected maps.
**Done when:** Rick approves the pristine landscape (decision file). That set is frozen as the baseline the later phases build on.

## P4. Human impacts over the centuries (2–3 sessions)
How settlement has changed the land since first arrival.
- Settlement history in stages (dates to agree with Rick): clearing, farming and grazing, roads and fords, towns, mills and drainage, quarries or mines, soil loss and siltation.
- Passes: revisit routes P1–P8, taken off the maps in P3 ([[world-geology-D027-passes-removed-for-now]]); start from the table in the notes.
- Maps of the present-day human landscape: land use, settlements and roads, altered rivers, lake and marsh; a short history section in the notes.
- Any terrain changes (drained marsh, cut banks, dams) go into a derived DEM; the pristine baseline is never edited.
**Done when:** Rick approves the human-landscape maps and history.

## P5. Red Hand → Red Maw conversion analysis (2–3 sessions)
Check the Vale has every landscape component the adventure needs.
- List every location and terrain the adventure uses (summarised, never quoted) and match each to a place in the Vale; gaps and misfits become changes.
- Settle Q1 (fane), Q2 (muster) and Q3 (Part II route).
- The drought summer (D010): lake level, marsh, rivers and vegetation for play.
- Site map of the key locations; clear `## Open questions` in the notes.
**Done when:** every component has a place on the map, the drought state is drawn, and Rick approves the conversion.

## P6. Final audits (2 sessions)
- Run the science audit over the full set at least twice, balancing accuracy against adventure needs; fix between runs.
**Done when:** Rick is satisfied with the last audit run (no findings he wants fixed).

## P7. Final maps and close (1 session)
- Generate the final map set and DEMs; final notes and README; an index note in `Mapping/` for campaign prep.
- Archive drafts; close the project (`status: complete`); archive the old Claude Project.
**Done when:** the final maps are generated and Rick confirms he can start building the adventure.

## Links
[[world-geology.state]] · [[world-geology.board]] · [[world-geology-D010-red-hand-conversion-basis]] · [[world-geology-D011-retire-height-map-v1]]
