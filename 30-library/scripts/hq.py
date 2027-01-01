#!/usr/bin/env python3
"""AI HQ's helper. Standard library only. Never deletes. No locks.
Run from the AI HQ folder: python3 30-library/scripts/hq.py <command>
Steps for doing each job by hand: 30-library/scripts/by-hand.md
Exit codes: 0 fine, 2 bad input or not found, 3 clash (nothing saved),
            4 something Rick accepted would be lost (nothing saved)."""
import argparse, difflib, hashlib, os, re, sys
from datetime import datetime
from pathlib import Path
try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Australia/Melbourne")
except Exception:
    TZ = None

ROOT = Path(__file__).resolve().parents[2]
PROJ, INBOX, LIB, GUIDES = ROOT/"20-projects", ROOT/"10-inbox", ROOT/"30-library", ROOT/"40-guides"
ARCH = ROOT/"90-archive"
# word limits (plan, proposal 8)
LIM = {"open": 800, "task": 1500, "save": 150, "summary": 150}
TASK_MAX = 900          # the task file itself
KEEP_DONE = 12          # older Done lines stay in the log only
SETUP = ["lead", "kind", "commands_needed", "auditors", "tools", "subprojects", "other_models"]

def now(): return datetime.now(TZ)
def stamp(): return now().strftime("%Y-%m-%d %H:%M")
def words(t): return len(t.split())
def ver(t): return hashlib.sha256(t.encode()).hexdigest()[:10]
def die(msg, code=2): print(msg); sys.exit(code)
def rel(p): return str(p.relative_to(ROOT))
def one(t): return " ".join(t.split())

def load(p):
    with open(p, encoding="utf-8", newline="") as f: return f.read().replace("\r\n", "\n")

def store(p, text, seen=None):
    """Write beside the file, then swap it in, so a crash can't leave half a file."""
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.parent/f".{p.name}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text); f.flush(); os.fsync(f.fileno())
    if seen is not None and ver(load(p)) != seen: clash(p, load(p), text)
    os.replace(tmp, p)

def create(p, text):
    """New files only: refuses to overwrite, even if two chats try at once."""
    p.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(p, "x", encoding="utf-8", newline="") as f: f.write(text)
    except FileExistsError: die(f"already exists, nothing changed: {rel(p)}")

def append(p, text):
    with open(p, "a", encoding="utf-8", newline="") as f: f.write(text)

def clash(p, disk, mine):
    keep = ARCH/"clashes"/f"{now():%Y-%m-%d-%H%M%S}-{os.getpid()}-{p.name}.txt"
    create(keep, mine)
    print(f"CLASH: {rel(p)} changed since you read it. Nothing saved over it.")
    print(f"Version now on file: {ver(disk)}. Your version is kept in {rel(keep)}")
    print("Show Rick both (- on file, + yours), read the file again, then save what he agrees:")
    print("\n".join(difflib.unified_diff(disk.splitlines(), mine.splitlines(), "on file", "yours", lineterm="", n=1)))
    sys.exit(3)

