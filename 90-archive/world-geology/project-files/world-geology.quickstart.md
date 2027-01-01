---
type: quickstart
project: world-geology
updated: 2026-11-22
---

# world-geology quick start

**Connect**: `Claude-HQ` and `The Red Maw of Doom`. Open **one chat at a time**.

| Command | When | Type |
|---|---|---|
| start | First chat of a session | `start` |
| continue | Next chat on the main line of work | `continue` |
| task: | A one-off with your own prompt | `task: <your prompt>` |
| save this prompt as | Keep a `task:` prompt for reuse | `save this prompt as <name>` |
| prompt: | Run a saved prompt | `prompt: <name>` |
| handover: | Start a chat from a handover | `handover: [[file]]` |
| handover for: | Leave work for a specific next chat | `handover for: <what it should do>` |
| science audit | Audit plausibility (add `, full` for a full read) | `task: run the science-plausibility audit` |
| checkpoint | Save progress before switching chats | `checkpoint` |
| Run the session-end ritual | Once, at the end of a session | `Run the session-end ritual` |

`task:`, `prompt:` and `handover:` are side chats: they never move the main line.

**Your files**
- Sources and audit kit: `Mapping/` in the Red Maw vault.
- Prompts: `20-projects/world-geology/prompts/` · handovers: `.../handovers/`.
- Guide: [[world-geology.guide]] · rules: [[world-geology.instructions]] · persona: [[landscape-consultant]] · state: [[world-geology.state]].

**Feedback:** type `pilot note: …` for anything annoying; it goes in the log.

**Claude will change:** Vale geology files and `Mapping/`; this project's state, board, decisions, prompts, handovers, log and inbox items.
**Claude won't change:** `red-maw-dnd` files, other projects, `CLAUDE.md`, templates or scripts. No deleting, no git.
