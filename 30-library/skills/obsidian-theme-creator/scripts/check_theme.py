#!/usr/bin/env python3
"""Check an Obsidian theme folder. Needs only Python 3.

    python3 check_theme.py path/to/ThemeFolder [--all] [--draft]

--all    also list the colour pairs that pass
--draft  for mockups: skip the manifest and folder-name checks

Exit code 0: nothing failed. 1: something failed. 2: couldn't run.
It reads colours from variables. Colours set by other rules are checked
in the rendered preview (see references/checks.md).
"""
import json, re, sys
from pathlib import Path

NAMED = {"white": (255, 255, 255, 1), "black": (0, 0, 0, 1), "transparent": (0, 0, 0, 0)}
HUES = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink"]
# What Obsidian falls back to when a theme leaves these out (from experience, not the docs)
DEFAULTS = {
    "--nav-item-color": "var(--text-muted)", "--nav-item-color-active": "var(--text-normal)",
    "--nav-item-background-active": "var(--background-modifier-hover)",
    "--link-color": "var(--text-accent)", "--link-external-color": "var(--text-accent)",
    "--link-unresolved-color": "var(--text-accent)", "--tag-color": "var(--text-accent)",
    "--tag-background": "transparent", "--bold-color": "var(--text-normal)",
    "--italic-color": "var(--text-normal)", "--code-background": "var(--background-primary-alt)",
    "--code-normal": "var(--text-muted)", "--checkbox-color": "var(--interactive-accent)",
    "--checkbox-marker-color": "var(--background-primary)", "--checkbox-border-color": "var(--text-faint)",
    "--checklist-done-color": "var(--text-muted)", "--blockquote-color": "var(--text-normal)",
    "--blockquote-background-color": "transparent", "--table-header-color": "var(--text-normal)",
    "--table-header-background": "transparent", "--table-row-alt-background": "transparent",
    "--metadata-label-text-color": "var(--text-muted)", "--tab-container-background": "var(--background-secondary)",
    "--tab-background-active": "var(--background-primary)", "--tab-text-color": "var(--text-faint)",
    "--tab-text-color-focused-active": "var(--text-normal)", "--status-bar-background": "var(--background-secondary)",
    "--background-modifier-border-focus": "var(--background-modifier-border)",
    **{f"--h{n}-color": "var(--text-normal)" for n in range(1, 7)},
}
P, S = "--background-primary", "--background-secondary"
# (what it is, text, [layers from bottom to top], needed ratio)
PAIRS = [(f"{n} text on {w}", f"--text-{n}", [b], 4.5)
         for n in ("normal", "muted", "faint") for w, b in (("notes", P), ("raised areas", P + "-alt"), ("sidebars", S))]
PAIRS += [(f"{n} text on notes", f"--text-{n}", [P], 4.5) for n in ("accent", "accent-hover", "error", "warning", "success")]
PAIRS += [
    ("text on accent buttons", "--text-on-accent", ["--interactive-accent"], 4.5),
    ("text on accent buttons, hover", "--text-on-accent", ["--interactive-accent-hover"], 4.5),
    ("text on plain buttons", "--text-normal", ["--interactive-normal"], 4.5),
    ("text on plain buttons, hover", "--text-normal", ["--interactive-hover"], 4.5),
    ("highlighted text", "--text-normal", [P, "--text-highlight-bg"], 4.5),
    ("selected text", "--text-normal", [P, "--text-selection"], 4.5),
    ("link", "--link-color", [P], 4.5), ("outside link", "--link-external-color", [P], 4.5),
    ("link to a missing note", "--link-unresolved-color", [P], 4.5),
    ("tag", "--tag-color", [P, "--tag-background"], 4.5),
    ("bold", "--bold-color", [P], 4.5), ("italic", "--italic-color", [P], 4.5),
    ("finished task", "--checklist-done-color", [P], 4.5),
    ("quote", "--blockquote-color", [P, "--blockquote-background-color"], 4.5),
    ("table header", "--table-header-color", [P, "--table-header-background"], 4.5),
    ("table alternate row", "--text-normal", [P, "--table-row-alt-background"], 4.5),
    ("property name", "--metadata-label-text-color", [P], 4.5),
    ("file name", "--nav-item-color", [S], 4.5),
    ("open file name", "--nav-item-color-active", [S, "--nav-item-background-active"], 4.5),
    ("tab name", "--tab-text-color", ["--tab-container-background"], 4.5),
    ("current tab name", "--tab-text-color-focused-active", ["--tab-background-active"], 4.5),
    ("status bar", "--text-muted", ["--status-bar-background"], 4.5),
    ("checkbox edge", "--checkbox-border-color", [P], 3), ("ticked checkbox", "--checkbox-color", [P], 3),
    ("tick mark", "--checkbox-marker-color", ["--checkbox-color"], 3),
    ("focused field edge", "--background-modifier-border-focus", [P], 3),
    ("accent shape on notes", "--interactive-accent", [P], 3), ("accent shape on sidebars", "--interactive-accent", [S], 3),
]
PAIRS += [(f"heading {n}", f"--h{n}-color", [P], 4.5) for n in range(1, 7)]
PAIRS += [(f"code {k}", f"--code-{k}", ["--code-background"], 4.5) for k in
          ("normal", "comment", "function", "important", "keyword", "operator", "property", "punctuation", "string", "tag", "value")]
