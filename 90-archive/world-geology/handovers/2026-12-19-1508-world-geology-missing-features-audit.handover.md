---
type: handover
project: world-geology
status: used
created: 2026-12-19
---

**Goal:** a one-off science and naturalness audit asking: **is anything missing from the landscape that should be there?** The output is a report for Rick only. He decides later what, if anything, goes into the next map run.

**Known:** height map v4 rev 1 is the latest. Metals and gems are in the notes but not on the maps ([[world-geology-D026-metals-and-gems]]); passes are on hold ([[world-geology-D027-passes-removed-for-now]]).

**Files:** [[Landscape Notes]] · `Mapping/audit-kit/HANDOVER.md` §3, §5 · [[world-geology-D015-v3-1-feature-set]] · feature maps 10–15 · `Mapping/drafts/v4r1/dem/` (README; DEM copy only) · [[2026-12-17-uniformity-world-geology]] (findings only).

**First action:** before opening the notes or maps, write the list of expected features (step 1 below).

**Done when:** the report is in this project's `reports/` and summarised in chat in ≤10 lines. Nothing else changes.

## Detail

### Scope
- **In:** the natural landscape before people. Geology and structure, landforms, rivers, lakes and groundwater, climate features, soils, and vegetation zones at landscape scale. Cover the floor, inner slopes, crests, NE and SW blocks, gorge, outer faces, NW dry ranges and plateau, and savanna.
- **Out:** people and their effects (roads, passes, towns, mines, waste rock), story and plot, build scripts, and whether existing features are right (other audits cover that).
- This is not a run of the science-plausibility or uniformity inquisitor: no score, no `WG-SP`/`WG-UN` IDs, no charter change. Their certainty labels and analogue rule apply.

### Method
1. **Expected list, made blind.** From HANDOVER §3 and the light boot only, list what a tropical, non-volcanic, fault-bounded mountain basin of this size, height, rainfall and history should contain, zone by zone. Save it in the report before reading the notes.
2. **Present list.** What the notes describe, what the maps show and what the height map holds. A feature can be in one and missing from another.
3. **Compare.** Put each gap in one class:
   - **A. Should be there:** its absence is physically odd.
   - **B. Usually there:** most real equivalents have it.
   - **C. Optional:** plausible, but nothing is wrong without it. Keep this list short.
   - **D. In the notes, but not on the maps or height map.**
4. **Check each gap against the height map** (on a copy) where it can be measured, and against a real analogue. Reference tiles are in `Repos/vale13-reference-dem/`.
5. **Try to disprove each A and B finding.** Drop it, or lower its class, if the vale's own conditions explain the absence.

### Each finding gives
ID (`GAP-01` on) · class · what is missing · where, on the km grid · why it should be there · certainty · real analogue, only if sure · what adding it would take (notes only, map symbol, or height map change) · any HANDOVER §3 fact it touches · overlap with the fixes accepted in [[world-geology-D025-s4-uniformity-triage]].

### Rules
- Report only: change no notes, maps, height maps, HANDOVER, specs, decisions or state. Create no inbox item. A log line is fine.
- Rick already chose the feature set (D015). The full catalogue and his selection are in `Mapping/archive/v3.1/vale13_v3.1_draft_notes.md`; read the catalogue and "Selected features" sections at step 3, not before. If a gap is something he turned down, say so; don't present it as new.
- An already accepted uniformity fix (such as savanna relief, inselbergs or shoreline ridges) is listed as "already planned", not as a new gap.
- A short list is a good result. Don't pad it. Include a section on what was checked and found complete, and one on what couldn't be checked.
- The DEM may be loaded as a copy for this audit (Rick asked for a science and naturalness audit, 2026-12-19); never change the original.
- Write for an informed amateur: explain technical terms briefly; metric only.

### Report
`20-projects/world-geology/reports/YYYY-MM-DD-missing-features-audit-world-geology.md`, with frontmatter like the other reports there. Order: verdict in 3–5 lines, summary table, findings by class, complete areas, limits, then the blind list as an appendix. Images go in `Claude outputs/`, linked from the report.
