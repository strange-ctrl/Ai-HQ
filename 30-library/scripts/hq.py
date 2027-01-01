#!/usr/bin/env python3
"""AI HQ's helper. Standard library only. Never deletes, except its own temporary file. No locks.
Run from the AI HQ folder: python3 30-library/scripts/hq.py <command>
Steps for doing each job by hand: 30-library/scripts/by-hand.md
Exit codes: 0 fine, 2 bad input or not found, 3 clash (nothing saved),
            4 something Rick accepted would be lost (nothing saved)."""
import argparse, difflib, hashlib, os, re, sys
from datetime import datetime, timedelta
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
    """A ticked update with no words has only been read: there's nothing to act on."""
    return [(p, f) for p, f in inbox_items() if f and f["done"].lower() == "true" and not f.get("handled") and not (f.get("kind") == "update" and not f.get("answer")) and (not slug or f.get("project") == slug)]

def logline(d, slug, text):
    p = d/f"{slug}.log.md"
    if not p.exists():
        try:
            with open(p, "x", encoding="utf-8") as f: f.write(f"---\ntype: log\nproject: {slug}\n---\n\n# Log: {slug}\nOne line per saved step, newest last. Not read unless Rick asks.\n\n")
        except FileExistsError: pass
    append(p, f"- {stamp()} · {one(text)}\n")

# ---------- a project's "Now" ----------
# The part between the markers is worked out from the task files and log, so no chat has to remember it.
# Anything outside the markers is a typed note and is kept.
NOW_A, NOW_B = "<!-- now:start -->", "<!-- now:end -->"
SKIP_LOG = re.compile(r"project created|mistake \(|inbox cleared|[a-z_]+ set to: ")
def clip(s, n):
    w = one(s).split(); return " ".join(w[:n]) + ("…" if len(w) > n else "")
def plain(t): return re.sub(r"<!-- now:(?:start|end) -->\n?", "", t)
def sumwords(t):
    """Words in a summary that someone typed. The script's own part of Now is left out."""
    return words(re.sub(re.escape(NOW_A) + r".*?" + re.escape(NOW_B), "", re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S), flags=re.S))
def now_note(t):
    n = re.sub(re.escape(NOW_A) + r".*?" + re.escape(NOW_B), "", section(t, "Now"), flags=re.S)
    n = plain(n).replace(NOW_A, "").replace(NOW_B, "").strip()
    return "" if n == "Just set up." else n
def now_other(d):
    """Newest log line that isn't about a task: a decision, a milestone or other logged work."""
    slug = d.name; p = d/f"{slug}.log.md"
    if not p.exists(): return ""
    names = tuple(f"{x.name[:-8]}: " for x in tasks(d))
    rows = [(w, x) for w, x in re.findall(r"(?m)^- (\d{4}-\d\d-\d\d \d\d:\d\d) · (.+)$", load(p)) if not x.startswith(names) and not SKIP_LOG.match(x)]
    return f"- Latest other step, {rows[-1][0]}: {clip(rows[-1][1], 14)}" if rows else ""
def now_lines(d):
    all_ = sorted(((front(t).get("updated", ""), x, t) for x in tasks(d) for t in [load(x)]), key=lambda r: (r[0], r[1].name), reverse=True)
    op = [r for r in all_ if front(r[2]).get("status") != "finished"]; out = []
    for when, x, t in op[:3]:
        f = front(t); plan = re.findall(r"(?m)^- \[([ xX])\] \d+\. ", section(t, "Plan"))
        bits = [f"{sum(c != ' ' for c in plan)} of {len(plan)} steps done"] if plan else []
        if f.get("status") != "open": bits.append(f.get("status") or "no status")
        out.append(f"- **{f.get('title') or x.name[:-8]}** ({', '.join(bits + ['saved ' + when])}). Next: {clip(section(t, 'Next'), 12) or 'not written'}")
    if len(op) > 3: out.append(f"- And {len(op)-3} more open task{'s' if len(op) > 4 else ''}")
    if not op: out.append(f"- No open tasks. Last finished: {front(all_[0][2]).get('title')}, {all_[0][0]}" if all_ else "- No tasks yet")
    return out + [x for x in [now_other(d)] if x]
def with_now(p, t):
    """The summary's text with Now brought up to date."""
    note = now_note(t); block_ = "\n".join([NOW_A] + now_lines(p.parent) + [NOW_B])
    new = setsection(t, "Now", (note + "\n\n" if note else "") + block_)
    if new == t: return t
    return setkey(new, "updated", max([front(t).get("updated", "")] + [front(load(x)).get("updated", "") for x in tasks(p.parent)]))
def refresh_now(p):
    """Works from the files as they are, so if another chat gets in first, just work it out again."""
    for _ in range(20):
        t = load(p); new = with_now(p, t)
        if new == t: return
        tmp = p.parent/f".{p.name}.{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8", newline="") as f: f.write(new); f.flush(); os.fsync(f.fileno())
        if load(p) == t: os.replace(tmp, p); continue
        try: os.remove(tmp)     # its own temporary file; where deleting is blocked it stays, hidden and out of git
        except OSError: pass
    if load(p) != with_now(p, load(p)): print(f"WARNING: Now in {rel(p)} may be behind. Run: hq.py dashboard")

