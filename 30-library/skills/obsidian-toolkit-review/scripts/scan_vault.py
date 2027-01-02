#!/usr/bin/env python3
"""Describe an Obsidian vault. Reads only; prints counts, names and status-type labels, never note text or plugin settings.

Usage: python3 scan_vault.py VAULT [--config .obsidian] [--days 30] [--skip 90-archive ...]
"""
import argparse, collections, json, os, re, sys, time

SKIP = {".git", ".trash", "node_modules", "__pycache__"}


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except (ValueError, OSError) as e:
        print(f"! could not read {os.path.basename(path)}: {e}")
        return default


def top(counter, n=15):
    shown = ", ".join(f"{k} ({v})" for k, v in counter.most_common(n))
    extra = len(counter) - n
    return (shown or "none") + (f", and {extra} more" if extra > 0 else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vault")
    ap.add_argument("--config", default=".obsidian")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--skip", nargs="*", default=[], help="folders to leave out, as paths from the vault's top")
    a = ap.parse_args()
    skip = {os.path.normpath(s) for s in a.skip}
    vault = os.path.abspath(os.path.expanduser(a.vault))
    cfg = os.path.join(vault, a.config)
    if not os.path.isdir(cfg):
        sys.exit(f"No {a.config} folder in {vault}. Point at the vault's top folder.")

    print(f"# Vault: {os.path.basename(vault)}\n\n## Settings")
    look = load(os.path.join(cfg, "appearance.json"), {})
    print("Theme:", look.get("cssTheme") or "default")
    app = load(os.path.join(cfg, "app.json"), {})
    print("Changed app settings:", ", ".join(sorted(app)) or "none")
    keys = load(os.path.join(cfg, "hotkeys.json"), {})
    print("Custom hotkeys:", ", ".join(sorted(keys)) or "none")
    core = load(os.path.join(cfg, "core-plugins.json"), {})
    if isinstance(core, list):
        print("Built-in plugins on:", ", ".join(core))
    else:
        print("Built-in plugins on:", ", ".join(k for k, v in core.items() if v) or "unknown")
        print("Built-in plugins off:", ", ".join(k for k, v in core.items() if not v) or "none")

    print("\n## Community plugins")
    enabled = load(os.path.join(cfg, "community-plugins.json"), [])
    pdir, seen = os.path.join(cfg, "plugins"), set()
    for d in sorted(os.listdir(pdir)) if os.path.isdir(pdir) else []:
        if not os.path.isdir(os.path.join(pdir, d)):
            continue
        m = load(os.path.join(pdir, d, "manifest.json"), {})
        pid = m.get("id", d)
        seen.add(pid)
        print(f"- {m.get('name', d)} [{pid}] {m.get('version', '?')}, {'on' if pid in enabled else 'OFF'}"
              + (", desktop only" if m.get("isDesktopOnly") else ""))
    for pid in enabled:
        if pid not in seen:
            print(f"- {pid}: switched on but NOT INSTALLED here")
    if not seen and not enabled:
        print("none")

    print("\n## CSS snippets")
    sdir, on = os.path.join(cfg, "snippets"), set(look.get("enabledCssSnippets", []))
    files = {f[:-4] for f in os.listdir(sdir) if f.endswith(".css")} if os.path.isdir(sdir) else set()
    for s in sorted(files | on):
        print(f"- {s}: {'on' if s in on else 'OFF'}{'' if s in files else ', FILE MISSING'}")
    if not files | on:
        print("none")

    C = collections.Counter
    types, folders, recent_f, props, tags, blocks, callouts, feats = (C() for _ in range(8))
    spell, notes, unread = collections.defaultdict(set), [], 0
    sizes, big, labels = C(), [], collections.defaultdict(C)
    cutoff = time.time() - a.days * 86400
    for root, dirs, names in os.walk(vault):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")
                   and os.path.relpath(os.path.join(root, d), vault) not in skip]
        rel = os.path.relpath(root, vault)
        area = "(top level)" if rel == "." else "/".join(rel.split(os.sep)[:2])
        for n in names:
            if n.startswith("."):
                continue
            ext = os.path.splitext(n)[1].lower() or "(none)"
            types[ext] += 1
            try:
                size = os.path.getsize(os.path.join(root, n))
            except OSError:
                size = 0
            sizes[rel.split(os.sep)[0] if rel != "." else "(top level)"] += size
            if size > 20e6:
                big.append((size, os.path.relpath(os.path.join(root, n), vault)))
            if ext != ".md":
                continue
            path = os.path.join(root, n)
            try:
                mtime = os.path.getmtime(path)
                with open(path, encoding="utf-8", errors="replace") as f:
                    text = f.read()
            except OSError:
                unread += 1
                continue
            folders[area] += 1
            recent_f[area] += mtime >= cutoff
            body = text
            fm = re.match(r"\ufeff?---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
            if fm:
                body = text[fm.end():]
                feats["notes with properties"] += 1
                for k, v in re.findall(r"^(status|stage|type|priority):[ \t]*(\S.*?)[ \t]*$", fm.group(1), re.M | re.I):
                    labels[k.lower()][v.strip("\"'")[:40]] += 1
                for k in set(re.findall(r"^([^\s#:\-][^:\n]*):(?:\s|$)", fm.group(1), re.M)):
                    props[k] += 1
                    spell[re.sub(r"[\s_\-]|s$", "", k.lower())].add(k)
            for b in re.findall(r"^[ \t>]*(?:```|~~~)[ \t]*([\w\-]+)", body, re.M):
                blocks[b.lower()] += 1
            plain = re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", "", body, flags=re.S | re.M)
            plain = re.sub(r"`[^`\n]*`", "", plain)
            for c in re.findall(r"^[ \t>]*>[ \t]*\[!([\w\-]+)", plain, re.M):
                callouts[c.lower()] += 1
            tags.update(set(re.findall(r"(?:^|\s)#([^\W\d][\w/\-]*)", plain)))
            feats["open checkboxes"] += len(re.findall(r"^\s*(?:[-*+]|\d+[.)]) \[ \]", plain, re.M))
            feats["ticked checkboxes"] += len(re.findall(r"^\s*(?:[-*+]|\d+[.)]) \[[xX]\]", plain, re.M))
            feats["wikilinks"] += len(re.findall(r"(?<!!)\[\[", plain))
            feats["embeds"] += plain.count("![[")
            feats["tables"] += len(re.findall(r"^[ \t]*\|?[ \t]*:?-{2,}:?[ \t]*\|[-|: \t]*$", plain, re.M))
            feats["Templater code"] += text.count("<%")
            feats["inline Dataview fields"] += len(re.findall(r"^[^\n`|]{1,40}::\s", plain, re.M))
            feats["notes named by date"] += bool(re.match(r"\d{4}-\d\d-\d\d", n))
            notes.append((mtime, len(body.split()), os.path.relpath(path, vault)))

    print(f"\n## Contents\nNotes: {len(notes)}. File types: {top(types)}")
    if skip:
        print("Left out:", ", ".join(sorted(skip)))
    if unread:
        print(f"! {unread} notes could not be read")
    print(f"\nNotes by folder (two levels), and edited in the last {a.days} days:")
    for k, v in folders.most_common(25):
        print(f"- {k}: {v}, {recent_f[k]} recent")
    print("\n## Features used in notes")
    for k, v in feats.most_common():
        if v:
            print(f"- {k}: {v}")
    print("- code and plugin blocks:", top(blocks))
    print("- callouts:", top(callouts))
    print("- tags in text, by notes:", top(tags))
    print("- properties, by notes:", top(props, 30))
    alike = [" / ".join(sorted(v)) for v in spell.values() if len(v) > 1]
    print("- properties that may be the same:", "; ".join(alike) or "none")
    for k, v in labels.items():
        print(f"- values of {k}: {top(v)}")
    print("\n## Size")
    print("By top folder:", ", ".join(f"{k} {v / 1e6:,.0f} MB" for k, v in sizes.most_common(8)) or "none")
    print("Files over 20 MB:", "; ".join(f"{p} ({s / 1e6:,.0f} MB)" for s, p in sorted(big, reverse=True)[:8]) or "none")
    print("\n## Notes worth opening")
    print("Newest:", "; ".join(p for _, _, p in sorted(notes, reverse=True)[:8]) or "none")
    print("Longest:", "; ".join(f"{p} ({w} words)" for _, w, p in sorted(notes, key=lambda x: -x[1])[:5]) or "none")
    print("\nEdit dates can be reset by sync, Git or copying, so treat 'recent' as a hint.")


if __name__ == "__main__":
    main()
