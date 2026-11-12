# DREAM GIRL — Background (美術 / BG) Pipeline v2

Owner mandate (2026-11-11): "make the backgrounds, the scenery, however it's done" — to real anime
industry standard, full production level. This document is the law for the BG lane, alongside
`docs/BIBLE.md`, `docs/ANIME-PRODUCTION-STANDARDS.md`, `docs/production/COLOR-AND-BACKGROUND-STANDARDS.md`
and `docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md`.

Everything here is runnable from a fresh clone (Blender 5.2 + python3 with numpy/Pillow + ffmpeg):

```bash
python3 tools/bg/render_plates.py --all          # every EP01 Part 1 plate (BG + BOOK + preview), INDEX.md, plates.json, SHA256SUMS
python3 tools/bg/render_plates.py 001R           # one cut
python3 tools/bg/build_set.py tammy_room --all-tods   # reusable .blend set(s) per location / time of day
python3 tools/bg/make_sheets.py                  # location design sheets (plan + cameras + TOD boards + palette)
python3 tools/bg/make_sheets.py --color-script   # EP01 Part 1 colour script
python3 tools/comp/build_hybrid_shot.py 001R --move parallax_proof   # 2.5D hybrid comp proof (BG+BOOK+3D char, one camera)
# optional, re-creates the committed donor GLBs from Poly Haven (network):
python3 tools/bg/fetch_donors.py
python3 tools/bg/paint_textures.py               # re-paints clouds / posters / diary paper / signage (deterministic)
```

Blender is found via `$BLENDER`, `../dcc/blender-5.*/blender`, `dcc/…`, `/workspace/dcc/…` or `PATH` (`tools/bg/bgcommon.py`).

---

## 1. How real anime studios make backgrounds (research, with sources)

### 1.1 The department chain (TV + feature)
| Stage | JP term | What it is | DREAM GIRL equivalent |
|---|---|---|---|
| Location design | 美術設定 *bijutsu settei* | Line drawings that fix the structure of every recurring place: architecture, room layout, door/window positions, prop sizes — so any angle reads as the same place. Often from location scouting (ロケハン). | `production/backgrounds/locations/<loc>/` floor plan + camera map, built from `tools/bg/sets.py` |
| Art board | 美術ボード (+ 色変えボード per time of day) | Coloured key paintings that lock palette, light direction, materials, mood; colour design picks character colours *against* these boards. One board per location **and per time of day** (morning, sunset…). | `<loc>_tod_<tod>.jpg` boards + `TOD` palette table in `tools/bg/anime_lib.py` |
| Layout | レイアウト (LO) / 背景原図 BG genzu | The animator's per-cut layout: camera, framing, character placement, perspective; the BG part is copied as the **BG genzu** (order sheet) to the art studio. BOOK parts are marked separately. | `production/backgrounds/cuts.json` (one entry per cut = the BG order: location, TOD, camera preset, plate size incl. overscan, BOOK yes/no, method) |
| BG painting | 背景 / 美術 | Each cut's BG painted from LO + settei + board; checked by the art director (美術監督). | `tools/bg/render_plates.py` → `EP01_<cut>_BG_v002.png` |
| BOOK | ブック | A background element painted on its own sheet and placed **in front of** the character cels (grass, pillars, rocks, multi-layer clouds). Numbered BOOK①②… bottom-up. Abroad it is called an *overlay*. | `EP01_<cut>_BOOK_v002.png` (RGBA), rendered from the set's `BOOK` collection with everything else held out |
| Photography / compositing | 撮影 | Stacks BG → cels → BOOK, moves layers at different speeds (密着マルチ multiplane), adds light (diffusion/bloom), grading, camera work. | `tools/bg/post.py` (grade/bloom/grain/manga/defocus/dark-pole) + `tools/comp/build_hybrid_shot.py` |

