# DG PIECE LIBRARY V001 — MANIFEST

**Owner order 22:12 CT Nov 12:** cut the stuff out of the sheets — ALL the sheets used to make the intro and all the other things — CLEANLY CUT OUT ALONG THE OUTLINES, industry standard wise, FLA style. Make FLA pieces from them.

**Library:** `DG_PIECE_LIBRARY_V001` — **410 pieces, 10 characters**, one graphic symbol per verified cut piece (`DG_<CHARACTER>_<PART>_<VIEW>`). Stage 1920×1280 @24fps, XFL 2.1, white void. Scene 1 holds only a NOTES guide layer — this is a LIBRARY, not a posed puppet; place symbols from the Library.

**Method:** Toon Boom Harmony cutout method — `docs/production/HARMONY-CUTOUT-METHOD.md`, branch `method/harmony-cutout` HEAD `32fb2951`. TEMPLATE → OVERLAY → PIECE → PLACE; one thing per piece, nothing baked in; head bases carry NO baked features. XFL direct authoring reuses the `build_fla.py` pattern from the Animate wire-in lane (`~/workspace/_adobe-animate-wirein-20261112/build_fla.py`) — same DOMDocument / DOMSymbolItem / DOMBitmapItem shapes, same `bin/*.dat` CRC media store. The full single-file library (`DG_PIECE_LIBRARY_V001.fla`, 165,786,868 B, sha256 `dc186aedfa7e54615b66190510b542069e2ca060a0ef274d8ea1cfa5e705af5d`) was the build intermediate; the per-character volumes below are the canonical staged form (rebuildable from `build_fla_library.py` + `split_fla_library.py` in `fla-library/scripts/`).

## Volumes (on branch `cuts/fla-piece-library`, dir `fla-library/`)

| Volume | Symbols | Bytes | sha256 |
|---|---|---|---|
| DG_PIECE_LIBRARY_V001_BOOCHIE.fla | 24 | 2,120,584 | 62e10b9322e78d2452491cae366b07e219903bf4dd8739ac6fcdaa98c69a4761 |
| DG_PIECE_LIBRARY_V001_CUTOUT.fla | 9 | 19,539,596 | 536de97affcf518ebc9eea8557aa9bf9a65d1d7de26c992aea32c4642922e574 |
| DG_PIECE_LIBRARY_V001_FREAKYT.fla | 31 | 2,955,879 | db76d96aace2cd39be555d33c17036e5a5549e3f9423d1f263772c4a29bc2261 |
| DG_PIECE_LIBRARY_V001_JANAE.fla | 64 | 5,953,826 | 2dbfaed296516c4ee0c3bd844512b7670a3d6a0de2aaaaf50151e8898458e9e6 |
| DG_PIECE_LIBRARY_V001_MONTRAY.fla | 24 | 2,328,277 | e66c1a4a52eb0c771cb794afea0fdf022631e16498d3ea2785c9d0fb67185f6a |
| DG_PIECE_LIBRARY_V001_OZZIE.fla | 56 | 18,161,317 | 2b0cb1ec838b9c6bf731ddfe5b2fb40f5fe4eebd5f3e65eeb2992e3ce6f05c78 |
| DG_PIECE_LIBRARY_V001_QUEZADA.fla | 124 | 92,341,799 | eb55e9c49357027b0434632ff1923cb7c1ad321e31fdf38de7fe3e3ff3e2e9ff |
| DG_PIECE_LIBRARY_V001_TAMMY.fla | 68 | 8,265,922 | c20fdce44441131856d3fe6c2070c414a0a6b593abf04506ba59b37559fedd7f |
| DG_PIECE_LIBRARY_V001_TERICO.fla | 7 | 10,892,908 | 28dea600da286b96edfcd48ad00c7cd978890d7ffae7bc83e23cc170f0ec541d |
| DG_PIECE_LIBRARY_V001_VALERIE.fla | 3 | 3,241,959 | dc7fd6736235153caaeaa5332883a13e88872ffea376284f1a281bcc07060b77 |
| **Total** | **410** | **165,802,067** | — |

## Per-character contents