def front(t):
    m = re.match(r"---\n(.*?)\n---(?:\n|$)", t, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        k, s, v = line.partition(":")
        if s and not line.startswith((" ", "-")): out[k.strip()] = v.strip().strip("\"'")
    return out

def setkey(t, k, v):
    v = one(str(v))
    if re.search(r'[:#"\[\]{}]|^[\'&*!|>%@`-]', v): v = '"' + v.replace('"', "'") + '"'
    head, sep, body = t[4:].partition("\n---")
    pat = rf"(?m)^{re.escape(k)}:.*$"
    head = re.sub(pat, lambda _: f"{k}: {v}".rstrip(), head, count=1) if re.search(pat, head) else f"{head}\n{k}: {v}".rstrip()
    return "---\n" + head + sep + body

def section(t, name):
    m = re.search(rf"(?ms)^## {re.escape(name)}\n(.*?)(?=^## |\Z)", t)
    return m.group(1).strip("\n") if m else ""

def setsection(t, name, body):
    if not re.search(rf"(?m)^## {re.escape(name)}$", t): return t.rstrip("\n") + f"\n\n## {name}\n{body}\n"
    return re.sub(rf"(?ms)^## {re.escape(name)}\n.*?(?=^## |\Z)", lambda _: f"## {name}\n{body}\n\n", t, count=1).rstrip("\n") + "\n"

def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ---------- finding things ----------
def summaries(): return sorted(PROJ.glob("**/*.summary.md"))
def project(slug):
    for p in summaries():
        if p.name == f"{slug}.summary.md": return p
    die(f"no project called '{slug}'. Projects: {', '.join(p.name[:-11] for p in summaries()) or 'none'}")
def tasks(d): return sorted((d/"tasks").glob("*.task.md"))
def find_task(name):
    name = name.replace(".task.md", "")
    hits = [p for p in PROJ.glob("**/tasks/*.task.md") if p.name == f"{name}.task.md"]
    if not hits:
        part = [p for p in PROJ.glob("**/tasks/*.task.md") if slugify(name) in p.name]
        if len(part) == 1: return part[0]
        die(f"no single task matches '{name}'" + (": " + ", ".join(p.name[:-8] for p in part) if part else ""))
    return hits[0]
def inside(name):
    p = (ROOT/name).resolve()
    if ROOT not in p.parents or not p.is_file(): die(f"not found in AI HQ: {name}")
    return p
def milestones(t):
    rows = re.findall(r"(?m)^- \[([ xX])\] (.+)$", section(t, "Milestones"))
    return [(a != " ", b) for a, b in rows]
def missing(t):
    f = front(t)
    out = [k.replace("_", " ") for k in SETUP if not f.get(k)]
    if f.get("kind") != "ongoing" and not milestones(t): out.append("milestones")
    return out
def inbox_items():
    for p in sorted(INBOX.glob("*.md")):
        f = front(load(p))
        if f.get("type") == "inbox" and f.get("done", "").lower() in ("true", "false"): yield p, f
        else: yield p, None
def waiting(slug=None):
    return [(p, f) for p, f in inbox_items() if f and f["done"].lower() == "false" and (not slug or f.get("project") == slug)]
def answered(slug=None):
    return [(p, f) for p, f in inbox_items() if f and f["done"].lower() == "true" and not f.get("handled") and (not slug or f.get("project") == slug)]

def logline(d, slug, text):
    p = d/f"{slug}.log.md"
    if not p.exists():
        try:
            with open(p, "x", encoding="utf-8") as f: f.write(f"---\ntype: log\nproject: {slug}\n---\n\n# Log: {slug}\nOne line per saved step, newest last. Not read unless Rick asks.\n\n")
        except FileExistsError: pass
    append(p, f"- {stamp()} · {one(text)}\n")

# ---------- commands ----------
def c_open(a):
    p = project(a.project); t = load(p); f = front(t)
    print(re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S).strip())
    print(f"\nFolders: {f.get('folders') or 'not set'} · Lead: {f.get('lead') or 'not set'} · Other models: {f.get('other_models') or 'not asked yet, so none'}")
    op = [x for x in tasks(p.parent) if front(load(x)).get("status") != "finished"]
    print(f"Open tasks: {len(op)}" + (" (" + ", ".join(x.name[:-8] for x in op[:6]) + ")" if op else ""))
    for q, g in answered(a.project): print(f"Rick answered in the inbox: {g.get('ask')} -> {g.get('answer') or 'ticked, no words'} [{q.stem}]")

def c_tasks(a):
    for s in ([project(a.project)] if a.project else summaries()):
        for x in tasks(s.parent):
            t = load(x); f = front(t)
            if f.get("status") == "finished" and not a.all: continue
            print(f"{x.name[:-8]} ({f.get('status')}, saved {f.get('updated')}): {one(section(t,'Next'))[:160] or 'no next step written'}")

def c_read(a):
    p = inside(a.file) if "/" in a.file else find_task(a.file)
    t = load(p); print(f"FILE {rel(p)}\nVERSION {ver(t)}\n"); sys.stdout.write(t)

