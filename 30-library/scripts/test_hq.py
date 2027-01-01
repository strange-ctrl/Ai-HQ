#!/usr/bin/env python3
"""Tests hq.py on a throwaway copy, never on the real files.
Run from the AI HQ folder: python3 30-library/scripts/test_hq.py"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path
SRC = Path(__file__).resolve().parents[2]
TMP = Path(tempfile.mkdtemp(prefix="hq-test-")); HQ = TMP/"AI HQ copy"
shutil.copytree(SRC, HQ, ignore=shutil.ignore_patterns(".obsidian", ".git", "practice", "Claude outputs", "90-archive"))
S = HQ/"30-library/scripts/hq.py"; fails = 0
def hq(*a, stdin=None):
    r = subprocess.run([sys.executable, str(S), *a], input=stdin, capture_output=True, text=True, cwd=TMP)
    return r.returncode, r.stdout + r.stderr
def ver(o): return re.findall(r"(?i)version (\w{10})", o)[-1]
def ok(name, cond, out=""):
    global fails
    print(("pass  " if cond else "FAIL  ") + name)
    if not cond: fails += 1; print("      " + out.replace("\n", "\n      "))
T = "zz-test-kettle"; F = HQ/f"20-projects/zz-test/tasks/{T}.task.md"

c, o = hq("new-project", "zz-test", "--name", "Test: a [room]", "--goal", "Test", "--lead", "Claude")
ok("new project: shows first, creates nothing without a yes", c == 0 and not (HQ/"20-projects/zz-test").exists(), o)
c, o = hq("new-project", "zz-test", "--name", "Test: a [room]", "--goal", "Test", "--lead", "Claude", "--folders", "/x: y", "--yes")
ok("new project: created, with the Claude project text", c == 0 and "project: zz-test" in o, o)
ok("new project: a second of the same name is refused", hq("new-project", "zz-test", "--name", "B", "--goal", "x", "--yes")[0] == 2)
c, o = hq("new-sub", "zz-test", "parts", "--name", "Parts", "--goal", "x", "--yes")
ok("sub-project: double-dash name, opens", c == 0 and hq("open", "zz-test--parts")[0] == 0, o)
c, o = hq("new-task", "zz-test", "Kettle", "--goal", "Boil", "--step", "fill", "--step", "boil", "--next", "fill it", "--accept", "blue kettle", "--accept", "two cups")
ok("new task", c == 0, o)

# Lost-chat test 1: chat A saves, then is lost. B knows only the files.
v = ver(hq("read", T)[1]); c, o = hq("save", T, "--seen", v, "--done", "filled it", "--tick", "1", "--next", "boil it"); va = ver(o)
c, o = hq("tasks", "zz-test"); ok("lost chat 1: a new chat finds the task and its next step", T in o and "boil it" in o, o)
c, o = hq("read", "kettle"); ok("lost chat 1: reads what's done, next and accepted", all(x in o for x in ("filled it", "boil it", "A1. blue kettle", "[x] 1. fill")), o)
# 2: B moves it on; A is reopened with its old version.
c, o = hq("save", T, "--seen", va, "--done", "boiled it", "--next", "pour"); vb = ver(o); before = F.read_text()
c, o = hq("save", T, "--seen", va, "--done", "boiled it again", "--next", "boil it")
ok("lost chat 2: the old chat's save is refused, file untouched", c == 3 and F.read_text() == before, o)
# 3: both versions shown at once, the refused one kept.
ok("lost chat 3: the second to save sees both versions", "-pour" in o and "+boil it" in o, o)
ok("lost chat 3: the refused version is kept", any("boiled it again" in p.read_text() for p in (HQ/"90-archive/clashes").glob("*.txt")))
v = ver(hq("read", T)[1]); ok("lost chat 3: after reading again it can save", hq("save", T, "--seen", v, "--next", "pour two cups")[0] == 0)
# 4: nothing to release. No chat ids, locks or temporary files anywhere.
junk = [p for p in HQ.rglob("*") if p.suffix in (".lock", ".tmp")]
ok("lost chat 4: nothing left that needs releasing", not junk, str(junk))

t = F.read_text(); v = ver(hq("read", T)[1])
c, o = hq("write", T, "--seen", v, stdin=t.replace("- A2. two cups\n", "")); ok("accepted: dropping one is refused and named", c == 4 and "two cups" in o and F.read_text() == t, o)
c, o = hq("write", T, "--seen", v, stdin=t.replace("blue kettle", "kettle")); ok("accepted: rewording one is refused", c == 4, o)
ok("accepted: a cut without Rick's words is refused", hq("save", T, "--seen", v, "--cut", "A2")[0] == 2)
c, o = hq("save", T, "--seen", v, "--cut", "A2", "--yes", "drop the cups"); ok("accepted: a cut with his words is recorded", c == 0 and "drop the cups" in F.read_text(), o)
c, o = hq("save", T, "--seen", ver(o), "--accept", "a teapot"); ok("accepted: cut numbers aren't reused", "- A3. a teapot" in F.read_text(), o)
F.write_text(F.read_text().replace("- A1. blue kettle\n", ""))
c, o = hq("check"); ok("accepted: check notices one removed by hand", c == 1 and "blue kettle" in o, o)
F.write_text(F.read_text().replace("## Accepted\n", "## Accepted\n- A1. blue kettle\n")); ok("check: clean again once it's back", "zz-test" not in hq("check")[1], hq("check")[1])
for i in range(15): c, o = hq("save", T, "--seen", ver(hq("read", T)[1]), "--done", f"step {i}")
log = (HQ/"20-projects/zz-test/zz-test.log.md").read_text()
ok("long tasks: old steps leave the task but stay in the log", "filled it" not in F.read_text() and "filled it" in log and "step 0" in log)

# Two chats saving at the same moment
v = ver(hq("read", T)[1]); ps = [subprocess.Popen([sys.executable, str(S), "save", T, "--seen", v, "--next", f"racer {i}"], stdout=subprocess.PIPE, text=True, cwd=TMP) for i in range(6)]
outs = [(p.communicate()[0], p.returncode)[1] for p in ps]
print(f"      (six saves at the same instant: {outs.count(0)} saved, {outs.count(3)} refused; more than one saved means the tiny gap was hit)")
ok("same instant: the file is still whole", hq("read", T)[1].count("## Next") == 1 and set(outs) <= {0, 3}, str(outs))

c, o = hq("ask", "zz-test", "colour", "--ask", "Which colour: red or blue?"); item = next((HQ/"10-inbox").glob("*zz-test-colour.md"))
ok("inbox: waiting", "red or blue" in hq("inbox", "zz-test")[1], o)
item.write_text(item.read_text().replace("done: false", "done: true").replace("answer:", "answer: red", 1))
ok("inbox: ticked in Obsidian, the next chat is told", "-> red" in hq("open", "zz-test")[1], hq("open", "zz-test")[1])
c, o = hq("clear", item.stem); ok("inbox: once acted on, it isn't repeated", "-> red" not in hq("open", "zz-test")[1], o)
c, o = hq("decide", "zz-test", "Use red", "--decided", "red", "--yes", "red please"); ok("decision saved", c == 0 and "D001" in o, o)
c, o = hq("milestone", "zz-test", "--add", "Tea served"); hq("milestone", "zz-test", "--done", "tea"); home = (HQ/"home.md").read_text()
ok("dashboard: counts milestones and shows missing set-up", "1 of 1 milestones" in home and "other models" in home, home)
c, o = hq("prompt-save", "Tea note", "--project", "zz-test", stdin="Write about <tea>"); ok("prompts: saved, listed, printed", "tea-note" in hq("commands", "zz-test")[1] and "<tea>" in hq("prompt", "tea note", "--project", "zz-test")[1], o)
ok("files outside AI HQ are refused", hq("read", "../../etc/passwd")[0] == 2)
c, o = hq("save", T, "--seen", ver(hq("read", T)[1]), "--status", "finished"); ok("finishing lists the accepted items", "A1. blue kettle" in o, o)

# A project's Now stays current, whatever kind of work is saved
hq("new-project", "zz-now", "--name", "Now", "--goal", "x", "--yes"); N = HQ/"20-projects/zz-now/zz-now.summary.md"
def nowtext(): return N.read_text().split("## Now\n")[1].split("## Milestones")[0]
def props(): return re.search(r"(?m)^updated: (.+)$", N.read_text()).group(1)
ok("now: a new project says there are no tasks, not 'Just set up'", "No tasks yet" in nowtext() and "Just set up" not in nowtext(), nowtext())
c, o = hq("new-task", "zz-now", "Tray", "--goal", "g", *sum((["--step", s] for s in ("pot", "cups", "jug", "cake", "spoon")), []), "--next", "choose pot"); v = ver(o)
ok("now: shows a new task", "0 of 5 steps" in nowtext() and "choose pot" in nowtext(), nowtext())
good = True
for i, nx in enumerate(["choose cups", "choose jug", "choose cake", "choose spoon"], 1):
    c, o = hq("save", "zz-now-tray", "--seen", v, "--done", f"item {i}", "--tick", str(i), "--next", nx); v = ver(o)
    good &= c == 0 and f"{i} of 5 steps" in nowtext() and nx in nowtext() and nowtext().count("**Tray**") == 1
ok("now: right after each of four saves, with no extra command", good, nowtext())
ok("now: what a new chat is shown matches, without markers", "4 of 5 steps" in hq("open", "zz-now")[1] and "<!--" not in hq("open", "zz-now")[1], hq("open", "zz-now")[1])
b = N.read_text(); hq("save", "zz-now-tray", "--seen", "0000000000", "--next", "stale"); ok("now: a refused save doesn't change it", N.read_text() == b)
hq("set", "zz-now", "now", "Waiting for the good china"); hq("set", "zz-now", "now", "Good china is here")
c, o = hq("save", "zz-now-tray", "--seen", v, "--next", "choose a blue spoon"); v = ver(o)
ok("now: a typed note is dated, replaced not piled up, and survives saves", "china is here" in nowtext() and "Waiting for" not in nowtext() and "Note, 20" in nowtext() and "blue spoon" in nowtext(), nowtext())
hq("set", "zz-now", "now", ""); ok("now: a note can be taken off", "china" not in nowtext() and "blue spoon" in nowtext(), nowtext())
hq("decide", "zz-now", "Use tin", "--decided", "tin", "--yes", "tin"); ok("now: a decision shows", "Use tin" in nowtext(), nowtext())
hq("milestone", "zz-now", "--add", "Tea served"); hq("milestone", "zz-now", "--done", "tea"); ok("now: a milestone shows", "milestone finished" in nowtext(), nowtext())
hq("log", "zz-now", "swept the floor"); ok("now: other logged work shows", "swept the floor" in nowtext(), nowtext())
H = HQ/"20-projects/zz-now/tasks/zz-now-tray.task.md"; H.write_text(H.read_text().replace("choose a blue spoon", "typed by hand"))
ok("now: a task edited by hand: a new chat still sees the truth, check notices", "typed by hand" in hq("open", "zz-now")[1] and "zz-now: Now is behind" in hq("check")[1])
hq("dashboard"); ok("now: refreshing the dashboard puts it right", "typed by hand" in nowtext() and "zz-now" not in hq("check")[1], hq("check")[1])
b = N.read_text(); hq("dashboard"); ok("now: nothing new, nothing rewritten", N.read_text() == b)
vs = [ver(hq("new-task", "zz-now", f"Job {i}", "--goal", "g", "--next", "wait")[1]) for i in range(2)]
ps = [subprocess.Popen([sys.executable, str(S), "save", f"zz-now-job-{i}", "--seen", vs[i], "--next", f"parallel {i}"], stdout=subprocess.PIPE, text=True, cwd=TMP) for i in range(2)]
codes = [(p.communicate(), p.returncode)[1] for p in ps]; n3 = nowtext(); hq("dashboard")
ok("now: two chats saving different tasks at once all save", codes == [0]*2 and all(f"parallel {i}" in nowtext() for i in range(2)), str(codes) + nowtext())
print("      (Now was complete straight after both saves)" if all(f"parallel {i}" in n3 for i in range(2)) else "      (the tiny gap was hit: the next save or refresh put it right)")
hq("new-task", "zz-now", "Job 2", "--goal", "g", "--next", "wait")
ok("now: more than three open tasks are counted", "And 1 more open task\n" in nowtext(), nowtext())
for n in ("zz-now-tray", "zz-now-job-0", "zz-now-job-1", "zz-now-job-2"): hq("save", n, "--seen", ver(hq("read", n)[1]), "--status", "finished")
ok("now: says so when every task is finished", "No open tasks. Last finished" in nowtext(), nowtext())
ok("now: no temporary files left", not [p for p in HQ.rglob("*.tmp") if "summary" in p.name])
# ---------- audits, reviews and jobs ----------
A = HQ/"20-projects/zz-aud"; VAULT = TMP/"Work Vault"; (VAULT/"Notes").mkdir(parents=True); (VAULT/"Other").mkdir()
for n in ("Notes/a.md", "Notes/b.md", "Other/c.md"): (VAULT/n).write_text(f"text of {n}\n")
MP = "/Users/someone/Documents/Work Vault/"; today = None
hq("new-project", "zz-aud", "--name", "Aud", "--goal", "g", "--lead", "Claude", "--other-models", "Gemini", "--yes")
hq("new-task", "zz-aud", "Fix", "--goal", "g", "--accept", "SECRET blue door", "--next", "n")
base = ["--why", "test", "--purpose", "a test note"]
c, o = hq("audit-new", "zz-aud", "Small one", "--kind", "small", "--auditor", "continuity-checker", "--file", MP+"Notes/a.md", "--against", MP+"Notes/b.md", "--doubts", "SUSPICION", *base)
G = next(iter(A.glob("audits/*/*.audit.md")), None); ok("audit: small one made, guide and findings file", c == 0 and G and len(list(A.glob("audits/*/continuity-checker/*.findings.md"))) == 1, o)
ok("audit: steps name only the auditor's folder and the smallest work folder", o.count("   - `") == 2 and "`/Users/rsproal/Documents/Ai HQ/20-projects/zz-aud/audits/" in o and f"   - `{MP}Notes`" in o, o)
msg = o.split("~~~~text")[1].split("~~~~")[0]
ok("audit: the message holds no accepted items, doubts or unfilled gaps", not any(x in msg for x in ("SECRET", "SUSPICION", "{{", "zz-aud-fix")) and "red-team" in msg, msg)
ok("audit: doubts are on Rick's page only", "SUSPICION" in G.read_text() and not any("SUSPICION" in p.read_text() for p in A.glob("audits/*/*/*")))
ok("audit: a file that can't be found is refused", hq("audit-new", "zz-aud", "X", "--kind", "small", "--auditor", "continuity-checker", "--file", MP+"no.md", *base)[0] == 2)
ok("audit: a model without permission is refused", hq("audit-new", "zz-aud", "X", "--kind", "small", "--auditor", "continuity-checker:grok", "--file", MP+"Notes/a.md", *base)[0] == 2)
ok("audit: an unknown auditor is refused", hq("audit-new", "zz-aud", "X", "--kind", "small", "--auditor", "nobody", "--file", MP+"Notes/a.md", *base)[0] == 2)
ok("audit: a major one without an accepted list is refused", hq("audit-new", "zz-aud", "X", "--kind", "major", "--auditor", "continuity-checker", "--file", MP+"Notes/a.md", *base)[0] == 2)
ok("audit: open says it isn't finished", "0 of 1 finished" in hq("open", "zz-aud")[1])
FF = next(iter(A.glob("audits/*/continuity-checker/*.findings.md")))
FF.write_text(FF.read_text().replace("## Findings\n", "## Findings\n### F1 · must fix · Wrong year\n- **Where:** a\n### F2 - Minor - Typo | pipe\n- x\n### F3 broken heading\n").replace("status: open", "status: finished"))
c, o = hq("open", "zz-aud"); ok("audit: the next chat is told it's finished", "Audit finished" in o, o)
hq("dashboard"); ok("audit: the dashboard shows it", "Small one" in (HQ/"home.md").read_text() and "not gone through yet" in (HQ/"home.md").read_text())
c, o = hq("findings", "small-one"); ok("audit: findings shown, loose headings read, a broken one flagged", "F1" in o and "continuity-checker F2" in o and "can't read" in o and "F3" in o, o)
ok("audit: accepting without a task is refused", hq("answer", "small-one", "--auditor", "continuity-checker", "--accept", "F1", "--yes", "ok")[0] == 2)
ok("audit: closing with findings unanswered is refused", hq("close", "small-one")[0] == 2)
b = FF.read_text(); c, o = hq("answer", "small-one", "--auditor", "continuity-checker", "--accept", "F1", "--task", "zz-aud-fix", "--yes", "fix it")
tk = (A/"tasks/zz-aud-fix.task.md").read_text(); ok("audit: an accepted finding joins the task's accepted list", "- A2. Wrong year. Must fix (audit " in tk and "- A1. SECRET blue door" in tk, o + tk)
ok("audit: an answer can't be given twice", hq("answer", "small-one", "--auditor", "continuity-checker", "--dismiss", "F1", "--yes", "x")[0] == 2)
c, o = hq("answer", "small-one", "--auditor", "continuity-checker", "--dismiss", "f2", "--yes", "no"); ok("audit: closes once all are answered, findings untouched", "closed" in o and FF.read_text() == b and "Audit finished" not in hq("open", "zz-aud")[1], o)
FF.write_text(b + "sneaky\n"); ok("audit: a changed findings file is noticed", "has changed since it was first read" in hq("check")[1]); FF.write_text(b)
ok("audit: check is clean again", "zz-aud" not in hq("check")[1], hq("check")[1])
(VAULT/"Notes/a.md").write_text("edited\n"); ok("audit: says when the audited file has moved on", "a.md has changed since" in hq("findings", "small-one")[1])

c, o = hq("audit-new", "zz-aud", "Big one", "--kind", "major", "--auditor", "continuity-checker", "--auditor", "continuity-checker:gemini", "--task", "zz-aud-fix", "--file", MP+"Notes/a.md", "--file", MP+"Other/c.md", *base)
m = o.split("~~~~text"); ok("major: two auditors, two messages each, accepted list only in the second", c == 0 and len(m) == 5 and "SECRET" not in m[1] + m[3].split("~~~~")[0] and "SECRET" in m[2] and "SECRET" in m[4], o)
ok("major: nothing in the auditors' folders hints at a second step", not any("SECRET" in p.read_text() or "accepted" in p.read_text().lower() for p in A.glob("audits/*big-one/*/*") if p.is_file()))
gm = o.split("(Gemini)")[1]; gd = next(iter(A.glob("audits/*big-one/continuity-checker-2/copies")))
ok("major: Gemini's steps are for its own app, with one folder holding exact copies", "Gemini app" in gm and "Add Mac folder" in gm and gm.count("   - `") == 1 and (gd/"a.md.txt").read_text() == (VAULT/"Notes/a.md").read_text() and (gd/"c.md.txt").exists() and "copies/a.md.txt" in gm, gm)
one_, two = sorted(A.glob("audits/*big-one/*/*.findings.md"))
one_.write_text(one_.read_text().replace("status: open", "status: finished")); c, o = hq("open", "zz-aud"); ok("major: first step saved but second to come is shown", "0 of 2" in o and "second message still to paste" in o, o)
def chk(p): return p.with_name(p.name.replace(".findings.", ".accepted-check."))
chk(one_).write_text("---\ntype: accepted-check\nstatus: finished\n---\n## Findings\n### C1 · should fix · Door not blue\n- x\n"); ok("major: 1 of 2 finished", "1 of 2 finished" in hq("open", "zz-aud")[1])
two.write_text(two.read_text().replace("status: open", "status: finished")); chk(two).write_text("---\nstatus: finished\n---\nall there\n")
c, o = hq("findings", "big-one"); ok("major: finished, second-step finding listed", "continuity-checker C1" in o and "Audit finished" in hq("open", "zz-aud")[1], o)
ok("major: dropping one needs Rick's words", hq("close", "big-one")[0] == 2 and hq("close", "big-one", "--yes", "never mind")[0] == 0)

hq("mistake", "zz-aud", "drew it twice", "--who", "Claude", "--cause", "didn't ask", "--cost", "one redo"); ok("mistake: logged with who, cause and cost, and kept out of Now", "mistake (Claude): drew it twice | cause: didn't ask | cost: one redo" in (A/"zz-aud.log.md").read_text() and "drew it" not in hq("open", "zz-aud")[1])
c, o = hq("set", "zz-aud", "status", "complete"); ok("review: offered when a project is complete", "review" in o and "hasn't been reviewed" in (HQ/"home.md").read_text(), o)
c, o = hq("review-new", "zz-aud"); ok("review: made, one folder to connect", c == 0 and o.count("   - `") == 1 and "{{" not in o and "hasn't been reviewed" not in (HQ/"home.md").read_text(), o)
R = next(iter(A.glob("reviews/*/project-review/*.findings.md"))); R.write_text(R.read_text().replace("## Lessons\n", "## Lessons\n### L1 · strong · Ask before drawing\n- x\n### L2 · weak · Hum\n- x\n").replace("status: open", "status: finished"))
c, o = hq("findings", "zz-aud-project-review"); c, o = hq("answer", "zz-aud-project-review", "--auditor", "project-review", "--accept", "L1", "--dismiss", "L2", "--yes", "good")
ls = (HQ/"30-library/lessons.md").read_text(); ok("review: accepted lessons reach the Library, dismissed ones don't", "Ask before drawing" in ls and "Hum" not in ls and "closed" in o, o)

S2 = HQ/"30-library/models/gemini/gemini.setup.md"; S2.unlink(missing_ok=True)   # so this is its first time, whatever the real folder holds
c, o = hq("job-new", "zz-aud", "Count", "--model", "gemini", "--purpose", "count", "--file", MP+"Notes/a.md"); ok("job: made, first time includes setting itself up", c == 0 and "GEMINI.md" in o and "set-yourself-up.md" in o and o.count("   - `") == 1 and len(list(A.glob("model-reports/gemini/*/copies/a.md.txt"))) == 1, o)
(VAULT/"Notes/a.md").write_text("moved on\n"); ok("job: says when the original has moved on since it was copied", "a.md has changed since" in hq("findings", "zz-aud-count")[1])
J = next(iter(A.glob("model-reports/gemini/*/*.report.md"))); ok("job: no gaps left in the job or report", not any("{{" in p.read_text() for p in J.parent.glob("*.md")))
J.write_text(J.read_text().replace("status: open", "status: finished").replace("## Result\n", "## Result\nforty-two\n")); ok("job: the next chat is told, without Rick carrying it", "Job finished" in hq("open", "zz-aud")[1]); c, o = hq("findings", "zz-aud-count"); ok("job: report shown, then closed", "forty-two" in o and hq("close", "zz-aud-count")[0] == 0 and "Job" not in hq("open", "zz-aud")[1], o)
S2 = HQ/"30-library/models/gemini/gemini.setup.md"; had = S2.exists(); S2.parent.mkdir(parents=True, exist_ok=True); S2.write_text("x") if not had else None
ok("job: later ones read its own set-up instead", "set-yourself-up" not in hq("job-new", "zz-aud", "Again", "--model", "gemini", "--purpose", "x", "--file", MP+"Notes/a.md")[1])
ok("audits: check finds nothing wrong", "zz-aud" not in hq("check")[1], hq("check")[1])

# Dashboard, backup and the daily check
import os, time
home = lambda: (HQ/"home.md").read_text()
hq("new-project", "zz-on", "--name", "Ongoing one", "--goal", "x", "--kind", "ongoing", "--yes")
v = ver(hq("new-task", "zz-on", "Sweep", "--goal", "g")[1]); hq("save", "zz-on-sweep", "--seen", v, "--status", "finished")
ok("dashboard: ongoing projects show tasks finished in 30 days", "| 1 task finished in 30 days |" in home(), home())
OT = HQ/"20-projects/zz-on/tasks/zz-on-sweep.task.md"; OT.write_text(re.sub(r"(?m)^updated: .*$", 'updated: "2020-01-01 10:00"', OT.read_text())); hq("dashboard")
ok("dashboard: older finished tasks aren't counted", "| 0 tasks finished in 30 days |" in home())
ok("dashboard: milestones listed and drawn", "### Milestones" in home() and "✅ Tea served" in home() and "▰ 1 of 1" in home(), home())
PL = HQ/"20-projects/hq-care/hq-care.planned.md"; PL.write_text("- New thing · `zz-planned` · soon\n"); hq("dashboard"); a1 = "| New thing | soon |" in home()
hq("new-project", "zz-planned", "--name", "New thing", "--goal", "x", "--yes"); ok("dashboard: a planned project drops off once it exists", a1 and "| New thing | soon |" not in home())
hq("close", "zz-aud-again", "--yes", "x")
for n in ("red-maw", "tea-room", "zz-now"): shutil.rmtree(HQ/"20-projects"/n, ignore_errors=True)      # other projects' state mustn't sway these
INB = HQ/"10-inbox"; upd = lambda: sorted(INB.glob("*daily-check*.md")); [q.unlink() for q in upd()]
G = HQ/".git"; [(G/x).mkdir(parents=True) for x in ("logs", "refs/heads", "refs/remotes/origin")]; (G/"HEAD").write_text("ref: refs/heads/main\n")
def made(hours, far="a"):
    """A backup this long ago, with every file last changed four hours ago."""
    (G/"logs/HEAD").write_text(f"0 a Rick <r@x> {int(time.time() - hours * 3600)} +1100\tcommit: backup\n"); (G/"refs/heads/main").write_text("a\n"); (G/"refs/remotes/origin/main").write_text(far + "\n")
    for q in HQ.rglob("*"):
        if q.is_file() and ".git" not in q.parts: os.utime(q, (time.time() - 4 * 3600,) * 2)
made(3); c, o = hq("daily")
ok("daily: nothing wrong, nothing in the inbox", "all fine" in o and not upd(), o)
ok("daily: the dashboard shows when it ran", "Daily check, about 6 pm | 20" in home() and "**late**" not in home(), home())
made(5); c, o = hq("daily"); ok("daily: a late backup is noticed, in one inbox note", "backup is late" in o and len(upd()) == 1 and "backup is late" in upd()[0].read_text() and "**late**" in home(), o)
c, o = hq("daily"); ok("daily: the same thing isn't posted twice", len(upd()) == 1 and "already in the inbox" in o, o)
u = upd()[0]; u.write_text(u.read_text().replace("done: false", "done: true")); c, o = hq("daily")
ok("daily: nor again once he has ticked it", "done: true" in u.read_text() and "already in the inbox" in o, o)
ok("daily: a ticked update isn't reported as an answer", "Rick answered" not in hq("open", "hq-care")[1], hq("open", "hq-care")[1])
u.write_text(u.read_text().replace("done: true", "done: false"))
made(0); c, o = hq("daily"); ok("daily: once sorted out, its note clears itself", "all fine" in o and "sorted out since" in u.read_text() and "done: true" in u.read_text(), o + u.read_text())
made(5); c, o = hq("daily"); ok("daily: the same trouble coming back is posted again", "in the inbox" in o and "already" not in o and "done: false" in u.read_text(), o)
made(3, "b"); c, o = hq("daily"); ok("daily: a backup that never reached GitHub is noticed", "hasn't reached GitHub" in o, o)
made(0); D = HQ/"20-projects/hq-care/hq-care.daily-check.md"
for i in range(33): hq("daily")
ok("daily: keeps the last 30 runs", len(re.findall(r"(?m)^- 20", D.read_text())) == 30)
D.write_text("- 2020-01-01 18:00 · all fine\n"); hq("dashboard"); ok("daily: a missed run shows as late", "2020-01-01 18:00, **late**" in home())
LS = HQ/"20-projects/zz-on/zz-on.summary.md"; LS.write_text(LS.read_text().replace("## Milestones", "word " * 160 + "\n## Milestones")); ok("check: a summary someone typed too long is still caught", "zz-on: summary" in hq("check")[1], hq("check")[1])
print(f"\n{'ALL PASSED' if not fails else str(fails) + ' FAILED'}"); shutil.rmtree(TMP, ignore_errors=True); sys.exit(bool(fails))
