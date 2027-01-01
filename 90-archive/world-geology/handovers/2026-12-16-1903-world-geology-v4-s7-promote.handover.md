---
type: handover
project: world-geology
status: used
created: 2026-12-16
---

**Goal:** v4 stage S7 of [[world-geology-v4-rollout.spec]]: promote v4. Rewrite Landscape Notes and HANDOVER §3 for v4, archive v3 rev 3 and the v3.1 draft, move v4 into `Mapping/current-v4/`, delete `drafts/v4/work/`, close board card P2.

**Known:**
- All 19 v4 maps are done and approved, in `Mapping/drafts/v4/maps/` (S6: [[world-geology-D019-s6-map-choices]]). Height map v4: decoded sha256 `4faf59d7…4815f3b3`, catchment above B 44,016 km², lake catchment 6,996 km² ([[world-geology-D018-height-map-v4-approved]]).
- The §3 wording for Q1–Q3 is ready in the spec under S0. Q4 (saddle) is unchanged.
- Facts that change in the notes: the remnant lake (surface 1,016 m, 123.5 km², max depth 215 m) and the delta; the NW tilt (0.35 m/km, NW floor lowered by up to ~18 m) and the backswamp channels; the new course and oxbows; the trench dying out at ~70 km and the reversed old course (D017); the col at ~1,515 m; and the peaks at 3,804 m and 3,719 m (were 3,777 and 3,709; Landscape Notes and HANDOVER don't quote them, but check the route key and any campaign-facing text in `Mapping/`). Probe numbers are in `drafts/v4/work/vale13_probe_v4s4fix.json`.
- Rainfall: the v4 maps use the v3 field (catchment 1,442 mm). Forced uplift gives 751 mm on v4, the same verdict as 2026-12-05 (convective rain carries about half). State it under Climate › Rainfall (the C2 patch).
- `drafts/v4/work/` is 207 MB in 25 entries, including the S4-superseded maps.

**Files:** `Mapping/Landscape Notes.md` (v3, ~3,900 words; find sections with `grep -n '^#'`), `Mapping/audit-kit/HANDOVER.md` §3, the READMEs in `drafts/v4/dem/` and `drafts/v4/scripts/` (S6 in `scripts/s6/README.md`), and the S1–S5 results in `drafts/v4/work/`.

**First action:**
1. Draft the Landscape Notes rewrite for v4 (one version only; sources rank HANDOVER §3 > v4 DEM > v7 notes). Show Rick the changed sections first.
2. Apply the S0 wording to HANDOVER §3.
3. Raise approval items: archiving v3 rev 3 and v3.1 under [[archive-sweep]] (Law 3), and deleting `drafts/v4/work/` (Law 1). Move or delete nothing before approval.
4. After approval: move v4 into `Mapping/current-v4/` (dem, maps, scripts) and fix any paths that point to `current-v3r3/`.

**Watch out:**
- Shared vault: touch only Vale geology files, `Mapping/` and `Conversion Notes/` (D010). Never touch `red-maw-dnd` campaign files.
- Bulk moves need approval (Law 3); deletions need approval (Law 1).
- Ask Rick conversationally, one question at a time, don't assume, and discuss what each choice implies.

**Done when:** the notes and §3 describe v4; v3 rev 3 and v3.1 are archived and `work/` deleted (both approved); v4 is in `current-v4/`; P2 is Done; a decision is written and the state file updated.
