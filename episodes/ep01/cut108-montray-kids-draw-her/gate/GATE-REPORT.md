# GATE REPORT — CUT 108 (MONTRAY, THE KIDS DRAW HER) — FULL CUT

**Verdict: PASS — Beats A+B+C gated. Tier V3.**
**Date:** 2026-11-15 ~07:20 CT · **Lane:** CUT 108 Beat C follow-up · **Branch:** `cuts/panels-fill`
**Path:** `episodes/ep01/cut108-montray-kids-draw-her/`
**Supersedes:** the A+B PARTIAL gate report (commit `a6da6fa`, 192 drawings, 16.0s) — the partial's numbers and docs are preserved in git history and in the A+B lane workdir (`~/workspace/_cut108-fill-20261114/`). The `dreamgirl_ep01_cut108_ab_v1.mp4` partial is KEPT in the cut dir, not deleted.

## Measured numbers (from the assembled file, never guessed)
| | |
|---|---|
| File | `dreamgirl_ep01_cut108_v1.mp4` |
| Size | 29,026,462 bytes |
| SHA-256 | `48c0af2057bf513757708b774582925b620b1f63c59a3f0c560a1eee7efae2ed` |
| Frames | 480 (ffprobe `nb_read_frames=480`) |
| Duration | 20.000 s |
| Rate | 24/1 fps |
| Unique drawings | **240** (Beat A 144 + Beat B 48 + Beat C 48) |
| Drawings/sec | **12.00** (240 / 20.0 s) |
| Exposure | twos throughout (2f per drawing) |
| Resolution | 1920x1080 (cells 349–410 square, blurred-fill pillarbox, sharp cell 1080x1080 centered) |
| Encode | libx264, yuv420p, crf 18, preset veryfast, `+faststart`; NO `-shortest` (no audio in this cut) |
| Frame-diff check | intra (same drawing, twos hold): max **0.0000%** · boundary (drawing change): min **19.83%**, mean 46.94%, p5 24.10% — 0 of 239 boundary pairs below the 2% bar. Every drawing change is real, measured motion. |
| Beat C boundaries alone | n=47, min **21.56%**, mean 44.24%, max 67.77% — the ECU shimmer is real per-cell change, not near-identical holds. |
| Cut boundaries | A→B (f288→289): **84.4%** · B→C CUT TO ECU (f384→385): **86.98%** — both hard cuts, as staged. |
| Eye check | f001 (Beat A open: Montray grins behind the kids, first crayon circle on the page), f289 (Beat B open: Montray leans in, cap shadowing his eyes, near-complete crayon face with blue hair + necklace + plus mark), f385 (Beat C open: CUT TO ECU crayon Tammy — cross under one eye, pink cheeks, blue loopy hair, bead necklace), f480 (Beat C end) viewed in the assembled frames — clean, no gutter strips, no seams, framing holds. Proof stills in `gate/` (`sample-f001.png`, `sample-f289.png`, `sample-f385.png`, `sample-f480.png`). |

## What is in this cut (f001–480)
- **Beat A f001–288 (144 drawings):** the kids draw. The crayon drawing grows stroke by stroke — first circle → smiley → blue hair/scribble → necklace → pink cheeks → complete face with the plus mark — while Montray watches from behind, big grin. Push-in lives in the drawings: framing tightens grid by grid from wide MS to close-ups on the page (G16/G20).
- **Beat B f289–384 (48 drawings):** Montray leans in, cap shadowing his eyes, grin fading into curiosity — THE ACTING BEAT, delivered on twos (G04 → G15 → G22 → G24 → G30 c11–c12).
- **Beat C f385–480 (48 drawings):** CUT TO ECU of the crayon Tammy — big round eyes, blue hair, tiny cross under one eye, pink cheeks, bead necklace, paper edge to edge, camera locked. The crayon shimmers: texture, grain and line wobble change on every drawing (G35 c04/c08/c12 → G36 → G37 → G38 → G39 → G40 c03/c07/c11, grouped by grid). Montray's line "… everybody?" (VOX-MONTRAY, bright → suddenly quiet) lands on this beat.

