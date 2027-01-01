#!/usr/bin/env python3
"""Fact tables for the world-geology project review (S1).
Usage: python3 -I harvest.py <Claude-HQ> <The Red Maw of Doom> <World-Geology-Chats>
Writes versions, audits, findings, decisions, churn, turns (.csv) beside this file. No chat text is written.
Columns named *_read were filled in by reading the source, not parsed: check them against `source`."""
import csv, glob, json, os, re, subprocess, sys, collections, datetime as D
from zoneinfo import ZoneInfo
HQ, VAULT, CHATS = sys.argv[1:4]
OUT = os.path.dirname(os.path.abspath(__file__)); MEL = ZoneInfo('Australia/Melbourne')
P = f'{HQ}/20-projects/world-geology'; M = f'{VAULT}/Mapping'
def save(name, head, rows):
    with open(f'{OUT}/{name}', 'w', newline='') as f: w = csv.writer(f); w.writerow(head.split()); w.writerows(rows)
    print(f'{name}: {len(rows)} rows')
def fm(path):
    t = open(path, encoding='utf-8').read(); d = {}
    m = re.match(r'---\n(.*?)\n---', t, re.S)
    for l in (m.group(1) if m else '').split('\n'):
        k = re.match(r'(\w+):\s*(.*)', l)
        if k: d[k[1]] = k[2].strip('"')
    return d, t
mt = lambda p: f'{D.datetime.fromtimestamp(os.path.getmtime(p), MEL):%Y-%m-%d %H:%M}'

