# GATE REPORT — CUT 108 (MONTRAY, THE KIDS DRAW HER) — PARTIAL

**Verdict: PARTIAL PASS — Beats A+B gated. Beat C BLOCKED (see §7). Tier V3.**
**Date:** 2026-11-15 ~06:30 CT · **Lane:** CUT 108 fill · **Branch:** `cuts/panels-fill`
**Path:** `episodes/ep01/cut108-montray-kids-draw-her/`

## Measured numbers (from the assembled file, never guessed)
| | |
|---|---|
| File | `dreamgirl_ep01_cut108_ab_v1.mp4` |
| Size | 23,579,583 bytes |
| SHA-256 | `a8a663bad7dbafcbb34b67d99945c9ef25deb39074bd27a5c5784cbcd4839154` |
| Frames | 384 (ffprobe `nb_read_frames=384`) |
| Duration | 16.000 s |
| Rate | 24/1 fps |
| Unique drawings | **192** (Beat A 144 + Beat B 48) |
| Drawings/sec | **12.00** (192 / 16.0 s) |
| Exposure | twos throughout (2f per drawing) |
| Resolution | 1920x1080 (400x400 cells, blurred-fill pillarbox, sharp cell 1080x1080 centered) |
| Encode | libx264, yuv420p, crf 18, preset veryfast, `+faststart`; NO `-shortest` (no audio in this cut) |
| Frame-diff check | intra (same drawing, twos hold): max **0.0000%** · boundary (drawing change): min **21.9%**, mean 51.0%, p5 26.3% — 0 of 191 boundary pairs below the 2% bar. Every drawing change is real, measured motion. |
| Eye check | f001 (Beat A open: Montray grins behind the kids, first crayon circle on the page) and f289 (Beat B open: Montray leans in, cap shadowing his eyes, near-complete crayon face with blue hair + necklace + plus mark) viewed in the assembled frames — clean, no gutter strips, no seams, framing holds. Proof stills in `gate/` (`sample-f001.png`, `sample-f289.png`). |

## What is in this cut (Beats A+B, f001–384)
- **Beat A f001–288 (144 drawings):** the kids draw. The crayon drawing grows stroke by stroke — first circle → smiley → blue hair/scribble → necklace → pink cheeks → complete face with the plus mark — while Montray watches from behind, big grin. Push-in lives in the drawings: framing tightens grid by grid from wide MS to close-ups on the page (G16/G20).
- **Beat B f289–384 (48 drawings):** Montray leans in, cap shadowing his eyes, grin fading into curiosity — THE ACTING BEAT, delivered on twos (G04 → G15 → G22 → G24 → G30 c11–c12).

