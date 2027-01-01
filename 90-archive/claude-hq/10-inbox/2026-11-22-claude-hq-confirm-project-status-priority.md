---
type: inbox
kind: question
project: claude-hq
from: claude
status: closed
closed: 2026-11-22
done: true
priority: med
created: 2026-11-22
---
## Ask
Set project priorities and confirm paused projects. Tick any that apply, then tick `done` at the top.

## Context
[[#Detail]] · [[claude-hq-D001-project-slugs]]

## Q1. Which are high priority? (unticked = med)
- [x] claude-hq
- [ ] roll-smith
- [x] finance-app
- [ ] vault-creator
- [ ] world-geology
- [ ] toolkit
- [ ] long-ebb
- [ ] guards-wwn
- [ ] red-maw-dnd
> Answer:

## Q2. Which are low priority?
- [ ] claude-hq
- [ ] roll-smith
- [ ] finance-app
- [x] vault-creator
- [ ] world-geology
- [ ] toolkit
- [x] long-ebb
- [ ] guards-wwn
- [ ] red-maw-dnd
> Answer:

## Q3. Which are paused?
- [ ] claude-hq
- [ ] roll-smith
- [ ] finance-app
- [ ] vault-creator **(my guess)**
- [ ] world-geology
- [ ] toolkit **(my guess)**
- [ ] long-ebb
- [ ] guards-wwn
- [ ] red-maw-dnd
> Answer: none

## Detail
### Ask
Two of the statuses were guesses, and no project has a priority yet. Please confirm or correct the table, and I'll update the state files.

### Context
[[claude-hq-D001-project-slugs]]. I left `priority:` blank in every state file rather than invent it.

### Options
| slug | status (now) | priority (you choose high / med / low) |
|---|---|---|
| claude-hq | active | |
| roll-smith | active | |
| finance-app | active | |
| vault-creator | paused (guess) | |
| world-geology | active | |
| toolkit | paused (guess) | |
| long-ebb | active | |
| guards-wwn | active | |
| red-maw-dnd | active | |

Outcome: priorities set in every state file: high claude-hq, finance-app; low vault-creator, long-ebb; med the rest. Nothing paused, so toolkit and vault-creator are now active.
