# Cut build tools

From the repo root, after `./setup_toolchain.sh` (see `docs/STUDIO-HANDBOOK.md`):

    python3 tools/cuts/build_cut.py cut001r       # CUT 001R v1 — Pipeline V1 puppet
    python3 tools/cuts/build_cut.py cut001r-v2    # CUT 001R v2 — same pipeline, seam + lid work
    python3 tools/cuts/build_cut.py cut002        # CUT 101 (Quezada, morning) — Pipeline V2 drawn

`build_cut.py` is the single entry point. Flags: `--skip-render`,
`--from-frame N`, `--to-frame N`.

- V1 (simple scenes only): `docs/production/PIPELINE-V1-PUPPET.md`
- V2 (CUT 002 and forward): `docs/production/PIPELINE-V2-DRAWN.md`
  · drawings built by `tools/cuts/pipeline_v2/draw_cels.py`
- Background plates for CUT 101 live in
  `production/backgrounds/ep01/quezada-room-morning/` (library INDEX:
  `production/backgrounds/INDEX.md`).

Do not use `episodes/ep01/cut001r-tammy-puppet/pieces-v2/` as Tammy's face
(the kit head is a different design with hoop earrings).
