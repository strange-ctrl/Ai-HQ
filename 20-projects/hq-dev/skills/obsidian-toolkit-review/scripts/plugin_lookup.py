#!/usr/bin/env python3
"""Look up Obsidian community plugins in Obsidian's own published lists. Sends nothing about the vault.

Usage: python3 plugin_lookup.py --ids dataview obsidian-git
       python3 plugin_lookup.py --search "kanban board" [--limit 15]
"""
import argparse, datetime, json, sys, urllib.request

BASE = "https://raw.githubusercontent.com/obsidianmd/obsidian-releases/master/"


def get(name):
    try:
        with urllib.request.urlopen(BASE + name, timeout=60) as r:
            return json.load(r)
    except Exception as e:
        sys.exit(f"Could not fetch {name}: {e}\nPlugin facts are unchecked. Say so, or look on community.obsidian.md.")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ids", nargs="+")
    g.add_argument("--search")
    ap.add_argument("--limit", type=int, default=15)
    a = ap.parse_args()
    plugins = {p["id"]: p for p in get("community-plugins.json")}
    stats = get("community-plugin-stats.json")
    removed = {p["id"]: p.get("reason", "no reason given") for p in get("community-plugins-removed.json")}

    def show(pid):
        if pid in removed:
            print(f"- {pid}: REMOVED from the directory. Reason: {removed[pid]}")
        if pid not in plugins:
            if pid not in removed:
                print(f"- {pid}: not in the directory (private, renamed or a wrong id)")
            return
        p, s = plugins[pid], stats.get(pid, {})
        when = "unknown"
        if s.get("updated"):
            d = datetime.datetime.fromtimestamp(s["updated"] / 1000, datetime.timezone.utc)
            months = (datetime.datetime.now(datetime.timezone.utc) - d).days // 30
            when = f"{d:%Y-%m-%d}" + (f" (about {months} months ago)" if months else " (this month)")
        print(f"- {p['name']} [{pid}] by {p['author']}: {p['description']}\n"
              f"  Updated {when}; {s.get('downloads', 0):,} downloads\n"
              f"  https://community.obsidian.md/plugins/{pid} · https://github.com/{p['repo']}")

    if a.ids:
        for pid in a.ids:
            show(pid)
        return
    words = a.search.lower().split()
    hits = [i for i, p in plugins.items()
            if all(w in f"{i} {p['name']} {p['description']}".lower() for w in words)]
    hits.sort(key=lambda i: -stats.get(i, {}).get("downloads", 0))
    print(f"{len(hits)} match, most downloaded first (popular isn't the same as suitable):")
    for pid in hits[:a.limit]:
        show(pid)
    if not hits:
        print("Try fewer or different words.")


if __name__ == "__main__":
    main()
