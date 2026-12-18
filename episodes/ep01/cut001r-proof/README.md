# CUT 001R — Tammy in her room (EP01)

**Current version: v9 (2026-12-18) — her soft smile as her eyes land on camera; every beat on the douga order drawn.** `dreamgirl_ep01_cut001r_v9_picture.mp4`
(no audio, 96f, 4.000 s, 24 fps, 1920x1080, 7,316,348 B, sha256 `7977d76db74e08c1aa7e5b18c381c5c35e0c42a326c4c39827d1a3db7bc9a4a8`)

Why v9: the script keeps CUT 001R silent with "the mouth in the neutral -> soft-smile set". Her approved mouth
holds to f61; then her own lips turn up at the corners by 3 px by f72 and hold (`tools/douga/mouth_redraw.py`,
`layers/character_mouth/`). The composite uses `--body-seq layers/character_mouth`. Everything else is v8.

v8 (2026-12-18): she breathes: `dreamgirl_ep01_cut001r_v8_picture.mp4`
(no audio, 96f, 4.000 s, 24 fps, 1920x1080, 7,315,091 B, sha256 `b63388dfef48479566d1b484c86e752456bd6978597b4158987499d47095d62e`)

Why v8: her shoulder line and the top fold of her sweater are redrawn on every frame at the breath height
(`tools/douga/breath_redraw.py`, `layers/character_breath/`), on the same 48-frame curve as her hair. The
composite uses `--body-seq layers/character_breath`. Everything else is v7.

v7 (2026-12-18): her painted head kept, eyes travel, bigger shelf figures: `dreamgirl_ep01_cut001r_v7_picture.mp4`
(no audio, 96f, 4.000 s, 24 fps, 1920x1080, 7,311,859 B, sha256 `f758c37b8358a53917dea3b337033ea3932356c04b0ecb2f78d3a2876220ae13`)

Why v7: v6 re-filled all of her hair, crown and bangs included, with flat colours (my mistake: I checked only
the moving tips). v7 keeps her locked painted head above the shoulder line and redraws only the lengths that
move; the douga gate's HEAD GUARD now fails any frame whose head differs from her locked art. Her eyes are
drawn at each gaze position (`tools/douga/gaze_redraw.py`, `layers/character_gaze/`): toward the tablet until
f48, travelling to camera f49–f61, landing on her approved drawing. The three small figures on her shelf were
scaled up (`tools/bg/tammy_items.py` SCALE) and plates 000D, 000E, 001R re-rendered. The composite uses
`--body-seq layers/character_gaze`; blink redrawn into `blink_v5/`; every gate passes.

v6 (kept for the record): `dreamgirl_ep01_cut001r_v6_picture.mp4`
(no audio, 96f, 4.000 s, 24 fps, 1920x1080, 7,548,788 B, sha256 `3a75ac22d1cfd741f1ee181893e62f3326acef87d01bf40df769060689f0fdd6`)

Why v6: the owner ordered the 89 missing drawings made with the repo's own tools (no animator, no hand
drawing) and the repeated snowman plushies replaced with the real items from her photos. Her hair is traced
on every puppet frame and drawn fresh on a follow-through and breath curve (`tools/douga/douga_redraw.py`,
`douga.json`, `layers/character_douga/`; method in `docs/production/DOUGA-METHOD.md`); the face and body are
untouched. The frame map now reads 96 drawing changes in 96 frames (24/s); `tools/douga/douga_gate.py` proves
each one (`DIFF-REPORT.md`, `contact-sheet-douga.jpg`). The plate was re-rendered with her 16 real items
(`production/backgrounds/textures/ROOM-ITEMS.json`), `layers/book/` rebuilt from the new BOOK plate, the cut
re-composited, and the blink redrawn into `blink_v5/` (gate PASS). Still owed: gaze travel f49–f61, body and
shoulder breath redraw, mouth.

v5 (2026-12-18) — every poster on the wall is different. `dreamgirl_ep01_cut001r_v5_picture.mp4`
(no audio, 96f, 4.000 s, 24 fps, 1920x1080, 6,289,070 B, sha256 `5eead3efe4227ef028c08bb343b6a031d9ba208ff6a7561c1bc2419140939e3f`)
= `comp_frames/` f1–f72 and f89–f96 + `blink_v4/` f73–f88.