## Beat C production record (this lane)
- 8 fresh grids (G33–G40), 96 cells generated via built-in generation (Horde already BLOCKED for this cut: job `ce3ba804-4142-4e1c-91b5-a8ba934c3488` timed out in the A+B lane — one real attempt, per route-switching law; built-in generation is the working route). Fresh prompts, new requests — NOT a re-issue of the barred batch-8 (G25–G28) requests.
- Reference: face-only crop of the completed A+B drawing (`ref-ecu-face2.png`, from G20/c12) — verified finger-free by eye before use.
- Yield: 48 strict cells slotted (G35 3 + G36 9 + G37 12 + G38 12 + G39 9 + G40 3). All 96 cells retained in `grids/` + `grids/cells/`; rejects listed in DIFF-REPORT.md, nothing silently discarded.
- Crop: true-boundary re-crop per grid (never assume uniform pitch). Beat C grids came back at mixed sizes (1792x1344 / 1536x1408 / 1920x1280), so each grid crops to its OWN min-interior square (g33 381, g34 362, g35 396, g36 369, g37 410, g38 410, g39 393, g40 380). G37/G38 needed a uniform-pitch override (gutter detection bloated to 77–94px on white paper and ate the necklaces) — re-cropped 410², verified by eye.
- Family decision (disclosed): Beat C matches the A+B drawing as last seen (G30/c12: PALE face). G33's brown-fill family (8 cells) is banked as spares — a brown fill at the CUT TO would be a continuity break, not shimmer.

## Timing deviation from konte (disclosed, not silent)
Konte puts P-028 on THREES (96f/3 = 32 drawings). Sequential threes would give 192 (f1–384 twos) + 32 = 224 unique = 11.2/sec — BELOW the 12/sec house floor. This pack puts P-028 on TWOS (48 drawings) per the coordinator's ruling: the crayon shimmer is drawn per cell (crayon texture / paper grain / line wobble changes every drawing — the shimmer IS the per-cell change). Full-cut total is 240 unique = 12.00/sec measured.

## Tier: V3 (weakest phase)
- Pre-pro: V3 (gated pack; gaps G1–G8 logged, see CUT-SPEC-108.md §7).
- Genga/douga: V3 (240 generated drawings, eye-gated per cell).
- Line/color: V3 (generation-native; no separate line/color pass — the CUT 101 v4 method).
- BG: V3 (one BG plate, 1632x1408, bowl edge + sketchbook + pink board, amber light — staged, not composited as a separate layer; cells carry their own backgrounds per the generated-way method).
- Satsuei: V4 (measured assembly, 12.00/sec, frame-diff verified, eye-checked).
- Audio: MISSING_CLIP — VOX-MONTRAY voice ref TBD; kid line is CAPTION ONLY (no VOX slot). No audio claimed.

## Captions (verbatim, [PH])
- Kid (CAPTION ONLY, no VOX slot): "we all draw her. everybody does."
- Montray (VOX-MONTRAY, bright → suddenly quiet, f385–480): "… everybody?"