Sources:
- J.C.STAFF art department (美術設定 / 美術ボード incl. per-scene 色変えボード / 背景原図 / 2D vs **3D背景: model buildings in 3DCG, place them to the BG genzu, render, retouch in 2D paint**): http://www.jcstaff.co.jp/kaisya/kakubu/bijutsu/bijutsu.htm
- Creative Freaks guide — 背景美術 / 美術設定 / 美術ボード, process steps, 2D vs 3DCG vs combined: https://creativefreaks.net/guide/anime-background-art/
- A-1 Pictures art-dept interview (settei = line drawings of places; BG genzu = "order form" for the BG; time-of-day colour direction): https://a1p.jp/interview/20240305_01/
- Art director Arisa Taira interview (settei = blueprint; art board passed to colour design and BG painters; boards for the room + the key exterior first): https://otonari-anime.com/special/interview03.html
- Studio Ghibli *Tales from Earthsea* production diary #7 (layout → BG transfer → 地塗り base wash → detail; BG on poster paper; BG mostly static, camera/clouds moved in photography): https://www.ghibli.jp/ged_01/30special/000609.html
- BOOK definition (M.S.C glossary: "BG material placed in front of the BG for composition, e.g. grass in front of a character, or clouds layered for depth"; PAN, Follow, T.U/T.B terms): https://msc-jp.biz/material/glossary/words_ALPHABET
- BOOK in practice (cel-era assistant director: BOOK hides foot-slide in Follow shots, BG must be larger than the cel, PAN paper extended in pan direction, flicker limits on fast pans): https://note.com/katsunosuke/n/n195a3e405887
- BG genzu + BOOK marked in cold colours on the layout copy: https://www.planet-es.net/TECHNORA/anime/story009.html
- 密着マルチ (multiplane) literature incl. *スタジオジブリの撮影術* — up to BG + 4 BOOKs; today "background mapping" photography with continuously varying depth is mainstream: https://note.com/multi_slide_2023/n/nd2fdb124d11d
- "BOOK" term explained by a 30-year industry veteran: https://ameblo.jp/mangetsuhakase/entry-11944886521.html

### 1.2 The modern hybrid (3D layout → painted / projected / toon-rendered)
- **CoMix Wave Films (Makoto Shinkai)** — BGs painted in Photoshop from heavy location scouting; 3DCG (3ds Max) used for vehicles, crowds, effects and to *move painted BGs in 3D*; the photography dept composites cels + BG + 3D and adds the signature light: https://www.cwfilms.jp/hr/animation-production.html , https://www.animenewsnetwork.com/feature/2025-04-18/inside-comix-wave-films-the-studio-that-made-your-name/.217914
- **Suzume (2022), CWF CG supervisor** — CG layout decided *first* to lock composition + camera; Ochanomizu buildings: rough CG shapes with the art team's painted windows **camera-mapped (projected)** onto them; CG renders avoid "CG-looking" passes like AO and match hand-painted colour; BG CG delivered split into many layers (roads, houses, poles) so photography can grade each: https://area.autodesk.jp/case/animation/suzume-no-tojimari/
- **ufotable (Demon Slayer)** — 3D layout (3DLO) built from simple models is now mainstream for both art and key animation; BG CG models are textured with the art dept's painted material; *Infinity Castle* rendered almost entirely in 3D with 2D hand-drawn characters, keys sent to the 3D team to lock camera so characters don't slide: https://note.com/morikai33/n/nec657a68642f , https://deadline.com/2025/12/demon-slayer-infinity-castle-yuichi-terao-cinematography-1236651864/ , https://variety.com/2026/artisans/news/demon-slayer-infinity-castle-director-haruo-sotozaki-1236625206/
- **Arc System Works — Guilty Gear Xrd (GDC 2015)** — 3D characters that read 2D: hand-controlled normals, artist-picked lit/shadow colours (not multiplied ambient), inverted-hull outlines with per-vertex width, "kill everything 3D" (no AO, no normal maps): https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf , https://www.youtube.com/watch?v=yhGjCzxJV3E
- **Blender camera projection for anime BGs** — PolyPaint (BlenderNation 2024): project 2D paintings onto 3D blockout for camera moves: https://www.blendernation.com/2024/10/11/creating-anime-backgrounds-in-blender-using-projection-mapping/ ; Blender manual UV Project modifier + its perspective/behind-camera limits: https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/uv_project.html ; POLYCOSM 2D+3D parallax: https://www.blendernation.com/2020/10/11/combining-2d-and-3d-to-create-a-parallax-effect-in-blender/
- **Shinkai-style paint-over technique** (grade toward cyan shadows, repaint sky/clouds, atmospheric haze layer): http://www.mclelun.com/2017/06/painting-makoto-shinkai-style-anime.html