# versions: key, stage, file (for date and size), built (when no file is left), trigger, fate, source
V = [
('drawn v1-v7','Drawn elevation maps, 7 in 45 min','', '2026-11-08 19:04-19:43','Rick: elevation map; then gorge, floor and realism fixes','v7 = reference shape','chat aaa7a244'),
('v1','First height map, 100 m, vale only','', '2026-11-20 21:22','Rick asked for a height map','superseded in 2 h','chat be43ace2; D011'),
('v2','Range added round the vale',f'{M}/archive/v2/vale13_range_heightmap_metres.tif','2026-11-20 23:17','Rick: expand the landscape','superseded','chat be43ace2 (file date is the copy)'),
('v3','Science fixes, first build','', '2026-12-05 20:15','Science audit 85','superseded in 2 h','D006; log 5 Dec'),
('v3r2','Second build of the same fixes',f'{M}/archive/v3r2/vale13_range_heightmap_v3r2_metres.tif','','Rick asked why known faults were left','superseded','D006'),
('v3r3','Mouth rebuilt',f'{M}/archive/v3r3/dem/vale13_range_heightmap_v3_metres.tif','','Rick saw a plateau at the mouth','superseded','D007'),
('v4-draft 1-3','Wider floor, S-bend, wetland; rough','', '2026-12-08 19:30-20:50','Rick: v4 workshop','scrapped','D012; log 8 Dec'),
('v3.1','Lake, new river, wetland',f'{M}/archive/v3.1/vale13_range_heightmap_v3.1_draft_metres.tif','','Rick marked up the map','folded into v4','D013'),
('v4 S1','Floor fixes, 100 m','', '2026-12-12 17:02','Science audit 80','superseded','log 12 Dec'),
('v4 S1r2','Irregular meanders','', '2026-12-13 11:35','Rick saw the bends were all alike','superseded','log 13 Dec'),
('v4 S2','50 m build','', '2026-12-13 13:10','planned','superseded in 90 min','D018'),
('v4','East inflow cut',f'{M}/archive/v4/dem/vale13_range_heightmap_v4_metres.tif','','Claude found the tributary missed the lake','promoted 16 Dec, now archived','D018, D020'),
('v4r1','Flat lake floor',f'{M}/drafts/v4r1/dem/vale13_range_heightmap_v4r1_metres.tif','','Science audit 90','superseded','D023'),
('v4r2 S5a','Large landforms',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_metres.tif','','Missing-features and age audits','stage','D028, D030'),
('v4r2 S5b','Smaller landforms',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5b_metres.tif','','planned','stage','log 19 Dec'),
('v4r2 S5c','Naturalness fixes',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5c_metres.tif','','Uniformity audit 40','never accepted; start of S5c2','log 20 Dec'),
('S5c2 stage2','Mountains, gorge',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5c2_stage2_metres.tif','','Audits 75 and 65; limits loosened','stage','D032'),
('S5c2 stage3','Plateau, savanna',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5c2_stage3_metres.tif','','planned','stage','log 21 Dec'),
('S5c2 stage4a first','River, trench, fans','', '2026-12-21 13:52','planned','replaced the same day','log 21 Dec'),
('S5c2 stage4a','Apron north of the lake rebuilt',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5c2_stage4a_metres.tif','','Rick had asked for that area to be fixed','stage','D034'),
('S5c2 stage4 first','Delta, wetlands, floor','', '2026-12-21 21:35','planned','replaced the same night','log 21 Dec'),
('S5c2 stage4','River ridges redone',f'{M}/drafts/v4r2/dem/vale13_range_heightmap_v4r2_s5c2_stage4_metres.tif','','Rick left the look to Claude','stage','log 21 Dec'),
('v4r2 final','Clean-up',f'{M}/current-v4r2/dem/vale13_range_heightmap_v4r2_s5c2_metres.tif','','planned','current','D036, D038'),
('v4r2 PNG','PNG base 560 to 480 m',f'{M}/current-v4r2/dem/vale13_range_heightmap_v4r2_s5c2_16bit.png','','Savanna below the PNG base','current','D035'),
('S6 render copy','Ground for the image only','', '2026-12-23 23:37-2026-12-24 08:15','Naturalism audit 65; Rick: fix the E rim','image only','D039; log 24 Dec'),
]
rows = []
for n, (k, stage, f, when, trig, fate, src) in enumerate(V, 1):
    ok = f and os.path.exists(f)
    if f and not ok: print('MISSING FILE', f)
    rows.append([n, k, stage, when or mt(f), 'read' if when else 'file date', trig, os.path.getsize(f)//10**6 if ok else '', fate, src])
save('versions.csv', 'n version stage_read built_melb built_basis trigger_read size_mb fate_read source', rows)

# audits and findings
rows, F = [], {}
def add(i, sev, title, d, rep): F.setdefault(i, dict(sev=sev, title=re.sub(r'\*\*|\(needs Rick\)', '', title).strip(' .')[:90], raised=d, rep=rep, seen=[]))
reps = sorted(glob.glob(f'{HQ}/40-order/reports/*world-geology*.md')) + sorted(glob.glob(f'{P}/reports/2026-12-*audit*.md')) + sorted(glob.glob(f'{P}/reports/*proposal.md'))
reps.sort(key=lambda p: (os.path.basename(p)[:10], 'naturalism' in p))
PAT = [r'^- \[.\] (WG-SP-\d+) · (\w+) · [^·]+ · (.+)$', r'^\*\*(WG-SP-\d+) · (\w+) · C\d · (.+?)\*\*', r'^### (WG-UN-\d+) · (\w+) · C\d[^·]* · (.+)$', r'^\| ((?:GAP|AGE)-\d+) \| (\w) \| ([^|]+)']
for p in reps:
    d, t = fm(p); b = os.path.basename(p)[:-3]; new = collections.Counter()
    for l in t.split('\n'):
        for pat in PAT:
            m = re.match(pat, l)
            if m and m[1] not in F: add(m[1], m[2], m[3], d['date'], b); new[m[2]] += 1
    for i in F:
        if re.search(rf'{i}\b|\*\*{i[-3:]}\b|^\| {i[-3:]} ', t, re.M): F[i]['seen'].append(d['date'])
    rows.append([d['date'], d.get('auditor', ''), d.get('phase') or d.get('scope', '')[:60], d.get('audit') or 'one-off', d.get('score', ''), new['high'], new['med'], new['low'], sum(new.values()), len(t.split()), b])
save('audits.csv', 'date auditor target mode score new_high new_med new_low new_total report_words report', rows)
# id range -> triage, fixed in, reopened, final state, source. All read from decisions, later reports and the known-issues file.
S = {}
def st(pre, ids, *v):
    for i in ids: S[f'{pre}-{i:03d}' if 'WG' in pre else f'{pre}-{i:02d}'] = v
SP, UN = 'WG-SP', 'WG-UN'
st(SP, range(1, 10), 'accepted', 'v3', '', 'closed', 'D006'); st(SP, [5, 6], 'accepted', 'v3r2', 'first fix incomplete (v3)', 'closed', 'D006 item 5')
st(SP, range(10, 22), 'accepted', 'v4 S1', '', 'closed', 'D016; report 17 Dec'); st(SP, [10, 13, 14, 21], 'accepted', 'notes, HANDOVER (S7)', '', 'closed', 'D016, D020')
st(SP, [17], 'accepted', 'v4 S1r2', 'Rick: bends too uniform', 'closed', 'log 13 Dec')
st(SP, [22], 'accepted, wording', 'HANDOVER', '', 'closed', 'D022'); st(SP, [23, 24], 'dismissed', '', '', 'dismissed', 'D022'); st(SP, [25], 'accepted', 'v4r1', '', 'closed', 'D023')
st(SP, range(26, 35), 'accepted', 'S5c2', '', 'closed', 'D032; report 23 Dec'); st(SP, [32], 'accepted', 'S5c2, in part', '', 'open, low', 'known issues'); st(SP, [35], 'accepted, wording', 'HANDOVER', '', 'closed', 'log 20 Dec')
st(SP, [36, 37, 38], 'later', '', '', 'open', 'D036'); st(SP, [39], 'later', 'one sentence in the notes', '', 'open, low', 'D036')
st(UN, [1, 2], 'accepted', 'S5c', '', 'closed', 'D025; report 20 Dec'); st(UN, [9], 'accepted', 'S5a', '', 'closed', 'log 19 Dec')
st(UN, [3], 'accepted', 'S5a, S5c', 'yes: as 016, then 027', 'image only', 'D025, D039'); st(UN, [4], 'accepted', 'S5c, S5c2', 'worse in stage 4a', 'closed', 'D032')
st(UN, [5], 'accepted', 'S5c, S5c2', '', 'open, low', 'known issues'); st(UN, [6, 12], 'accepted', 'S5c, S5c2', '', 'closed', 'report 23 Dec')
st(UN, [8], 'accepted', 'S5c, S5c2', 'yes: 45-degree lines again as 020', 'closed', 'report 23 Dec'); st(UN, [7], 'left as is (Rick)', 'S5c, in part', '', 'let go', 'D032')
st(UN, [10], 'later', '', '', 'let go', 'D025; report 23 Dec'); st(UN, [11], 'accepted', 'S5a, S5c', 'yes: step at y 118 back as 022', 'image only', 'report 23 Dec'); st(UN, [13], 'later', '', '', 'open, failed twice', 'D025, D036')
st(UN, [14, 15, 17, 18, 19], 'accepted', 'S5c2', '', 'closed', 'D032; report 23 Dec'); st(UN, [16], 'accepted', 'S5c2', 'yes: as 027', 'image only', 'report 23 Dec (naturalism)')
st(UN, range(20, 27), 'later', '', '', 'open', 'D036'); st(UN, [27, 28, 29, 30, 31], 'image only (Rick)', 'S6 render copy', '', 'image only', 'D039')
st('GAP', [1, 2, 3, 6, 8], 'accepted', 'S5a', '', 'built', 'D028; P3 spec'); st('GAP', [4, 5, 11, 14, 15, 16], 'accepted', 'S5b', '', 'built', 'D028; P3 spec'); st('GAP', [7, 9, 10, 12, 13], 'accepted', 'maps, notes (S5e)', '', 'built', 'D028; P3 spec')
st('AGE', [3, 5], 'accepted', 'S5a', '', 'built', 'D030; P3 spec'); st('AGE', [4, 6, 7], 'accepted', 'S5b', '', 'built', 'D030; P3 spec'); st('AGE', [1, 2, 8], 'accepted', 'notes (S5e)', '', 'built', 'D030; P3 spec')
miss = sorted(set(S) ^ set(F));  print('id mismatch:', miss or 'none')
save('findings.csv', 'id severity title first_raised report reports_naming_it triage_read fixed_in_read reopened_read final_read source', [[i, f['sev'], f['title'], f['raised'], f['rep'], len(set(f['seen'])), *S.get(i, [''] * 5)] for i, f in sorted(F.items())])

# decisions D001-D039
REV = {'D006': 'rev 2 replaced the first v3', 'D007': 'v3 rev 2 mouth', 'D008': 'SW block rainfall in HANDOVER', 'D009': 'section E and water balance in HANDOVER', 'D011': 'v1', 'D012': 'v4 draft', 'D015': 'offset streams; shoreline height', 'D017': 'concave trench target; old course as built',
 'D022': 'trench depth in HANDOVER', 'D026': 'gold sites on the NW flank', 'D027': 'passes P1-P8', 'D030': 'parts of D028, D029 (same day)', 'D032': "limits in D031; Claude's shorter list", 'D033': 'nine test limits', 'D034': 'lake catchment margin in D032', 'D035': 'PNG base height', 'D037': 'lake volume and sediment rate in the notes'}
rows = []
for p in sorted(glob.glob(f'{P}/decisions/*-D0[0-3]?-*.md')):
    d, t = fm(p); i = d['id']
    if i <= 'D039': rows.append([i, d['date'], os.path.basename(p)[19:-3], 'changes earlier work' if i in REV else 'new', REV.get(i, ''), d.get('supersedes', ''), len(t.split())])
save('decisions.csv', 'id date title kind changes_what_read supersedes_field words', rows)

# churn: HQ files of this project, to the end of 24 Dec
g = subprocess.run(['git', '-C', HQ, 'log', '--no-renames', '--until=2026-12-24T23:59:59+11:00', '--format=@%h', '--numstat'], capture_output=True, text=True).stdout
C = collections.defaultdict(lambda: [0, 0, 0])
for l in g.split('\n'):
    a = l.split('\t')
    if len(a) == 3 and 'world-geology' in a[2] and a[0] != '-': c = C[a[2]]; c[0] += 1; c[1] += int(a[0]); c[2] += int(a[1])
save('churn.csv', 'file commits lines_added lines_removed', sorted(([k, *v] for k, v in C.items()), key=lambda r: -r[2] - r[3]))

# turns: one row per Claude reply in the build chats. Times and counts only.
rows = []
for c in json.load(open(f'{CHATS}/raw/world-geology-conversations.json')):
    cid = c['uuid'][:8]
    for n, m in enumerate(sorted(c['chat_messages'], key=lambda m: m['created_at']), 1):
        if m['sender'] == 'human': continue
        ts = [D.datetime.fromisoformat(b[k].replace('Z', '+00:00')) for b in m['content'] for k in ('start_timestamp', 'stop_timestamp') if b.get(k)]
        u = [b for b in m['content'] if b['type'] == 'tool_use']; r = [b for b in m['content'] if b['type'] == 'tool_result']
        rows.append([cid, n, f"{D.datetime.fromisoformat(m['created_at'].replace('Z', '+00:00')).astimezone(MEL):%Y-%m-%d %H:%M}", round((max(ts) - min(ts)).total_seconds() / 60, 1) if ts else 0, len(u), sum(bool(b.get('is_error')) for b in r), sum(len(json.dumps(b.get('content'))) for b in r) // 1000])
group = {r['id']: r['group'] for r in csv.DictReader(open(f'{CHATS}/chats.csv'))}
rows = sorted((r for r in rows if group.get(r[0]) == '1-build'), key=lambda r: (r[2], r[1]))
save('turns.csv', 'chat n start_melb minutes tool_calls failed output_kchars', rows)
print('build chats: minutes', round(sum(r[3] for r in rows)), 'tool calls', sum(r[4] for r in rows))
