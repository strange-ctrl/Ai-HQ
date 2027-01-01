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
| Logs sit in each project | Your choice, 1 Jan. The dashboard combines the latest lines |
| No community plugins needed | The dashboard uses only what Obsidian includes |