---

## 2. Decision: 2D vs 2.5D vs full 3D backgrounds (owner question t8u)

| Approach | What it is | Who uses it, when (evidence) | Cost / risk |
|---|---|---|---|
| **2D painted** | One painted plate per cut (+ BOOKs), moved only by photography (slide / PAN paper / T.U). | The default for most anime cuts: locked (FIX) shots, pans, slides, close-ups. Ghibli BG workflow; J.C.STAFF "2D背景"; every TV series. | Cheapest per cut; no true parallax beyond BOOK layers. |
| **2.5D (3D blockout → painted/rendered plate → camera-projected onto simple geo)** | 3D layout fixes perspective; the painted plate is projected back onto the layout geometry so a moving camera gets real parallax while the pixels stay painted. | Suzume (camera-map onto CG buildings), CWF "moving painted BG in 3D", J.C.STAFF 3D背景 (render to genzu then 2D retouch), Blender community projection-mapping workflow. Used for push-ins, trucks, short dollies, follow shots. | Medium. Breaks when the camera reveals surfaces the plate never saw (stretching) — limit move size or paint clean plates. |
| **Full 3D toon-rendered BG** | The environment itself is rendered per frame with an anime material/line look. | ufotable Infinity Castle (camera travels through a gravity-less castle), Suzume's opening orbit around ruins, CWF vehicles/crowds; anything where the camera flies, orbits or travels far through space. | Highest; must be art-directed hard to not look CG (no AO, picked colours, painted textures). |

**Rule table (per shot type) — applied to every EP01 Part 1 cut in `production/backgrounds/INDEX.md` (column *BG method*):**

