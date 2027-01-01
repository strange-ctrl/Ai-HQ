---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D004
status: accepted
date: 2026-11-22
supersedes:
---

## Context
The Vale needs an adversarial check of scientific plausibility. No Inquisitors existed. Design: [[claude-hq-blueprint]] §4.6.

## Decision
1. **science-plausibility**, global in `40-order/inquisitors/`, scope multi, target `world-geology`: [[science-plausibility.charter]], [[science-plausibility.rubric]] v1.0.
2. Audits Vale notes and DEM outputs (not scripts) for geology, geomorphology, hydrology and climate, against HANDOVER §3, using HANDOVER §1 rules.
3. Manual trigger only, via `task: run the science-plausibility audit`. First run full, then diff unless `full`.
4. Five criteria, 0–4 ×5 = 100. Impossible = high, unlikely = med, source contradiction = low. IDs `WG-SP-###`. No token-efficiency checks.

## Why
Rick's choices in chat, approved in [[2026-11-22-world-geology-approve-science-inquisitor]].

## Consequences
- `inquisitors: [science-plausibility]` in [[world-geology.project]]. How to use it: [[world-geology.guide#8. Auditing the science (the science Inquisitor)]].
- Full-DEM analysis needs [[2026-11-22-world-geology-approve-full-dem-audit]]; until then audits read previews, READMEs and `data/` only.
