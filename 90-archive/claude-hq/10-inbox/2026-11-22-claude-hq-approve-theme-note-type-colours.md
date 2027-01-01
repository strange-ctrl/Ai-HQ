---
type: inbox
kind: approval
project: claude-hq
from: claude
status: closed
closed: 2026-11-22
done: true
decision: approved
priority: low
created: 2026-11-22
---
## Ask
May I add a `cssclasses` line to 7 templates so each note type shows a small coloured bar above its title? Tick a decision below, then `done` at the top.

## Context
[[claude-hq-theme-spec]] · [[claude-hq-theme-preview]]

## Q1. Which templates?
- [x] a. inbox, state, board, spec, report, decision, log **(recommended)**
Why: these are the types you scan daily; the rest stay plain.
- [ ] b. Only inbox and state
- [ ] c. None, keep notes uncoloured
> Answer:

## Decision
- [x] Approve
- [ ] Changes (write them below)
- [ ] Reject
> Changes:

Outcome: option a approved. `cssclasses: hq-<type>` added to the inbox, state, board, spec, report, decision and log templates; new notes get the bar. See [[claude-hq-theme-spec]].
