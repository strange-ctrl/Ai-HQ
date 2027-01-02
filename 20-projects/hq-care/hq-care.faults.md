---
type: faults
project: hq-care
---
# Faults in AI HQ
Tick when fixed.

- [ ] F1. New Claude projects can't attach an existing folder, so `Ai HQ` is added by hand in each chat. Workaround: the project text tells Claude to ask for it.
- [ ] F2. The rules file doesn't load by itself. Workaround: the project text says to read it.
- [x] F3. Fixed 1 Jan, 18:07. The scheduled test of 1 Jan, 13:10 was marked as succeeded but left no file. Cause not known. Until it is, check the file, not the status. Possible cause, found 1 Jan, 17:26, not confirmed: a task can use a folder only after Rick allows it on that task's page in the desktop app (warning mark). **Happened again 1 Jan, 17:46:** the daily check was marked succeeded after 14 seconds, with no line saved. Rick had looked at 17:43 and said the folder seems to be connected, so a missing permission looks less likely. **Cause of the 17:46 failure, from that run's own message (Rick pasted it, 18:01):** the Mac was online, but "No folders are connected to this device for the current session." The task lists the folder, but it wasn't allowed there. Rick allowed it, and the next run (on demand, 18:07) saved its line: proven. Every new scheduled task that uses a folder needs this once. The 13:10 test probably failed the same way.
- [x] F4. Fixed 1 Jan: the script's own part is left out of the count. The check warned when a project has three open tasks: the script fills in "Now" and can push the summary past its own 150-word limit (red-maw, 165 words, 1 Jan). Harmless: opening a chat stays far under 800. Fix: shorter task lines, or leave "Now" out of the count.
- [ ] F5. On 1 Jan no backup was made after 14:57, for over two hours, though files kept changing. Likely cause, not confirmed: the Git plugin's option to back up only after edits stop (`autoBackupAfterFileChange`) is on, so each change restarts its 30 minutes. Fix: Rick turns it off in the plugin's settings. The daily check now reports a late backup. **2 Jan, 10:41:** cause confirmed in the plugin's code: each file change restarts the 30 minutes. Rick turned the option off in AI HQ and ran a manual backup in both vaults; both reached GitHub. Turned off in Claude-HQ too, 10:42. **To close:** see backups about 30 minutes apart in `.git/logs/HEAD` while files are changing.
