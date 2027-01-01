---
type: inbox
cssclasses:
  - hq-inbox
kind: approval
project: world-geology
from: claude
status: closed
done: true
decision: approve
priority: med
created: 2026-11-22
closed: 2026-11-22
---
## Ask
Approve [[science-plausibility.charter]] and [[science-plausibility.rubric]]. On approval, Claude adds `science-plausibility` to `inquisitors:` in [[world-geology.project]].

## Context
Check the rubric's 0–4 anchors and "not assessable" rule: you didn't choose these. See [[#Detail]].

## Decision
- [x] Approve
- [ ] Changes (write them below)
- [ ] Reject
> Changes:

Outcome: approved 2026-11-22; `science-plausibility` added to `inquisitors:` in [[world-geology.project]]; handover [[2026-11-22-2234-world-geology-science-inquisitor.handover]] closed.

## Detail
Agreed in chat 2026-11-22: global in `40-order/` (scope multi, target world-geology); audits Vale notes + DEM outputs, not scripts; manual trigger only; first run full, then diff unless asked; four subjects (geology, geomorphology, hydrology, climate); HANDOVER §1 rules as-is; five criteria; 0–4 ×5 = 100; Impossible=high, Unlikely=med, note inconsistency=low; token checks excluded; IDs `WG-SP-###`.

Drafted by Claude, not yet agreed:
- Anchors: 4 = no high/med, ≤2 low · 3 = no high, 1–2 med or ≥3 low · 2 = no high, ≥3 med · 1 = one high · 0 = ≥2 high.
- Not assessable (data missing, e.g. v1 DEM): blank score, max_score −20.
- Each finding counts under one criterion only.
- Contradictions between sources become `low` findings, never guessed.
