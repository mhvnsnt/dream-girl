# PROVENANCE: Tammy 3D anime rig v1, parts and 2D cut-out (branch rig/tammy-3d-anime)

Built 2026-11-11 on the studio box, by script only. Nothing in this lane is AI-generated:
no face, texture, mask or part.

## Tools
| tool | version | licence | use |
|---|---|---|---|
| Blender | 5.2.0 (linux x64) | GPL-3.0 (output is ours) | build, render |
| MPFB (MakeHuman Plugin For Blender) | 2.0.18, extensions.blender.org sha256 c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad | code GPL-3.0; **assets CC0** (base mesh, targets, default rig) | body donor: mesh, 163-bone rig, weights |
| Python: pillow, numpy, scipy | system | permissive | atlases, matte, part split, boards |
| ffmpeg | system | LGPL/GPL | proof mp4 (h264) |

## Owner sources (read only, never modified)
| file | sha256 |
|---|---|
| `designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp` | `f37df6c37cca4fef32b11af7019637be01681f765acee57c4e538ca8c00d1cd3` |
| `designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg` | `b266d8b67f7fae388cde87450037bebad50c9515244455083d3d0df862a1fd2f` |
| `designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg` | `177512cc5219d58450bdd997009e401098f22e476d961dc9e7e24f42b7b465ea` |
| `episodes/ep01/cut001r-tammy-puppet/pieces-v2/kit/*.png` (owner kit pieces, extracted earlier by build_kit.py) | per file in `rig/parts/tammy/KIT/parts.json` |

## Derived in this lane (labels)
- `rig/tammy-3d/textures/*`: cut from the kit pieces by `tools/rig/make_face_atlases.py`.
  - **DERIVED:** HAPPY eyes (blink flipped), SURPRISED (open ×1.15), the iris disc (measured colour), and the marks (vector cross, gems and blush at kit positions).
- `rig/parts/tammy/*`: cut from the outfit 2 settei by `tools/rig/cut_sheet_parts.py` (matte plus split). Each manifest holds the source and part sha256.
- `rig/tammy-3d/tammy_rig_v1.blend`: `tools/rig/build_tammy_rig.py` with `rig/tammy-3d/tammy_params.json`.
- `rig/tammy-2d-cutout/tammy_cutout_FR_v1.blend`: `tools/rig/build_cutout_rig_2d.py`.
- Colours were sampled from the V4 sheet (skin-tone lock).
- **STAND-IN:** Rhubarb G and H; the MPFB body. **NOT IN V4 FRAME:** feet and footwear. **Not canon:** the 1.60 m staging height.

Checksums for every file in this lane: `rig/tammy-3d/SHA256SUMS`.

## v2 (2026-11-11)
- **`tammy_rig_v2.blend`:** built by `tools/rig/build_tammy_rig_v2.py` (+ `tools/rig/v2/*`) from:
  - MPFB 2.0.18 (GPL code, CC0 assets)
  - the base body of record `designs/tammy-basebody-OWNER-20261111.jpg`
  - the V4 sheet (colours, jewellery offsets, hem)
  - the owner's face kit decals. **The face is not AI-generated.**
- **Third-party tools:**
  - Wiggle 2 v2.2.4 (GPL-3, pinned commit; see `third_party/blender-wiggle-2/README.md`)
  - Poly Haven CC0 HDRIs (`production/materials/hdri/ATTRIBUTION.md`)
- **`proofs-v2/*`:** rendered from that blend by `render_v2_proofs.py`, `make_proof_boards.py` and
  `v4_checklist_board.py`. The hair sim is baked in the head-turn and wind tests.
- **Labels:**
  - **WIP:** face, hands/nails, dress folds, hair polish.
  - **STAND-IN:** bare base anatomy (smooth MPFB).