# ---------- commands ----------
def c_open(a):
    p = project(a.project); t = with_now(p, load(p)); f = front(t)
    print(plain(re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)).strip())
    print(f"\nFolders: {f.get('folders') or 'not set'} · Lead: {f.get('lead') or 'not set'} · Other models: {f.get('other_models') or 'not asked yet, so none'}")
    op = [x for x in tasks(p.parent) if front(load(x)).get("status") != "finished"]
    print(f"Open tasks: {len(op)}" + (" (" + ", ".join(x.name[:-8] for x in op[:6]) + ")" if op else ""))
    for x in reclines(a.project): print(x)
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
        store(p, new, a.seen); dashboard(); print(f"saved {rel(p)}, version {ver(load(p))}")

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
    logline(s.parent, a.project, f"decision D{n:03d}: {a.title}"); dashboard(); print(f"created {rel(p)}")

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
    if a.key == "now": t = setsection(t, "Now", f"Note, {stamp()}: {one(a.value)}" if a.value.strip() else "")
    else: t = setkey(t, a.key, a.value)
    t = setkey(t, "updated", stamp()); store(p, t, v)
    logline(p.parent, a.project, f"{a.key} set to: {a.value}"); dashboard(); print(f"saved {rel(p)}"); n = sumwords(load(p))
    if a.key == "status" and a.value == "complete": print(f"Project complete. Offer Rick a review of how it went (command: review): hq.py review-new {a.project}")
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
        tf = [front(load(x)) for x in tasks(s.parent)]; d30 = (now() - timedelta(days=30)).strftime("%Y-%m-%d %H:%M"); n = sum(d for d, _ in ms)
        if f.get("kind") == "ongoing":
            k = sum(g.get("status") == "finished" and g.get("updated", "") >= d30 for g in tf); prog = f"{k} task{'' if k == 1 else 's'} finished in 30 days"
        elif ms: prog = ("▰" * n + "▱" * (len(ms) - n) + " " if len(ms) <= 10 else "") + f"{n} of {len(ms)} milestones"
        else: prog = "no milestones yet"
        op = [x for x in tasks(s.parent) if front(load(x)).get("status") != "finished"]
        for x in op:
            tt = load(x); ff = front(tt); nx = one(section(tt, "Next")).replace("|", "/")
            tl.append((ff.get("updated", ""), f"| [[{x.name[:-3]}\\|{ff.get('title')}]] | {f.get('name')} | {ff.get('status')} | {nx[:110] + ('…' if len(nx) > 110 else '')} | {ff.get('updated')} |"))
        last = max([f.get("updated", "")] + [front(load(x)).get("updated", "") for x in tasks(s.parent)])
        label = ("↳ " if "--" in slug else "") + f"[[{s.name[:-3]}\\|{f.get('name')}]]"
        rows.append(f"| {label} | {f.get('status')} | {prog} | {len(op)} | {len(waiting(slug))} | {', '.join(missing(t)) or 'nothing'} | {last} |")
    return rows, [r for _, r in sorted(tl, reverse=True)]

# ---------- audits, project reviews and jobs for other models ----------
# One record per piece: <id>.audit.md, .review.md or .job.md. Each worker has its own file and marks it finished itself.
MAC = str(ROOT) if str(ROOT).startswith("/Users/") else "/Users/rsproal/Documents/Ai HQ"   # what Rick sees in Finder
KINDS = {"audit": "Audit", "review": "Project review", "job": "Job"}
HEAD = re.compile(r"(?mi)^#{2,4}[ \t]*([FCL]\d+)[ \t]*[·:|.–—-]+[ \t]*(must fix|should fix|minor|strong|moderate|weak)[ \t]*[·:|.–—-]+[ \t]*(.+?)[ \t]*$")
ANYHEAD = re.compile(r"(?m)^#{2,4}[ \t]*\**([FCL]\d+)\b")
def mac(p): return f"{MAC}/{rel(p)}"
def tpl(name, mark="template"): return re.split(r"(?m)^<!-- \w+ -->\n", load(LIB/"templates"/name).split(f"<!-- {mark} -->\n", 1)[1])[0].strip("\n") + "\n"
def put(t, **kv):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: str(kv.get(m.group(1), m.group(0))), t)
def locate(path):
    """A Mac path, found from here. In Claude's workspace connected folders sit side by side, so try shorter and shorter tails."""
    p = Path(path).expanduser()
    if p.exists(): return p
    for i in range(1, len(p.parts)):
        c = ROOT.parent.joinpath(*p.parts[i:])
        if c.exists(): return c
def filever(path):
    p = locate(path)
    return hashlib.sha256(p.read_bytes()).hexdigest()[:10] if p and p.is_file() else None
def records(slug=None, every=False):
    for s in summaries():
        if slug and s.name[:-11] != slug: continue
        for k, pat in (("audit", "audits/*/*.audit.md"), ("review", "reviews/*/*.review.md"), ("job", "model-reports/*/*/*.job.md")):
            for p in sorted(s.parent.glob(pat)):
                f = front(load(p))
                if every or not f.get("closed"): yield k, p, f
def find_record(name):
    hits = [r for r in records(every=True) if slugify(name) in r[1].name]
    exact = [r for r in hits if r[1].name.split(".")[0] == name]
    if len(exact or hits) == 1: return (exact or hits)[0]
    die(f"{len(hits)} match '{name}'" + (": " + ", ".join(r[1].name.split('.')[0] for r in hits) if hits else ""))
