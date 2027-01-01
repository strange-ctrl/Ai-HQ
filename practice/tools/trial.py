#!/usr/bin/env python3
"""Stage 1 practice tool. Standard library only. No deleting, no locks.

  trial.py inbox                     list items, split into waiting and cleared
  trial.py clear <item> --by <who>   clear an item (same property Obsidian shows)
  trial.py read <file>               print the file's version, then its text
  trial.py save <file> --seen <ver>  save new text from stdin if nobody changed it
Exit codes: 0 fine, 2 not found or bad input, 3 clash (nothing saved).
"""
import argparse, difflib, hashlib, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def ver(text): return hashlib.sha256(text.encode()).hexdigest()[:10]

def load(p):
    with open(p, encoding="utf-8", newline="") as f: return f.read()

def store(p, text):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(text); f.flush(); os.fsync(f.fileno())

def front(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
    if not m: return None
    out = {}
    for line in m.group(1).splitlines():
        k, s, v = line.partition(":")
        if s: out[k.strip()] = v.strip().strip("\"'")
    return out

def inside(name):
    p = (ROOT / name).resolve()
    if ROOT not in p.parents or not p.is_file():
        print(f"not found in practice folder: {name}"); sys.exit(2)
    return p

def inbox(_):
    waiting, cleared, bad = [], [], []
    for p in sorted((ROOT / "inbox").glob("*.md")):
        f = front(load(p))
        if f is None or f.get("done", "").lower() not in ("true", "false"): bad.append(p.stem); continue
        if f["done"].lower() == "true": cleared.append(f"{p.stem} (by {f.get('cleared_by') or 'Rick, in the inbox'})")
        else: waiting.append(f"{p.stem}: {f.get('ask','')}")
    for title, rows in (("WAITING", waiting), ("CLEARED", cleared), ("UNREADABLE", bad)):
        if rows or title != "UNREADABLE":
            print(f"{title} {len(rows)}"); [print("  " + r) for r in rows]

def clear(a):
    p = inside(f"inbox/{a.item}.md"); t = load(p); f = front(t)
    if f is None or "done" not in f: print("unreadable item"); sys.exit(2)
    if f["done"].lower() == "true": print(f"already cleared: {a.item}"); return
    t = re.sub(r"(?m)^done:.*$", "done: true", t, count=1)
    if "cleared_by" in f: t = re.sub(r"(?m)^cleared_by:.*$", lambda _: f"cleared_by: {a.by}", t, count=1)
    else: t = re.sub(r"(?m)^done: true$", lambda _: f"done: true\ncleared_by: {a.by}", t, count=1)
    store(p, t); print(f"cleared: {a.item}")

def read(a):
    t = load(inside(a.file)); print(f"VERSION {ver(t)}"); sys.stdout.write(t)

def save(a):
    p = inside(a.file); new = sys.stdin.read(); now = load(p)
    if not new.strip(): print("empty text, nothing saved"); sys.exit(2)
    if ver(now) != a.seen:
        print(f"CLASH: {a.file} changed since you read it. Nothing saved. Current version {ver(now)}")
        print("".join(difflib.unified_diff(now.splitlines(True), new.splitlines(True), "on disk", "yours")))
        sys.exit(3)
    store(p, new); print(f"saved, version {ver(new)}")

ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="c", required=True)
sp.add_parser("inbox").set_defaults(fn=inbox)
s = sp.add_parser("clear"); s.add_argument("item"); s.add_argument("--by", required=True); s.set_defaults(fn=clear)
s = sp.add_parser("read"); s.add_argument("file"); s.set_defaults(fn=read)
s = sp.add_parser("save"); s.add_argument("file"); s.add_argument("--seen", required=True); s.set_defaults(fn=save)
a = ap.parse_args(); a.fn(a)
