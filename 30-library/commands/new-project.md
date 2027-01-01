---
type: command
command: new project
does: Sets up a project, quick or full
order: 1
---
Works in any chat with `Ai HQ` connected, inside a Claude project or not.
1. Read `30-library/lessons.md` and use what fits. Look through the connected folders. Don't ask what they already show.
2. Ask: quick or full?
   - **Quick:** name, goal, folders it may write to, lead model.
   - **Full adds:** ongoing or end point, milestones, commands it needs, auditors, other tools, sub-projects, which other models may see its files.
3. Run `hq.py new-project <short-name> --name … --goal … --folders … --lead …` with any of `--kind "ongoing|end point" --milestone … --commands-needed … --auditors … --tools … --subprojects … --other-models …`. Write "none" where Rick said none; leave out what he wasn't asked. Without `--yes` it creates nothing.
4. Show Rick what it will create. After his yes, run it again with `--yes`.
5. List existing notes that belong to the project and record the ones he agrees to.
6. Give him the printed text for the Claude project's instructions. He adds the `Ai HQ` folder by hand in each chat.
7. Fill in later answers with `hq.py set` and `hq.py milestone`. The dashboard shows what's missing.