def accepted(t): return dict(re.findall(r"(?m)^- (A\d+)\. (.+)$", section(t, "Accepted")))
def cuts(t): return dict(re.findall(r"(?m)^- (A\d+)\. (.+)$", section(t, "Cut with Rick's yes")))
def guard(old, new):
    """Every accepted item must still be there, word for word, or sit in the Cut list."""
    lost = [f"{k}. {v}" for k, v in accepted(old).items() if accepted(new).get(k) != v and k not in cuts(new)]
    lost += [f"{k}. (cut record) {v}" for k, v in cuts(old).items() if cuts(new).get(k) != v]
    if lost: die("STOPPED: these accepted items would be lost or reworded. Nothing saved.\n  " + "\n  ".join(lost) + "\nCutting one needs its own yes from Rick: save with --cut A1 --yes \"his words\"", 4)

def finish_save(p, old, new, seen, lines):
    guard(old, new)
    new = setkey(new, "updated", stamp())
    store(p, new, seen)
    for k, v in accepted(new).items():
        if k not in accepted(old): lines.append(f"accepted {k}: {v}")
    for k, v in cuts(new).items():
        if k not in cuts(old): lines.append(f"cut {k}: {v}")
    slug = front(new).get("project"); d = p.parent.parent; name = p.name[:-8]
    for l in lines or ["saved"]: logline(d, slug, f"{name}: {l}")
    dashboard()
    print(f"saved {rel(p)}, version {ver(new)}")
    body = words(new)
    if body > TASK_MAX: print(f"WARNING: this task file is {body} words (limit {TASK_MAX}). Shorten the Plan or Next, or split the task. Don't cut accepted items.")

def c_save(a):
    p = find_task(a.task); old = t = load(p); lines = []
    done = [f"- {now():%d %b, %H:%M} · {one(x)}" for x in a.done or []]
    if done:
        rows = [r for r in section(t, "Done").splitlines() if r.startswith("- ")] + done
        cut = len(rows) > KEEP_DONE; rows = rows[-KEEP_DONE:]
        t = setsection(t, "Done", "\n".join(([f"(Earlier steps are in {front(t).get('project')}.log.md)"] if cut or "(Earlier steps" in section(old, "Done") else []) + rows))
        lines += [f"done: {one(x)}" for x in a.done]
    for n in a.tick or []:
        plan, hit = re.subn(rf"(?m)^- \[ \] {n}\. ", f"- [x] {n}. ", section(t, "Plan"))
        if not hit: die(f"no unticked plan step {n}. Nothing saved.")
        t = setsection(t, "Plan", plan); lines.append(f"plan step {n} finished")
    if a.next is not None: t = setsection(t, "Next", a.next.strip())
    for x in a.accept or []:
        nums = [int(k[1:]) for k in {**accepted(t), **cuts(t)}]
        body = section(t, "Accepted"); t = setsection(t, "Accepted", (body + "\n" if body else "") + f"- A{max(nums, default=0)+1}. {one(x)}")
    if a.cut:
        if not a.yes or not a.yes.strip(): die("cutting an accepted item needs --yes with Rick's own words. Nothing saved.")
        if a.cut not in accepted(t): die(f"{a.cut} isn't in the accepted list. Nothing saved.")
        txt = accepted(t)[a.cut]
        keep = [r for r in section(t, "Accepted").splitlines() if not r.startswith(f"- {a.cut}. ")]
        t = setsection(t, "Accepted", "\n".join(keep))
        body = section(t, "Cut with Rick's yes")
        t = setsection(t, "Cut with Rick's yes", (body + "\n" if body else "") + f"- {a.cut}. {txt} · Rick, {stamp()}: \"{one(a.yes)}\"")
    if a.status: t = setkey(t, "status", a.status); lines.append(f"status: {a.status}")
    if t == old: die("nothing to save: give --done, --next, --tick, --accept, --cut or --status")
    if ver(old) != a.seen: clash(p, old, t)
    spent = words(" ".join((a.done or []) + (a.accept or []) + [a.next or ""]))
    finish_save(p, old, t, a.seen, lines)
    if spent > LIM["save"]: print(f"note: {spent} words written in this save (aim for {LIM['save']})")
    if a.status == "finished":
        print("Accepted items to check one by one before telling Rick it's finished:")
        for k, v in accepted(t).items(): print(f"  {k}. {v}")