| Character | Pieces | From |
|---|---|---|
| QUEZADA | 124 | v11 (30, all BINARY) + rebuild front (41) + back (15) + TQ (38). v11 body is the current set; rebuild supplies the feature set v11 lacks (eyes ×8, mouths ×10, brows, ears, neck tattoo, pouch, FX guardian glows, HAIR_FRONT). |
| TAMMY | 68 | tammy-2d pieces (66, ALL binary) + 2 whole-figure cutouts (fullbody-v1, tablet-v2). |
| JANAE | 64 | janae-2d pieces + clothing (manifest lists 74; 5 are UNUSED-marked, 5 are belt-buckle prop JPGs — see Gaps). |
| OZZIE | 56 | ozzie-2d bare-body 19 + clothing/form layers 37 (v3 GATE PASS, full-canvas 831×1989 planes). |
| FREAKYT | 31 | freakyt-2d pieces (draw_order + peg + pivot recorded per piece in MANIFEST.json). |
| BOOCHIE | 24 | boochie-2d current clothing: relaxed v3 ×5 + swim v3 ×2 + everyday set ×16 + katana prop. No bare-body pieces exist for Boochie. |
| MONTRAY | 24 | montray-2d bare-action + everyday clothing + v01 head set. |
| TERICO | 7 | terico-2d clothing only (relaxed + swim). No bare-body pieces exist for Terico. |
| CUTOUT | 9 | designs/ whole-figure cutouts (boochie ×2, janae ×2, montray, ozzie, quezada, terico ×2). |
| VALERIE | 3 | **Fresh cuts this lane** — the 3 approved portraits (front / closeup / catpaws), flood-fill outline cut, binary alpha, own-eyes checked on pink. Loose PNGs also staged at `designs/cutout-valerie-{front,closeup,catpaws}.png`. |

## Alpha verification (measured, per piece — full detail in MANIFEST.json)

445 files audited (PIL mode + histogram + distance-transform classification of intermediate-alpha pixels: edge-AA vs soft interior).

| Alpha class | Pieces in library | Meaning |
|---|---|---|
| BINARY | 230 | alpha exactly 0/255 (flood-fill key / clean cut) |
| NEAR-BINARY | 54 | median nonzero alpha ≥253 — soft edge band only, visually opaque |
| EDGE-AA | 3 | intermediate pixels hug the outline only |
| SOFT-EDGE | 89 | generated art with a soft edge band — usable as-is |
| SOFT-INTERIOR | 32 | thin soft-stroke feature art (brows/eyes/mouths/hands) — the alpha IS the art, not a cut defect; + 1 real defect (see G-2) |
| FX-GLOW | 2 | guardian glow FX — translucent by design |

**Honest note on the bar:** the method doc's strict "binary 0/255" holds for 230/410 pieces. The rest are not failed cuts — most are generated pieces whose art is inherently soft-edged (pencil strokes, glows). Thresholding them to binary would destroy the line art. The manifest records the measured class per piece instead of forcing binary.

## Excluded (38 files — NOT in the library, with reason)