## Disclosures / drift (honest read)
- **Cap colour:** v1 sheet shows a BLACK Champions cap; CUT 102 established a WHITE Champions cap in-cut. This cut follows CUT 102 (white) — gap G6.
- **Crayon drawing's hair** flips blue/pink/black across cells in Beats A+B (work-in-progress crayons); in late cells (G20/G29) the "hair" reads as a blue sunburst halo — childlike, disclosed. Beat C holds BLUE hair throughout, loopy scribbled mass — cells reading as a sunburst halo were FAILED, not slotted (G33 c01–c03, G36 c01/c02, G39 c01/c02/c12, G40 c01/c02).
- **The drawing** appears on one page in some cells and two pages in others (each kid draws a face).
- **Montray's cap** sometimes reads "CHAMPION" (CUT 102 flag F3 carried).
- **The pink board** is visible in the BG plate but in almost no cells (framing is tight on the sketchbook).
- **PASS-WITH-NOTE cells (Beats A+B):** tiny pink/blue crayon smudges on the kids' cheeks (and one tiny blue mark on Montray's jumpsuit, G13 c06) read as kid-mess from drawing, NOT Tammy's mark — accepted, disclosed. A plus/cross mark on a face, blue eye-rings, blue hair on a person, or crayon scribble covering a face is a FAIL (see DIFF-REPORT.md).
- **PASS-WITH-NOTE cells (Beat C):** bead-necklace colours vary across grids — blue (G35/G36), mixed pink/purple/blue (G37), blue/pink (G38), yellow/green/tan/blue (G39), multi-colour (G40) — a kid colouring beads with whatever crayon; cells are ordered grouped by grid so bead colour changes at grid boundaries, never cell to cell. Pink inner ears in G36 rows 1–2 (tiny). G38 c12 right-side hair strands straighter than the family norm (hanging down, not radiating). G40 c03/c07/c11 pink smile accent under the black smile line.
- **Hoodie-colour families never mixed mid-beat:** this cut is the BLUE family throughout. BROWN (G06, 12 cells) and GREY (G07+G08, 24 cells) banked as spares only; BLACK (G05, 0 usable).
- **Horde G01 job** `ce3ba804-4142-4e1c-91b5-a8ba934c3488` (512x512, Nova Anime XL, submitted 2026-11-15 ~05:52 CT) timed out at 150s (queue 241→130, wait 450→275s) — BLOCKED, one real attempt; job left pending, unchecked.
- **Crop notes:** `crop108.py` (Beat C version, staged as `crop108.py`) detects each grid's true gutters (pitch-search, per-grid measured) and crops to the grid's own min-interior square; G37/G38 use a uniform-pitch override. G14's gutters peak at 0.69 white (vs 1.0 elsewhere) — handled by a 0.60 threshold. G11 came back 1920x1280 (not 1792x1344) — handled. G04 has no outer border (panels bleed to edge) — handled. Beat C cell sizes: 349–410 square; A+B cells 400 square; the build script resizes every cell to 1080x1080 at composite.
- **Assembly incidents (this lane):** /tmp is a 512M tmpfs — the first full build died ENOSPC at frame ~399/480; freed /tmp by deleting the A+B lane's STALE intermediates (`/tmp/cut108_ab_frames` 114M + the /tmp ab mp4 copy 23M — the deliverable is staged on the branch, frames reproducible) and my partial frames; the CUT 109 lane's `/tmp/_cut109-fill-20261115` (235M) was left untouched. The second run rendered all 480 frames but ffmpeg's `+faststart` second pass died ENOSPC on /tmp (moov rewrite needs ~2x mp4); re-encoded straight to the workspace mp4 (frames stayed in /tmp) — OK try 1. Lesson recorded in the Beat C checkpoint: encode the mp4 to the workspace, not /tmp.
- **Truncated cell incident (this lane):** `g35/c05.png` was truncated (0 bytes) after a quota-wall crop run rewrote g35 mid-flicker and the skip logic trusted the file count. Found by PIL load-check of all 96 Beat C cells; deleted + re-cropped, verified OK. Lesson: verify every cell loads after any wall-hit run; file count alone is not proof.

## Files in this cut dir
- `dreamgirl_ep01_cut108_v1.mp4` — the full cut (20.0s, 240 drawings)
- `dreamgirl_ep01_cut108_ab_v1.mp4` — the A+B partial (16.0s, kept, not deleted)
- `grids/` — all 38 generated grids (A+B 30 + Beat C 8, webps) + `grids/cells/` (456 cropped PNGs: A+B 360 + Beat C 96)
- `prepro/CUT-SPEC-108.md`, `prepro/timesheet.csv` (pre-pro pack, commit `19d7c71`)
- `gate/GATE-REPORT.md` (this file), `gate/DIFF-REPORT.md`, `gate/FRAME-MAP.md`, `gate/SHA256SUMS`, `gate/timesheet.csv`, `gate/timesheet-ab.csv`, `gate/sample-f001.png`, `gate/sample-f289.png`, `gate/sample-f385.png`, `gate/sample-f480.png`
- `build108.py`, `build108-full.py`, `crop108.py`, `diff108-full.py`, `horde_grid.py`, `horde-jobs.json`, `ref-montray-teacher.png`, `ref-tammy-main.png`, `ref-ecu-face.png`, `ref-ecu-face2.png`, `CHECKPOINT.md`, `CHECKPOINT-BEATC.md`, `media-generation-bg-plate-108-*.webp`