def c_write(a):
    p = inside(a.file) if "/" in a.file else find_task(a.file)
    new = sys.stdin.read()
    if not new.strip(): die("empty text, nothing saved")
    old = load(p)
    if ver(old) != a.seen: clash(p, old, new)
    if p.name.endswith(".task.md"):
        if front(new).get("type") != "task": die("the new text has lost its properties block. Nothing saved.")
        finish_save(p, old, new, a.seen, ["rewritten"])
    else:
        store(p, new, a.seen); dashboard(); print(f"saved {rel(p)}, version {ver(new)}")

def c_newtask(a):
    s = project(a.project); name = f"{a.project}-{slugify(a.name)}"; p = s.parent/"tasks"/f"{name}.task.md"
    plan = "\n".join(f"- [ ] {i}. {one(x)}" for i, x in enumerate(a.step or [], 1))
    acc = "\n".join(f"- A{i}. {one(x)}" for i, x in enumerate(a.accept or [], 1))
    t = load(LIB/"templates/task.md").split("<!-- template -->\n", 1)[1]
    for k, v in {"PROJECT": a.project, "TITLE": one(a.name), "UPDATED": stamp(), "GOAL": one(a.goal), "PLAN": plan, "NEXT": one(a.next or ""), "ACCEPTED": acc}.items(): t = t.replace("{{"+k+"}}", v)
    create(p, t); logline(s.parent, a.project, f"{name}: task created")
    for k, v in accepted(t).items(): logline(s.parent, a.project, f"{name}: accepted {k}: {v}")
    dashboard(); print(f"created {rel(p)}, version {ver(t)}")

def c_log(a): s = project(a.project); logline(s.parent, a.project, a.text); dashboard(); print("logged")

def c_decide(a):
    s = project(a.project); d = s.parent/"decisions"
    nums = [int(m.group(1)) for x in d.glob("*.md") for m in [re.search(r"-D(\d+)-", x.name)] if m]
    n = max(nums, default=0) + 1; p = d/f"{a.project}-D{n:03d}-{slugify(a.title)}.md"
    create(p, f"---\ntype: decision\nproject: {a.project}\ndate: {now():%Y-%m-%d}\n---\n\n# {one(a.title)}\n\n**Decided:** {one(a.decided)}\n\n**Why:** {one(a.why or 'not given')}\n\n**Rick's words:** \"{one(a.yes)}\"\n")
    logline(s.parent, a.project, f"decision D{n:03d}: {a.title}"); print(f"created {rel(p)}")

def c_ask(a):
    project(a.project)
    p = INBOX/f"{now():%Y-%m-%d}-{a.project}-{slugify(a.title)}.md"
    t = f"---\ntype: inbox\nproject: {a.project}\nask:\nanswer:\ndone: false\nkind: {a.kind}\ncreated: {stamp()}\ncleared_by:\nhandled:\n---\n\n{(a.detail or '').strip()}\n"
    create(p, setkey(t, "ask", a.ask)); dashboard(); print(f"created {rel(p)}")

def c_inbox(a):
    w = waiting(a.project); print(f"WAITING ON RICK {len(w)}")
    for p, f in w: print(f"  [{p.stem}] {f.get('ask')}")
    d = answered(a.project)
    if d: print(f"ANSWERED, NOT YET ACTED ON {len(d)}")
    for p, f in d: print(f"  [{p.stem}] {f.get('ask')} -> {f.get('answer') or 'ticked, no words'}")
    bad = [p.name for p, f in inbox_items() if f is None]
    if bad: print("UNREADABLE " + ", ".join(bad))

def c_clear(a):
    p = INBOX/f"{a.item}.md"
    if not p.is_file(): die(f"no inbox item called {a.item}")
    t = load(p); v = ver(t); f = front(t)
    if f.get("handled"): print(f"already cleared: {a.item}"); return
    was = f.get("done", "").lower() == "true"
    if a.answer: t = setkey(t, "answer", a.answer)
    t = setkey(t, "done", "true")
    if not was: t = setkey(t, "cleared_by", "Rick, in chat")
    t = setkey(t, "handled", stamp()); store(p, t, v)
    s = project(f["project"]); logline(s.parent, f["project"], f"inbox cleared: {f.get('ask')} -> {a.answer or f.get('answer') or 'done'}")
    dashboard(); print(f"cleared: {a.item}")

