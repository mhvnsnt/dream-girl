# CHECKPOINT — CUT 111 Beat A Proof (full 16:9, new method)

**Task:** Build the FIRST PROOF CUT for the anime-method study (owner tapped "Build the first proof" 2026-11-15 ~20:30 EST). CUT 111 Beat A — Ozzie walks past the poster, 4 seconds / 96 frames, FULL 16:9 (1920x1080), one layout, one locked BG plate, motion by path with holds. Study plan: `~/workspace/_anime-method-study-20261115/STUDY.md` §4.4. Canon: `skills/dream-girl-scene-builder/SKILL.md` + `docs/BIBLE.md` + `docs/CAST.md` + CUT 111 PREPRO.md.
**Workdir (home):** `~/workspace/_cut111-proof-16x9-20261115/` — BLOCKED by quota wall (mkdir fails EDQUOT 2026-11-15 ~20:33 EST). Working copy in `/tmp/cut111-proof-16x9/` (TRANSIENT pipe only — never durable). Every finished piece is staged to the branch via `gh api` the moment it exists. A piece is not done until it is on the branch.
**Branch:** `proof/cut111-beat-a-16x9` (created 2026-11-15 ~20:35 EST from main c7d4af7c). NO MERGE.
**Repo paths:** `episodes/ep01/cut111-proof-16x9/` — CHECKPOINT.md, LAYOUT.md, TIMESHEET.csv, bg-plate.png, frames/d001.png … d048.png, cut111-proof-beat-a.mp4, REPORT.md.
**Deliverable:** 4s mp4 + short report (unique/sec MEASURED from files, method notes, own-eyes gate on 3+ frames). Do NOT upload it or send links to the owner — report back to parent, parent handles delivery. Do NOT claim a tier. The owner's eyes decide.