def workers(f): return [x.strip() for x in f.get("workers", "").split(",") if x.strip()]
def worker_files(k, p, f, wk):
    i = p.name.split(".")[0]
    if k == "job": return [p.parent/f"{i}.report.md"]
    out = [p.parent/wk/f"{i}--{wk}.findings.md"]
    return out + ([p.parent/wk/f"{i}--{wk}.accepted-check.md"] if f.get("kind") == "major" else [])
def is_done(x): return x.is_file() and front(load(x)).get("status", "").lower() == "finished"
def state(k, p, f):
    """(every worker finished?, words for it)"""
    ws = workers(f); done = [all(map(is_done, worker_files(k, p, f, wk))) for wk in ws]
    half = [wk for wk, d in zip(ws, done) if not d and k == "audit" and f.get("kind") == "major" and is_done(worker_files(k, p, f, wk)[0])]
    txt = "finished, not gone through yet" if all(done) else f"{sum(done)} of {len(ws)} finished"
    return all(done), txt + (f"; second message still to paste: {', '.join(half)}" if half else "")
def reclines(slug):
    return [f"{KINDS[k]} {st}: {p.name.split('.')[0]}" for k, p, f in records(slug) for _, st in [state(k, p, f)]]
def recipes(slug, sub="auditors", pat="*.auditor.md"):
    """Shared ones from the Library, then the project's own (and its parent's), which win on a shared name."""
    out = {x.name.split(".")[0]: x for x in sorted((LIB/sub).glob(pat))}
    if sub == "auditors":
        for s in dict.fromkeys([slug.split("--")[0], slug]):
            out.update({x.name.split(".")[0]: x for x in sorted((project(s).parent/sub).glob(pat))})
    return out
def body_of(p): return re.sub(r"\A---\n.*?\n---\n", "", load(p), flags=re.S).strip()
def c_auditors(a):
    for n, x in recipes(a.project).items(): print(f"{n} ({'this project' if PROJ in x.parents else 'shared'}): {front(load(x)).get('does')}")
def may_see(f, model):
    allowed = f"{f.get('lead','')}, {f.get('other_models','')}".lower()
    if not re.search(rf"\b{re.escape(model.lower())}\b", allowed): die(f"{model} isn't allowed to see this project's files. Ask Rick, then: hq.py set <project> other_models \"…\". Nothing created.")

def paths(given):
    for x in given:
        if not x.startswith("/"): die(f"give the full Mac path, starting with /Users: {x}")
        if not filever(x): die(f"can't find this file from here: {x}. Is its folder connected? Nothing created.")
    return given
def folders_of(files):
    """The fewest, smallest folders that hold the files."""
    ds = sorted({str(Path(x).parent) for x in files}, key=len); out = []
    for d in ds:
        if not any(d.startswith(o + "/") for o in out): out.append(d)
    return out
ONE_FOLDER = {"gemini"}     # apps that connect only one folder per chat (Rick, 1 Jan 2027)
def copyname(x, files):
    """Notes become .txt, so Obsidian doesn't see a second note of the same name."""
    n = Path(x).name + (".txt" if x.endswith(".md") else "")
    return n if [Path(y).name for y in files].count(Path(x).name) == 1 else f"{files.index(x)+1}-{n}"
def copyfiles(d, files):
    d.mkdir(parents=True, exist_ok=True)
    for x in files: (d/copyname(x, files)).write_bytes(locate(x).read_bytes())
def filelist(files, among=None):
    """With among: the worker reads copies, so name those first."""
    rows = []
    for x in files:
        q = locate(x); c = f"`copies/{copyname(x, among)}`, an exact copy of " if among else ""
        rows.append(f"- {c}`{x}` (version {filever(x)}, saved {datetime.fromtimestamp(q.stat().st_mtime, TZ):%Y-%m-%d %H:%M})")
    return "\n".join(rows)
def brief(a, copies=False):
    al = a.file + (a.against or []) if copies else None
    fx = "\n**Fixed. Treat as settled:**\n" + "\n".join(f"- {one(x)}" for x in a.fixed) + "\n" if a.fixed else ""
    ch = "\n**Check in particular:**\n" + "\n".join(f"- {one(x)}" for x in a.check) + "\n" if a.check else ""
    ag = "\n**Check it against these, for reference:**\n" + filelist(a.against, al) + "\n" if a.against else ""
    return dict(FILES=filelist(a.file, al), AGAINST=ag, FIXED=fx, CHECKS=ch, PURPOSE=one(a.purpose))
APPS = {"claude": "In the Claude desktop app, open a **new chat outside any project**", "gemini": "In the Gemini app on your Mac, open a **new chat** and click **Task** below the text box"}
ADD = {"claude": "From the **+** menu choose **Add folder**, and add", "gemini": "Under **Connected folders**, click **Add Mac folder**, and add"}
def steps(model, folders, message, after, only=True):
    m = model.lower(); n = "these folders" if len(folders) > 1 else "this one folder"
    return "\n".join([f"1. {APPS.get(m, f'In {model}, open a **new chat** that can connect folders')}.",
        f"2. {ADD.get(m, 'Connect')} {n}{' and **nothing else**' if only else ''}. In the folder window, press **Cmd+Shift+G** and paste the path:"] + [f"   - `{x}`" for x in folders] +
        ["3. Paste this message:", "", "~~~~text", message.strip(), "~~~~", "", f"4. {after}"])
def props(**kv):
    t = "---\ntype: " + kv.pop("type") + "\n---\n"
    for k, v in kv.items(): t = setkey(t, k, v if v is not None else "")
    return t