def fill(slug, name, parent, a):
    f = {"SLUG": slug, "NAME": one(name), "PARENT": parent or "", "GOAL": one(a.goal), "UPDATED": stamp()}
    t = load(LIB/"templates/summary.md").split("<!-- template -->\n", 1)[1]
    for k, v in f.items(): t = t.replace("{{"+k+"}}", v)
    vals = {"folders": a.folders, "lead": a.lead, "kind": a.kind, "commands_needed": a.commands_needed, "auditors": a.auditors, "tools": a.tools, "subprojects": a.subprojects, "other_models": a.other_models}
    for k, v in vals.items(): t = setkey(t, k, v or "")
    ms = "\n".join(f"- [ ] {one(m)}" for m in a.milestone or [])
    return setsection(t, "Milestones", ms or "None yet.")

def make(slug, name, d, parent, a):
    if slug != slugify(slug.replace("--", "-x-")).replace("-x-", "--"): die("names use lowercase letters, numbers and single dashes")
    if any(p.name == f"{slug}.summary.md" for p in summaries()): die(f"a project called {slug} already exists")
    t = fill(slug, name, parent, a)
    g = load(LIB/"templates/project-guide.md").split("<!-- template -->\n", 1)[1].replace("{{SLUG}}", slug).replace("{{NAME}}", one(name)).replace("{{GOAL}}", one(a.goal))
    files = {d/f"{slug}.summary.md": t, d/f"{slug}.guide.md": g}
    print("WOULD CREATE" if not a.yes else "CREATING")
    for p in files: print("  " + rel(p))
    print(f"  {rel(d)}/{slug}.log.md\n  folders inside it, made when first needed: tasks, decisions, commands, prompts, audits, model-reports")
    print("Still missing from set-up: " + (", ".join(missing(t)) or "nothing"))
    if not a.yes: print("Nothing created yet. Show Rick, then run again with --yes."); return
    for p, x in files.items(): create(p, x)
    logline(d, slug, f"project created ({'quick' if missing(t) else 'full'} set-up)"); dashboard()
    if not parent: print("\nText for the Claude project:\n" + project_text(slug))

def c_newproject(a):
    if "--" in a.slug: die("a double dash is only for sub-projects: use new-sub")
    make(a.slug, a.name, PROJ/a.slug, None, a)
def c_newsub(a):
    s = project(a.parent)
    if "--" in a.parent: die("a sub-project can't have its own sub-projects")
    slug = f"{a.parent}--{a.slug}"; pf = front(load(s))
    a.folders = a.folders or pf.get("folders"); a.lead = a.lead or pf.get("lead"); a.other_models = a.other_models or pf.get("other_models")
    make(slug, a.name, s.parent/slug, a.parent, a)

def c_set(a):
    p = project(a.project); t = load(p); v = ver(t)
    if a.key not in SETUP + ["status", "now", "folders"]: die("keys: " + ", ".join(SETUP + ["status", "now", "folders"]))
    if a.key == "now": t = setsection(t, "Now", a.value.strip())
    else: t = setkey(t, a.key, a.value)
    t = setkey(t, "updated", stamp()); store(p, t, v); dashboard()
    logline(p.parent, a.project, f"{a.key} set to: {a.value}"); print(f"saved {rel(p)}")
    n = words(re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S))
    if n > LIM["summary"]: print(f"WARNING: summary is {n} words (limit {LIM['summary']}). Every chat reads it: shorten it.")

def c_milestone(a):
    p = project(a.project); t = load(p); v = ver(t); body = section(t, "Milestones")
    rows = [r for r in body.splitlines() if r.startswith("- [")]
    if a.add: rows.append(f"- [ ] {one(a.add)}"); what = f"milestone added: {a.add}"
    elif a.done:
        hit = [i for i, r in enumerate(rows) if a.done.lower() in r.lower() and r.startswith("- [ ]")]
        if len(hit) != 1: die(f"{len(hit)} open milestones match. Nothing changed.")
        rows[hit[0]] = rows[hit[0]].replace("- [ ]", "- [x]", 1); what = f"milestone finished: {rows[hit[0]][6:]}"
    else: die("give --add or --done")
    t = setkey(setsection(t, "Milestones", "\n".join(rows)), "updated", stamp())
    store(p, t, v); logline(p.parent, a.project, what); dashboard(); print(what)

