---
type: handover
project: world-geology
status: used
created: 2026-12-12
---

**Goal:** v4 stage S2 of [[world-geology-v4-rollout.spec]]: the 50 m build. Start only after Rick approves the S1 preview and sections.

**Known:** S1 is done ([[vale13_v4s1_results]], [[world-geology-D017-s1-trench-old-course]]). The 100 m design grid has decoded sha256 `8a39244c…bf65` (rev 2, irregular meanders, 2026-12-13). All floor parameters are in `vale13_v4s1_params.json`.

**Files** (`Mapping/drafts/v4/`):
- `work/vale13_v4s1_design_100m_metres.tif`
- `work/*.geojson`: course and levees, trench and old course, lake fault, backswamp channels
- `work/vale13_v4s1_kept_swamps_mask.tif`
- `scripts/`: `build_s1.py`, `render.py`, `probe/` (use `--cell 0.05`)

**First action:** stage the design TIFF and the scripts. Plan the tiled C stream-power and diffusion pass, with resumable tiles of ≤10 minutes.

**Done when:**
- The mountains carry 50 m detail and the floor is rebuilt natively from the vectors.
- Summits, the saddle, B and the catchment hold.
- The probe passes at 50 m.
- The TIFF, PNG and README (with hashes) are in `dem/`.
- `checkpoint` is done and the S3 handover is written.
