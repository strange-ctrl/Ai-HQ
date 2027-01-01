# Doing the script's jobs by hand
Only for a model that can't run `hq.py`. Say in your reply that you worked by hand.

| Job | By hand |
|---|---|
| open | Read `20-projects/<project>/<project>.summary.md` (sub-project: one folder deeper). List `tasks/`. In `10-inbox/`, look for this project's items with `done: true` and an empty `handled:` |
| read | Open the task file and keep a copy of its exact text |
| save | Open it again. If it differs from your copy, **stop**: show Rick both versions. Otherwise add a dated line under Done, replace Next, update `updated:`, and change nothing else |
| Now | In the project's summary, correct the task's line between the `now` markers: steps done, time, next. The next script run rewrites it |
| accepted items | Never remove or reword one. Cut only with Rick's yes: move it to "Cut with Rick's yes" with his words |
| log | Add one line at the end of `<project>.log.md`: `- YYYY-MM-DD HH:MM · <what>` |
| new task | Copy the part of `30-library/templates/task.md` below its marker to `tasks/<project>-<name>.task.md` |
| decide | New file `decisions/<project>-D###-<title>.md`, next free number |
| ask | New file in `10-inbox/`, same properties as an existing item, `done: false` |
| clear | Fill `answer:`, set `done: true`, `cleared_by: Rick, in chat` and `handled:` to the time |
| audit, review, job | Look in the project's `audits/`, `reviews/` and `model-reports/` for a record with an empty `closed:`. It's finished when every worker's file says `status: finished`. To prepare one, copy the layout of an earlier record and the messages in `30-library/templates/` |
| mistake | A log line: `mistake (<who>): <what> \| cause: … \| cost: …` |
| daily check | Not by hand. Say it wasn't run |
| dashboard | Leave it. The next script run refreshes it |

Times are Melbourne time. Delete nothing.