def c_auditnew(a):
    s = project(a.project); sf = front(load(s)); have = recipes(a.project); files = paths(a.file); paths(a.against or [])
    team = []
    for x in a.auditor:
        n, _, m = x.partition(":"); m = (m or "claude").capitalize()
        if n not in have: die(f"no auditor called '{n}'. There are: {', '.join(have)}. Nothing created.")
        if n in [t[0] for t in team]: n_ = n + "-2"; have[n_] = have[n]; n = n_
        may_see(sf, m); team.append((n, m))
    if a.kind == "small" and len(team) > 1: die("a small audit has one auditor. Use --kind major for more. Nothing created.")
    acc = []
    for t in a.task or []: q = find_task(t); acc += [f"- {q.name[:-8]} {k}: {v}" for k, v in accepted(load(q)).items()]
    acc += [f"- {one(x)}" for x in a.accepted or []]
    if a.kind == "major" and not acc: die("a major audit needs the accepted list: give --task <task>, or --accepted for each item. Nothing created.")
    i = f"{now():%Y-%m-%d}-{a.project}-{slugify(a.name)}"; d = s.parent/"audits"/f"{now():%Y-%m-%d}-{slugify(a.name)}"; rec = d/f"{i}.audit.md"
    if d.exists(): die(f"already exists, nothing changed: {rel(d)}")
    b = brief(a); fo = folders_of(files + (a.against or [])); parts = []
    for n, m in team:
        own = d/n; fn = f"{i}--{n}.findings.md"; solo = m.lower() in ONE_FOLDER; al = files + (a.against or [])
        if solo: copyfiles(own/"copies", al)
        msg = put(tpl("audit-messages.md", "first"), AUDITOR=n, OWN=mac(own), FOLDERS="the `copies` folder inside it" if solo else ", ".join(f"`{x}`" for x in fo), ROLE=body_of(have[n]), FINDINGS=fn, **(brief(a, True) if solo else b))
        after = "When it says it's finished, close the chat. You don't need to tell anyone; the next project chat will know."
        if a.kind == "major":
            after = "When it says it's finished, paste this second message in the **same chat**. (If that chat is lost: new chat, same folders, paste the first message and then this one.)\n\n~~~~text\n" + put(tpl("audit-messages.md", "second"), ACCEPTED="\n".join(acc), CHECK=f"{i}--{n}.accepted-check.md").strip() + "\n~~~~\n\n5. When it says it's finished again, close the chat. The next project chat will know."
        parts.append(f"## Chat for {n} ({m})\n" + steps(m, [mac(own)] + ([] if solo else fo), msg, after))
    t = props(type="audit", project=a.project, name=one(a.name), kind=a.kind, workers=", ".join(n for n, _ in team), created=stamp(), closed="")
    t += f"\n# Audit: {one(a.name)}\n\n**{a.kind.capitalize()}**, because {one(a.why)}\n\nAuditors can't see this page: they connect only their own folder inside it.\n\n" + "\n\n".join(parts)
    t += "\n\n## The lead's doubts, for Rick only\n" + ("\n".join(f"- {one(x)}" for x in a.doubts or []) or "None.") + "\n\n## Files audited\n" + b["FILES"] + "\n\n## Rick's answers\n"
    for n, _ in team: create(d/n/f"{i}--{n}.findings.md", put(tpl("findings.md"), ID=i, AUDITOR=n))
    create(rec, t); logline(s.parent, a.project, f"audit prepared ({a.kind}): {a.name}"); dashboard()
    print(f"created {rel(rec)}\n\n" + "\n\n".join(parts))

def c_reviewnew(a):
    s = project(a.project); sf = front(load(s)); may_see(sf, a.model) if a.model.lower() != "claude" else None
    role = recipes(a.project, "inquisitors", "*.inquisitor.md")["project-review"]; n = "project-review"
    i = f"{now():%Y-%m-%d}-{a.project}-project-review"; d = s.parent/"reviews"/f"{now():%Y-%m-%d}"; rec = d/f"{i}.review.md"
    if d.exists(): die(f"already exists, nothing changed: {rel(d)}")
    extra = list(a.folder or []) + ([a.chats] if a.chats else [])
    for x in extra:
        if not x.startswith("/"): die(f"give the full Mac path, starting with /Users: {x}")
    if extra and a.model.lower() in ONE_FOLDER: die(f"{a.model} can connect only one folder, so it can't have the extra ones. Use Claude, or leave them out. Nothing created.")
    msg = put(tpl("review-message.md"), PROJECT=mac(s.parent), OWN=mac(d/n), FOLDERS=", ".join(f"`{x}`" + (" (exported chats)" if x == a.chats else "") for x in extra) or "nothing else", ROLE=body_of(role), FINDINGS=f"{i}--{n}.findings.md")
    part = f"## Chat for the Inquisitor ({a.model.capitalize()})\n" + steps(a.model, [mac(s.parent)] + extra, msg, "When it says it's finished, close the chat. The next project chat will know.")
    t = props(type="review", project=a.project, name=f"{sf.get('name')}, project review", kind="review", workers=n, created=stamp(), closed="") + f"\n# Project review: {sf.get('name')}\n\n{part}\n\n## Rick's answers\n"
    create(d/n/f"{i}--{n}.findings.md", put(tpl("review-report.md"), ID=i, AUDITOR=n, NAME=sf.get("name")))
    create(rec, t); logline(s.parent, a.project, "project review prepared"); dashboard(); print(f"created {rel(rec)}\n\n{part}")