REQUIRED = [P, P + "-alt", S, "--text-normal", "--text-muted", "--text-faint", "--text-accent", "--text-on-accent",
            "--interactive-accent", "--text-highlight-bg", "--text-selection"] + [f"--color-{h}" for h in HUES]


class Unreadable(Exception): pass


def split_top(s, sep=","):
    out, depth, cur = [], 0, ""
    for c in s:
        depth += (c == "(") - (c == ")")
        if c == sep and depth == 0: out.append(cur.strip()); cur = ""
        else: cur += c
    return out + [cur.strip()]


def rules(css):
    """Top-level (selector, body) pairs. Blocks inside @media and similar are skipped."""
    out, depth, start, sel = [], 0, 0, ""
    for i, c in enumerate(css):
        if c == "{":
            if depth == 0: sel, start = css[start:i].split(";")[-1].strip(), i + 1
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0: raise Unreadable("there is a closing } with no opening {")
            if depth == 0:
                if not sel.startswith("@"): out.append((sel, css[start:i]))
                start = i + 1
    if depth: raise Unreadable("a { is never closed")
    return out


def decls(body):
    for d in split_top(body, ";"):
        k, sep, v = d.partition(":")
        if sep: yield k.strip(), re.sub(r"\s*!important\s*$", "", v.strip())


def variables(rs, mode):
    """Variables in force for one mode: later and more specific rules win."""
    rank, out = {}, {}
    weight = {":root": 1, "html": 0, "body": 0, f".theme-{mode}": 1, f"body.theme-{mode}": 2}
    for n, (sel, body) in enumerate(rs):
        hits = [weight[s] for s in split_top(sel) if s in weight]
        if not hits: continue
        for k, v in decls(body):
            if k.startswith("--") and (max(hits), n) >= rank.get(k, (-1, -1)): rank[k], out[k] = (max(hits), n), v
    return out


def expand(v, env, used, seen=()):
    """Replace every var() by its value."""
    while (i := v.find("var(")) >= 0:
        depth, j = 0, i + 3
        while True:
            depth += (v[j] == "(") - (v[j] == ")")
            if depth == 0: break
            j += 1
            if j >= len(v): raise Unreadable(f"unfinished var() in {v}")
        name, *fb = split_top(v[i + 4:j])
        if name in seen: raise Unreadable(f"{name} refers back to itself")
        if name in env: val = expand(env[name], env, used, seen + (name,))
        elif name in DEFAULTS: used.add(name); val = expand(DEFAULTS[name], env, used, seen + (name,))
        elif fb: val = expand(",".join(fb), env, used, seen)
        else: raise Unreadable(f"{name} isn't set by the theme")
        v = v[:i] + val + v[j + 1:]
    return v


def number(x, whole=1.0):
    x = x.strip()
    return float(x[:-1]) / 100 * whole if x.endswith("%") else float(x)


