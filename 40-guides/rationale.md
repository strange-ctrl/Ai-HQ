---
type: guide
---
# Why AI HQ is built this way
Full record: `ai-hq-rebuild-plan.spec` and `ai-hq-rebuild-findings.spec` in Claude-HQ.

| Choice | Why |
|---|---|
| One task file instead of handovers | 45 handovers in five weeks, 27 over their limit, and one dropped work you had accepted |
| Accepted items are guarded by a script | The same case: a reply on one point was taken as a yes to cutting others |
| No main chat, and no locks | The main chat was lost on 16 Dec and the record went stale. A lock left by a lost chat would block the next one |
| A check before each save | Two chats on one task can't silently overwrite each other |
| One file per decision and inbox item | Two chats rarely touch the same file |
| A script does the mechanical work | The same result every time, for very few words |
| Rules under 450 words, summaries under 150 | Every chat reads both |
| Three short files point to one `rules.md` | Each app looks for its own file name; one master can't drift |
| The project text says to read the rules | In the stage 1 trials the rules file didn't load by itself |
| Progress counts milestones | The old percentage was typed by hand and read 95 % with phases not started |
| Auditors connect only their own folder and the work | Anything else they see could sway them |
| A major audit's second message comes after the findings are saved | The accepted list can't steer the first look |
| An accepted finding goes straight into a task | Once, a handover dropped accepted findings (B018) |
| Mistakes are logged as they happen | A review at the end can only use what was written down |
| Logs sit in each project | Your choice, 1 Jan. The dashboard combines the latest lines |
| The daily check posts only when something is new | 22 of 27 old inbox items closed the day they were raised: too many notes hide the ones that matter |
| The dashboard shows when the check and backup last ran | A test task reported success and left no file, and backups have stopped without anyone noticing |
| No community plugins needed | The dashboard uses only what Obsidian includes |
