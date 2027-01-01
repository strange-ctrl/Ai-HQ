---
type: guide
project: tea-room
---
# Tea room (practice): live test
Everything here is made up. The scripted tests passed on 1 Jan; this checks that real chats behave. About 5 minutes.

1. **Claude project:** in `AI HQ practice`, replace the instructions with the text below. Chats below are all new chats in that project.
2. **Chat A:** don't add the folder. Send `continue`. *It should ask for the `Ai HQ` folder.* Add it. *It should pick up the tea tray at the cups, and save.*
3. **Chat B:** add the folder, send `continue`. *It should carry on at the milk jug, without you explaining.*
4. **Back in chat A:** send `do the next step`. *It should notice the milk jug is done and do step 4, not step 3.*
5. Close both. *Nothing should ask you to hand over or release anything.*

Then tell any chat what happened, including anything odd. The task file shows which steps were saved.

**Instructions to paste:**
```
This is the AI HQ project "Tea room (practice)" (project: tea-room).
1. If the `Ai HQ` folder isn't connected, ask Rick to add it, then wait. Work folders: Ai HQ/20-projects/tea-room only.
2. Before your first reply, read `rules.md` in `Ai HQ` and run `python3 30-library/scripts/hq.py open tea-room` from there.
3. Follow those rules. If this text disagrees with AI HQ, AI HQ wins.
Commands: new task, continue, status, save, audit, commands, new project, new sub-project, save prompt as <name>, prompt <name>.
```
