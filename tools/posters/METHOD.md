# METHOD — How the V1 Posters Were Made (and how to make more)

Owner order 2026-11-14: save the little Python scripts and the way the V1
posters were made, so we can make more V1s — and upgrade them.

## What it is

No AI, no photos. One Python script draws every poster with code — flat
shapes only. Circles, triangles, sun rays, stripes, moons, hearts, then a
word at the bottom. Every poster is a little recipe in the script, so the
same design always comes out the same.

- Generator: `make_posters.py` (this folder, verbatim v1)
- Output: 36 posters, `poster_u00.png` … `poster_u35.png`, 600×850 PNG,
  saved in `production/backgrounds/textures/` (Pack One)
- Manifest: `POSTERS.md` (this folder) — design name + inspiration per file
- Library: PIL / Pillow 10.2.0 (`python3 make_posters.py`)
- Fonts: DejaVu Sans Bold
  (`/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`);
  Noto Serif CJK Bold (`/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc`)
  for the Japanese on u35
- Deterministic: every random element uses `random.Random(<fixed seed>)`,
  so re-running the script regenerates byte-identical files.
  Verified 2026-11-14: all 36 regenerated PNGs md5-identical to the originals.

## The helpers (all ImageDraw primitives)

| Helper | What it draws |
|---|---|
| `vgrad(d, top, bot, y0, y1)` | Vertical gradient, one line per row |
| `rays(d, cx, cy, n, c1, c2, r)` | Sunburst / fan of alternating wedges |
| `star(d, x, y, r, col)` | 8-point star polygon |
| `sparkle(d, x, y, s, col)` | 4-point sparkle polygon |
| `heart(d, x, y, s, col)` | Heart from two ellipses + a triangle |
| `moon(d, cx, cy, r, col, bg)` | Crescent moon via two overlapping ellipses |
| `band(d, word, bg, fg, sz)` | Title band at the bottom with centred text |
| `frame(d, col, w)` | Border rectangle |
| `txt(d, x, y, s, t, col, anchor, cjk)` | Text at a size, optionally CJK font |
| `new(bg)` | Fresh 600×850 canvas + draw context |

## The 36 designs

- **u00–u07 — the 8 kept designs.** The 12 existing poster files in
  `production/backgrounds/textures/poster_0..11.png` were only 6 distinct
  templates (seeds 0–5 repeated at 6–11). The 8 kept are those 6 templates
  recreated faithfully, plus 2 motif-extractions from the manga template
  (black-rectangle LOVE LIVE, black-circle NIGHT RUN), each with its own
  layout so all 8 are visually distinct.
- **u08–u35 — 28 new designs.** One function per poster, each drawing one
  motif: crescent + ribbons, energy burst, leaf swirl, spirit flame, spiral,
  bunny face, Dream Girl logo, Quezada point, Janae buckle, Valerie cat,
  diary, skate, Boochie, vinyl, Ozzie, diary page, galaxy, strawberry
  garland, wigs, tablet, flip phone, choker, boots, record shop, skate bowl,
  Quickie Mart, dusk street, title card. See `POSTERS.md` for the full list.

## How to add a new design

1. Write one function `def n_<name>():` that builds a canvas with `new(bg)`,
   draws with the helpers above (or plain `ImageDraw` calls), ends with
   `band(d, "WORD", ...)` and `frame(d)`, and returns the image.
2. Append it to the `NEW` list (order = file number).
3. Run `python3 make_posters.py` — it asserts the total count and writes
   every poster. Add the new row to `POSTERS.md`.
4. Own-eyes check the new poster: reads clean, no garbled text, no
   duplicate of an existing design.

## Rules that bind every design

- Original art only — inspirations evoked, never copied or traced.
- Canon: Valerie's eyes are never drawn (hair covers them), yaeba fangs show
  where her mouth shows; Tammy and Janae are thick and curvaceous, never
  slimmed; skin tone is never lightened.
- Same 600×850 size, same deterministic seeds — a design re-runs to the
  same image forever.

## The upgrade (v2)

`make_posters_v2.py` (this folder) keeps this exact method — same PIL,
same deterministic seeds, same 600×850, no AI, no photos — and adds more
detail: more primitives (curves, arcs, halftone dots, layered gradients,
finer line work, texture/noise, borders), more show motifs, and the title
band treated as design, not just a label. See `PACK-V2.md`.