def project_text(slug):
    f = front(load(project(slug)))
    t = load(LIB/"templates/claude-project-text.md").split("<!-- template -->\n", 1)[1]
    return t.replace("{{NAME}}", f["name"]).replace("{{SLUG}}", slug).replace("{{FOLDERS}}", f.get("folders") or "none yet").strip()
def c_text(a): print(project_text(a.project))

def cmd_files(slug=None):
    out = [("HQ", x) for x in (LIB/"commands").glob("*.md")]
    for s in summaries():
        if s.name[:-11] in ([slug, slug.split("--")[0]] if slug else []): out += [(s.name[:-11], x) for x in (s.parent/"commands").glob("*.md")]
    return sorted(out, key=lambda r: (r[0] != "HQ", int(front(load(r[1])).get("order") or 99), r[1].name))
def prompt_files(slug=None):
    out = [("everywhere", x) for x in sorted((LIB/"prompts").glob("*.prompt.md"))]
    for s in summaries():
        if not slug or s.name[:-11] in (slug, slug.split("--")[0]): out += [(s.name[:-11], x) for x in sorted((s.parent/"prompts").glob("*.prompt.md"))]
    return out
def cmd_table(slug=None):
    return "| Say | What happens |\n|---|---|\n" + "\n".join(f"| `{f.get('command')}` | {f.get('does')} |" for _, x in cmd_files(slug) for f in [front(load(x))])
def c_commands(a):
    if a.project: project(a.project)
    print(cmd_table(a.project)); ps = prompt_files(a.project)
    print("\nSaved prompts: " + (", ".join(f"{x.name[:-10]} ({w})" for w, x in ps) or "none yet"))
    print("Guides: 40-guides/quick-start.md, 40-guides/full-guide.md")
    if a.update:
        for n in ("quick-start.md", "full-guide.md"):
            p = GUIDES/n; t = load(p); new = block(t, "commands", cmd_table())
            if new != t: store(p, new, ver(t)); print(f"updated {rel(p)}")

def c_prompt(a):
    hits = [x for w, x in prompt_files(a.project) if x.name == f"{slugify(a.name)}.prompt.md"]
    if not hits: die(f"no saved prompt called '{a.name}'. Saved: {', '.join(x.name[:-10] for _, x in prompt_files()) or 'none'}")
    print(re.sub(r"\A---\n.*?\n---\n", "", load(hits[-1]), flags=re.S).strip())
def c_promptsave(a):
    d = project(a.project).parent if a.project else LIB; t = sys.stdin.read().strip()
    if not t: die("empty prompt, nothing saved")
    p = d/"prompts"/f"{slugify(a.name)}.prompt.md"
    create(p, f"---\ntype: prompt\nname: {slugify(a.name)}\ncreated: {stamp()}\n---\n\n{t}\n"); print(f"created {rel(p)}")

def block(t, name, body):
    a, b = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if a not in t or b not in t: die(f"markers for '{name}' are missing")
    return t.split(a)[0] + a + "\n" + body + "\n" + b + t.split(b, 1)[1]

def overview():
    rows = ["| Project | Status | Progress | Open tasks | Waiting on you | Set-up still missing | Last saved |", "|---|---|---|---|---|---|---|"]; tl = []
    for s in summaries():
        t = load(s); f = front(t); slug = s.name[:-11]; ms = milestones(t)
        prog = f"{sum(d for d, _ in ms)} of {len(ms)} milestones" if ms else ("ongoing" if f.get("kind") == "ongoing" else "no milestones yet")
        op = [x for x in tasks(s.parent) if front(load(x)).get("status") != "finished"]
        for x in op:
            tt = load(x); ff = front(tt); nx = one(section(tt, "Next")).replace("|", "/")
            tl.append((ff.get("updated", ""), f"| [[{x.name[:-3]}\\|{ff.get('title')}]] | {f.get('name')} | {ff.get('status')} | {nx[:110] + ('…' if len(nx) > 110 else '')} | {ff.get('updated')} |"))
        last = max([f.get("updated", "")] + [front(load(x)).get("updated", "") for x in tasks(s.parent)])
        label = ("↳ " if "--" in slug else "") + f"[[{s.name[:-3]}\\|{f.get('name')}]]"
        rows.append(f"| {label} | {f.get('status')} | {prog} | {len(op)} | {len(waiting(slug))} | {', '.join(missing(t)) or 'nothing'} | {last} |")
    return rows, [r for _, r in sorted(tl, reverse=True)]