| Shot type (e-konte camera note) | BG method code | Plate |
|---|---|---|
| FIX / locked, or ≤ ~10% T.U/T.B, slow slide | `2D_FIX` | 16:9 plate with overscan (110–120%) |
| PAN / tilt (camera rotates, doesn't travel) | `2D_PAN` | extended PAN paper: 2× wide (lateral) or 2× tall (tilt) |
| Slow drift / truck / push-in where foreground must parallax | `2.5D_MULTIPLANE` | BG plate + BOOK layer(s); in 3D comp the BG is camera-projected onto layout geo (`tools/comp`) |
| Dolly / track THROUGH space, orbit, crane, follow round a subject, crowds or vehicles moving | `3D_REQUIRED` | per-frame render from the 3D set (the set is already toon-shaded); a still plate is only the layout key |
| Paper / diary / title art | `2D_PAINTED` | procedural 2D plate |

**Verdict (confirms the default expectation, with one correction):** most EP01 cuts are 2D/2.5D — 12 of 21
Part 1 plates are `2D_FIX`/`2D_PAN`(+BOOK), 7 are `2.5D_MULTIPLANE`, 1 is `2D_PAINTED`, and only **SC03-BOWL
(the trick run following Montray round the bowl)** is `3D_REQUIRED`. Correction: in this pipeline even
the 2D plates *come from* the 3D sets (3D layout → toon render → 撮影 post), exactly like J.C.STAFF's
"3D背景 then 2D retouch" — so "2D" here means *handled as a flat plate in compositing*, not hand-painted
from nothing. The sets are reusable so any cut can be upgraded to 2.5D/3D later without new art.

---

## 3. Our pipeline (what the code actually does)

```
script / e-konte ─► cuts.json (BG order per cut: loc, TOD, camera preset, plate size, BOOK, method)
                         │
tools/bg/sets.py ─► 3D set per location (SET / BOOK / SKY / GLOW collections, CAM_<cut> presets)
   ▲  anime_lib.py (v002 painted-light materials, sky fill, aerial haze, light shafts; v001 cel+ink for manga cuts)
   │  donors/*.glb (CC0 Poly Haven geometry, re-skinned toon)   textures/*.png (procedurally painted)
                         │
_blender_build.py ─► raw BG pass (BOOK excluded) + raw BOOK pass (all else holdout, RGBA)
                         │
post.py (撮影) ─► expose + Kuwahara brushwork + grade + bloom + grain | manga_bw | defocus | dark_pole
                         │
plates/ep01/<cut>/EP01_<cut>_BG_v002.png, _BOOK_v002.png, _preview.jpg
INDEX.md + plates.json (cut → files, consumed by cut builders) + SHA256SUMS + PROVENANCE.md
```

### 3.1 Anime BG look recipe — v002 "TV BG" look (owner quality bar 2026-11-11)
Owner bar: *professional TV-anime BG quality — painterly detail, real lighting/atmosphere, readable perspective;
not graphic flat shapes, not dark boxy rooms.* v001 (cel ramp + Freestyle ink on every edge) read as graphic
flats, so v002 changes the recipe. What studios actually do, and how the code follows it:

| Studio practice (source) | v002 implementation |
|---|---|
| BG painters paint **light**, not outlines: BGs carry no ink lines; lines belong to the cels. Value + colour temperature do the drawing (美術ボード per time of day). (§1.1 sources; Shinkai paint-over breakdown, mclelun) | `anime_lib._paint_mat`: every surface is a Principled BSDF lit by **real lights** — a warm sun/window key + a coloured sky fill (cool shadow side comes from the sky colour, i.e. picked per TOD), EEVEE ray-traced GI + soft shadows. Freestyle is **off** for colour plates (kept only for the manga B&W opening 000D/000E). |
| Brushwork: flat-brush patches, never CG gradients or photo texture | Two-scale value mottling + warm/cool hue drift + directional brush streak noise in every material, plus **CC0 Poly Haven surface detail** (value-only, `TEXMAP`), then Blender's built-in **anisotropic Kuwahara** compositor node in-render (`_blender_build.paint_compositor`) that turns render noise/gradients/photo detail into flat brush patches with clean edges (filter: https://en.wikipedia.org/wiki/Kuwahara_filter); RGBA BOOK layers get the box-Kuwahara in `post.painterly`. |
| Readable perspective: board-by-board floors, skirting, crown, window/door casings, shelves — the BG layout's perspective lines | `plank_floor`, `wall_x_with_window` (a real opening, so the sun lands on the floor/back wall), `window_dressing` (frame, sill, gathered curtain folds, rod), skirting/crown/door casings, clutter (books, shoes, clothes, lamp donors). |
| Atmosphere is added in 撮影: 透過光/入射光 (light shafts), diffusion, flare; light layers are screen-blended with a gradient falloff from the source; depth info drives BG blur (泉津井陽一 in https://www.filmart.co.jp/pickup/25113/ ; https://mapdate.net/post-0055/ ; diffusion/glow: https://fantasist.org/anime-techniques/e-08/) | `light_shaft`: additive prism from each window along the sun direction, fading with distance and toward its edges (撮影-style 光線, not a volume sim); bloom/diffusion + grain in `post.py`; exteriors get **aerial perspective** (distance haze mixed in the shader by camera distance toward the TOD horizon colour). |
| Distant city/skyline: painted window rhythm, value lifted toward the sky | `toon(..., facade=(glass, cell_w, cell_h))` paints a window grid procedurally on far blocks; foliage = many smooth, lumpy leaf clumps (displaced) instead of faceted icospheres. |
| Exposure set per board, not per light count; one grade per time of day shared by every cut | `post.expose`: per-TOD white point; then the **Dream Girl LUT** `library/dg/DG_<tod>.cube` (our grade + the owner-approved cape-jones 33³ base LUT at a pinned mix). Fill light = CC0 HDRI per TOD, tinted to the board. See `docs/production/LOOK-LIBRARY.md` (required library for all lanes). |

v001 (cel ramp + ink) is still selectable (`--style cel`) and is what the manga B&W cuts use. The v001 plates
remain in git history.

### 3.2 Overscan law
A plate keeps the 1920×1080 frame's pixel density: `plate_px / 1920` multiplies the sensor, so 2304×1296 = 120%
field (e-konte 001R), 3840×1080 = 2× PAN paper, 1920×2160 = 2× tilt paper. The cut's frame is the centred window.

### 3.3 Time-of-day variants
`TOD` table in `anime_lib.py`: morning, day, late_afternoon, golden, evening, night, dark_pole, interior_morning,
interior_night — each has sky top/horizon, sun colour/elevation/azimuth, lit tint, shadow tint, line colour, cloud
set. `build_set.py --list` shows which TODs each location carries.

### 3.4 Labels
All plates are `BLENDER_PLATE` (rendered from repo sets) or `PROCEDURAL_2D_PLATE`. **No `AI_PLATE` exists (v001 or v002).**
Posters in the sets are **STAND-IN generic art** (we do not paint licensed JJK / Naruto / K-pop art); the #BEAUWAY
poster is a graphic stand-in with the face left blank for the character lane.

---

## 4. Hybrid compositing: 2D-look BG + 3D toon characters (owner t6u)

Target = the standard modern anime hybrid: painted / 2D-look BG plates, 3D characters toon-shaded to read 2D
(Tammy rig, branch `rig/tammy-3d-anime`), married in one camera.

How productions do it and what the template does:

| Problem | Industry practice (source) | `tools/comp/build_hybrid_shot.py` |
|---|---|---|
| Parallax on a painted BG | Camera-map the painting onto rough 3D geo (Suzume / CWF; Blender projection mapping) | BG plate projected onto the set's own layout geometry from a **PROJECTOR camera = the plate camera** (per-pixel perspective divide in the shader, so no UV-Project subdivision artefacts); far sky card for empty sky |
| BOOK / foreground | BOOK sheets above the cels, moved faster (密着マルチ) | BOOK plate projected onto the BOOK geometry → true depth-correct parallax; alpha from the plate |
| Lens / perspective match | One CG layout camera drives both BG and character (Suzume CG layout first; ufotable keys matched to 3D camera) | `SHOT_CAM` starts as an exact copy of the plate camera (same lens, sensor, transform); the plate was rendered from that camera, so horizon/vanishing points match by construction |
| Light / colour match | Colour design picks character colours against the art board; CG avoids AO and matches painted colour (Suzume) | Character materials use the **same** `toon()` ramp and TOD lit/shadow tints and the **same sun** as the plate |
| Contact | Animators draw contact shadows (影) under feet | `CONTACT_SHADOW` disc in the TOD shadow hue under the character mark |
| Line | Inverted hull (Guilty Gear Xrd) | Solidify-flip hull outline in the TOD line colour on the character |
| Rig not ready | — | `--rig <file.blend>` links the rig collection (`DG_TAMMY*`); without it a labelled **STAND-IN** figure (Tammy colour locks: royal-blue hair, warm-brown skin, black knit) is used |

Known 2.5D limits (be honest in review): surfaces hidden from the plate camera (behind furniture) smear when the
move reveals them — keep 2.5D moves short, put revealed foreground on BOOK (the BG plate is rendered *without* BOOK
objects, i.e. a clean plate behind them), and promote long moves to `3D_REQUIRED`.

Rebuild commands: `python3 tools/comp/build_hybrid_shot.py 001R` (e-konte move) and
`python3 tools/comp/build_hybrid_shot.py 001R --move parallax_proof` (exaggerated move proving the parallax).

---

## 5. Honest status v1 (see PR description for the per-plate quality read)
- Sets are procedural blockout-to-mid-detail with CC0 donor props; they read as anime BG *layouts / mid-quality BGs*,
  not yet as hand-painted feature-film BGs (no hand paint-over pass; Ito-level linework density only in places).
- Next steps to studio grade: paint-over pass per hero plate (Krita/CSP) on top of these renders, more donor props,
  per-location hand-painted texture sheets, multiple BOOKs per cut, moving cloud BOOK layers.
