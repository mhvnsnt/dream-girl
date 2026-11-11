# Cut build tools

Rebuild a cut from the repo root after `./setup_toolchain.sh`:

    python3 tools/cuts/build_cut.py cut001r

`build_cut.py` is the single entry point. It:

1. Runs `prepare_cut001r_assets.py` (derived blinks, BG plates, stand-in SFX)
2. Writes the X-sheet (`timesheet.csv` / `.md` / `.pdf`)
3. Builds `cut001r_v1.blend` via `cut001r_blender.py` (Blender 5.2 EEVEE, 2.5D cutout puppet)
4. Renders 96 PNG frames at 1920×1080, 24 fps
5. Mixes synthesized SFX, muxes an H.264 mp4, writes a 48-exposure contact sheet,
   check frames, SHA256SUMS, and PROVENANCE.md

Flags: `--skip-render`, `--from-frame N`, `--to-frame N`.

Do not use `episodes/ep01/cut001r-tammy-puppet/pieces-v2/` as Tammy's face
(the kit head is a different design with hoop earrings).