def colour(v):
    v = v.strip().lower()
    if v in NAMED: return NAMED[v]
    if re.fullmatch(r"#([0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})", v):
        h = v[1:]
        if len(h) < 5: h = "".join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return r, g, b, int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    m = re.fullmatch(r"(rgba?|hsla?|color-mix)\((.*)\)", v, re.S)
    if not m: raise Unreadable(f"can't read the colour '{v}'")
    fn, arg = m.groups()
    try:
        if fn == "color-mix":
            space, a, b = split_top(arg)
            if space != "in srgb": raise Unreadable(f"can only read color-mix in srgb, not '{space}'")
            def part(x):
                w = re.search(r"\s([\d.]+)%$", x)
                return (colour(x[:w.start()]), float(w[1]) / 100) if w else (colour(x), None)
            (ca, wa), (cb, wb) = part(a), part(b)
            if wa is None: wa = 1 - wb if wb is not None else .5
            if wb is None: wb = 1 - wa
            t = wa + wb; fade = min(t, 1); wa, wb = wa / t, wb / t
            al = ca[3] * wa + cb[3] * wb
            if al == 0: return 0, 0, 0, 0
            return (*[(ca[i] * ca[3] * wa + cb[i] * cb[3] * wb) / al for i in range(3)], al * fade)
        bits = [x for x in re.split(r"[\s,/]+", arg.strip()) if x]
        alpha = number(bits[3]) if len(bits) > 3 else 1.0
        if fn.startswith("rgb"): return (*[number(x, 255) for x in bits[:3]], alpha)
        h, s, l = float(bits[0].replace("deg", "")) % 360, number(bits[1]), number(bits[2])
        f = lambda n: l - s * min(l, 1 - l) * max(-1, min((k := (n + h / 30) % 12) - 3, 9 - k, 1))
        return f(0) * 255, f(8) * 255, f(4) * 255, alpha
    except (ValueError, IndexError): raise Unreadable(f"can't read the colour '{v}'")


def over(top, under): return tuple(top[i] * top[3] + under[i] * (1 - top[3]) for i in range(3)) + (1.0,)
def light(c):
    r, g, b = ((x / 255 / 12.92 if x / 255 <= .04045 else ((x / 255 + .055) / 1.055) ** 2.4) for x in c[:3])
    return .2126 * r + .7152 * g + .0722 * b
def ratio(a, b):
    x, y = sorted((light(a), light(b)), reverse=True)
    return (x + .05) / (y + .05)
def hexed(c): return "#" + "".join(f"{round(max(0, min(255, x))):02X}" for x in c[:3])


def nearest(fg, bg, need):
    """Closest shade of fg, towards black or white, that passes."""
    best = None
    for end in ((0, 0, 0), (255, 255, 255)):
        for i in range(1, 101):
            c = tuple(round(fg[k] + (end[k] - fg[k]) * i / 100) for k in range(3)) + (1.0,)
            if ratio(c, bg) >= need:
                if best is None or i < best[0]: best = (i, hexed(c))
                break
    return best[1] if best else None


