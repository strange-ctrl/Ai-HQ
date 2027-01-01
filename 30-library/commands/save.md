---
type: command
command: save
does: Saves everything now and tidies up
order: 6
---
Also done without being asked, after each finished step.
1. Task: `hq.py save <task> --seen <version> --done … --next … --tick <plan step> --accept …`. Aim for under 150 words. Next must make sense to a chat that has seen nothing else, with file paths.
2. Decisions Rick made: `hq.py decide <project> "<title>" --decided … --why … --yes "<his words>"`.
3. Waiting on Rick: `hq.py ask <project> "<title>" --ask …`. Answered in chat: `hq.py clear <item> --answer …`.
4. Scripts or lists made in a temporary place that the work still needs: copy them into the project's work folder.
5. The project's "Now" updates itself at every save. Only for something the tasks don't show, add a note: `hq.py set <project> now "…"` (`""` takes it off). Remove a note once it's out of date.
6. Anything redone or got wrong: `hq.py mistake <project> "<what>" --who Claude|Rick|… --cause … --cost …`. Say plainly whose it was. Something only building could show, or Rick changing his mind, isn't a mistake: log it as such in the cause.
7. When Rick asks for a save: run `hq.py check`, then tell him in one or two lines what was saved.

**Clash (exit 3):** nothing was overwritten and your version is kept. Show Rick both, read again, save what he agrees.
**Stopped (exit 4):** something accepted would be lost. Put it back, or ask him about that item alone, then use `--cut A1 --yes "<his words>"`.
**Finishing:** `--status finished` lists the accepted items. Check each before telling him it's done.
