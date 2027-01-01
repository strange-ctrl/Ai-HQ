---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D016
status: accepted
date: 2026-12-12
supersedes:
---

## Context
The full science audit of the v3.1 draft ([[2026-12-12-science-plausibility-world-geology]], 80/100) raised WG-SP-010–021, each with a proposed fix. Rick reviewed it on 2026-12-12.

## Decision
Settled by Rick, 2026-12-12:
1. All of the audit's proposed fixes are accepted ([[2026-12-12-world-geology-review-science-audit-v3-1]]).
2. **v4** = the v3.1 draft changes ([[world-geology-D013-v3-1-draft]], [[world-geology-D015-v3-1-feature-set]]) plus those fixes.
3. v4 also changes the map scale and reviews which maps the set contains.
4. **Height map at 50 m cells** (Rick, 2026-12-12), up from 100 m, over the same extent (x −115 to 465 km, y −80 to 510 km): 11,600 × 11,800 cells. The goal is more real detail per km, not a larger area.
5. **Maps:** the combined v3 + v3.1 list without duplicates (19 maps), each at twice its current px/km and over the same area as now.

## Why
It folds the draft and its fixes into one next version, rather than approving v3.1 and then patching it.

## Consequences
- The audit's owner questions Q1–Q4 (changes to HANDOVER §3) still need answers before v4 is built.
- The name v4 was used before, for the draft archived in [[world-geology-D012-archive-v4-draft]] (`Mapping/archive/v4-draft-2026-12-08/`). This v4 is a new build and doesn't reuse that draft.
- v3 rev 3 stays current until Rick approves v4.
- A 50 m height map needs new detail at 50–100 m scales (finer valleys and hillslopes), not just a resampled 100 m grid. The size, slope, concavity and drainage checks must be re-run on it.
- Rollout plan: [[world-geology-v4-rollout.spec]] (stages S0–S7).
- S0 settled (Rick, 2026-12-12): Q1–Q4 answered as in the spec; map 19 is the floor before/after v3.1 → v4; map 10 is one file plus 2 × 2 tiles; styles, extent and grid, 16-bit height scale and rainfall field carried over.
