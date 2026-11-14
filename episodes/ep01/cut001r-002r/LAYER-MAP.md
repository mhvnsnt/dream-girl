# LAYER MAP — CUT 001R → TRANSITION STYLE ONE → CUT 101 (owner's "002R")

**Stretch:** CUT 001R (4 s) + Transition Style One / Inception Zoom (5 s) + CUT 101 (20 s) = **29 s total**
**Branch:** `cuts/001r-002r-production` — NO MERGE. This lane's home: `episodes/ep01/cut001r-002r/`
**Date:** 2026-11-14. Owner order ~13:39 CT.

## 0. THE NAMING — VERIFIED, NOT ASSUMED

There is **no CUT 002 or CUT 002R in the storyboard** (`episodes/ep01/storyboard-e-konte-v1.md`).
The cut after 001R in story order is **CUT 101 — Quezada, morning, mirror** (§3, Act 1).
The owner's "002R" is the next cut in his words; this lane builds **001R → transition → 101**
and calls the target **CUT 101 (owner's "002R")** everywhere, so nobody hunts for a cut
that does not exist. If the owner renames it, the rename lands here first.

## 1. THE LAYER STACK — BOTTOM TO TOP (satsuei order)

Every cut in the stretch is built from the same stack. A layer is a real directory
of files, not a word in a doc. Nothing is baked into another layer.

| # | Layer | What lives in it | 001R source on disk | 101 source |
|---|---|---|---|---|
| L0 | BG FAR | Poster wall, galaxy-projector stars, window light. Painted plate, 120% overscan for the camera drift. | `production/backgrounds/plates/ep01/001R/EP01_001R_BG_v002.png` (v003 with the poster/plushie fixes, when the room lane lands it — this lane consumes it, never rebuilds it) | Quezada's room plate (EP01 scene lane, `cut101-quezada-morning/`) |
| L1 | BG NEAR | Plush shelf, garland, ribbon — the foreground parallax layer. Moves fastest in the drift. | `production/backgrounds/plates/ep01/001R/EP01_001R_BOOK_v002.png` — verified 2026-11-14: this is NOT a book, it is the near string-light garland (97.4% transparent). It belongs IN FRONT of the character, not behind. | FG bed/pouch (`fg-bed-v2.png` in the production-line lane) |
| L2 | CHARACTER | The character drawings, one file per drawing, numbered. Tammy: C-01–C-46 + H-01–H-02 (48). Quezada: twos across 480 f (240). | 001R douga + composite proof: production-line lane (6B) — this lane does NOT re-render it. The character pass is theirs; this lane consumes it. | `cut101-quezada-morning/` (EP01 scene lane) + Quezada puppet pieces |
| L3 | SECONDARY | Hair/cloth lag pieces — the physics layers (P0–P5 ladder, `docs/research/PHYSICS-LEVELS.md`). Hair is its own layer with its own drawings, counted inside the character total. | H-01 (f33–34), H-02 (f95–96) — hair-back / hair-front mini-cycle | Quezada's dreads (bleached tips trail last), Stand spectral layer |
| L4 | FX | Effects drawings, their own layer, never baked into the character. Petals, sparkles, stars, shimmer, debris. | 001R: 24 petal + 8 sparkle = 32 FX drawings on threes. Stars: static light layer, 1 state held 96 f, NOT counted as drawings. | Stand forming (48 drawings on threes, f289–432); shimmer swell (count TBD — the konte does not number it; this lane counts it when the drawings exist) |
| L5 | FOREGROUND | Anything that crosses IN FRONT of the character: the near garland (L1, placed above the character in the composite), the diary book frame in the transition, the page edge. | BOOK v002 (garland) composited after the body | Mirror frame / bed foreground |
| L6 | GRADE + TITLE | Colour grade, vignette, captions, logo lockup. Composited in POST. The logo is NEVER generated in-video. | Template grade (production-line `v4_comp_template.py`); caption *"oh. you're here."* is a handwritten caption layer, not burnt into a drawing | Same template; VOX-QUEZADA line *"you're early."* |

**Composite order (bottom → top):** L0 BG far → L2 character → L3 secondary → L4 FX →
L1/L5 foreground → L6 grade + title. The production-line template already stacks this
way; this lane's cuts use that template and do not invent a second stack.

## 2. THE TRANSITION'S OWN LAYERS (Transition Style One — Inception Zoom)

The transition is its own cut with its own layers. It is NOT a crossfade and NOT a
hard cut — it is a picture in the diary, hands on the diary, in the picture, inside
the diary.

| # | Layer | What it is | Drawings |
|---|---|---|---|
| T-BG | Diary surface | The desk / surface the diary sits on. Painted plate. | 1 plate (held, camera zooms on it) |
| T-HANDS | Hands on the diary | The hands holding/turning the diary. Drawn on twos at 12 dps in the flip-book phase, then on ones as it comes alive. | Part of the 132 (see DRAWING-COUNTS.md) |
| T-PHOTO | The photograph | The 001R frame AS a photograph inside the diary — Tammy in her room, the end pose (f96). Starts as a still photo, then its Tammy starts to move. | The photo is 1 still; the "coming alive" is fresh drawings of Tammy inside the photo |
| T-CHAR | The photo coming alive | Tammy inside the photograph, redrawn at the ramp (24 → 36 → 48 dps). Her eyes move first, then her head, then the whole photo breathes. | Part of the 132 |
| T-PAGE | The page turn | The paper itself bending and turning — paper on threes, fingers on twos (CUT 106 grammar). | Part of the 132 |
| T-FX | Zoom FX | Petals / sparkles / light as the tier ramps V2 → V3 → V4. | FX layer, counted separately |

## 3. PRE-PRODUCTION / PRODUCTION / POST-PRODUCTION — SEPARATED AND VISIBLE

| Phase | What it is | What must exist before the next phase starts | Gate |
|---|---|---|---|
| PRE | Layout, timing chart (xsheet), layer list, drawing budget, voice refs, camera plan | LAYOUT.md + TIMING-CHART.md + this LAYER-MAP + DRAWING-COUNTS.md, all in the cut dir | Pre-production pack complete — no cut starts production without it (repo rule) |
| PROD | Genga keys, douga drawings per layer, BG plates, FX drawings, physics level per shot | Numbered drawings per layer, own-eyes gated per drawing, likeness locked | Every drawing own-eyes checked; DPS never below 12 undisclosed |
| POST | Composite (satsuei stack §1), grade, sound/VOX, delivery encode | Composite MP4 + contact sheet + drawing-count card | Gate vs the original: never claim a fix without own-eyes comparison |

**What is NOT in this lane:** the 001R douga+composite proof itself (production-line lane,
6B — blink fixed, character pass owed, blocked on the quality-bar render). This lane
consumes that proof when it lands and does not re-render it. The room plate v003
(room-detail lane). The CUT 101 douga (EP01 scene lane). This lane owns the STRETCH:
the layer map, the transition, the hybrid method, the counts, the template.

## 4. WHERE THE FILES LIVE

```
episodes/ep01/cut001r-002r/
  LAYER-MAP.md                  (this file)
  HYBRID-METHOD.md              (AI + draw, and the fade path)
  DRAWING-COUNTS.md             (counts per beat + dps, measured)
  TRANSITION-001R-002R-TIMESHEET.md
  pre/                          (pre-production pack: layout, timing chart, layer list)
  prod/
    001r/                       (references to the 001R proof — not copies)
    transition/                 (transition drawings, per layer T-BG/T-HANDS/T-PHOTO/T-CHAR/T-PAGE/T-FX)
    101/                        (references to the CUT 101 material — not copies)
  post/                         (composite outputs, contact sheets, count cards)
docs/production/PER-SCENE-TEMPLATE.md   (the pack every later scene repeats)
```

**Rule:** plates and proofs are REFERENCED by path, never copied into this cut dir.
A copy is a second truth that drifts. The cut dir holds only what this stretch makes.

## 5. OPEN ITEMS

- Room plate v003 (poster + plushie fixes) — room-detail lane; this lane consumes it.
- 001R character pass + composite — production-line lane 6B; blocked on the quality-bar
  render (chunk 49-72). This lane does not launch Blender renders under that contention.
- Studio Orange / Uzumaki structure research — research lane running
  (`research/STUDIO-STRUCTURE.md`); folds into this map when it lands.
- Transition segment lengths (2 s @12 + 1 s @24 + 1 s @36 + 1 s @48) are the lane's
  proposal — the owner gave the ramp, not the lengths. He confirms or changes them.