def check(folder, draft=False):
    """Returns (fails, warnings, passes)."""
    bad, warn, ok = [], [], []
    css_path, man = folder / "theme.css", folder / "manifest.json"
    if not css_path.is_file(): return [f"theme.css is missing from {folder}"], [], []
    css = re.sub(r"/\*.*?\*/", "", css_path.read_text(encoding="utf-8"), flags=re.S)

    if not draft:
        try:
            m = json.loads(man.read_text(encoding="utf-8"))
            for k in ("name", "version", "minAppVersion", "author"):
                if not m.get(k): bad.append(f"manifest.json has no {k}")
            for k in ("version", "minAppVersion"):
                if m.get(k) and not re.fullmatch(r"\d+\.\d+\.\d+", str(m[k])): bad.append(f"manifest.json {k} must look like 1.0.0, not {m[k]}")
            if m.get("name") and m["name"] != folder.resolve().name: bad.append(f"folder is '{folder.resolve().name}' but manifest.json says '{m['name']}'; they must match")
        except FileNotFoundError: bad.append("manifest.json is missing")
        except (json.JSONDecodeError, AttributeError) as e: bad.append(f"manifest.json can't be read: {e}")
        extra = sorted(p.name for p in folder.iterdir() if p.name not in ("theme.css", "manifest.json", ".DS_Store"))
        if extra: warn.append("extra files in the theme folder: " + ", ".join(extra))

    if re.search(r"@import\b", css): bad.append("uses @import, which loads another file")
    for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", css):
        if not u.startswith(("data:", "#")): bad.append(f"loads something from outside the theme: {u[:80]}")
    motion = re.sub(r"@media[^{]*prefers-reduced-motion[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", css)
    if n := len(re.findall(r"!important", motion)): warn.append(f"!important used {n} times outside the Reduce motion rule; snippets can't override those")
    if n := len(re.findall(r":has\(", css)): warn.append(f":has() used {n} times; it can slow Obsidian, mostly in Canvas")
    if "is-translucent" in css: warn.append("has translucent-window rules; contrast there depends on the desktop behind and can't be checked")
    if re.search(r"(transition|animation)\s*:", css) and "prefers-reduced-motion" not in css: bad.append("has transitions or animation but no Reduce motion rule")
    for s, b in re.findall(r"([^{}]*\.(?:cm-line|HyperMD-)[^{}]*)\{([^{}]*)\}", css):
        if re.search(r"margin(-top|-bottom|-block[\w-]*)?\s*:", b): warn.append(f"margin on an editor line can misplace the cursor: {' '.join(s.split())[:70]}")

    try: rs = rules(css)
    except Unreadable as e: return bad + [f"theme.css is broken: {e}"], warn, ok
    ring = [1 for sel, body in rs if ":focus-visible" in sel for k, v in decls(body)
            if k in ("outline", "outline-style", "box-shadow") and not re.match(r"(none|0)\b", v)]
    if not ring: bad.append("no visible keyboard-focus ring (:focus-visible)")

    known = set(re.findall(r"(--[\w-]+)\s*:", css))
    for name in sorted(set(re.findall(r"var\(\s*(--(?:t|hq)-[\w-]+)\s*\)", css)) - known): bad.append(f"{name} is used but never set")

    used = set()
    for mode in ("dark", "light"):
        env = variables(rs, mode)
        gone = [v for v in REQUIRED if v not in env]
        if gone: bad.append(f"{mode}: not set, so can't be checked: {', '.join(gone)}"); continue
        if "underline" not in expand(env.get("--link-decoration", "none"), env, used): bad.append(f"{mode}: links aren't underlined, so they rely on colour alone")
        try:
            if number(expand(env.get("--link-unresolved-opacity", "0.7"), env, used)) < 1: bad.append(f"{mode}: --link-unresolved-opacity is below 1 or unset, which fades links to missing notes; set it to 1")
        except (ValueError, Unreadable): warn.append(f"{mode}: couldn't read --link-unresolved-opacity")
        tests = [(w, f, b, n) for w, f, b, n in PAIRS if not (f.startswith("--code-") and f not in env and f not in DEFAULTS)]
        for what, fg, layers, need in tests:
            try:
                bgs = [colour(expand(f"var({l})", env, used)) for l in layers]
                f = colour(expand(f"var({fg})", env, used))
                # a see-through bottom layer is tested over both black and white
                grounds = [(0, 0, 0, 1), (255, 255, 255, 1)] if bgs[0][3] < 1 else [(0, 0, 0, 1)]
                worst = None
                for g in grounds:
                    for l in bgs: g = over(l, g)
                    r = ratio(over(f, g), g)
                    if worst is None or r < worst[0]: worst = (r, g, over(f, g))
                judge(mode, what, fg, worst, need, bad, ok)
            except Unreadable as e: bad.append(f"{mode}: {what}: can't check, {e}")
        for h in HUES:
            try:
                c = colour(expand(f"var(--color-{h})", env, used)); base = colour(expand(f"var({P})", env, used))
                g = over((*c[:3], .1), base)   # callouts print the colour on a 10% tint of itself
                judge(mode, f"{h} callout title", f"--color-{h}", (ratio(c, g), g, c), 4.5, bad, ok)
                trip = env.get(f"--color-{h}-rgb")
                if not trip: warn.append(f"{mode}: --color-{h}-rgb isn't set; older plugins will show Obsidian's own {h}")
                elif hexed(colour(f"rgb({expand(trip, env, used)})")) != hexed(c): bad.append(f"{mode}: --color-{h} and --color-{h}-rgb are different colours")
            except Unreadable as e: bad.append(f"{mode}: {h}: can't check, {e}")
    if used: warn.append("left to Obsidian's defaults, and checked against what those normally are: " + ", ".join(sorted(used)))
    return bad, list(dict.fromkeys(warn)), ok


def judge(mode, what, var, worst, need, bad, ok):
    r, bg, fg = worst
    line = f"{mode}: {what}: {r:.2f} to 1, needs {need} ({var} {hexed(fg)} on {hexed(bg)})"
    if r >= need: ok.append(line)
    else:
        n = nearest(fg, bg, need)
        bad.append(line + (f"; nearest that passes: {n}" if n else "; the background must change"))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or not Path(args[0]).is_dir():
        print(__doc__); return 2
    bad, warn, ok = check(Path(args[0]), "--draft" in sys.argv)
    for x in bad: print("FAIL", x)
    for x in warn: print("WARN", x)
    if "--all" in sys.argv:
        for x in ok: print("pass", x)
    print(f"\n{len(bad)} failed, {len(warn)} warnings, {len(ok)} colour pairs passed.")
    if not ok: print("No colour pairs were checked.")
    return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
