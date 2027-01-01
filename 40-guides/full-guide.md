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
| `audit` | Says major or small and why, then prepares the audit guide |
| `commands` | Lists every command and saved prompt, with links to the guides |
| `save prompt as <name>` | Tidies a prompt, shows you, then keeps it |
| `prompt <name>: <detail>` | Runs a saved prompt, in any chat |
<!-- commands:end -->
A project can add its own. `commands` lists those too.

## Projects
`new project` works in any chat with `Ai HQ` connected. Quick set-up asks for a name, goal, folders and lead model. Full set-up also covers milestones, commands, auditors, tools, sub-projects and which other models may see the files. After a quick one, [[home]] shows what's still missing.

A **sub-project** is an ongoing part with its own memory, named with a double dash (`guards--npcs`). Claude can suggest one; only your yes creates it.

**Progress** counts finished milestones. Change them at any time by saying so.

## Tasks
Work that won't finish in one chat gets one task file: goal, plan, what's done, what's next, and everything you accepted. You don't need to open or edit it. Claude makes one when it's needed and tells you, or say `new task`.

Something you accepted can't drop off the list by accident: the save is refused. Cutting it needs its own yes, and your words are kept.

Several chats can be open in one project, each on its own task. If two end up on the same one, the second to save stops and shows you both versions.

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
| `20-projects` | One folder per project: summary, guide, log, tasks, decisions, prompts, commands |
| `30-library` | Commands, scripts, templates, personas, shared prompts, ideas |
| `40-guides` | These guides |
| `90-archive` | Old records, and versions kept after a clash |

Maps, notes, code and other project work stay in the project's own folder, not here.

## Not built yet
Audits are a draft (stage 5). Scheduled updates, and the full dashboard and archive, come at stage 6.
