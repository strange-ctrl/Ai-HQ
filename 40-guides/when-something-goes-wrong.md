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
| **Something wrong was saved** | Tell Claude what's wrong. Each saved step is a line in the project's log. Obsidian's File recovery may hold earlier versions of a note, and so does the GitHub backup (`ai-hq`), made every 30 minutes while Obsidian is open |
| **An auditor's chat ran out or was lost** | Open a new one with the same folders and message. It carries on from its file |
| **An audit is done but shows as unfinished** | Its file still says `status: open`. Ask that chat to finish its file |
| **The dashboard looks out of date** | Ask `refresh the dashboard`. It also refreshes at every save |
| **The daily check shows as late, or not run yet** | The Mac may have been asleep or the app closed. Or the folder isn't allowed yet: open the task in the Claude desktop app, and allow `Ai HQ` if it has a warning mark. Say `run the daily check`, and see whether it runs by itself the next day |
| **The backup shows as late** | Is Obsidian open, with the `Ai HQ` vault? If so, run "Git: Commit-and-sync" from its command palette. If it keeps happening, look in the Git plugin's settings for the option that backs up only after you stop editing: while it's on, each change seems to restart the 30 minutes |
| **A scheduled task says it succeeded** | Check that its file exists. On 1 Jan one reported success and left no file |
| **You want the old HQ back** | `Claude-HQ` is unchanged apart from the rebuild's own plan, findings, state and log. Connect it instead of `Ai HQ` |

Ask Claude to add a repeating fault to [[hq-care.faults]].
