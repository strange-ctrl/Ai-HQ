---
type: log
project: world-geology
date: 2026-12-12
---

- 13:34 · chat start (start)
- 13:48 · Rick: Vale Sources renamed to Mapping and reorganised: current-v3r3/{maps,dem}, drafts/v3.1, audit-kit (was vale13_audit_kit), archive/{v7,v2,v3r2,v4-draft-2026-12-08}; 122 files moved, md5 identical before/after, nothing deleted
- 13:48 · paths updated in 30 files (HQ docs incl. logs, closed inbox items, project file, science charter with Rick OK, claude-hq debug list; Landscape Notes, v3.1 notes/README/scripts, v4 scripts, 3 conversion reports). Not touched: 90-archive (Law 9), conversations.csv export, .obsidian/workspace.json, the vale13-audit-kit repo
- 13:50 · checkpoint: state Now/now/updated rewritten; D014 written; no board card changed
- 13:53 · Rick: added B006 (clean continue command) to [[claude-hq.debug-list]]
- 13:55 · chat start (continue)
- 14:08 · Rick picked catalogue features to explore (groups 1-5 selected items; 6-7 Claude to choose; 8-10 all); no mapping yet; plausibility check given in chat
- 14:16 · feature set checked and recorded: notes section "Selected features (12 Dec 2026)", D015; defaults: landslide dam crest ~1,150-1,250 m, breach ~15 ka
- 14:18 · Rick approved the single-flood assumptions; tufa towers restored (notes, D015)
- 14:20 · map plan: main map plus separate zoomed maps of areas of interest, incl. the wetland
- 14:43 · main features map built: Mapping/drafts/v3.1/vale13_v3.1_draft_features_main.png (8500x7200, relief enlarged x2, ~300 symbols, legend) + preview jpg; scripts in drafts/v3.1/scripts/features/. Dam site measured at (174,69), crest ~1,100 m, ~350 m high: notes and D015 updated. Zoomed maps not started (waiting on Rick)
- 14:57 · five zoomed feature maps built and saved to Mapping/drafts/v3.1/ (lake_delta_wetland, old_course, gorge_dam_floodplain, sw_limestone, high_ne_block; height map enlarged 2-6x, 10/100 m contours, own keys and locator); scripts render_zoom.py, zooms.py added to scripts/features/
- 15:02 · floor views rendered: Mapping/drafts/v3.1/vale13_v3.1_draft_floor_views.jpg (N/E/S/W from floor centroid (198,195), eye 1.7 m, heights x3 and true scale, curvature + refraction, dry-season haze); scripts vs.c, vprep.py, vsheet.py
- 15:06 · handover written for the v3.1 science audit: [[2026-12-12-1507-world-geology-science-audit-v3-1.handover]]
- 16:10 · chat start (handover: v4 S1 floor fixes)
- 17:02 · v4 S1 built: probe script merged (reproduces the audit on v3.1); fixes 011, 012, 015-020 applied on the 100 m grid; probes show all resolved; outputs and scripts in Mapping/drafts/v4/ (design grid decoded sha256 83876e0a…a8b verified)
- 17:02 · Rick chose: trench dies out ~70 km (concave, ~1.0 m/km at the lip); old course reversed (D017)
- 17:02 · bug caught and fixed before export: the infill raised the gorge below the lip by up to 13 m
- 17:03 · checkpoint: spec S1 ticked (awaiting Rick check), P2 card updated (side chat; Now untouched), S1 handover used, S2 handover written
