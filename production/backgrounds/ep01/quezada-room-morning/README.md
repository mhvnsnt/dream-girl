# Location — Quezada's room, morning

- Episode: EP1
- First cut: CUT 101 (build alias `cut002`), e-konte
  `episodes/ep01/storyboard-e-konte-v1.md` § CUT 101
- Honesty: **NOT AI_PLATE**. Painted in-repo by
  `tools/cuts/prepare_cut002.py` (`paint_bg_room`, `paint_mid_shaft`,
  `paint_fg_bed`, `paint_shadow_plate`).
- Canvas: 2560×1440 (16:9 overscan) so a 50 mm MS push-in and a last-2 s
  CU of the mirror still have picture.
- Lighting: morning window on the left wall (gold), cooler back wall,
  light shaft + dust as a mid plane, contact shadow under the figure,
  FG bed / pouch for multiplane parallax.
- Contents: perspective floor and walls, typographic/abstract posters
  (no faces), hook and chains, tall framed mirror (reflection and Stand
  are drawn cels in the cut, not painted into the glass).

The cut's Blender scene should load these files from this folder, not
from a second copy under the cut directory.

## v2 upgrade (CUT 101 v2)

Same location, new plates: `bg-room-v2.png`, `mid-shaft-v2.png`,
`mid-shadow-v2.png`, `fg-bed-v2.png`, painted by
`tools/cuts/pipeline_v2/paint_room_v2.py`. v1 plates are unchanged so
existing cuts keep their lookup. The backgrounds workstream can adopt
the v2 set as the location default when ready.

## BG-lane adoption (branch `bg/ep01-locations`)

The backgrounds workstream adopted this location: v1/v2 files above are kept byte-identical. Its painted set
rebuilds the same layout (window left, typographic/occult posters + candle shelf, chains on a hook, tall mirror
back-right, bed + pouch FG) as a lit 3D set, `tools/bg/sets.py::quezada_room`, rendered with the v002 TV-BG look:

- `bg-room-paint-v002.png` (2560×1440, BG) and `fg-bed-paint-v002.png` (RGBA BOOK) = copies of
  `production/backgrounds/plates/ep01/101/EP01_101_{BG,BOOK}_v002.png`. Rebuild: `python3 tools/bg/render_plates.py 101`.
- Same 2560×1440 canvas as v1/v2. The light shaft is baked into the BG, and the contact shadow belongs to the
  cut. NOT AI_PLATE. This is now the location default; cuts may keep using v2 until they re-time.