def c_jobnew(a):
    s = project(a.project); sf = front(load(s)); m = a.model.lower(); may_see(sf, m); files = paths(a.file); paths(a.against or [])
    i = f"{now():%Y-%m-%d}-{a.project}-{slugify(a.name)}"; d = s.parent/"model-reports"/m/f"{now():%Y-%m-%d}-{slugify(a.name)}"; rec = d/f"{i}.job.md"
    if d.exists(): die(f"already exists, nothing changed: {rel(d)}")
    solo = m in ONE_FOLDER; b = brief(a, solo); su = LIB/"models"/m/f"{m}.setup.md"
    setup = f"Then read `{rel(su)}`, your own set-up notes. " if su.exists() else f"Then set yourself up: follow `30-library/models/set-yourself-up.md` and save `{rel(su)}`. "
    msg = f"Read `{m.upper() if m == 'gemini' else 'AGENTS'}.md` in the connected `Ai HQ` folder first, and follow it. {setup}Then do the job in `{rel(rec)}`."
    part = f"## Chat for {m.capitalize()}\n" + steps(m, [MAC] + ([] if solo else folders_of(files + (a.against or []))), msg, "When it says it's finished, close the chat. The next project chat will find its report.")
    t = props(type="job", project=a.project, name=one(a.name), model=m.capitalize(), workers=m, created=stamp(), closed="") + "\n" + put(tpl("model-job.md"), NAME=one(a.name), FINDINGS=f"{i}.report.md", **b) + "\n"
    if solo: copyfiles(d/"copies", files + (a.against or []))
    create(d/f"{i}.report.md", put(tpl("model-report.md"), ID=i, NAME=one(a.name))); create(rec, t)
    create(d/f"{i}.steps.md", f"---\ntype: steps\n---\n{part}\n")
    logline(s.parent, a.project, f"job prepared for {m.capitalize()}: {a.name}"); dashboard(); print(f"created {rel(rec)}\n\n{part}")

def heads(x): return [(a_.upper(), b_.lower(), c_) for a_, b_, c_ in HEAD.findall(load(x))]
def prints(t): return dict(re.findall(r"(?m)^<!-- read (\S+) (\w{10}) -->$", t))
def answers(t): return {(w_, i_): v for w_, i_, v in re.findall(r"(?m)^- ([a-z0-9-]+) ([FCL]\d+) · (accepted|dismissed)", section(t, "Rick's answers"))}
def unanswered(k, p, f, t):
    got = answers(t)
    return [(wk, h) for wk in workers(f) for x in worker_files(k, p, f, wk) if x.is_file() for h in heads(x) if (wk, h[0]) not in got]
def changed(p, t):
    """Findings files that differ from what the lead first read."""
    return [n for n, v in prints(t).items() if not (q := next(iter(p.parent.glob(f"**/{n}")), None)) or ver(load(q)) != v]

def c_findings(a):
    k, p, f = find_record(a.name); t = old = load(p); fin, st = state(k, p, f); print(f"{KINDS[k].upper()} {f.get('name')}: {'closed ' + f['closed'] if f.get('closed') else st}\n")
    for n in changed(p, t): print(f"WARNING: {n} has changed since it was first read. Tell Rick.")
    for x, v in re.findall(r"(?m)^- (?:`copies/[^`]+`, an exact copy of )?`(/[^`]+)` \(version (\w{10}),", t):
        n = filever(x)
        if n != v: print(f"NOTE: {Path(x).name} " + ("isn't reachable from here, so its version wasn't checked" if n is None else "has changed since this was prepared. Check each point still applies"))
    for wk in workers(f):
        for x in worker_files(k, p, f, wk):
            if not x.is_file(): print(f"--- {x.name}: not there yet\n"); continue
            tx = load(x); print(f"--- {rel(x)} ({front(tx).get('status') or 'no status'}, model: {front(tx).get('model') or 'not given'})\n{body_of(x)}\n")
            odd = set(ANYHEAD.findall(tx)) - {h[0] for h in heads(x)}
            if odd: print(f"WARNING: the script can't read these headings, so they won't be counted: {', '.join(sorted(odd))}")
            if is_done(x) and x.name not in prints(t): t = t.rstrip("\n") + f"\n<!-- read {x.name} {ver(tx)} -->\n"
    if t != old: store(p, t, ver(old))
    left = unanswered(k, p, f, t)
    if left and k != "job": print("Waiting for Rick's answer: " + ", ".join(f"{wk} {h[0]}" for wk, h in left))
    elif fin and not f.get("closed"): print(f"Nothing left to answer. Once Rick has heard the result: hq.py close {p.name.split('.')[0]}")

