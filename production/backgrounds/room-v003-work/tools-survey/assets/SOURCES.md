# SOURCES — CC0 assets pulled for the Tammy's-room tools survey (2026-11-14)

Every file below was downloaded 2026-11-14 by `fetch_assets.py` in this workdir
(same md5-verified pattern as the repo's `tools/bg/fetch_donors.py` /
`tools/bg/fetch_library.py`). Full machine-readable record with sha256 + source
md5: `assets/MANIFEST.json`. All licences CC0 1.0 — no attribution required.
Nothing here was re-pulled from the repo's existing library/donors.

## Textures — Poly Haven (CC0 1.0, https://polyhaven.com/license)

| File | Source URL | Licence | Size | Use in the room |
|---|---|---|---|---|
| `textures/white_plaster_rough_01_diff_1k.jpg` | https://polyhaven.com/a/white_plaster_rough_01 | CC0 1.0 | 628,421 B, 1024×1024 | White wall grain; tint pink via `toon()` base colour |
| `textures/rough_linen_diff_1k.jpg` | https://polyhaven.com/a/rough_linen | CC0 1.0 | 835,801 B, 1024×1026 | Curtain / bedding linen weave |
| `textures/plank_flooring_diff_1k.jpg` | https://polyhaven.com/a/plank_flooring | CC0 1.0 | 740,798 B, 1024×1024 | Alt plank floor (repo already holds Poly Haven `wood_floor`) |

## Textures — AmbientCG (CC0 1.0, https://ambientcg.com/license/)

| File | Source URL | Licence | Size | Use in the room |
|---|---|---|---|---|
| `textures/Fabric080_1K-JPG_Color.jpg` (+ `Fabric080_1K-JPG.zip`) | https://ambientcg.com/a/Fabric080 — zip: https://ambientcg.com/get?file=Fabric080_1K-JPG.zip | CC0 1.0 | Color 843,154 B, 1024×512; zip 4,902,996 B | Pink-mauve fabric (API colours 735e6d / ca656e / d7cbcc): rug + curtains |
| `textures/Plaster001_1K-JPG_Color.jpg` (+ zip) | https://ambientcg.com/a/Plaster001 — zip: https://ambientcg.com/get?file=Plaster001_1K-JPG.zip | CC0 1.0 | Color 828,790 B, 1024×1024; zip 7,414,156 B | Plain plaster: walls, tint pink via `toon()` base |
| `textures/WoodFloor051_1K-JPG_Color.jpg` (+ zip) | https://ambientcg.com/a/WoodFloor051 — zip: https://ambientcg.com/get?file=WoodFloor051_1K-JPG.zip | CC0 1.0 | Color 1,047,153 B, 1024×1024; zip 5,104,319 B | Light wood floor, alt to Poly Haven `wood_floor` |
| `textures/Paper001_1K-JPG_Color.jpg` (+ zip) | https://ambientcg.com/a/Paper001 — zip: https://ambientcg.com/get?file=Paper001_1K-JPG.zip | CC0 1.0 | Color 398,173 B, 1024×600; zip 5,028,873 B | Paper: diary pages / desk paper |

AmbientCG zips also contain Roughness / NormalGL / NormalDX / Displacement
maps (+ AO on WoodFloor051 only) + a `.blend` / `.usdc` — only the `_Color.jpg`
was extracted; the zip is kept for provenance. All 7 texture JPGs were opened and verified (PIL: real RGB images,
sizes above).

## Models — Poly Haven (CC0 1.0, https://polyhaven.com/license)

Raw 1k glTF + `.bin` + `_diff_1k.jpg`, md5-verified against
`api.polyhaven.com/files/<asset>` — the same layout as the repo's
`production/backgrounds/donors/_src/`, ready for the repo's
`tools/bg/_strip_donor.py` → stripped GLB → `donor()` pipeline.
Polycounts are the Poly Haven API `polycount` field, all ≤ 50k.

| Model | Polys | Source URL | Licence | Placement in the room |
|---|---|---|---|---|
| `models/alarm_clock_01/` | 13,006 | https://polyhaven.com/a/alarm_clock_01 | CC0 1.0 | Nightstand, next to galaxy projector |
| `models/ceramic_vase_01/` | 2,548 | https://polyhaven.com/a/ceramic_vase_01 | CC0 1.0 | Desk / plush shelf vase |
| `models/potted_plant_04/` | 6,097 | https://polyhaven.com/a/potted_plant_04 | CC0 1.0 | Small plant (replaces dropped `potted_plant_01`, which was >1 MB stripped) |
| `models/planter_pot_clay/` | 3,080 | https://polyhaven.com/a/planter_pot_clay | CC0 1.0 | Pot for the plant / shelf |
| `models/rubber_duck_toy/` | 4,288 | https://polyhaven.com/a/rubber_duck_toy | CC0 1.0 | Plush-adjacent cute prop, shelf / bed |
| `models/binder_notebook/` | 18,077 | https://polyhaven.com/a/binder_notebook | CC0 1.0 | Desk, beside the pink diary |
| `models/wooden_bookshelf_worn/` | 10,106 | https://polyhaven.com/a/wooden_bookshelf_worn | CC0 1.0 | Optional: bookshelf against back wall (room already has plush shelves) |

## NOT pulled (verified, excluded on purpose)

- Poly Haven `book_encyclopedia_set_01` (67,306 polys) and
  `decorative_book_set_01` (112,560 polys) — over the 50k/prop budget.
- Poly Haven `potted_plant_02` (69,806) and `periwinkle_plant` (67,388) — over budget.
- Kenney Furniture Kit 2.0 — the direct zip URL quoted in a third-party
  SOURCES.md (`kenney.nl/media/pages/assets/furniture-kit/440e0608a4-1677580847/kenney_furniture-kit.zip`)
  now returns an HTML page, not a zip. Needs one browser click on
  https://kenney.nl/assets/furniture-kit (CC0, no account). See TOOLS.md §2.
- Everything already in the repo library/donors (see TOOLS.md §0).
