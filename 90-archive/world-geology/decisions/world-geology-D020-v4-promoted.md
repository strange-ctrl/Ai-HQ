---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D020
status: accepted
date: 2026-12-16
supersedes:
---

## Context
v4 S7 ([[world-geology-v4-rollout.spec]], [[2026-12-16-1903-world-geology-v4-s7-promote.handover]]): promote v4 to current. The spec planned to delete `Mapping/drafts/v4/work/` (207 MB) at promotion.

## Decision
Rick, 2026-12-16:
1. **Notes:** the v4 rewrite of [[Landscape Notes]] approved and made current. The v3 notes are kept as `archive/v3r3/Landscape Notes v3 2026-12-05.md`.
2. **HANDOVER §3:** the S0 wording for Q1–Q3 applied (vault copy), with D017's note on the steep trench reach.
3. **Archive (Law 3, approved):** `Mapping/current-v3r3/` → `archive/v3r3/`; `Mapping/drafts/v3.1/` → `archive/v3.1/`.
4. **v4 is current:** `drafts/v4/dem`, `maps` and `scripts` → `Mapping/current-v4/`.
5. **`drafts/v4/work/` is not deleted** (Rick). It stays where it is.

## Why
v4 is approved (D018, D019) and folds in v3.1, so both earlier versions become history. Rick wants the build intermediates kept.

## Consequences
- Board P2 is Done. Paths fixed in `current-v4/scripts/probes/load.py`, `s6/m18.py` and the v4 DEM README; the instructions file describes the new layout.
- The audit-kit repo copy of HANDOVER (`~/Documents/Repos/vale13-audit-kit/HANDOVER.md`) no longer matches the vault copy.
- Open in the notes: trench depth at the gorge head (§3 ~40 m, v4 ~30–33 m); route crossings P1/P3/P5/P7.