def c_answer(a):
    k, p, f = find_record(a.name); i = p.name.split(".")[0]; t = load(p); v = ver(t); wk = a.auditor
    if k == "job": die("a job's report has nothing to accept. Use close.")
    if wk not in workers(f): die(f"auditors here: {', '.join(workers(f))}")
    if not a.yes.strip(): die("needs Rick's own words in --yes. Nothing saved.")
    found = {h[0]: h for x in worker_files(k, p, f, wk) if x.is_file() for h in heads(x)}; got = answers(t); rows = []; take = []
    for ids, what in ((a.accept or [], "accepted"), (a.dismiss or [], "dismissed")):
        for n in [x.upper() for y in ids for x in re.split(r"[ ,]+", y) if x]:
            if n not in found: die(f"{wk} has no {n}. It has: {', '.join(found) or 'none'}. Nothing saved.")
            if (wk, n) in got or n in [r[0] for r in rows]: die(f"{wk} {n} already has an answer. Nothing saved.")
            rows.append((n, f"- {wk} {n} · {what} · {found[n][2]} · Rick, {stamp()}: \"{one(a.yes)}\""))
            if what == "accepted": take.append(found[n])
    if not rows: die("give --accept or --dismiss")
    if take and k == "audit":
        if not a.task: die("accepted findings go into a task, so none is lost: give --task (make one first if needed). Nothing saved.")
        q = find_task(a.task); tt = old = load(q); tt_v = ver(old)
        for n, sev, title in take:
            tag = f"(audit {i}, {wk} {n})"
            if tag in tt: continue
            nums = [int(x[1:]) for x in {**accepted(tt), **cuts(tt)}]; body = section(tt, "Accepted")
            tt = setsection(tt, "Accepted", (body + "\n" if body else "") + f"- A{max(nums, default=0)+1}. {title.rstrip('.')}. {sev.capitalize()} {tag}")
        if tt != old: finish_save(q, old, tt, tt_v, [])
    if take and k == "review":
        lp = LIB/"lessons.md"; lt = old = load(lp)
        for n, sev, title in take:
            tag = f"([[{i}--{wk}.findings|{f.get('project')} {n}]], {sev} evidence, {now():%Y-%m-%d})"
            if tag not in lt: lt = lt.rstrip("\n") + f"\n- {title.rstrip('.')}. {tag}\n"
        if lt != old: store(lp, lt, ver(old))
        if words(lt) > 400: print(f"WARNING: lessons.md is {words(lt)} words (limit 400). Suggest to Rick what to merge or retire.")
    note = re.findall(r"(?m)^<!-- read .*-->$", t); body = re.sub(r"(?m)^<!-- read .*-->\n?", "", section(t, "Rick's answers")).strip()
    t = setsection(t, "Rick's answers", "\n".join(([body] if body else []) + [r[1] for r in rows] + ([""] + note if note else [])))
    left = unanswered(k, p, f, t); fin, _ = state(k, p, f)
    if fin and not left: t = setkey(t, "closed", stamp())
    store(p, t, v); s = project(f["project"]); logline(s.parent, f["project"], f"{k} {f.get('name')}: {wk} {len(take)} accepted, {len(rows) - len(take)} dismissed" + (", closed" if fin and not left else "")); dashboard()
    print("saved. " + ("All answered: closed." if fin and not left else "Still to answer: " + (", ".join(f"{x} {h[0]}" for x, h in left) or "nothing yet, but not every auditor has finished")))

def c_close(a):
    k, p, f = find_record(a.name); t = load(p); v = ver(t); fin, st = state(k, p, f)
    if f.get("closed"): print("already closed"); return
    left = unanswered(k, p, f, t) if k != "job" else []
    if (left or not fin) and not a.yes: die(f"not closed: {st}" + (", no answer yet for " + ", ".join(f"{w_} {h[0]}" for w_, h in left) if left else "") + ". If Rick wants to drop it, give --yes with his words.")
    t = setkey(t, "closed", stamp())
    if a.yes: t = setkey(t, "dropped", a.yes)
    store(p, t, v); s = project(f["project"]); logline(s.parent, f["project"], f"{k} closed: {f.get('name')}" + (f" (dropped: {a.yes})" if a.yes else "")); dashboard(); print("closed")

def c_mistake(a):
    s = project(a.project); logline(s.parent, a.project, f"mistake ({a.who}): {a.what} | cause: {a.cause}" + (f" | cost: {a.cost}" if a.cost else "")); dashboard(); print("logged")

def unreviewed(): return [s for s in summaries() if front(load(s)).get("status") == "complete" and not list(s.parent.glob("reviews/*/*.review.md"))]
def recboard():
    rows = [f"| [[{p.name[:-3]}\\|{f.get('name')}]] | {KINDS[k]}{' for ' + f['model'] if k == 'job' else ''} | {front(load(project(f['project']))).get('name')} | {st} | {f.get('created')} |" for k, p, f in records() for _, st in [state(k, p, f)]]
    out = "\n".join(["| What | Kind | Project | State | Prepared |", "|---|---|---|---|---|"] + rows) if rows else "None open."
    return out + "".join(f"\n\n**{front(load(s)).get('name')}** is complete and hasn't been reviewed. Say `review` in its project." for s in unreviewed())

# ---------- planned projects, milestones, backup and the daily check ----------
def planned():
    """Lines in hq-care.planned.md, until a project of that short name exists."""
    p = PROJ/"hq-care"/"hq-care.planned.md"; have = {s.name[:-11] for s in summaries()}
    rows = re.findall(r"(?m)^- (.+?) · `([a-z0-9-]+)` · (.+)$", load(p)) if p.exists() else []
    return [f"| {n} | {w} |" for n, slug, w in rows if slug not in have]
def milestone_board():
    out = []
    for s in summaries():
        t = load(s); ms = milestones(t)
        if ms: out.append(f"- **{front(t).get('name')}:** " + " · ".join(("✅ " if d else "⬜ ") + one(m) for d, m in ms))
    return "\n".join(out)
