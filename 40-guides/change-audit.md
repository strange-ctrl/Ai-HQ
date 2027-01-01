---
type: guide
---
# What changed
One dated entry per version, newest first.

## 1 Jan 2027: switch over (rebuild stage 6)
**New:** a daily check (`hq.py daily`), run by a scheduled task about 6 pm. The dashboard also shows milestones, planned projects, and when the check and the backup last ran. Ongoing projects show tasks finished in 30 days (Rick, 1 Jan).
**Changed:** a summary's word limit no longer counts the part the script fills in (fault F4). An update you've ticked is no longer reported as an answer. One test assumed Gemini had never set itself up; fixed.
**Archived:** the rest of Claude-HQ's records, copied to `90-archive/claude-hq/`. The originals stay where they are.
**Not carried over:** Roll Smith, The Long Ebb and Toolkit, which were empty (Rick, 1 Jan). Weekly summary and weekly tidy, offered but not chosen.

| Claude-HQ | AI HQ |
|---|---|
| Morning check-in and weekly sweep, planned but never scheduled | One daily check, which says nothing when all is well |
| Backup trusted to run | Backup's last time on the dashboard, and a note when it's late |

## 1 Jan 2027: audits, project reviews and other models (rebuild stage 5)
**New:** commands `review` and `job for <model>`; `audit` is no longer a draft. Library folders `auditors`, `inquisitors` and `models`, and the page `lessons`. Two auditors in red-maw. An audits table on the dashboard. A mistake line in project logs.
**Rules changed (Rick's yes, 1 Jan, 16:40):** another model may also write in its own set-up folder and, as an auditor, in its own audit folder; mistakes are logged as they happen; a new chat says when an audit, review or job has finished.

**Same day, fixed:** Gemini connects only one folder per chat, so its jobs and audits now hold exact copies of the files. The copies stay out of the GitHub backup.

| Claude-HQ | AI HQ |
|---|---|
| Charter and rubric per Inquisitor, scores out of 100 | Half a page per auditor; must fix, should fix, minor |
| "Inquisitor" checked the work | Auditors check the work. The Inquisitor reviews how a project was run |
| The auditor connected all of HQ | Only its own folder and the files' folder |
| Review items in the inbox | The next chat says it's finished; each finding is answered in chat |

## 1 Jan 2027: "Now" keeps itself current
In the live test, a project's summary still said "Just set up" after four saved steps, because only a separate command changed it. The script now fills in "Now" at every save, from the task files and log. Changed: `hq.py`, its tests, `save`, and the by-hand steps. Typed notes are kept, with their date.

## 1 Jan 2027: first version (rebuild stage 2)
Compared with Claude-HQ.

| Claude-HQ | AI HQ |
|---|---|
| State file and board per project | A short summary with milestones, plus task files |
| Handovers, `start`, `checkpoint`, `task:`, session-end ritual | Retired. `continue` and `save` |
| `CLAUDE.md` with boot steps, and ten laws | `rules.md`, and one script command to open a project |
| Commands in geology's own files | Ten commands in the Library, listed by `commands` |
| Inbox items with a set layout and word limits | An item is one question with an `answer` box and a `done` tick |
| Shared `50-logs/`, one file per chat | One log inside each project |
| Typed percentage | Milestones finished |
| Campaigns in a `ttrpg-campaigns/` folder | Every project directly under `20-projects/`; parts use a double dash |
| Hooks that work only in Claude Code | Checks in the script, for any model that can run it |

**Copied unchanged:** landscape-consultant persona, ideas list (its two links point to a note still in Claude-HQ), Strata theme.
**Left in Claude-HQ until stage 6:** the three old workflows, twelve templates, laws, auditors, reports, logs.
**Not carried over yet:** all real projects (stages 3 and 4), audits (stage 5), scheduled updates and archive (stage 6).