Why v5: the owner said the background had "too many repeated" posters. The old wall put 6 designs on 37
slots. The room plate was re-rendered with 37 different posters from the wall registry
(`production/backgrounds/textures/POSTER-WALLS.json`, gate `tools/posters/wall_gate.py`), `layers/bg_001r_1920.png`
re-made from it, all 96 frames re-composited and the blink redrawn on the new frames (blink gate PASS,
`evidence/blink-check-current.txt`). Animation is unchanged: still 7 drawings in 96 frames (1.75/s), 89
short of 24/s, see `DOUGA-ORDER.md`. How every step was done: `docs/production/HOW-WE-MADE-IT.md`.

v4 (2026-12-14, blink redrawn): `dreamgirl_ep01_cut001r_v4_picture.mp4`, 6,036,147 B, sha256
`5df05aec65d0b31a165bbd553c9a314ba083a55adc397a23397bda6d835ecfff` (old poster wall).

Why v4: the owner saw that in v3 the blink "didn't fully cover the eyes ... It didn't come from above her
eyelashes". Measured: in every v3 blink frame the top lash line never moved (0–2% of the way down) and
about 24% of the left eye still showed while "closed". In v4 the top lash line comes down from above
(28% → 55% → closed → 55% → 28%, on twos) and the closed frames show 0% of the left eye and 1–2% of the
right. Records: `evidence/blink-check-v3.txt` (FAIL) and `evidence/blink-check-v4.txt` (PASS). Tools and
method: `tools/cuts/cut001r_blink/` (run `check_blink.py` before showing any blink).

---

## v3 (landed on main 2026-12-14, superseded by v4 for the blink)

**What this is:** Episode 1, CUT 001R. Tammy holds the tablet in the pink diary room,
her eyes travel to camera (arrives f61), she blinks (closed f77–84, f80 fully closed),
and holds the end pose (f96). 4.000 s, 96 frames, 24 fps, 1920x1080.

## Files
| File | What |
|---|---|
| `dreamgirl_ep01_cut001r_v3_picture.mp4` | Picture master, no audio. Encoded 2026-12-14 from `comp_frames/` (libx264 crf 14, yuv420p). 96 frames, 4.000 s, 6,037,216 B, sha256 `80452e77bc86066bbeb77e87961fc322f70844ca0e387abd8b1b94e255f895bd`. |
| `dreamgirl_ep01_cut001r_proof_TEMP.mp4` | The 2026-11-23 v3 proof encode with the TEMP audio bed (labelled TEMP; no voice exists). sha256 `ed1fd0bc…c1557`. |
| `comp_frames/comp_0001-0096.png` | Final composited frames (v3, chestline fix + blink fix). |
| `layers/` | Character, FX, FX-merged and book layer sequences + BG and stars plates. |
| `evidence/run-v3-gates/` | v3 gate claims, gate record, timing record, manifest. |
| `GATE-REPORT.md` | Run 69 report (superseded by v3; kept as the record of the composite bug and its fix). |
| `COMPOSITE-DRIVER.sh` | How the passes + composite + encode were run. |

Composite template: `tools/comp/v4_comp_template.py`. Timing checker: `docs/production/tooling/timing_check.py`.

## Where it came from
Built on branch `tools/production-line-v4` (tip 7bd5ac7, 2026-11-23). Landed onto main
2026-12-14 on the owner's order to finish the cut and merge every finished piece into main.
Only this cut (and the tools it names) was brought over; the rest of that branch was not merged here.

## Checks re-run 2026-12-14 on main's copy
- ffprobe: 1920x1080, 24/1, 96 frames read, 4.000 s (both mp4s).
- Own eyes: f49 eyes to the side, f61 eyes on camera, f80 eyes closed (no iris), f96 end pose;
  skin tone held, necklace / choker / crosses / tablet present in every frame checked.
- Flash check (luma, 96 frames): largest frame-to-frame mean-luma change 0.02%, no frame over 10%.
  (`check_flash.py` is not in this repo; the 2026-11-23 run of it on the TEMP encode passed WCAG 2.3.1 + Japan broadcast.)

## Honest gaps (unchanged from the v3 gate claims)
- **Drawings per second:** 4.75 effective dps against the 12 dps scene floor. It is a held
  acting beat (look + blink); the character is a 2D puppet on twos. Reaching the floor needs
  new hand-made in-betweens (a douga lane), not interpolation.
- **Audio:** no voice (VOX-TAMMY missing). The only audio is the TEMP bed.
- **Hair edge:** a pale cut-out edge shows around the hair against the background.
- **Tooling gaps:** `QC-AUDIT-CHECKLIST.json` and a likeness-run script do not exist in this repo.

Visual embargo still applies: do not post any of these frames or videos publicly.
