#!/usr/bin/env python3
"""Replay (S7): walks the proposed process through the redo register and the audit findings.
Usage: python3 -I replay.py   (run harvest.py and redos.py first). Writes replay.csv and replay-findings.csv.
Verdicts are judgements made with hindsight: P prevented, E caught earlier but still a fix, M still missed.
Cautious reading: trusts tests, stage order and Rick's three picture checks; gives no credit to habits ("Claude will remember").
Hopeful reading: trusts the habits too. Shares of the minutes saved are ASSUMPTIONS, not measurements."""
import csv, os, collections
H = os.path.dirname(os.path.abspath(__file__))
SAVE = {'cautious': dict(P=.75, E=.25, M=0), 'hopeful': dict(P=1, E=.6, M=0)}
T = {(r['chat'], int(r['n'])): float(r['minutes']) for r in csv.DictReader(open(f'{H}/turns.csv'))}
R = {r['id']: r for r in csv.DictReader(open(f'{H}/redos.csv'))}
# id: (cautious, hopeful, what acts, why)
V = {
'R01': ('P','P','stage 2','rivers come from the height map, not drawn by hand'),
'R02': ('P','P','stage 4','rain and plants are drawn after the terrain'),
'R03': ('P','P','test','river is the lowest line'),
'R04': ('E','P','test, own look','a ridge across an outlet makes a closed hollow; a code bug can still happen'),
'R05': ('P','P','test','slopes, hollows and scale checked on every version'),
'R06': ('P','P','stage 4','notes written once'),
'R07': ('E','P','rough check','real terrain sets the slope and river figures before the full build'),
'R08': ('M','P','habit','Claude had already measured the fault and sent it anyway'),
'R09': ('P','P','stage 4','maps drawn once'),
'R10': ('E','P','picture check 1','Rick sees it on the rough land; a roughness test may see it first'),
'R11': ('M','E','facts file','a script can refresh measured facts, not reasoning built on them'),
'R12': ('E','P','test','tests rerun on every version, but no test looked for the groove'),
'R13': ('E','P','test','repeated bends came back twice after a fix (UN-019, UN-028)'),
'R14': ('E','P','test','only if the brief names the lake catchment as a focus-place check'),
'R15': ('E','P','picture check 1','focus place shown close up; asking about the markup is a habit'),
'R16': ('P','P','stage 4','maps wait for a check that includes the rivers alone and a satellite-style view'),
'R17': ('M','E','rough check','a full audit looked at this lake and missed it'),
'R18': ('E','E','picture check 1, test','straight rivers show on the rough land; fine texture does not'),
'R19': ('P','P','test','dead-level patches'),
'R20': ('E','E','see parts',''),
'R21': ('M','P','tracker','a coverage script helps, but B018 says it is not enough'),
'R22': ('M','P','limits list','noticing that a limit is in the way is a habit'),
'R23': ('M','E','test','tests proven on real terrain still cannot judge a landform'),
'R24': ('E','P','test','whole suite after every stage'),
'R25': ('P','P','test','straight-step test, proven on this very fault'),
'R26': ('P','P','test','range check on export'),
'R27': ('E','P','picture checks 1 and 2, test','rivers judged by size, and shown alone'),
'R28': ('M','M','none','outside the landscape process'),
}
PARTS = [ # R20 split by chat
('audits, planning, proof','c6fb8f8a#2; 0de087a5#2,6,8,12,14; 06791877#2','E','P','one audit round, one tracker'),
('mountains, gorge','3b53585e#2,4','E','E','box divide shows on the rough land; two audits took to find it'),
('plateau, savanna','75007eec#2,4; 036c5a81#2,4','E','E','partly S5c\'s own damage; partly figures nobody would see'),
('river, trench, fans','f0075995#2','M','E','the raised banks passed three audits'),
('delta, wetlands, floor','c8f36df2#2,10','E','E','focus places: built first, but still have to be built'),
('clean-up','e48a52e3#2','E','P','suite after every stage'),
]
def mins(s): return sum(T[(p.strip().split('#')[0], int(n))] for p in s.split(';') for n in p.split('#')[1].split(','))
red = {k: r for k, r in R.items() if r['class'] == 'redo'}; assert set(red) == set(V)
out = []; sav = collections.Counter(); noR20 = collections.Counter()
for k, (c, h, act, why) in V.items():
    m = float(red[k]['minutes'] or 0)
    if k == 'R20':
        ps = [(mins(s), a, b) for _, s, a, b, _ in PARTS]; assert abs(sum(p[0] for p in ps) - m) < .2
        sc, sh = sum(x * SAVE['cautious'][a] for x, a, b in ps), sum(x * SAVE['hopeful'][b] for x, a, b in ps)
    else: sc, sh = m * SAVE['cautious'][c], m * SAVE['hopeful'][h]
    sav['c'] += sc; sav['h'] += sh
    if k != 'R20': noR20['c'] += sc; noR20['h'] += sh; noR20['m'] += m
    out.append([k, red[k]['what'], red[k]['caught_by'], m, c, h, round(sc), round(sh), act, why])
