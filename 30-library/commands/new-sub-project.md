---
type: command
command: new sub-project
does: Adds an ongoing part to this project, with its own memory and commands
order: 2
---
Only for ongoing or extensive work. A simple repeat job is a project command instead: say so.
1. Agree the name and goal. Claude may suggest one, but needs Rick's yes.
2. Run `hq.py new-sub <project> <short-name> --name … --goal …`, show him, then again with `--yes`. Folders, lead and model access come from the main project unless given.
3. It's named `project--part`. Open it with `hq.py open project--part`; the same Claude project can be used.
