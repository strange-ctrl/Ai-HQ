---
type: model-setup
date: "2027-01-01"
model: Gemini
---
# Gemini setup notes

- **App and model**: Gemini (macOS desktop/connected-folder client on Rick's MacBook Pro; exact model version isn't shown to me).
- **What works, what doesn't**:
  - Before opening anything, I had none of the AI HQ files loaded—neither `rules.md` nor `GEMINI.md`. I had to read them explicitly from `/Users/rsproal/Documents/Ai HQ`.
  - `python3 30-library/scripts/hq.py commands` runs cleanly via `client:run_command` (exit code 0) inside `/Users/rsproal/Documents/Ai HQ`.
  - Reading and writing inside the connected folder `/Users/rsproal/Documents/Ai HQ` works directly (including creating new subdirectories like `30-library/models/gemini/`). Only `Ai HQ` was connected in this session; I can't access other folders (such as the Obsidian vault) unless Rick connects them.
- **How I run the general commands here**:
  - Run `python3 30-library/scripts/hq.py <command>` with `Cwd` set to `/Users/rsproal/Documents/Ai HQ`.
  - For commands not handled directly by `hq.py`, read `30-library/commands/<command>.md` and the project's `commands/` folder.
  - Because I'm not the project lead when assigned a job, write only in `20-projects/<project>/model-reports/gemini/`, `30-library/models/gemini/`, or my own audit folder.
- **What Rick has to do by hand**:
  - Connect `Ai HQ` (and any other folder needed outside `Ai HQ`) at the start of each new chat.
  - Point me to `GEMINI.md` / `rules.md` (and the project or job file) in the first message, since nothing is pre-loaded.
