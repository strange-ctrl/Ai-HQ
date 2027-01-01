#!/usr/bin/env python3
"""Sort a Claude data export into readable transcripts, an index, Rick's messages and likely corrections.
Usage: python3 -I chats.py <raw/world-geology-conversations.json> <output folder>
Holds chat ids and rules only, no chat text. Output has private text: keep it out of synced folders."""
import json, re, csv, sys, os, collections, datetime as D
from zoneinfo import ZoneInfo
SRC, OUT = sys.argv[1], sys.argv[2]
GROUPS = {
 '1-build': """0fce8e3b e950b8e0 58338153 7addd3db 0cd36e3d 2240b4f8 2f4bfc52 b6b32beb f9e275c2 0c6fc720 aaa7a244 43bd7860
  0d23b8c3 557665b4 be43ace2 82bda9bf 9d8c5df0 a1e72f7b 55dcbab0 475b285a 18bd2aa8 2c3b16ab 6b172f49 86ec595b eb49a3fa 2871566c
  83a2679c ddabbc47 2105f50c da85ab14 98bb51e6 74fbcc28 de0f08d2 780a5219 9dc06b78 44e1c76c d30e4901 784aaee2 78d16e10 acd8f5ff
  fc866179 21395845 93d31f4a cab4bff9 c6fb8f8a 0de087a5 3b53585e 75007eec 036c5a81 f0075995 c8f36df2 e48a52e3 06791877 7a711b15
  621b65b0 4d6339cf""",
 '2-background': """cea64475 b82a925b 27f91ca5 117da6f6 118b1540 2c31cafd 3edabfb9 9d553390 ff6e2c5a d92aaf08 403dce6c 8421e22b
  e9aa1f67 1400dd4f be49491c 00d927a2 45545fcc 96bd8dbb ae7b1109 3b6a9160 856efa63 e2f3266e""",
 '3-later': """7f33fd1d 75db0b6c 87d5b257 d7e5be45 1491690b 0648870e d4b1dc55 8563685e 8630d675""",
}
MEL = ZoneInfo('Australia/Melbourne')
dt = lambda s: D.datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(MEL)
FLAG = re.compile(r"(^\s*no\b|\bwrong\b|\bnot what\b|\bnot right\b|\bincorrect\b|\byou (missed|forgot|didn'?t|haven'?t|were supposed)\b|\bagain\b|\bstill\b|"
                  r"\bi (already )?(said|told|asked)\b|\bwhy (did|didn'?t|have|are|is)\b|\binstead\b|\bundo\b|\brevert\b|\bmistake|\bmissing\b|\bconfus)", re.I)
ADMIT = re.compile(r"(\bsorry\b|\bmy mistake\b|\bmy error\b|\bi should have\b|\bi was wrong\b|\bi missed\b|\byou'?re right\b|\bi got (that|this|it) wrong\b)", re.I)
strip = lambda t: re.sub(r'<(system-reminder|system_reminder)>.*?</\1>', '', t, flags=re.S).strip()
short = lambda t, n: (t := ' '.join(t.split())) if len(' '.join(t.split())) <= n else ' '.join(t.split())[:n] + ' …'
def body(m): return strip('\n\n'.join(b.get('text', '') for b in m['content'] if b['type'] == 'text') or m['text'])
def desc(b):
    i = b.get('input') or {}
    for k in ('description', 'file_path', 'path', 'query', 'subject', 'url', 'command'):
        if isinstance(i, dict) and i.get(k): return short(str(i[k]), 140)
    return ''