- **Mislabeled (verified by eye):** `DG_QUEZADA_FRONT_HAIR_SIDE_L/R.png` — arm/shirt crops, NOT hair. Torso + arm pieces already cover that art. (The v11 HAIR piece itself is clean dreads; the "whole drawn face" note refers to the raw gen webp, not the cut piece.)
- **Blink-cycle strips:** `DG_QUEZADA_FRONT_EYES_BLINK_CYCLE.png`, `DG_QUEZADA_TQ_EYES_BLINK_CYCLE.png` (strips, not single pieces).
- **Composites / contact sheets / debug (no alpha):** 2× v11 contact sheets, freakyt `features-contact-sheet.png`, janae `_debug-head-base-painted-front.png`, 3× `reassembly.png`.
- **UNUSED per lane manifests:** boochie relaxed/swim v1+v2+v4 (21 files), janae unused 5 (brow-L-tq, ear-L/R-front, head-base-tq, nose-tq), freakyt unused (brow_L/R NOT CUT, nose-v1, mouth-*-v1, everyday/*-v1).
- **Translucent prop:** `DG_MONTRAY_PROP_SKATEBOARD_PINK.png` (SOFT-INTERIOR — renders ghostly; standard skateboard piece included instead; pink re-cut owed).
- **Never cut from:** Ozzie v1 (UNUSED), Montray v2 (owner-REJECTED), `valerie-sheet-wip/` (unapproved).

## Fresh cuts this lane (Valerie ×3)

`cut_valerie.py` — PIL/OpenCV flood-fill background key (tol 30, border-connected only so interior light spots like teeth/lacing stay opaque; close 3×3 ×2 to reconnect hair flyaways; largest-component + fill enclosed holes; crop to bbox + 8px). All 3 binary alpha, own-eyes checked composited on Dream Girl pink: clean figures, no background box, no ghosting. Minor: 1–2px light fringe at hair curls (JPEG edge) — Inkscape vector re-cut owed for a hard edge.

## Gaps (recorded, not forced)

- **G-1 Tammy V4 sheet panel-1 cut OWED.** The V4 sheet of record is a scrapbook sheet: the main full-body figure shares edges with the panel border, the tablet crosses into the center text column, background is textured pink paper with tape/doodles. A flood-fill key cannot separate it cleanly; needs an Inkscape vector-path trace (tooling lane's proof-cut method). `tammy-figure-fullbody-v1.png` (NEAR-BINARY) stands as her whole-figure cutout meanwhile.
- **G-2 `cutout-boochie.png` (v1) SOFT-INTERIOR defect.** Figure interior median alpha 221/255 (p10 110) — genuinely translucent, ghosts over any non-black background. Included in the library ONLY flagged RE-CUT OWED (order was to build on the existing cutouts, not redo them). Re-cut from the Boochie v1 sheet needs the Inkscape path.
- **G-3 Terico true bare turnaround OWED** (terico-2d manifest: PARTIAL — clothing sets + sheets + assembly gate landed; no bare-body pieces exist). Boochie likewise has no bare-body pieces.
- **G-4 Janae "profile d45" file not located by name.** d45 = denoise-0.45 generation batch (per Valerie NOTES.md convention); closest on disk are `designs/janae-profile-view-front-v1.webp` + `janae-sheet-profile-v1.jpg`.
- **G-5 Janae belt-buckle props** (`props/janae-prop-buckle-*.jpg` ×5) are JPG prop photos, not cut pieces — need their own cut pass (bank lane).
- **G-6 Montray pink skateboard** re-cut owed (see Excluded).

## Validation (this lane, on this VM)

- All 410 LIBRARY XMLs parse; DOMDocument.xml parses; **every media / bin / include / bitmap-instance reference resolves** (checked in the full .fla and in each of the 10 volumes). 3 bin CRC collisions = byte-identical files sharing one `.dat` (same as `build_fla.py`).
- 26 symbol-name collisions (same basename in two sources, e.g. v11 vs rebuild front) renamed with a `_2` suffix; media bytes verified by sha256 against the manifest source for the colliding pairs.
- **NOT proven (honest limits):** Adobe Animate cannot run on this VM (Windows/macOS only, $20.99/mo, owner's access not established) — no Animate-open verification of any .fla, same as the v001 puppet lane. ffdec 26.4.0 runs but opens SWF, not .fla — it cannot read back a .fla. Inkscape is NOT installed yet (tooling lane installing) — fresh cuts are PIL/OpenCV interim; vector re-cuts owed. The research lane's RESEARCH.md had not landed at build time — this library follows the Harmony method + `build_fla.py` approach; re-check against RESEARCH.md when it lands.

## Scripts (in `fla-library/scripts/`)

- `audit_alpha.py` — PIL alpha audit (mode/size/histogram/binary) over any roots.
- `cut_valerie.py` — fresh Valerie portrait outline cuts.
- `build_fla_library.py` — include set from manifests + classified audit; authors the full `DG_PIECE_LIBRARY_V001.fla`.
- `split_fla_library.py` — splits the full library into the 10 per-character volumes.

## Repro / pull-back

- Lane workdir: `~/workspace/_fla-cutout-bank-20261112/cutout/` (CHECKPOINT.md, MANIFEST.json, MANIFEST.md, scripts, `pieces/` Valerie cuts, `fla/` full .fla + split volumes).
- Every piece's source path is recorded in MANIFEST.json (`src` field) — pull the source from its lane workdir or its `basebody/*` branch; the .fla embeds the media, so the volumes are self-contained.
- Branch: `cuts/fla-piece-library` (no merge, no PR).
