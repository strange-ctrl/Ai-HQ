#!/usr/bin/env python3
"""Claude-HQ Warden hard blocks (PreToolUse hook). Exit 2 = refuse the tool call; stderr is the reason.
(a) rm/rmdir/unlink/find -delete outside .claude/scratch/   (b) git push --force/-f anywhere
(c) Edit/Write to 40-order/LAWS.md                          (d) any git write inside Claude-HQ (Law 10)
"""
import json, os, re, shlex, sys

GIT_WRITES = {"add", "am", "apply", "branch", "checkout", "cherry-pick", "clean", "clone", "commit", "config",
              "fetch", "gc", "init", "merge", "mv", "pull", "push", "rebase", "reset", "restore", "revert", "rm",
              "stash", "switch", "tag", "update-ref", "worktree", "filter-branch", "prune", "notes", "submodule"}
PREFIXES = {"sudo", "command", "builtin", "exec", "nohup", "time", "nice", "env", "xargs"}

def block(msg):
    print("BLOCKED by Claude-HQ Warden: " + msg, file=sys.stderr)
    sys.exit(2)

data = json.load(sys.stdin)
vault = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.path.join(os.path.dirname(__file__), "..", ".."))
scratch = os.path.join(vault, ".claude", "scratch")
laws = os.path.join(vault, "40-order", "LAWS.md")
cwd = data.get("cwd") or vault
tool = data.get("tool_name", "")
inp = data.get("tool_input") or {}

def resolve(p, base):
    return os.path.realpath(os.path.join(base, os.path.expanduser(p)))

def inside(p, root):
    return p == root or p.startswith(root + os.sep)

if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
    p = inp.get("file_path") or inp.get("notebook_path") or ""
    if p and resolve(p, cwd) == laws:
        block("40-order/LAWS.md can only be changed by Rick (Law 8). Raise an approval inbox item instead.")
    sys.exit(0)

if tool != "Bash":
    sys.exit(0)

cmd = inp.get("command", "")

def check(cmd, base):
    if re.search(r">>?\s*['\"]?[^\s;|&]*LAWS\.md\b", cmd) and not re.search(r">>?\s*['\"]?[^\s;|&]*LAWS\.rationale", cmd):
        block("writing to LAWS.md is refused (Law 8).")
    for seg in re.split(r"&&|\|\||[;|&\n()`]|\$\(", cmd):
        try:
            t = shlex.split(seg, comments=True)
        except ValueError:
            t = seg.split()
        while t and (re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", t[0]) or t[0] in PREFIXES or (t[0].startswith("-") and len(t) > 1)):
            t = t[1:]
        if not t:
            continue
        prog, args = os.path.basename(t[0]), t[1:]
        if prog == "cd" and args:
            base = resolve(args[0], base)
            continue
        if prog in ("bash", "sh", "zsh") and "-c" in args:
            i = args.index("-c")
            if i + 1 < len(args):
                check(args[i + 1], base)
            continue
        if prog in ("rm", "rmdir", "unlink"):
            targets, opts_done = [], prog == "unlink"
            for a in args:
                if a == "--" and not opts_done:
                    opts_done = True
                elif a.startswith("-") and not opts_done:
                    continue
                else:
                    targets.append(a)
            for a in targets:
                p = resolve(a, base)
                if "$" in a or not inside(p, scratch) or p == scratch:
                    block(f"{prog} {a}: deletion is only allowed inside .claude/scratch/ (Law 1). Raise an approval inbox item.")
        if prog == "find" and ("-delete" in args or any(x in args for x in ("rm", "rmdir", "unlink"))):
            starts = [a for a in args if not a.startswith(("-", "(", "!"))][:1] or ["."]
            for a in starts:
                if not inside(resolve(a, base), scratch):
                    block("find -delete / -exec rm outside .claude/scratch/ (Law 1).")
        if prog in ("tee", "mv", "cp", "truncate", "ln", "install") and any(os.path.basename(a) == "LAWS.md" for a in args):
            block(f"{prog} on LAWS.md is refused (Law 8).")
        if prog in ("sed", "perl") and any(a.startswith("-i") or a == "-pi" for a in args) and any(os.path.basename(a) == "LAWS.md" for a in args):
            block("in-place edit of LAWS.md is refused (Law 8).")
        if prog == "git":
            target, i = base, 0
            while i < len(args) and args[i].startswith("-"):
                if args[i] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") and i + 1 < len(args):
                    if args[i] == "-C":
                        target = resolve(args[i + 1], target)
                    i += 2
                else:
                    i += 1
            sub = args[i] if i < len(args) else ""
            rest = args[i + 1:]
            if sub == "push" and any(a in ("-f", "--force", "--force-with-lease") or a.startswith("--force") or (re.match(r"^-[a-zA-Z]*f", a)) or a.startswith("+") for a in rest):
                block("git push --force is refused everywhere (Law 3).")
            if sub in GIT_WRITES and inside(target, vault):
                if sub in ("branch", "tag", "config", "stash", "worktree", "notes") and (not rest or rest[0] in ("list", "--list", "-l", "-a", "-v", "--get", "--show-current")):
                    continue
                block(f"git {sub} in Claude-HQ is refused: the Obsidian Git plugin is the only writer (Law 10). Read-only git status/log is fine.")

check(cmd, cwd)
sys.exit(0)