def openlines(n):
    p = PROJ/"hq-care"/n
    return [x for x in re.findall(r"(?m)^- \[ \] (.+)$", load(p))] if p.exists() else []
def dashboard():
    p = ROOT/"home.md"
    if not p.exists(): return
    rows, tl = overview(); recent = []
    for s in summaries():
        lg = s.parent/f"{s.name[:-11]}.log.md"
        if lg.exists(): recent += [(m[0], s.name[:-11], m[1]) for m in re.findall(r"(?m)^- (\d{4}-\d\d-\d\d \d\d:\d\d) · (.+)$", load(lg))[-8:]]
    body = "## Projects\n" + "\n".join(rows) + "\n\n## Open tasks\n"
    body += "\n".join(["| Task | Project | Status | Next | Last saved |", "|---|---|---|---|---|"] + tl) if tl else "None."
    body += "\n\n## Latest activity\n" + ("\n".join(f"- {d} · **{s}** · {x[:140]}" for d, s, x in sorted(recent, key=lambda r: r[0])[-8:][::-1]) or "None yet.")
    body += f"\n\n## HQ care\n{len(openlines('hq-care.faults.md'))} open faults ([[hq-care.faults|list]]) · {len(openlines('hq-care.watch-list.md'))} things to watch ([[hq-care.watch-list|list]])"
    body += f"\n\n*Filled in by script, {stamp()}. Changes typed here are replaced.*"
    t = load(p); store(p, block(t, "hq", body))
def c_dashboard(a): dashboard(); print("dashboard updated")

def c_status(a):
    for s in ([project(a.project)] if a.project else summaries()):
        t = load(s); f = front(t); ms = milestones(t); slug = s.name[:-11]
        print(f"{f.get('name')} ({f.get('status')}) · {sum(d for d,_ in ms)} of {len(ms)} milestones · {one(section(t,'Now'))}")
        nxt = [m for d, m in ms if not d]
        if nxt: print(f"  next milestone: {nxt[0]}")
        a2 = argparse.Namespace(project=slug, all=False); c_tasks(a2)
        for p, g in waiting(slug): print(f"  waiting on Rick: {g.get('ask')}")
        if missing(t): print(f"  set-up still missing: {', '.join(missing(t))}")

def c_check(a):
    bad = []
    for s in summaries():
        t = load(s); slug = s.name[:-11]; f = front(t); n = words(re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S))
        if n > LIM["summary"]: bad.append(f"{slug}: summary {n} words, limit {LIM['summary']}")
        if f.get("project") != slug: bad.append(f"{slug}: summary's project property is '{f.get('project')}'")
        lg = s.parent/f"{slug}.log.md"; log = load(lg) if lg.exists() else ""
        for x in tasks(s.parent):
            tt = load(x); name = x.name[:-8]
            if words(tt) > TASK_MAX: bad.append(f"{name}: {words(tt)} words, limit {TASK_MAX}")
            have, gone = accepted(tt), cuts(tt)
            for k, v in re.findall(rf"(?m) · {re.escape(name)}: accepted (A\d+): (.+)$", log):
                if k not in gone and have.get(k) != v: bad.append(f"{name}: accepted {k} is missing or reworded. It was: {v}")
    for p, f in inbox_items():
        if f is None: bad.append(f"inbox item can't be read: {p.name}")
    seen = {}
    for p in ROOT.rglob("*.md"):
        if any(x.startswith(".") for x in p.relative_to(ROOT).parts) or p.relative_to(ROOT).parts[0] in ("practice", "90-archive"): continue
        if p.name in seen: bad.append(f"two notes share a name: {rel(p)} and {rel(seen[p.name])}")
        seen[p.name] = p
    print("\n".join(bad) if bad else "all fine"); sys.exit(1 if bad else 0)

