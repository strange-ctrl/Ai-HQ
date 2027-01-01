---
type: command
command: review
does: Sets up an Inquisitor to review how a project was run, and what to do better next time
order: 8
---
For a project marked complete, or any time Rick asks.
1. Ask once whether he wants to add exported chats. They show far more than the log, but he has to export them himself, and they must stay out of `Ai HQ`, which goes to GitHub.
2. `hq.py review-new <project> [--chats <folder>] [--model <model>]`. Give Rick exactly the steps and message it prints.
3. When it's finished, opening the project says so. Run `hq.py findings <review>` and take him through it, your own mistakes included. Don't soften or argue.
4. Rick decides each lesson: `hq.py answer <review> --auditor project-review --accept L1 --dismiss L2 --yes "<his words>"`. Accepted ones go on `30-library/lessons.md`. If one needs a rule, command or script changed, show him that change separately.
