---
type: command
command: job for <model>
does: Prepares a job for another model, such as Gemini; its report comes back by itself
order: 9
---
1. The project must already let that model see its files. If not, ask Rick first.
2. Keep it to one clear job with a result you can check. Name the exact files.
3. `hq.py job-new <project> "<name>" --model gemini --purpose … --file <full Mac path> [--against <path>] [--fixed …] [--check …]`. Give Rick exactly the steps it prints.
4. When it's finished, opening the project says so. Run `hq.py findings <job>`, check the report before using it, tell Rick what you'd use and what you wouldn't, then `hq.py close <job>`.
