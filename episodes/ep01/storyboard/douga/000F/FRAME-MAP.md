# CUT 000F — FRAME MAP (P-012, DREAM GIRL title card)

**Cut:** 000F (Opening, cut 6 of 6). **Panel:** P-012. **Duration:** 12.00s, 288 frames, 24fps, 1280x1280.
**Clip:** `cut000f-v1.mp4` (3,586,442 B, sha256 `9e502bb05a69e521fecf265549456157f781b86240847de4fb9c402f5c000bed`).
**Base douga:** `cut000f-base.mp4` (3,698,434 B, sha256 `d0aceb69f00645cd56449ddafe0f13da2a44d0ce85a2f16a49b737557bde9c50`) — 144 drawings, 12.00 dps, before compositing.
**Tier:** V2 (intro). **Method:** grid method (12 grids x 12 cells = 144 drawings, on twos) + post composite of real assets. No interpolation, no RIFE. Generator + ffmpeg only, no Blender.

## Structure (konte P-012)
- **f1–192 (Beat A drift-in + Beat B settle):** collage stickers drift from the frame edges to rest (ease-out), sparkle layer twinkles on twos. Logo holds centre. Manga strip holds at the bottom.
- **f193–288 (Beat C hold + sweep):** stickers at rest, sparkle layer keeps twinkling, light sweep crosses left→right f200–288. Logo holds centre. Ends on the title card.

## The 144 drawings (background douga — pink diary paper + twinkling sparkles/hearts)
Each grid is 4 cols x 3 rows, 12 cells, read left→right, top→bottom. Each cell held 2 frames (on twos).

| Beat | Grids | Cells | Frames | What moves |
|---|---|---|---|---|
| A — drift-in | beata-g1..g4 (48) | beata-g1-01..12 … beata-g4-01..12 | f1–96 | Sparkles/hearts twinkle; stickers drift in (post) |
| B — settle | beatb-g1..g4 (48) | beatb-g1-01..12 … beatb-g4-01..12 | f97–192 | Sparkles settle; stickers finish drifting to rest (post) |
| C — hold + sweep | beatc-g1..g4 (48) | beatc-g1-01..12 … beatc-g4-01..12 | f193–288 | Sparkles keep twinkling; light sweep f200–288 (post) |

Grid files (workdir `grids/`): `media-generation-bg-beata-grid{1..4}-*.webp`, `media-generation-bg-beatb-grid{1..4}-*.webp`, `media-generation-bg-beatc-grid1-retry-*.webp`, `media-generation-bg-beatc-grid{2..4}-*.webp`. All 12 grids gated PASS own-eyes.

## Post composite layers (ffmpeg, `composite_title.py`)
1. **Stickers (real PNGs, `designs/layers-ep1-cover/`):** blue hair-study (02), pink hair-study (03), red hair-study (04), Hello Kitty flip-phone (05). Extracted to trimmed RGBA, 180x180 (phone 140x162). Drift: ease-out `1-(1-min(n,191)/191)^2` from off-frame to rest f1–192, clamped at rest after. Rest: blue (40,40), pink (1060,40), red (1060,880 — above the strip), phone (60,260).
2. **Logo (real lockup, `designs/logo/logo-lockup-v1-pink.png`):** keyed to transparent (soft alpha; bg sample 255,240,246; opaque 10.6%), scaled 700x750, centred (290,265), holds f1–288. NEVER generated in-video.
3. **Manga strip (generated once, gated PASS):** `manga-strip-000f.webp` (2736x912) — Quezada pointing / Ozzie grinning / Montray landing, B&W manga, no text. Scaled 768x256, placed (256,1024), holds f1–288.
4. **Light sweep:** soft vertical white band (max alpha 90), sweeps left→right f200–288 (n 199–287).

## UNUSED (kept, never used)
- `grids/unused/media-generation-beata-grid1-*.webp` — portrait cells (332x634) + teleporting stickers + stray white chibi sticker. FAIL.
- `grids/unused/media-generation-beata-grid2-*.webp` — empty panels + a large blue sticker in the centre. FAIL.
- `grids/unused/media-generation-beata-grid1-retry-*.webp` — layout locked and clean, but stickers already at rest in all 12 panels (no drift). Kept as the layout reference for the stickers' rest positions. PASS-WITH-NOTE (unused).
- `grids/unused/media-generation-beata-grid2-retry-*.webp` — generic chibi/Sanrio-head stickers, NOT Tammy's hair-study portraits (style drift). FAIL.
- `grids/unused/media-generation-bg-beatc-grid1-*.webp` — wrong shape, 4x2 (8 panels) not 4x3. FAIL.
- Deco sticker layer `06-deco.png` — not used as an overlay (the grids already carry the sparkles/hearts).

## Method note (deviation, recorded)
The konte budgets 32 drawings; this build uses 144 drawings at 12 dps on twos per the owner's standing 12-dps floor. The generator holds a locked layout well but cannot animate a sticker drift across 12 panels in one grid (positions barely change panel to panel), so the sticker drift is done in post with the REAL sticker PNGs (exact, smooth, real-source) and the grids carry only the background sparkle douga. The logo, stickers, and strip are real/composited, never generated in-frame. This is the same post-composite principle the brief already sets for the logo.

## Sources
- Konte: `episodes/ep01/storyboard-e-konte-v1.md` §1 CUT 000F (P-012).
- Logo: `designs/logo/logo-lockup-v1-pink.png` (1400x1500 RGB). Cover: `designs/cover-ep1-default.png`.
- Stickers: `designs/layers-ep1-cover/02-sticker-hair-blue.png`, `03-sticker-hair-pink.png`, `04-sticker-hair-red.png`, `05-sticker-flipphone.png`.
- Manga strip refs: `cast-refs/quezada-christopher-1.jpg`, `cast-refs/dion-blackhart-1.jpg`, `cast-refs/montray-brooks-1.jpg`.
