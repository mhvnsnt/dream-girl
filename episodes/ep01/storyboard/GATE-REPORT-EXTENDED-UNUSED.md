# GATE REPORT — Dream Girl intro EXTENDED CUT (UNUSED version)
Owner order 2026-11-13 ~12:43 CT. Workdir: `~/workspace/_intro-extended-20261113/`
Date: 2026-11-13 ~17:30–17:50 CT (successor lane, resume after watchdog chain).
Status: **GATE PASS — staged to `cuts/intro-assembly`, NO MERGE. Owner judges first.**

## File
- `episodes/ep01/storyboard/dream-girl-intro-EXTENDED-UNUSED.mp4`
- **sha256: `3f425d88048e219fa0f301705c460d8adbbc5511b02c9dae4119a35b4f03b1ab`**
- Size: **125,803,797 B**
- 3959 frames / 164.958 s / 1280x1280 / 24 fps / h264 yuvj420p / no audio
- Encode: retry #4, concat demuxer + libx264 preset fast crf 19 re-encode (encode-retry4b.log, muxing summary present, no ffmpeg process remains).

## Verification (re-done by this lane, not taken on trust)
- ffprobe: 3959f, 164.958008s, 1280x1280, 24/1, h264 — matches plan exactly.
- Full decode: `ffmpeg -i file -f null -` exit 0, no errors.
- sha256 + size recorded above.
- norm/ (17 files) intact; concat.txt correct; frame counts sum to 3959.
- Season One intro untouched: local `dream-girl-intro-v1.mp4` sha256 still
  `a2bab9db09f7de91b33c9fe151428102b1552c9f06ad0f2eb8af82f450f82786` (63,982,325 B);
  its branch blob unchanged in this commit.

## Placement (7 S1 segments in original order, inserts between, no repeats)
1. 000A v6 (288f) · 2. 000B v1 (320f) · 3. TAMMY beats a+b+c (264f) · 4. 000C v3 (275f)
5. JANAE intro v1 (196f) · 6. 000D v1 (432f) · 7. VALERIE 007 r2 clips 1+2+3 (244f)
8. 000E v1 (432f) · 9. MONTRAY skate v3 (288f) · 10. 000F v1 (288f)
11. OZZIE transformation v3 (288f) · 12. JANAE beats2 single (288f) · 13. Poster finale v3 (356f)
Total 3959f / 164.958s (~2:45).

## Own-eyes gate — PASS
- Boundary strip `gate/boundary-sheet.jpg` (32 frames, a/b pairs at all 16 boundaries) read own-eyes:
  all legible approved art, clean cuts, no black/glitch/corrupt frames, no scrambled content.
- Mid-segment strip `gate/mid-sheet.jpg` (17 frames, one per segment) read own-eyes: every segment
  shows its correct content (000A sketch at desk, Quezada zombie, Tammy drawing, vinyl, Janae,
  Valerie rooftop/desk/hallway, Montray skate, title cards, Ozzie, Janae buckle, poster finale).
- Spot frames re-extracted by this lane from the finished file and read own-eyes:
  - f608 (first frame of Tammy beat a) = Tammy, blue hair, back at her desk — **the exact frame
    that exposed the stream-copy scramble (was money bag / Boochie / Terico). Scramble is fixed.**
  - f872 (first frame of 000C v3) = money-bag sketch on pink — 000C's own first frame, correct.
  - f3603 (first frame of poster finale v3) = DREAM GIRL title card on pink, correct.
- NOTE: a concurrent process (not this lane) built the gate sheets + luminance scans at
  ~17:26–17:31 CT without updating the checkpoint; this lane re-verified independently with its
  own spot frames and its own 12fps / 2fps scans below.

## Photosensitivity safety check — PASS (same rules as the S1 v1 gate)
- 12fps luminance scan (1980 frames, 64x64 gray): **ZERO alternating flash trains**
  (no ≥3 consecutive alternating jumps >40/255). Only 7 frames with |Δ|>60, all isolated
  single-frame hard cuts at segment boundaries — worst +110.8 at t=36.33s (Tammy beats → 000C
  boundary, the same cut value the S1 v1 gate recorded: +110.8 at t=36.25s, boundary 5→6).
  Mean luminance 159.0/255. No sustained flashing.
- Red check (2fps color, 330 frames): no red flashing. Worst single-sample saturated-red
  fraction 0.286 at t=16.0s — the red spirit guardian (Ara-mitama) in approved 000B, a static
  image element sustained across samples 28–32 (t=14–16s), not a flash. Second red element:
  Janae's buckle at t=49–50s (Janae intro, approved) — a static held object, not flashing.
  All red is static scene content in already-approved segments; no red alternation anywhere.

## UNUSED marking
- This file IS the UNUSED version: the approved Season One intro (`dream-girl-intro-v1.mp4`,
  99.625s) stays exactly as-is and is NOT replaced, re-cut, or merged by this cut.
- NOT INCLUDED (per checkpoint §1, stays unused): Ozzie v3.1 (owner-rejected 00:25 CT),
  Janae beats2 per-beat clips (repeat of the single), Valerie 007 round 1 (superseded),
  Montray v1/v2 (v3 replaces v1; v2 rejected), Ozzie v1 (not approved), OpenArt intro scenes
  (planning doc only, no clips).

## Staging
- Branch: `cuts/intro-assembly`, new commit on top of `0b58b88` (S1 intro assembly).
- **Clip staging deviation (GitHub hard limit):** the 125,803,797 B clip CANNOT be pushed as a git
  blob — GitHub's pre-receive hook rejects files >100MB (`GH001: Large files detected`,
  push of commit f3e2ca2 rejected 2026-11-13 ~18:00 CT). git-lfs is NOT installed on this VM
  and this repo does not use LFS (the S1 mp4 is a raw blob). Per the workspace's standing
  oversize pattern (Releases), the clip is staged as a **GitHub Release asset** on this repo:
  tag `intro-extended-unused-20261113`, asset `dream-girl-intro-EXTENDED-UNUSED.mp4`,
  download URL `https://github.com/mhvnsnt/dream-girl/releases/download/intro-extended-unused-20261113/dream-girl-intro-EXTENDED-UNUSED.mp4`.
  The branch commit carries this report + the workdir CHECKPOINT.md copy; the release is
  targeted at that commit. Byte-exact verify: release-asset download re-hashed against the
  sha256 above (recorded in workdir CHECKPOINT.md §13).
- NO MERGE, no PR — the owner judges first.
- **Byte-exact verification (done 2026-11-13 ~18:12 CT):** `gh api` read-back of release
  `intro-extended-unused-20261113` — asset size 125,803,797 B, target commit c8f7688.
  Asset downloaded back from the release URL and re-hashed:
  sha256 `3f425d88048e219fa0f301705c460d8adbbc5511b02c9dae4119a35b4f03b1ab` — IDENTICAL
  to the local file. Branch commit c8f7688 (docs) + this verification record commit, both on
  `cuts/intro-assembly` on top of 0b58b88.