def gitref(name):
    p = ROOT/".git"/name
    if p.is_file(): return p.read_text().strip()
    pk = ROOT/".git/packed-refs"; m = re.search(rf"(?m)^(\w+) {re.escape(name)}$", pk.read_text()) if pk.is_file() else None
    return m.group(1) if m else None
LATE = 2        # hours a change may wait for a backup
def backup():
    """(words for the dashboard, problem or None). Only reads; never runs git."""
    lg = ROOT/".git/logs/HEAD"
    times = re.findall(r"(?m)> (\d{9,}) [+-]\d{4}\t", lg.read_text()) if lg.is_file() else []
    if not times: return "none found", "AI HQ has no backup"
    last = int(times[-1]); when = datetime.fromtimestamp(last, TZ).strftime("%Y-%m-%d %H:%M"); wait = []
    for p in ROOT.rglob("*"):
        q = p.relative_to(ROOT).parts
        if any(x.startswith(".") for x in q) or q[0] == "Claude outputs" or "copies" in q or not p.is_file(): continue
        if p.stat().st_mtime > last + 60: wait.append(p.stat().st_mtime)
    if wait and now().timestamp() - min(wait) > LATE * 3600: return f"{when}, **late**", "AI HQ's GitHub backup is late"
    br = re.sub(r"^ref: ", "", (ROOT/".git/HEAD").read_text().strip()) if (ROOT/".git/HEAD").is_file() else ""
    far = gitref(br.replace("refs/heads/", "refs/remotes/origin/")) if br else None
    if far and far != gitref(br) and now().timestamp() - last > LATE * 3600: return f"{when}, **not sent to GitHub**", "AI HQ's last backup hasn't reached GitHub"
    return when, None
DAILY, KEEP_RUNS = PROJ/"hq-care"/"hq-care.daily-check.md", 30
def runs(): return re.findall(r"(?m)^- (\d{4}-\d\d-\d\d \d\d:\d\d) · (.+)$", load(DAILY)) if DAILY.exists() else []
def scheduled():
    r_ = runs(); txt, _ = backup(); last, res = r_[-1] if r_ else ("not run yet", "")
    late = r_ and last < (now() - timedelta(hours=26)).strftime("%Y-%m-%d %H:%M")
    return f"| What | Last ran | Result |\n|---|---|---|\n| Daily check, about 6 pm | {last}{', **late**' if late else ''} | {res} |\n| GitHub backup | {txt} | |"
def c_daily(a):
    """Refreshes the dashboard. Leaves one inbox note, only when something new needs Rick."""
    dashboard(); need = []
    for k, p, f in records():
        fin, st = state(k, p, f)
        if fin: need.append(f"{KINDS[k]} finished, ready to go through: {f.get('name')}")
        elif "second message" in st: need.append(f"{KINDS[k]} waiting for its second message: {f.get('name')}")
    need += [f"{front(load(s)).get('name')} is complete and hasn't been reviewed" for s in unreviewed()]
    need += [x for x in [backup()[1]] if x] + [f"Health check: {x}" for x in checks()]
    sig = ver("\n".join(sorted(need))); old = sorted(((f.get("created", ""), p, f) for p, f in inbox_items() if f and f.get("source") == "daily-check"), key=lambda x: x[0])
    op = [x for x in old if x[2]["done"].lower() == "false"]; week = (now() - timedelta(days=7)).strftime("%Y-%m-%d %H:%M")
    if not need:
        for _, p, f in op:
            t = load(p); v = ver(t)
            for k, x in (("done", "true"), ("cleared_by", "daily check, sorted out since"), ("handled", stamp())): t = setkey(t, k, x)
            store(p, t, v)
        res = "all fine"
    elif any(f.get("signature") == sig and not f.get("handled") and c >= week for c, _, f in old): res = f"{len(need)} to look at, already in the inbox"
    else:
        ask = need[0] if len(need) == 1 else f"{len(need)} things to look at. First: {need[0]}"
        t = props(type="inbox", project="hq-care", ask=ask, answer="", done="false", kind="update", created=stamp(), cleared_by="", handled="", source="daily-check", signature=sig)
        t += "\nFrom the daily check. Tick `done` once read, or ask Claude about any of these.\n\n" + "\n".join(f"- {x}" for x in need) + "\n"
        p = op[-1][1] if op else INBOX/f"{now():%Y-%m-%d}-hq-care-daily-check.md"
        if p.exists(): store(p, t, ver(load(p)))
        else: create(p, t)
        res = f"{len(need)} to look at, in the inbox"
    rows = [f"- {d} · {x}" for d, x in runs()][-(KEEP_RUNS - 1):] + [f"- {stamp()} · {res}"]
    store(DAILY, "---\ntype: daily-check\nproject: hq-care\n---\n# Daily check: last runs\nOne line per run, newest last. Written by the script.\n\n" + "\n".join(rows) + "\n")
    dashboard(); print(f"daily check: {res}" + "".join(f"\n- {x}" for x in need))

def openlines(n):
    p = PROJ/"hq-care"/n
    return [x for x in re.findall(r"(?m)^- \[ \] (.+)$", load(p))] if p.exists() else []
