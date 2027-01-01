---
type: guide
---
# When something goes wrong
| What happened | What to do |
|---|---|
| **A chat was lost or froze** | Open a new one and say `continue`. It starts from the last save |
| **You reopened an old chat** | Say `read the task again first`. If you forget and the task has changed, its save is refused, not written over |
| **Claude reports a clash** | It shows both versions. Say what to keep. The refused one is also in `90-archive/clashes/` |
| **Claude doesn't know the commands** | Check `Ai HQ` is connected, then send `Read rules.md in Ai HQ` |
| **Something wrong was saved** | Tell Claude what's wrong. Each saved step is a line in the project's log. Obsidian's File recovery may hold earlier versions of a note, and so will git once it's set up |
| **The dashboard looks out of date** | Ask `refresh the dashboard`. It also refreshes at every save |
| **A scheduled task says it succeeded** | Check that its file exists. On 1 Jan one reported success and left no file |
| **You want the old HQ back** | `Claude-HQ` is unchanged apart from the rebuild's own plan, findings, state and log. Connect it instead of `Ai HQ` |

Ask Claude to add a repeating fault to [[hq-care.faults]].
