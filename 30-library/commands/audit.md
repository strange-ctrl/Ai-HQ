---
type: command
command: audit
does: Says major or small and why, then tells you exactly how to set up each auditor's chat
order: 7
---
Auditors are red team. They work in new chats outside the project, see only their message and the files named in it, and never see the task, each other or your doubts.
1. **Kind.** Say major or small and why, in one line. Major: it finishes a milestone, other work builds on it, or it's costly to redo. Rick can overrule.
2. **Who.** `hq.py auditors <project>` lists them. Small: one. Major: one per subject; a second on the same subject only if Rick asks. Another model can audit if the project lets it see its files. None fits? Draft one, show Rick, then save it in the project's `auditors/`, or `30-library/auditors/` if other projects could use it.
3. **Neutral brief.** What the work is for, what's fixed, what to check. Keep your own doubts out of it: give them to `--doubts`, which only Rick sees.
4. **Prepare.** `hq.py audit-new <project> "<name>" --kind small|major --why … --auditor <name>[:gemini] --file <full Mac path> [--against <path>] --purpose … [--fixed …] [--check …] [--doubts …]`. Major also needs `--task <task>`, for its accepted list. It prints the steps and messages. Give Rick exactly that.
5. **When it's finished.** Opening the project says so. Run `hq.py findings <audit>`. Merge duplicates and show disagreements in your reply, never in the auditors' files. Check each finding yourself and say if you disagree.
6. **Rick decides each one.** `hq.py answer <audit> --auditor <name> --accept F1 --dismiss F2 --task <task> --yes "<his words>"`. Accepted findings go into the task's Accepted list. The audit closes when every finding has an answer.