def stem(c): return f"{dt(c['created_at']):%Y-%m-%d-%H%M}-{re.sub(r'[^a-z0-9]+','-',(c['name'] or 'untitled').lower()).strip('-')[:50]}"
data = {c['uuid'][:8]: c for c in json.load(open(SRC))}
rows, rick, flags, seen = [], collections.defaultdict(list), [], set()
for g, ids in GROUPS.items():
    os.makedirs(f'{OUT}/chats/{g}', exist_ok=True)
    for c in sorted((data[i] for i in ids.split()), key=lambda c: c['created_at']):
        ms = sorted(c['chat_messages'], key=lambda m: m['created_at']); cid = c['uuid'][:8]
        t = [f"# {c['name']}", f"id {cid} · {g} · {dt(c['created_at']):%Y-%m-%d %H:%M} to {dt(c['updated_at']):%Y-%m-%d %H:%M} Melbourne", '']
        tools = collections.Counter(); fails = 0; reads = collections.Counter(); res = out = rw = work = 0; nr = 0; last = ''; pend = None; longest = 0; nf = 0; compact = 0
        for n, m in enumerate(ms, 1):
            txt = body(m); when = dt(m['created_at']); ref = f'{cid}#{n}'
            if m['sender'] == 'human':
                files = [f.get('file_name') or 'file' for f in (m['attachments'] or []) + (m['files'] or [])]
                t += [f'## {n}. RICK {when:%d %b %H:%M}' , txt or '(no text)'] + ([f'Files: {", ".join(files)}'] if files else []) + ['']
                if re.match(r'This session is being continued', txt): compact += 1; continue
                if m['uuid'] in seen: continue
                seen.add(m['uuid']); nr += 1; rw += len(txt.split())
                rick[g].append((when, ref, c['name'], txt, files))
                if FLAG.search(txt): nf += 1; flags.append([when, ref, c['name'], g, 'Rick', last[-400:], txt, '']); pend = flags[-1]
                continue
            t.append(f'## {n}. CLAUDE {when:%d %b %H:%M}')
            st = [b[k] for b in m['content'] for k in ('start_timestamp', 'stop_timestamp') if b.get(k)]
            if st: work += (dt(max(st)) - dt(min(st))).total_seconds() / 60
            for b in m['content']:
                if b['type'] == 'text': t.append(strip(b['text'])); 
                elif b['type'] == 'tool_use':
                    tools[b['name']] += 1; t.append(f"- [tool] {b['name'].split('__')[-1]}: {desc(b)}")
                    if b['name'] == 'Read': reads[(b.get('input') or {}).get('file_path')] += 1
                elif b['type'] == 'tool_result':
                    r = json.dumps(b.get('content')); res += len(r)
                    if b.get('is_error'): fails += 1; t.append(f'  - FAILED: {short(r, 250)}')
            t.append(''); out += len(txt.split()); longest = max(longest, len(txt.split())); last = txt
            if pend: pend[7] = txt[:400]; pend = None
            a = ADMIT.search(txt)
            if a: flags.append([when, ref, c['name'], g, 'Claude admits', '', txt[max(0, a.start() - 200):a.end() + 300], ''])
        open(f'{OUT}/chats/{g}/{stem(c)}.md', 'w').write('\n'.join(t))
        rows.append([g, cid, f"{dt(c['created_at']):%Y-%m-%d %H:%M}", f"{dt(c['updated_at']):%Y-%m-%d %H:%M}", c['name'], nr, rw, out, longest, sum(tools.values()), fails,
                     sum(v - 1 for v in reads.values() if v > 1), res // 1000, round(work), nf, compact, f'chats/{g}/{stem(c)}.md'])
with open(f'{OUT}/chats.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('group id start_melb end_melb title rick_msgs rick_words claude_words longest_reply_words tool_calls failed_calls repeat_reads tool_output_kchars claude_work_min flagged compactions file'.split()); w.writerows(rows)
for g in rick:
    with open(f'{OUT}/rick-{g}.md', 'w') as f:
        prev = None
        for when, ref, name, txt, files in sorted(rick[g]):
            if name != prev: f.write(f'\n# {name}\n'); prev = name
            f.write(f"**{when:%d %b %H:%M} · {ref}** {txt}{' [files: '+', '.join(files)+']' if files else ''}\n\n")
with open(f'{OUT}/flags.md', 'w') as f:
    f.write('Leads only, found by keyword. Read each before counting it as a mistake.\n')
    for when, ref, name, g, who, b, x, a in sorted(flags, key=lambda r: r[0]):
        f.write(f"\n## {when:%d %b %H:%M} · {ref} · {name} · {g} · {who}\n" + (f'Before: …{short(b, 400)}\n' if b else '') + f'> {short(x, 1200)}\n' + (f'After: {short(a, 400)}\n' if a else ''))
for g in GROUPS:
    r = [x for x in rows if x[0] == g]; print(g, 'chats', len(r), 'rick msgs', sum(x[5] for x in r), 'rick words', sum(x[6] for x in r), 'claude words', sum(x[7] for x in r), 'tools', sum(x[9] for x in r), 'failed', sum(x[10] for x in r), 'claude min', sum(x[13] for x in r), 'compactions', sum(x[15] for x in r))
print('flags', collections.Counter((x[3], x[4]) for x in flags))