## What is NOT in this cut — Beat C BLOCKED (G9)
- **Beat C (P-028 ECU, f385–480, 48 drawings) is 0/48 and UNPRODUCED.** Batch 8 (grids G25–G28, ECU crayon Tammy) all failed on output write (`output_write_failed`, disk quota wall flicker, 2026-11-15 ~06:20 CT) — no G25–G28 files exist on disk. The runtime then barred re-issuing those requests, including with changed arguments or through another tool/endpoint; independent requests remain allowed. The brief's prescribed recovery (fresh request with `output_dir` = workdir root) conflicts with that developer bar, and the developer instruction wins — so no ECU re-issue was made in this lane, including the G27 grid that never executed. **The full 480f / 240-drawing / 20.0s cut needs Beat C from a coordinator-authorized follow-up** (fresh Beat C generation task, Horde attempt, or another route — the coordinator's call). The partial is 16.0s, not 20.0s.
- The grin-fade acting beat (f385–480 per konte) is NOT in this partial: its payoff (Montray's line "… everybody?") lands over the ECU in the full cut. Beat B (f289–384) carries the lean-in + grin fading into curiosity; the final quiet turn waits on Beat C.

## Timing deviation from konte (disclosed, not silent)
Konte puts P-028 on THREES (96f/3 = 32 drawings). Sequential threes would give 192 (f1–384 twos) + 32 = 224 unique = 11.2/sec — BELOW the 12/sec house floor. This pack puts P-028 on TWOS (48 drawings) when Beat C is produced: the crayon shimmer is drawn per cell (crayon texture / paper grain / line wobble changes every drawing — the shimmer IS the per-cell change). Full-cut target stays 240 unique = 12.00/sec. If the coordinator rules threes stand, the full cut re-tiles at 224 and the tier drops — disclosed here in advance.

## Tier: V3 (weakest phase)
- Pre-pro: V3 (gated pack; gaps G1–G8 logged, see CUT-SPEC-108.md §7).
- Genga/douga: V3 (192 generated drawings, eye-gated per cell; Beat C missing).
- Line/color: V3 (generation-native; no separate line/color pass — the CUT 101 v4 method).
- BG: V3 (one BG plate, 1632x1408, bowl edge + sketchbook + pink board, amber light — staged, not composited as a separate layer; cells carry their own backgrounds per the generated-way method).
- Satsuei: V4 (measured assembly, 12.00/sec, frame-diff verified, eye-checked).
- Audio: MISSING_CLIP — VOX-MONTRAY voice ref TBD; kid line is CAPTION ONLY (no VOX slot). No audio claimed.

## Captions (verbatim, [PH])
- Kid (CAPTION ONLY, no VOX slot): "we all draw her. everybody does."
- Montray (VOX-MONTRAY, bright → suddenly quiet, f385–480 — in the full cut): "… everybody?"

## Disclosures / drift (honest read)
- **Cap colour:** v1 sheet shows a BLACK Champions cap; CUT 102 established a WHITE Champions cap in-cut. This cut follows CUT 102 (white) — gap G6.
- **Crayon drawing's hair** flips blue/pink/black across cells (work-in-progress crayons); in late cells (G20/G29) the "hair" reads as a blue sunburst halo — childlike, disclosed.
- **The drawing** appears on one page in some cells and two pages in others (each kid draws a face).
- **Montray's cap** sometimes reads "CHAMPION" (CUT 102 flag F3 carried).
- **The pink board** is visible in the BG plate but in almost no cells (framing is tight on the sketchbook).
- **PASS-WITH-NOTE cells:** tiny pink/blue crayon smudges on the kids' cheeks (and one tiny blue mark on Montray's jumpsuit, G13 c06) read as kid-mess from drawing, NOT Tammy's mark — accepted, disclosed. A plus/cross mark on a face, blue eye-rings, blue hair on a person, or crayon scribble covering a face is a FAIL (see DIFF-REPORT.md).
- **Hoodie-colour families never mixed mid-beat:** this cut is the BLUE family throughout. BROWN (G06, 12 cells) and GREY (G07+G08, 24 cells) banked as spares only; BLACK (G05, 0 usable).
- **Horde G01 job** `ce3ba804-4142-4e1c-91b5-a8ba934c3488` (512x512, Nova Anime XL, submitted 2026-11-15 ~05:52 CT) timed out at 150s (queue 241→130, wait 450→275s) — BLOCKED, one real attempt; job left pending, unchecked (surplus now that Beat A closed without it).
- **G27 ECU grid never executed** (deferred-schema in the failed batch) — same bar as §7.
- **Crop notes:** `crop108.py` detects each grid's true gutters (pitch-search, per-grid measured). G14's gutters peak at 0.69 white (vs 1.0 elsewhere) — handled by a 0.60 threshold. G11 came back 1920x1280 (not 1792x1344) — handled; all cells uniform 400x400 center-crop (min interior across grids: 419x403). G04 has no outer border (panels bleed to edge) — handled.
- **Assembly detour:** the first workspace assembly run hit the quota wall (Errno 122) at 15/384 JPEG stills; frames + mp4 were rendered in /tmp per the brief and the finished mp4 moved into the workdir once the wall cleared (write test OK 06:24 CT). The mp4 in the workdir is the /tmp render, byte-identical (sha256 above).

## Files in this cut dir
- `dreamgirl_ep01_cut108_ab_v1.mp4` — the partial cut (16.0s)
- `grids/` — all 30 generated grids (webps + sidecars) + `grids/cells/` (360 cropped 400x400 PNGs)
- `prepro/CUT-SPEC-108.md`, `prepro/timesheet.csv` (pre-pro pack, commit `19d7c71`)
- `gate/GATE-REPORT.md` (this file), `gate/DIFF-REPORT.md`, `gate/FRAME-MAP.md`, `gate/SHA256SUMS`, `gate/timesheet-ab.csv`, `gate/sample-f001.png`, `gate/sample-f289.png`
- `crop108.py`, `build108.py`, `horde_grid.py`, `horde-jobs.json`, `ref-montray-teacher.png`, `ref-tammy-main.png`, `media-generation-bg-plate-108-*.webp`
