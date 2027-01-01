---
type: guide
---
# Full guide
What works the same in every project. What's special to one is in that project's own guide.

## Commands
<!-- commands:start -->
| Say | What happens |
|---|---|
| `new project` | Sets up a project, quick or full |
| `new sub-project` | Adds an ongoing part to this project, with its own memory and commands |
| `new task` | Makes something a task on the spot |
| `continue` | Lists open tasks, or picks up the one you name |
| `status` | Short briefing: where things stand, what is next, what waits on you |
| `save` | Saves everything now and tidies up |
| `audit` | Says major or small and why, then tells you exactly how to set up each auditor's chat |
| `review` | Sets up an Inquisitor to review how a project was run, and what to do better next time |
| `job for <model>` | Prepares a job for another model, such as Gemini; its report comes back by itself |
| `commands` | Lists every command and saved prompt, with links to the guides |
| `save prompt as <name>` | Tidies a prompt, shows you, then keeps it |
| `prompt <name>: <detail>` | Runs a saved prompt, in any chat |
<!-- commands:end -->
A project can add its own. `commands` lists those too.

## Projects
`new project` works in any chat with `Ai HQ` connected. Quick set-up asks for a name, goal, folders and lead model. Full set-up also covers milestones, commands, auditors, tools, sub-projects and which other models may see the files. After a quick one, [[home]] shows what's still missing.

A **sub-project** is an ongoing part with its own memory, named with a double dash (`guards--npcs`). Claude can suggest one; only your yes creates it.

**Now**, in each project's summary, is filled in by script at every save: open tasks, steps done and what's next. A note you ask for is kept above it, with its date.

**Progress** counts finished milestones. Change them at any time by saying so. An ongoing project has no end point, so it shows how many tasks were finished in the last 30 days.

**Planned** projects are listed on [[home]] from [[hq-care.planned]]. One drops off the list when it's set up. To add or reorder them, tell Claude.

## Tasks
Work that won't finish in one chat gets one task file: goal, plan, what's done, what's next, and everything you accepted. You don't need to open or edit it. Claude makes one when it's needed and tells you, or say `new task`.

Something you accepted can't drop off the list by accident: the save is refused. Cutting it needs its own yes, and your words are kept.

Several chats can be open in one project, each on its own task. If two end up on the same one, the second to save stops and shows you both versions.

## Audits
Say `audit`. Claude says major or small and why (you can overrule), then gives you the exact steps: which app, which folders to connect, what to paste. Nothing else should be connected, because auditors mustn't see the task or each other.

| | Small | Major |
|---|---|---|
| When | Everything else | Finishes a milestone, other work builds on it, or costly to redo |
| Auditors | One | One per subject; a second on the same subject if you ask |
| Messages to paste | One | Two. The second holds the list of what you accepted, to catch anything dropped |

- **Auditors are red team:** they assume the work is wrong and try to break it, but every finding needs evidence. Findings are *must fix*, *should fix* or *minor*. No scores.
- **You don't report back.** Each auditor marks its own file finished. The next project chat says so, and [[home]] shows it.
- **You accept or dismiss each finding.** Accepted ones join a task's accepted list, so they can't be dropped.
- **If an auditor's chat is lost,** open a new one with the same folders and message. The steps are kept in the audit's own page, linked from [[home]].
- **Which auditors exist:** shared ones are in `30-library/auditors`, a project's own are in its `auditors` folder. Gemini can audit a project that lets it see its files.

## Project reviews
When a project is marked complete, or any time you ask, say `review`. An **Inquisitor** in a new chat looks at how the project was run: results, efficiency, redos, Claude's mistakes, yours, and the process. You accept or dismiss each lesson. Accepted ones go on [[lessons]], which `new project` reads.

To give it something to work from, Claude logs each mistake or redo in one line as it happens. Exported chats show far more, if you choose to add them.

## Jobs for other models
Say `job for Gemini`, and what you want. Claude prepares the job and your steps. The report lands in the project by itself. See [[connecting-a-model]].

## Inbox
Things waiting on you are on [[home]]. Answer there (type in `answer`, tick `done`) or in any chat. Both update the same file.

## Saved prompts
`save prompt as <name>` shows you a tidied version before keeping it. `prompt <name>: <detail>` runs it. Ones useful everywhere go in the Library.

## What Claude may do
The list is in [[rules]]. Those are written rules, not locks: the script refuses clashes and lost accepted items, but it can't stop a model that ignores it.

## Where things are
| Folder | Holds |
|---|---|
| `10-inbox` | What's waiting on you |
| `20-projects` | One folder per project: summary, guide, log, tasks, decisions, prompts, commands, auditors, audits, reviews, other models' reports |
| `30-library` | Commands, scripts, templates, auditors, the Inquisitor, lessons, other models' set-up notes, personas, shared prompts, ideas |
| `40-guides` | These guides |
| `90-archive` | Old records, and versions kept after a clash |

Maps, notes, code and other project work stay in the project's own folder, not here.

## The daily check
A scheduled task, about 6 pm. It refreshes [[home]] and looks for finished audits, reviews and jobs, a late backup, and anything out of order in AI HQ. It leaves one inbox note only when something new needs you; tick it once read. If the trouble is sorted out first, the note clears itself.

It can run only while your Mac is awake and the Claude app is open. "Scheduled updates" on [[home]] shows when it last ran. To change or stop it, ask Claude, or use the app's scheduled tasks. To run it now, say `run the daily check`.

## The old HQ
`Claude-HQ` is unchanged, as the way back. Copies of its records are in `90-archive`: see [[world-geology.record]] and [[claude-hq.record]].
