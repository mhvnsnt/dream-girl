# production/comp — hybrid 2D-BG + 3D-toon shot template (BG lane)

Law: `docs/production/BG-PIPELINE.md` §4 (hybrid compositing) and `docs/production/LOOK-LIBRARY.md` (required look library).

| Path | What |
|---|---|
| `hybrid_shot_template/HYBRID_SHOT_TEMPLATE_<cut>.blend` | set + camera + BG plate projected from the plate camera (2.5D camera projection) + character collection slot + 撮影 compositor |
| `hybrid_shot_template/EP01_<cut>_hybrid_<move>_v002.mp4` | camera-move test (H.264, 24 fps) |
| `hybrid_shot_template/*_check_f*.png` | first / middle / last frames for review |
| `hybrid_shot_template/*_integration_report.json` | advisory character-vs-plate numbers from the vendored finish-gate measurers (`tools/comp/vendor/finish_gate/`) |

Rebuild from a fresh clone (Blender 5.2 at `../dcc/blender-5.2.0-linux-x64/blender`):

```bash
python3 tools/bg/fetch_library.py                                   # look library (HDRI / textures / LUTs)
python3 tools/bg/render_plates.py 001R --samples 16                 # the plate the shot projects
python3 tools/comp/build_hybrid_shot.py 001R --move parallax_proof  # 2.5D projected camera-move proof
python3 tools/comp/build_hybrid_shot.py 001R --move ekonte          # the e-konte move
# with the real rig once it lands:
python3 tools/comp/build_hybrid_shot.py 001R --rig rig/tammy-3d/<rig>.blend --rig-collection DG_TAMMY
```

The character in these tests is a STAND-IN toon mannequin until the Tammy rig branch lands.