def dashboard():
    for s in summaries(): refresh_now(s)
    p = ROOT/"home.md"
    if not p.exists(): return
    rows, tl = overview(); recent = []
    for s in summaries():
        lg = s.parent/f"{s.name[:-11]}.log.md"
        if lg.exists(): recent += [(m[0], s.name[:-11], m[1]) for m in re.findall(r"(?m)^- (\d{4}-\d\d-\d\d \d\d:\d\d) · (.+)$", load(lg))[-8:]]
    body = "## Projects\n" + "\n".join(rows) + (f"\n\n### Milestones\n{milestone_board()}" if milestone_board() else "")
    if planned(): body += "\n\n### Planned\n| Project | What |\n|---|---|\n" + "\n".join(planned())
    body += "\n\n## Open tasks\n"
    body += "\n".join(["| Task | Project | Status | Next | Last saved |", "|---|---|---|---|---|"] + tl) if tl else "None."
    body += "\n\n## Audits, reviews and jobs\n" + recboard()
    body += "\n\n## Latest activity\n" + ("\n".join(f"- {d} · **{s}** · {x[:140]}" for d, s, x in sorted(recent, key=lambda r: r[0])[-8:][::-1]) or "None yet.")
    body += "\n\n## Scheduled updates\n" + scheduled()
    body += f"\n\n## HQ care\n{len(openlines('hq-care.faults.md'))} open faults ([[hq-care.faults|list]]) · {len(openlines('hq-care.watch-list.md'))} things to watch ([[hq-care.watch-list|list]])"
    body += f"\n\n*Filled in by script, {stamp()}. Changes typed here are replaced.*"
    t = load(p); store(p, block(t, "hq", body))
def c_dashboard(a): dashboard(); print("dashboard updated")

def c_status(a):
    for s in ([project(a.project)] if a.project else summaries()):
        t = load(s); f = front(t); ms = milestones(t); slug = s.name[:-11]
        print(f"{f.get('name')} ({f.get('status')}) · {sum(d for d,_ in ms)} of {len(ms)} milestones" + (f" · {one(now_note(t))}" if now_note(t) else ""))
        if now_other(s.parent): print("  " + now_other(s.parent)[2:])
        nxt = [m for d, m in ms if not d]
        if nxt: print(f"  next milestone: {nxt[0]}")
        a2 = argparse.Namespace(project=slug, all=False); c_tasks(a2)
        for x in reclines(slug): print("  " + x)
        for p, g in waiting(slug): print(f"  waiting on Rick: {g.get('ask')}")
        if missing(t): print(f"  set-up still missing: {', '.join(missing(t))}")

def checks():
    bad = []
    for s in summaries():
        t = load(s); slug = s.name[:-11]; f = front(t); n = sumwords(t)
        if with_now(s, t) != t: bad.append(f"{slug}: Now is behind the task files. Fix: hq.py dashboard")
        if n > LIM["summary"]: bad.append(f"{slug}: summary {n} words, limit {LIM['summary']}")
        if f.get("project") != slug: bad.append(f"{slug}: summary's project property is '{f.get('project')}'")
        lg = s.parent/f"{slug}.log.md"; log = load(lg) if lg.exists() else ""
        for x in tasks(s.parent):
            tt = load(x); name = x.name[:-8]
            if words(tt) > TASK_MAX: bad.append(f"{name}: {words(tt)} words, limit {TASK_MAX}")
            have, gone = accepted(tt), cuts(tt)
            for k, v in re.findall(rf"(?m) · {re.escape(name)}: accepted (A\d+): (.+)$", log):
                if k not in gone and have.get(k) != v: bad.append(f"{name}: accepted {k} is missing or reworded. It was: {v}")
    for k, p, f in records(every=True):
        for n in changed(p, load(p)): bad.append(f"{n}: an auditor's file has changed since it was first read")
    for p, f in inbox_items():
        if f is None: bad.append(f"inbox item can't be read: {p.name}")
    seen = {}
    for p in ROOT.rglob("*.md"):
        if any(x.startswith(".") for x in p.relative_to(ROOT).parts) or p.relative_to(ROOT).parts[0] in ("practice", "90-archive"): continue
        if p.name in seen: bad.append(f"two notes share a name: {rel(p)} and {rel(seen[p.name])}")
        seen[p.name] = p
    return bad
def c_check(a):
    bad = checks(); print("\n".join(bad) if bad else "all fine"); sys.exit(1 if bad else 0)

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
    FILES = [(["--file"], {"action": "append", "required": True}), (["--against"], many), (["--purpose"], {"required": True}), (["--fixed"], many), (["--check"], many)]
    add("auditors", c_auditors, P)
    add("audit-new", c_auditnew, P, (["name"], {}), (["--kind"], {"required": True, "choices": ["small", "major"]}), (["--why"], {"required": True}), (["--auditor"], {"action": "append", "required": True}), (["--task"], many), (["--accepted"], many), (["--doubts"], many), *FILES)
    add("review-new", c_reviewnew, P, (["--model"], {"default": "claude"}), (["--folder"], many), (["--chats"], {}))
    add("job-new", c_jobnew, P, (["name"], {}), (["--model"], {"required": True}), *FILES)
    add("findings", c_findings, (["name"], {})); add("close", c_close, (["name"], {}), (["--yes"], {}))
    add("answer", c_answer, (["name"], {}), (["--auditor"], {"required": True}), (["--accept"], many), (["--dismiss"], many), (["--task"], {}), (["--yes"], {"required": True}))
    add("mistake", c_mistake, P, (["what"], {}), (["--who"], {"required": True}), (["--cause"], {"required": True}), (["--cost"], {}))
    add("dashboard", c_dashboard); add("check", c_check); add("daily", c_daily); add("measure", c_measure, P)
    a = ap.parse_args(); a.fn(a)
if __name__ == "__main__": main()
