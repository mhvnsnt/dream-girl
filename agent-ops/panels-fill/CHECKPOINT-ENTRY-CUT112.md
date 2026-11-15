# CUT 112 — CHECKPOINT ENTRY (P-033, Ozzie, The Phone Screen)

**Status: DONE — gated + pushed, NO MERGE. Owner approval NOT YET.**
Branch `cuts/panels-fill`, HEAD `8713c70` (main commit `8713c70`, 376 files).
Workdir: `~/workspace/_cut112-fill-20261115/` (CHECKPOINT.md, PREPRO.md, GATE-REPORT.md, DIFF-REPORT.md, FRAME-MAP.md, framemap.py, timesheet.csv).
Repo path: `episodes/ep01/cut112-phone-screen/` (376 files, 120 MB).

## Measured (from files)
- 240 unique drawings / 20.0s = **12.00 unique/sec** (floor 12.00, met exactly). 480f, 1920x1080, 24fps.
- Beats: A phone f001–288 (144, twos) · B tilt f289–432 (72, twos) · C face f433–480 (24, twos).
- Holds: 0 (all twos).
- Boundary diff mean 2.19%, median 0.01%, p95 8.09%, max 22.86% at f219. Luminance delta mean 0.38%, max 14.23%.
- 2 pairs >20% (f91 22.63%, f219 22.86%) — grid-boundary reframes, not flashes. Flash PASS (true A-B-A test; zero strobe triples).
- Beat starts: f289 K2 diff 15.59% / lum 10.09% (tilt-start reframe, intended); f433 K3 diff 4.99% / lum 0.46% (clean).
- Audio: phone blips f96–288 on threes (65 blips, synthesized stand-in; peak 0.541, blip-window RMS 0.0856). Voice: NONE (the post is read, not spoken).

## Files (verified by API read-back on the branch)
- `dreamgirl_ep01_cut112_v1.mp4` (SFX) — 12,717,532 B, sha256 e9cd7c7ed41c6f39a8daf6bad3382b537703a1f0cde7287e4f615532d4020b9e, blob 806d9f5a.
- `dreamgirl_ep01_cut112_v1_silent.mp4` — 12,586,346 B, sha256 21af5964ce18b4c74ccfef1d81871938ecb9a3780c949dba43027c379fa816a9. NOT on the branch (repo .gitignore:46 `*_silent.mp4`); lives in the workdir + coordinator worktree.
- `assembly/blips-f96-288.wav` — 3,840,044 B, sha256 e5113b966e7fa245deca1f6b76ca6104a4c2ba20e9949ae92b4a54d8cb0f2250, blob 2cd951bd.
- `cells/a1-phone-1000/a1-phone-1000-r1c1.png` — 232,954 B, blob 949c9eed.
- `keys/media-generation-key-k1-f001-phone-cu-0-7e1f9802-046b-406b-a8f6-56e0bd68a7e0.webp` — 421,824 B, blob b4f54d11.
- SHA256SUMS (root + assembly/) both verify with `sha256sum -c`.

## Gate: PASS, self-grade V3. Weakest phase: TILT + COUNT (stepped tilt, digit drift).
- Keys K1 f001 (1,000), K2 f289 (1,144), K3 f433 (face in phone light, front-on).
- Own-eyes (12-frame contact sheet): phone CU with count ticking (1,000 → 1,048 → 1,075 → 1,109 across viewed frames); tilt phone+chin → face looking down; face forward, grin arriving (f433) and holding wide (f479). No black/frozen frames, no text garbage, no watermark.

## Disclosed defects / carry-overs
1. DIGIT DRIFT (systematic, 7+ grids): generator cannot render a clean sequential 12-number tick — ticks 3–4 numbers, then stalls/duplicates/swaps/scrambles within the right range. Re-rolls do NOT fix it (A6-r2 scrambled worse than A6-v1). Count climbs overall; boundary tops near-monotonic; worst step-backs A3→A13 (1,035→1,030) and A15→K2 (1,153→1,144). Top count is the read. (CUT 106 letter-drift precedent.)
2. STEPPED TILT: no grid ever landed the intermediate "phone half out + face half in" framing. Tilt steps: phone CU → phone+chin (~1.6s hold) → phone+chin closer → face looking down → face forward. Reframing lives in the drawings, never a pan over a still — but it steps, it does not glide.
3. HAND POPS: hand visible in most grids, absent in A1/A3/A4/A8/A9/A13/A14 (screen-only) — vanishes ~1s at A1, ~1.33s at A3+A4, ~1s at A9.
4. FRAMING VARIES grid to grid (phone size/angle, pillarboxing); worst f91 22.63%, f219 22.86%. K1's phone is tilted; A1's is upright (f1→f3 straightens).
5. TABLET CHIBI drifts BLONDE in A3/A4/A5/A10 (tiny in frame).
6. C1 LAUGH: rows 2–3 escalate from grin to open-mouth laugh (tongue visible). Brief said "hold + grin"; the laugh is a stronger delight. C2 settles to a steady wide grin.
7. C2 ANGLE POP: C2 is 3/4 angle vs C1/K3 front-on (reframing at f459).
8. B3 r2c2 (tablet-zoom) EXCLUDED; B5 (16 face-forward cells) NOT slotted (spare).
9. SFX is a SYNTHESIZED stand-in (65 blips); no real phone-blip recording.
10. Horde attempt 1 (K1): SUBMIT HTTP 403 KudosUpfront ("requires 30.92 kudos") — one real attempt, not chased.

## Method notes (for the next lane)
- Crop: even division, 12px inset (gutter-blackness detection FAILED — Ozzie's black clothing makes false gutter bands). Layouts per-grid (rows, cols) from own-eyes viewing: 4x2 grids (A2-v1, A3, A4, A7, A8, A11, A12, A15), 4x4 grids (B2, B5), 3x3 grid (B3). The (3,4)-for-all default is WRONG.
- Assembly: fit-within-1080 on black, 480-frame symlink sequence, ffmpeg libx264 CRF 18, -vsync cfr -r 24, -t 20, NO -shortest.
- Flash check: use the TRUE A-B-A test (diff_check.py).
- Disk quota wall: /home writes fail EDQUOT with 28G free, wall opens in brief gaps. This cut was pushed from a blobless partial clone in /tmp with alternates to the main .git/objects (read-tree to populate the index; no checkout) — the /home worktree index/ref still point at a797626 and must be fast-forwarded to 8713c70 when the wall opens (`git fetch origin cuts/panels-fill` + `git reset --hard origin/cuts/panels-fill` in the panels-fill worktree; the cut dir is already copied there).
- `*_silent.mp4` is gitignored — do not force-add it; the SFX mp4 is the deliverable.
- Next in episode order: CUT 201–204 (P-034–P-037, panels drawn; cuts need production) → CUT 205 (P-038).

## Delivery status
- *** CUT 102 + CUT 103 + CUT 104 + CUT 105 + CUT 106 + CUT 107 + CUT 108 + CUT 109 + CUT 110 + CUT 111 + CUT 112 — ELEVEN cuts gated, pushed, coordinator-verified, NONE delivered to the owner yet. Delivery to the parent for the owner's verdict is the next step. ***
