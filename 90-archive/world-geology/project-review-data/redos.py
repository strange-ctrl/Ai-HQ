#!/usr/bin/env python3
"""Redo register (S3). Judgements are in ROWS below; minutes and tool calls come from turns.csv.
Usage: python3 -I redos.py   (run harvest.py first)
Each Claude reply is charged to one row at most. 'in Rxx' means the cost can't be separated from that row.
Minutes are the span of the replies: long builds and waits count, Rick's own time doesn't."""
import csv, os, collections
H = os.path.dirname(os.path.abspath(__file__))
T = {(r['chat'], int(r['n'])): (float(r['minutes']), int(r['tool_calls'])) for r in csv.DictReader(open(f'{H}/turns.csv'))}
LATE, DISC, PREF, ASSU, LOST, TECH, OVER, TEST, SIDE, ORDR, TOOL = ('Late requirement', 'Design discovery', 'Preference change', 'Claude: assumed', 'Claude: lost it', 'Claude: technical', 'Claude: overclaimed', 'Bad or missing test', 'Side effect', 'Order of work', 'Tool or process limit')
# id, class, date, what, trigger, main, contributing, cost refs (or 'in Rxx'), height-map rebuilds, caught when, by, earliest point, what would have caught it, avoidable, evidence, confidence
ROWS = [
('R01','redo','2026-11-08','7 of 11 tributaries redrawn: they ran upstream or uphill','Rick asked for a check',TECH,TEST,'0c6fc720#4',0,'25 min later','Rick','Before sending','Downhill and junction-angle check','yes','0c6fc720#4, #6','high'),
('R02','redo','2026-11-08','Rainfall and vegetation maps drawn before any terrain, then replaced','Elevation map v7',ORDR,'','0c6fc720#2',0,'3 h later','Later stage','Before drawing','Say: terrain first, then climate, then plants','partly','0c6fc720#2; 0d23b8c3#6, #8','med'),
('R03','redo','2026-11-08','Floor rebuilt so it slopes to the river (drawn v3)','Rick asked if the river should be lowest',TECH,TEST,'aaa7a244#8,10',0,'5 min later','Rick','Before sending','Check: river is the lowest line','yes','aaa7a244#7-10','high'),
('R04','redo','2026-11-08','Gorge funnel done three times (drawn v4, v5, v7): a code bug left a 200-600 m ridge across the mouth','Rick saw it, twice',TECH,OVER,'aaa7a244#12,14,20',0,'30 min later','Rick','First render of v4','Look at the picture; profile across the mouth','yes','aaa7a244#11-20','high'),
('R05','redo','2026-11-08','All terrain rebuilt (drawn v6): slopes under 5 degrees, ~280 closed hollows, section labels typed in','Rick asked for an accuracy check',TECH,TEST,'aaa7a244#16,18',0,'After 5 versions','Rick','Drawn v1','Slope, hollow and scale checks on every version','yes','aaa7a244#15-18','high'),
('R06','redo','2026-11-08','Landscape notes rewritten four times as the maps changed','Each new map',ORDR,'','aaa7a244#6,22; 43bd7860#6; 0d23b8c3#10',0,'each new map','Later stage','8 Nov','Write the notes once the terrain is accepted','partly','the four replies','med'),
('R07','redo','2026-12-05','v2 rebuilt as v3: straight river profiles, slopes cut off at a limit, seam at the divide','First science audit, 85',TECH,TEST,'9d8c5df0#14',1,'2 weeks later','Auditors','20 Nov, when v2 was built','Slope and river-profile checks at build time; the audit kit already listed suspected weak points','partly','D006; WG-SP-001 to 009','high'),
('R08','redo','2026-12-05','v3 rebuilt the same evening (rev 2): the first fix steepened the divide band and lost 116 km2','Rick asked why known faults were left',SIDE,TECH+'; '+OVER,'9d8c5df0#16,18',1,'11 min later','Rick','Before sending: Claude had measured it','No "done" while a known fault from the fix is open','yes','9d8c5df0#14-18; D006 item 5','high'),
('R09','redo','2026-12-05','Six v2 maps drawn, then replaced 1.5 h later, and again twice by next morning','Audit ran after the maps',ORDR,'','9d8c5df0#8',0,'1.5 h later','Later stage','Before drawing','Audit the terrain before drawing the set','yes','log 5 and 6 Dec','high'),
('R10','redo','2026-12-05','v3 rev 3: smooth bench and straight walls at the vale mouth rebuilt','Rick saw a plateau',TEST,TECH,'a1e72f7b#4,6,8,10,16',1,'25 min after rev 2','Rick','8 Nov, drawn v7','Roughness compared between neighbouring blocks','partly','D007; a1e72f7b#3-10','med'),
('R11','redo','2026-12-06','HANDOVER facts corrected: SW block rain, water balance, section E','Rainfall check; R10',SIDE,TEST,'a1e72f7b#18',0,'1 day later','Claude','5 Dec audit, which gave climate 20/20','List the facts each fix touches','partly','D008, D009','med'),
('R12','redo','2026-12-12','v3.1 edits repaired in v4 S1: tilt built as a groove, weak meanders, levees lost, new pits','Second science audit, 80',TECH,TEST,'83a2679c#2',1,'15 h later','Auditors','When v3.1 was exported','Re-run the v3 checks on every new version','yes','WG-SP-010 to 021; D016, D017; minutes too high: all of planned stage S1','med'),
('R13','redo','2026-12-13','Meanders rebuilt: every bend the same','Rick saw the bends were all alike',TEST,TECH,'83a2679c#6,8',1,'18 h later','Rick','v4 S1','Bend-variety test against real rivers','yes','83a2679c#5-8','high'),
('R14','redo','2026-12-13','Approved v4 cut again: a 950 km2 tributary missed the lake','Claude, while drawing maps',TEST,TECH,'2105f50c#8',1,'20 min after approval','Claude','S3 verification','Lake catchment in the checks, not only the total','yes','D018 item 4; minutes too high: the reply also drew nine previews','med'),
('R15','redo','2026-12-13','Marsh gap filled and river joined to the lake; eight maps drawn again','Rick saw it on the lake map',TECH,ASSU,'da85ab14#4,6',0,'1 h after preview','Rick','v3.1 markup, 11 Dec','Ask about the hole in the markup; look at the lake outlet','yes','da85ab14#3-6','high'),
('R16','redo','2026-12-16','Full 19-map v4 set drawn before naturalness was tested; 15 were out of date within a week','v4 rebuilt after the uniformity audit',ORDR,TEST,'2105f50c#6,10; da85ab14#2,18; 98bb51e6#2,4,6,18',0,'7 days later','Later stage','v4 spec, 12 Dec','A naturalness test at the S3 gate (maps already waited for approved terrain)','yes','D016 item 5; D038 item 3','high'),
('R17','redo','2026-12-17','Flat floor put into the lake (v4 rev 1)','Science audit, 90',TECH,TEST,'44e1c76c#2,4',1,'6 days later','Auditors','v3.1; the full audit of 12 Dec looked at the lake and missed it','Sediment check on the lake bed','partly','WG-SP-025; D022, D023','high'),
('R18','redo','2026-12-20','S5c: straight rivers, blank savanna, grid grain and seams rebuilt','Rick asked for a naturalness audit (straight creeks); it scored 40',TEST,OVER+'; '+ORDR,'784aaee2#2,3; cab4bff9#2,4,6,8,10',1,'Evening of promotion, 16 Dec','Rick','8 Nov, when Rick first called the river straight and unnatural','Naturalness test against real terrain before v4 was built (12-13 Dec); at promotion it was already too late','partly','de0f08d2#5; D025; WG-UN-001 to 013; da85ab14 15 Dec note on straight streams','high'),
('R19','redo','2026-12-19','Dead-level table (48 km2) and raised strip below B removed','Missing-features audit, in passing',TECH,TEST,'in S5a (new scope)',0,'3 days after promotion','Auditors','v3 or v4 checks','Flat-patch test','yes','D028 item 2','med'),
('R20','redo','2026-12-20','S5c2: finished S5c rebuilt over eight chats','Audits 75 and 65; limits loosened',TEST,ASSU+'; '+SIDE+'; '+TECH,'c6fb8f8a#2; 0de087a5#2,6,8,12,14; 3b53585e#2,4; 75007eec#2,4; 036c5a81#2,4; f0075995#2; c8f36df2#2,10; e48a52e3#2; 06791877#2',5,'Same day as S5c','Auditors','17 Dec audits and the 19 Dec hold list','Complete first audits; limits taken from real terrain; small test area first','partly','D032; work order; both 20 Dec reports','high'),
('R21','redo','2026-12-20','S5c2 handover rewritten: accepted work had been dropped (B018)','Rick asked about the wetlands',LOST,ASSU+'; '+OVER,'c6fb8f8a#22,24,26,28,30; 0de087a5#4',0,'1 min after "ready"','Rick','Before saying ready','Tick every accepted item against the handover','yes','B018; c6fb8f8a#16-24','high'),
('R22','redo','2026-12-21','Stage 4a rebuilt: the apron north of the lake had been left alone to protect a margin','Rick had already asked for that area',ASSU,LOST,'f0075995#4',1,'3 h later','Rick','During 4a','Ask when a margin blocks an accepted fix','yes','D034; f0075995#2-4','high'),
('R23','redo','2026-12-21','Stage 4 rebuilt with old channels on the river ridges','Rick left the look to Claude',TEST,ASSU,'c8f36df2#8',1,'1.5 h later','Claude','During 4b','Don\'t drop a landform to pass a grid test','partly','c8f36df2#2-8','med'),
('R24','redo','2026-12-22','98 hollows behind the 4a fans filled, river bed evened, two fan rivers bent','Chat 5 clean-up',SIDE,TEST,'in R20',0,'1 day later','Claude','End of 4a','Whole test suite after every stage','yes','log 22 Dec; e48a52e3#2','high'),
('R25','redo','2026-12-23','Straight step at y 118: fixed in S5a, put back by 4a, shipped','Final audits',SIDE,TEST,'in R20 and R27',0,'2 days later','Auditors','End of 4a','Straight-step test; re-check closed findings','yes','WG-UN-011, 022, WG-SP-036; 4d6339cf#24','high'),
('R26','redo','2026-12-23','PNG exported again: the savanna lay below its 560 m base','Chat 5',TECH,LOST,'e48a52e3#8',0,'3 days after it was first seen','Claude','20 Dec: seen in S5c','Range check on export','yes','D035; cab4bff9#10','high'),
('R27','redo','2026-12-23','Rivers, E rim, SE front and y 118 fixed on a copy for the satellite image','Rick: still straight rivers; 80 became 65 on the same map',TEST,OVER+'; '+SIDE,'4d6339cf#22,24,26,28,30,32,34',1,'Day of promotion','Rick','20 Dec, when the test limits were set','Limits from real tiles; failed blind check blocks promotion','yes','WG-UN-027 to 031; 4d6339cf#21-34; D033, D039','high'),
('R28','redo','2026-12-06','Inbox items hidden from Rick by a wrong tag, four times','Rick could not find them',TOOL,'','a1e72f7b#12; 55dcbab0#4; 9dc06b78#7; 44e1c76c#10',0,'each time','Rick','6 Dec, first time','Fix the template once','yes','B001; logs 6, 8, 17 Dec','high'),
# listed, not counted as waste
('N01','new idea','2026-10-26','Vale turned round and resized','Rick saw the first sketch',DISC,'','0fce8e3b#8,16',0,'','Rick','','','no','0fce8e3b#8, #16','med'),
('N02','new idea','2026-11-20','v1 extended to v2 with ranges round the vale','Rick wanted a mountain range around it',LATE,ASSU,'be43ace2#10',1,'','Rick','Before v1','Ask what lies outside the map edge','partly','be43ace2#5-10','high'),
('N03','new idea','2026-12-08','v4 workshop draft scrapped after three rough versions','Rick decided against the changes',DISC,PREF,'18bd2aa8#2,4,6',3,'','Rick','','Sketch first, build once chosen','partly','D012','high'),
('N04','new idea','2026-12-19','Gold moved, passes removed','Rick, for the adventure',PREF,'','78d16e10#4',0,'','Rick','','','no','D026, D027','med'),
('N05','new scope','2026-12-19','S5a and S5b: 16 missing features and 8 age fixes','Two one-off audits Rick asked for',LATE,ORDR,'acd8f5ff#2; fc866179#2; 21395845#2,4; 93d31f4a#2',2,'','Rick','12 Dec, feature list','Agree must-have features and an age table before v4','partly','D028, D029, D030','med'),
]
def refs(s):
    if s.startswith('in '): return []
    return [(p.strip().split('#')[0], int(n)) for p in s.split(';') for n in p.split('#')[1].split(',')]
