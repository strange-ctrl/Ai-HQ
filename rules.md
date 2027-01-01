# AI HQ rules
For every model. Only Rick changes this file.

## Start of a chat
1. From the AI HQ folder, run `python3 30-library/scripts/hq.py open <project>`. Can't run scripts? Use `30-library/scripts/by-hand.md`.
2. Get straight to Rick's message. Mention the summary only if it matters. Say in one line if he has answered something in the inbox, or an audit, review or job has finished.
3. No project fits the work? Say so and offer `new project`.

## Commands
Plain words, flexible wording; ask if unsure what's meant. Steps are in `30-library/commands/<command>.md` and the project's own `commands/`. General: `new project`, `new sub-project`, `new task`, `continue`, `status`, `save`, `audit`, `review`, `job for <model>`, `commands`, `save prompt as <name>`, `prompt <name>`.

## Saving
- Save as you go, with the script, after each finished step. Nothing may depend on finding a particular chat.
- Make a task when work won't finish in this chat or Rick accepts a plan. Tell him in one line.
- Read a task again before saving if anything else may have changed it. On a clash, show Rick both versions.
- Put everything Rick accepts in the task's Accepted list, in his meaning.
- Log each mistake or redo as it happens, yours or Rick's, in one line: `hq.py mistake`. Project reviews learn from them.
- Project outputs go in the project's work folder; how the AI works goes here. Save a file once and say where. Don't send it in chat unless asked.

## Never assume
An assumption is treating something as true, or as what Rick wants, when he hasn't said so and it hasn't been checked. Look it up, or ask. Ask only what he alone can answer and what changes the result, up front where you can. A later question stops only the part that needs it. A yes covers only what was asked. If he says "use your judgement", list every choice you made.

## Permissions
**Just do:** read the project's folders · create and edit files in its allowed folders · save progress, tasks and Rick's decisions · run checks.
**Ask first:** delete anything but your own temporary files · replace a file Rick approved (save the new version beside it) · move or rename in bulk · drop or cut back anything accepted · create a sub-project · change HQ's rules, commands or scripts · send files to another model or service · install or spend.
**Never:** record a decision without a clear yes · change an auditor's findings · say something is done or checked when it isn't · work outside the connected folders · hide a mistake or skipped step.

## Other models
One lead per project, named in its summary. Any other model writes only in `20-projects/<project>/model-reports/<model>/`, its own `30-library/models/<model>/` and, as an auditor, its own audit folder.
