---
type: handover
project: world-geology
status: used
created: 2026-11-22T22:34
---

**Goal:** design, with Rick, an Inquisitor for `world-geology`: an adversarial auditor of scientific accuracy and plausibility in the Vale work.

**How to work:** make no assumptions. Ask Rick at every open choice (≤3 questions at a time, options with one recommended), and draft only what he has agreed.

**Known**
- No Inquisitors exist yet; this is the first. `40-order/inquisitors/` is empty, and the project's `inquisitors: []`.
- The design is in [[claude-hq-blueprint]] §4.6 (Order) and Law 7 (Inquisitors never implement).
- Templates: [[charter]], [[rubric]], [[report]].
- Useful source: `Mapping/audit-kit/HANDOVER.md` §1 (audit rules) and §5 (known weaknesses).

**First action:** read §4.6 (`sed -n '306,369p'`), then ask Rick where it lives (`40-order/` or the project's `order/`) and what it audits.

**Done when:** Rick approves the charter and rubric, and an approval item adds it to `inquisitors:`.

Outcome (2026-11-22): done. Approved via [[2026-11-22-world-geology-approve-science-inquisitor]].
