---
type: guide
---
# Connecting a model
## Claude
1. In the desktop app, make a project for each AI HQ project.
2. Paste in its instructions. `new project` gives you the text; ask for it again at any time.
3. In each new chat, add the `Ai HQ` folder by hand. "Add context" on the project uploads copies instead, so don't use it for this. If you forget, the instructions tell Claude to ask.

## Gemini
Say `job for Gemini` in a project chat, and follow the steps it gives you. In short:
1. In the Gemini app on your Mac, open a new chat and click **Task** below the text box.
2. Under **Connected folders**, click **Add Mac folder**, and add the one folder your steps name. Gemini takes only one per chat, so the job holds exact copies of the files it needs (in `copies`). The originals stay the real ones.
3. Paste the message. It tells Gemini to read `GEMINI.md`, because it doesn't do that by itself.

The first time, Gemini also writes its own set-up notes (`30-library/models/gemini/`), and reads them from then on.

It may read a project's files only if you allowed that at set-up. It writes only in that project's `model-reports/gemini/`, its own set-up folder and, as an auditor, its audit folder. Those are written rules, not locks. As an **auditor** it must not have `Ai HQ` connected, only its own audit folder.

## ChatGPT and others
Not tried. `AGENTS.md` is there for apps that look for it.