def c_measure(a):
    import contextlib, io
    def cap(fn, **k):
        b = io.StringIO()
        with contextlib.redirect_stdout(b): fn(argparse.Namespace(**k))
        return words(b.getvalue())
    parts = {"Claude project text": words(project_text(a.project)), "CLAUDE.md": words(load(ROOT/"CLAUDE.md")), "rules.md": words(load(ROOT/"rules.md")), "project summary": cap(c_open, project=a.project)}
    tot = sum(parts.values())
    for k, v in parts.items(): print(f"  {k}: {v}")
    print(f"Opening a chat: {tot} words (limit {LIM['open']}) {'OK' if tot <= LIM['open'] else 'OVER'}")
    step = words(load(LIB/"commands/continue.md"))
    for x in tasks(project(a.project).parent):
        n = cap(c_read, file=x.name[:-8]) + step; print(f"Picking up {x.name[:-8]}: {n} more words (limit {LIM['task']}) {'OK' if n <= LIM['task'] else 'OVER'}")

def main():
    ap = argparse.ArgumentParser(description="AI HQ helper"); sp = ap.add_subparsers(dest="c", required=True)
    def add(n, fn, *args):
        s = sp.add_parser(n); s.set_defaults(fn=fn)
        for names, kw in args: s.add_argument(*names, **kw)
    P = (["project"], {}); OP = (["project"], {"nargs": "?"}); SEEN = (["--seen"], {"required": True}); many = {"action": "append"}
    add("open", c_open, P); add("status", c_status, OP); add("tasks", c_tasks, OP, (["--all"], {"action": "store_true"}))
    add("read", c_read, (["file"], {})); add("write", c_write, (["file"], {}), SEEN)
    add("save", c_save, (["task"], {}), SEEN, (["--done"], many), (["--next"], {}), (["--tick"], {"action": "append", "type": int}), (["--accept"], many), (["--cut"], {}), (["--yes"], {}), (["--status"], {"choices": ["open", "waiting", "finished"]}))
    add("new-task", c_newtask, P, (["name"], {}), (["--goal"], {"required": True}), (["--step"], many), (["--next"], {}), (["--accept"], many))
    add("log", c_log, P, (["text"], {}))
    add("decide", c_decide, P, (["title"], {}), (["--decided"], {"required": True}), (["--why"], {}), (["--yes"], {"required": True}))
    add("ask", c_ask, P, (["title"], {}), (["--ask"], {"required": True}), (["--detail"], {}), (["--kind"], {"default": "question", "choices": ["question", "approval", "update"]}))
    add("inbox", c_inbox, OP); add("clear", c_clear, (["item"], {}), (["--answer"], {}))
    setup = [(["--name"], {"required": True}), (["--goal"], {"required": True}), (["--folders"], {}), (["--lead"], {}), (["--kind"], {"choices": ["ongoing", "end point"]}), (["--milestone"], many), (["--commands-needed"], {}), (["--auditors"], {}), (["--tools"], {}), (["--subprojects"], {}), (["--other-models"], {}), (["--yes"], {"action": "store_true"})]
    add("new-project", c_newproject, (["slug"], {}), *setup); add("new-sub", c_newsub, (["parent"], {}), (["slug"], {}), *setup)
    add("set", c_set, P, (["key"], {}), (["value"], {})); add("milestone", c_milestone, P, (["--add"], {}), (["--done"], {}))
    add("project-text", c_text, P); add("commands", c_commands, OP, (["--update"], {"action": "store_true"}))
    add("prompt", c_prompt, (["name"], {}), (["--project"], {})); add("prompt-save", c_promptsave, (["name"], {}), (["--project"], {}))
    add("dashboard", c_dashboard); add("check", c_check); add("measure", c_measure, P)
    a = ap.parse_args(); a.fn(a)
if __name__ == "__main__": main()