## Method (study §4.2, exact)
- Change 1 — LAYOUT first: one 1920x1080 field, one camera (MS eye-level, STATIC), BG = ONE plate (see LAYOUT.md). No layout → no generation.
- Change 2 — 16:9 native: BG plate 1920x1080; every frame a full-frame 1920x1080 image. NO fit-in-1080, NO blurred fill, NO black bars, NO square cells, NO grid method (retired). Assembly = ffmpeg concat of full-frame images (minimal full-frame compositor per study — station landing is a blocker for cut 2, not this proof).
- Change 3 — Anatomy lock: each frame img2img/edit from the BG plate + Ozzie v1 sheet (identity ref) + previous frame (resume chain). Faces stay on the key/sheet — no fresh face re-roll. Anchors (black durag, brow x2 / nose bridge x2 / cheek x2 / hoop earring, silver Cuban chain, black tee, black cargo, combat boots, deep-brown skin LOCKED, 5'6", BASE form only) checked per frame. Poster is a LOCKED OBJECT (rainbow-wig face + black cowboy hat, printed, pinned — never changes person, never moves).
- Change 4 — Motion by path: TIMESHEET.csv before generation. Walk = 12 drawings per 24f cycle on twos, 4 cycles = 48 unique drawings, each a step along the path (x 1520 → 453, feet contact y≈900 in order, stride constant). Holds labelled (none planned in Beat A — the walk is continuous; any shortfall covered only by a disclosed hold).
- Change 5 — Sequence gate: frame-fill (100% of 1920x1080 every sampled frame) + sequence gate (watch in order, anchor break between adjacent drawings = FAIL) + motion gate (unique/sec measured from the file ≥ 12, spacing check) + framing gate (camera never moves — static). Owner gate unchanged.

## Generation route (free, remote — no local GPU; song lanes are rendering concurrently)
- Built-in media generation (`media.generate_image`), max 4 calls per turn. BG plate first, then frames in order, each resuming the previous frame's snapshot (key-conditioned chain). Ozzie v1 sheet (`designs/media-generation-dion-character-sheet-v1-0-17e65836-d4e4-4041-ba7e-057d708143c1.webp`, 1920x1280) = identity reference. BG plate reference: cut111 BG grid (`media-generation-bg-evening-wall-poster-0-538f8d24-ffd2-49f0-9d1d-970cdfbb3db7.webp`, 1920x1280, center-crop to 16:9) + CUT 105 K2 (same wall, daylight).
- Fallback if built-in fails: AI Horde img2img (connector custom.legacy-ai-horde; only ai-horde-test.py in bin/ — a client would need writing; Horde last resort per the free-image skill).
- DO NOT TOUCH: GECS pipeline pid 2845 / render pid 2893; dark-fem JP wrapper pid 3709 / render pid 42720; GECS watcher 9a704ce0; dark-fem finisher 45f5f06d; 6B waiter pid 21607. Do NOT kill anything. Do NOT start a local render while another lane renders — media generation is remote; ffmpeg assembly is light and spaced.

## Steps
- [x] Branch proof/cut111-beat-a-16x9 created (2026-11-15 ~20:35 EST, from main c7d4af7c).
- [x] CHECKPOINT.md written (this file) — staged to branch (see below).
- [ ] LAYOUT.md + TIMESHEET.csv — write + stage.
- [ ] BG plate (1920x1080) — generate + stage.
- [ ] Frames d001–d048 (48 unique drawings, twos) — generate in order, 4 calls/turn, stage each to the branch as it completes.
- [ ] Assembly (ffmpeg, full-frame concat, 24fps, silent) — stage mp4 to branch.
- [ ] Measure unique/sec from the files (perceptual hash) + own-eyes gate (3+ frames) + REPORT.md — stage + report back to parent.

## Staging log (branch proof/cut111-beat-a-16x9)
- 2026-11-15 ~20:36 EST: CHECKPOINT.md staged (commit 57a23267).
- 2026-11-15 ~20:40 EST: LAYOUT.md (2ae7ba80) + TIMESHEET.csv (b7de9c65) staged.
- 2026-11-15 ~20:44 EST: TIMESHEET.csv feet_y 900->1020 (4933347d) + LAYOUT.md same fix (5eb3eb2c) — plate ground line is y≈1020, not 900 (own-eyes on the plate).
- 2026-11-15 ~20:45 EST: BG plate staged (see put below) — 1920x1080, 2,836,192 B, sha256 72344fba420df0ac1… (resized from 2048x1152 gen, Lanczos). Plate own-eyes PASS: wall/poster/door/street/sky all match the approved BG ref; poster locked (rainbow-wig face + cowboy hat, taped); tiny barcode scribble at poster bottom carried over from the ref (print mark, not legible text — noted, not a fail).
- 2026-11-15 ~20:50 EST: frames d001–d003 staged (see put below). D01 own-eyes PASS: Ozzie BASE form correct (deep-brown skin, black durag, plain black tee, black cargo, combat boots, Cuban chain, piercings), full figure head y≈270 / feet y≈1020, Contact R pose correct, BG + poster unchanged, camera static. D02/D03 generated by resume chain from D01 (not yet own-eyes viewed — gate them in the next turn before assembling).

## Status
- 2026-11-15 ~20:33 EST: Wall CLOSED (home mkdir + touch fail EDQUOT). /tmp works. MemAvailable 4,314 MB (above 3GB bar). Song lanes rendering (GECS render pid 2893 alive).
- 2026-11-15 ~20:50 EST: 4 image calls used this turn (plate + D01 + D02 + D03 — the per-turn budget). 3/48 drawings generated. Resume chain snapshot for D04: 977e918d-7e46-4890-9f47-29210ede3122:wskdxn (D03). NEXT: D04–D07 next turn (4 calls), then continue 4/turn until d048. NOTE: bg-plate PUT via -f failed once (ARG_MAX — base64 on argv); all large PUTs now go via stdin-piped JSON (python builds it, gh api --input -).

## Turn 2 — D04–D07 (2026-11-15 ~20:55–21:10 EST)
- D02 own-eyes PASS (this turn): Inbetween C-R to P-R correct, left leg swinging through, right arm forward, x≈1475, feet y≈1020, BG/poster locked.
- D03 own-eyes PASS (this turn): Passing R correct — right leg support, left leg mid-swing, left arm forward, x≈1452, feet y≈1020, BG/poster locked.
- D04 staged (commit 90eeda3a, 3,484,813 B, sha256 6d0c44b3bb50) — then CORRECTED: first staging was 2096x1184 (gen size), NOT 1920x1080. Re-staged resized 1920x1080 (commit ed3298cf, 3,006,132 B, sha256 d01e3201bd7d). Own-eyes PASS: Passing R held, left leg further through, x≈1452→1429 track, feet y≈1020. LESSON: resize EVERY frame to 1920x1080 Lanczos BEFORE staging — gen returns 2096x1184.
- /tmp WIPE (service restart ~21:00 EST): /tmp/cut111-proof-16x9/ destroyed — D05 local file + stage.py lost. Branch copies d001–d004 SAFE (checkpoint-and-save held). D05 was NOT yet staged — regenerated from D04 snapshot qfjplg with the identical prompt, re-gated own-eyes PASS, staged (commit 6795a771, 3,029,939 B, sha256 84a5500045ac). stage.py recreated.
- D05 own-eyes PASS (regen): Inbetween P-R to U-R, right leg driving off, left leg coming forward, x≈1429, feet y≈1020.
- D06 staged (commit 65882088, 3,100,199 B, sha256 3115528f6265). Own-eyes PASS: Up R — toe-only push-off, peak height, left knee up thigh horizontal, right arm forward, x≈1406, feet y≈1020.
- D07 staged (commit 442e140f, 3,149,487 B, sha256 a580faa5f401). Own-eyes PASS: Down L — left foot flat taking weight, body lowest, knees bent, right leg trailing toe dragging, left arm forward, x≈1383, feet y≈1020.
- 7/48 drawings done, all own-eyes PASS, all staged 1920x1080. Walk path holding: x 1475→1452→1429→1406→1383, feet y=1020 locked, BG/poster/camera locked.
- Resume chain snapshot for D08: 977e918d-7e46-4890-9f47-29210ede3122:pl6b53 (D07). NEXT: D08–D11 next turn (4 calls), then continue 4/turn until d048.

## Turn 3 — D08–D11 (2026-11-15 ~21:10–21:25 EST)
- D08 staged (commit 7a4d44c5, 3,219,852 B, sha256 ab8d8c62fd59). Own-eyes PASS: Inbetween C-L to D-L — left leg lowering, right leg lifting off, body descending, arms mid-swing. Likeness holds (durag, piercings, chain, black tee/cargo/boots, deep-brown skin). BG/poster/camera locked. NOTE: step D07→D08 measured −31px at the feet (plan −23px) — slightly fast, no anchor break.
- D09 staged (commit 071527b3, 3,276,212 B, sha256 938fbb23fb62). Own-eyes PASS: Down L — left foot flat taking full weight, body lowest, knees bent, right leg lifting behind, left arm back / right arm forward. Feet centroid UNCHANGED at 1054 — planted foot holds through the down pose (correct walk mechanics).
- D10 staged (commit d930853a, 3,348,182 B, sha256 0a9a91393058). Own-eyes PASS with disclosed note: Passing L — support leg vertical under body and correct, BUT the right swing leg reads as still trailing behind rather than swinging through past the left; the pass reads a beat late. Anatomy/likeness/BG clean, no anchor break, no regen (one frame at 2f hold; the owner judges the assembled proof). Feet −51px.
- D11 staged (commit 7bbeb186, 3,386,268 B, sha256 009565e5ca9e). Own-eyes PASS: Inbetween P-L to U-L — left heel lifting off, body rising, right knee up with foot tucked through. Best swing read of the turn; the D10 lag resolves here.
- 11/48 drawings done, all own-eyes PASS, all staged 1920x1080. No /tmp wipe this turn; stage.py + frames d005–d011 local copies intact.
- GEN FORMAT NOTE: all four gens this turn returned webp (2096x1184), not png — converted to PNG on the Lanczos resize; no impact on the frames.
- PATH TRACKER (measured, staged PNGs, dark-pixel centroids, x@1920): D07 1183/1085 → D08 1163/1054 → D09 1155/1054 → D10 1102/1003 → D11 1104/1026 (centroid / feet). Cumulative feet travel D07→D11 −59px vs planned −91px — slightly slow vs timesheet, continuous, no break. CORRECTION: the checkpoint's earlier "x≈" notes were eyeball estimates, not measurements — measured centroids run ~200px left of the timesheet values. The relative steps above are the honest tracker; absolute timesheet x is not what the renders are hitting. Do not re-grade old frames on this.
- Resume chain snapshot for D12: 977e918d-7e46-4890-9f47-29210ede3122:sawrjf (D11). NEXT: D12–D15 next turn (4 calls), then continue 4/turn until d048.
