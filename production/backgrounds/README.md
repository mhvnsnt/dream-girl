# production/backgrounds — DREAM GIRL BG department

Law: `docs/production/BG-PIPELINE.md` (research, 2D / 2.5D / 3D decision + rule table, hybrid comp).

| Path | What |
|---|---|
| `INDEX.md` / `plates.json` | cut → BG / BOOK plate files, size, camera preset, BG method (cut builders read `plates.json`) |
| `cuts.json` | the BG orders (背景原図 equivalent): location, TOD, camera, plate size incl. overscan, BOOK, post mode, method |
| `plates/ep01/<cut>/` | `EP01_<cut>_BG_v001.png`, `EP01_<cut>_BOOK_v001.png` (RGBA overlay), `EP01_<cut>_preview.jpg` (BG+BOOK review comp) |
| `LOCATION_BIBLE.md` | every EP01 location: scenes, cuts, TODs, size, dressing |
| `locations/<loc>/` | design sheet (plan + camera map + TOD boards + palette), plan PNG, TOD boards, `cameras.json` |
| `COLOR_SCRIPT_EP01_P1.jpg` | Part 1 colour script from the plates |
| `donors/` | CC0 Poly Haven geometry (texture-stripped GLB) + `donors_manifest.json` |
| `textures/` | procedurally painted clouds, posters (STAND-IN), diary paper, sign, graffiti |
| `sets/` | build products of `tools/bg/build_set.py` (.blend, git-ignored) |
| `PROVENANCE.md`, `SHA256SUMS` | tools, sources, licences, labels; hashes of every committed file here |

Rebuild everything from a fresh clone:
```bash
python3 tools/bg/render_plates.py --all && python3 tools/bg/make_sheets.py && python3 tools/bg/make_sheets.py --color-script
```
