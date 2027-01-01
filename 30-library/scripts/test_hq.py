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
real = HQ/"20-projects/zz-test/tasks"; F.write_text(F.read_text().replace("- A1. blue kettle\n", ""))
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
print(f"\n{'ALL PASSED' if not fails else str(fails) + ' FAILED'}"); shutil.rmtree(TMP, ignore_errors=True); sys.exit(bool(fails))