for n, s, a, b, w in PARTS: out.append(['R20 part', n, '', round(mins(s), 1), a, b, '', '', '', w])
with open(f'{H}/replay.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('id what caught_by minutes cautious hopeful saved_min_cautious saved_min_hopeful acts why'.split()); w.writerows(out)
tot = sum(float(r['minutes'] or 0) for r in red.values()); rb = sum(int(r['height_map_rebuilds']) for r in red.values())
print(f'redos {len(red)}, {tot:.0f} min, height-map rebuilds in register {rb}')
for i, n in ((0, 'cautious'), (1, 'hopeful')):
    c = collections.Counter(v[i] for v in V.values()); rk = collections.Counter(V[k][i] for k in V if red[k]['caught_by'] == 'Rick')
    print(n, dict(c), '| Rick\'s own catches', dict(rk), f"| saved {sav[n[0]]:.0f} min = {100*sav[n[0]]/tot:.0f}% | without R20 {noR20[n[0]]:.0f} of {noR20['m']:.0f}")
print('missed (cautious):', [k for k in V if V[k][0] == 'M'], '(hopeful):', [k for k in V if V[k][1] == 'M'])
# --- findings, as a second check
W, S, G, F = 'one facts file', 'test', 'rough land', 'full build only'
X = {W: 'SP 1 2 3 4 10 13 14 21 22 23 24 35 39', S: 'SP 5 6 8 11 17 18 27 36 38 UN 2 3 4 8 11 12 15 16 17 19 20 22 25 27 28 29',
     G: 'SP 7 9 12 15 16 19 25 29 30 UN 1 14 23 26 31', F: 'SP 20 26 28 31 32 33 34 37 UN 5 6 7 9 10 13 18 21 24 30'}
wh = {}
for k, s in X.items():
    p = ''
    for t in s.split():
        if t in ('SP', 'UN'): p = t
        else:
            i = f'WG-{p}-{int(t):03d}'; assert i not in wh; wh[i] = k
fr = [r for r in csv.DictReader(open(f'{H}/findings.csv')) if r['id'].startswith('WG-')]; assert {r['id'] for r in fr} == set(wh)
with open(f'{H}/replay-findings.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'severity', 'title', 'first_possible_catch']); w.writerows([r['id'], r['severity'], r['title'], wh[r['id']]] for r in fr)
print('findings', len(fr), {k: (sum(wh[r['id']] == k for r in fr), sum(wh[r['id']] == k and r['severity'] != 'low' for r in fr)) for k in X}, '(all, high+med)')
A = list(csv.DictReader(open(f'{H}/audits.csv'))); print('audit reports', len(A), 'words', sum(int(a['report_words']) for a in A))
