---
type: inbox
kind: approval
project: claude-hq
from: claude
status: closed
closed: 2026-11-22
decision: approved
priority: med
created: 2026-11-22
---
## Ask
Approve three Phase 1 choices the blueprint doesn't cover.

## Context
[[#Detail]] · blueprint §2.2, §4.6, §5.2

## Q1. Hook logic lives in `.claude/hooks/warden-guard.py`?
- [x] a. Approve **(recommended)**
- [ ] b. Change it
> Answer:

## Q2. Report template only in `30-library/templates/`?
- [x] a. Approve **(recommended)**
- [ ] b. Also create the `40-order` copy
> Answer:

## Q3. Open findings column: add `open_findings:` to state later?
- [x] a. Approve the later approach **(recommended)**
- [ ] b. Other
> Answer:

> Changes:

Outcome: all three approved as built. `open_findings:` added to Phase 2 in [[claude-hq.state]].

## Detail
### Ask
In Phase 1 I made three choices the blueprint doesn't cover exactly. Approve each one, or tell me to change it.

### Context
Blueprint §2.2, §4.6 and §5.2.

### Options
1. **Hook script location: `.claude/hooks/warden-guard.py`.** The blueprint lists only `settings.json`, `agents/` and `scratch/` in `.claude/`. The hook logic was too long to fit inside `settings.json`, so it lives in this small Python script. If `python3` is ever missing, the hooks stop blocking (they fail open). **Approve / change**
2. **Report template location.** The blueprint lists `40-order/report-template.md`. I put it in `30-library/templates/report.md` instead, with the other templates, to keep one source of truth. **Approve / also create the 40-order copy**
3. **Dashboard "open findings" column.** Bases can't count findings inside report files, so the Active projects table has a marked placeholder. Proposal for later: add `open_findings:` to the state file, kept up to date by the audit run. **Approve the later approach / other**

Known limits of the hooks (not choices, just so you know):
- They're conservative, so a command that merely *mentions* `git commit` inside quotes after a `;` can be refused.
- They only act in Claude Code sessions started in Claude-HQ. A session launched in a repo with `--add-dir` uses that repo's settings.