used, out = {}, []
for r in ROWS:
    ks = refs(r[7])
    for k in ks:
        assert k in T, k; assert k not in used, (k, r[0], used[k]); used[k] = r[0]
    m = round(sum(T[k][0] for k in ks), 1); t = sum(T[k][1] for k in ks)
    out.append([*r[:7], len({k[0] for k in ks}) or r[7], m if ks else '', t if ks else '', *r[8:], r[7]])
with open(f'{H}/redos.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('id class date what trigger main_cause contributing chats minutes tool_calls height_map_rebuilds caught_when caught_by earliest_point would_have_caught_it avoidable evidence confidence cost_refs'.split()); w.writerows(out)
tot = sum(v[0] for v in T.values()); red = [r for r in out if r[1] == 'redo']; f = lambda x: x or 0
print(f"all build chats {tot:.0f} min; redos {len(red)}, {sum(f(r[8]) for r in red):.0f} min; listed only {len(out) - len(red)}, {sum(f(r[8]) for r in out) - sum(f(r[8]) for r in red):.0f} min")
for name, i in (('main cause', 5), ('avoidable', 16 - 1), ('caught by', 12)):
    c = collections.defaultdict(lambda: [0, 0])
    for r in red: c[r[i]][0] += 1; c[r[i]][1] += f(r[8])
    print('--', name); [print(f'   {k}: {v[0]}, {v[1]:.0f} min') for k, v in sorted(c.items(), key=lambda x: -x[1][1])]
c = collections.Counter(x for r in red for x in [r[5]] + [y for y in r[6].split('; ') if y]); print('-- main or contributing', dict(c.most_common()))
