# GATE REPORT — AMV v4.1 (Quezada "ROCKSTARSH!T", true-motion round-2 clips)

**Verdict: PASS.** Deliverable is built, safety-clean on master AND deliverable,
own-eyes gated on 44 frames read from the DELIVERABLE itself, all 10 captions
verified. Staged to `cuts/quezada-reel-230`, NO MERGE. Owner judges first.

## What v4.1 is (vs v4)
Same song, same 150.000s, v1/v2/v3/v4 untouched. v4's new footage was generated
STILLS animated with zoompan — the owner rejected that method outright
(2026-11-14 ~16:38 CT; now standing law NO-STILLS-WITH-PANS-AND-ZOOMS). v4.1
replaces the zoompan stills with the 6 owner-APPROVED round-2 TRUE-MOTION clips
(owner ~17:56 CT: "Yeah those are the ones"), per the updated trim table, with
REAL music-video editing: hard cuts on the onset grid, v4's flash/glitch/sprite
effects language retained, Murakami-esque sprites floating over the new
footage. The round-1 clips (photorealistic, owner-marked UNUSED ~17:16 CT) are
NEVER used in v4.1 or any AMV build; they stay on disk only.

Red-background sections (C / F red-wall beats): per the owner's ~17:59 CT
direction, SOME of the v4 red-background still stays in place — a 12f HELD
PERF-C still at the head of each of the 4 red-wall beats — AND the video runs
too (still + video mixed inside the existing span). The section is NOT extended.
The kept still is HELD (no pan/zoom — the no-zoompans law still stands).

## Deliverable
- `assembly/quezada-amv-v4.1.mp4` — **94,469,942 bytes (94.5MB)**
- sha256 `616b0a6653897cdd23077964599d37cc57bfe0fca3ca925f185b65225a6038ce`
- md5 `bb94158c2d74e42e31b48c3e05187cfe`
- 1280x1280, 24fps, **3600 frames / 150.000s**, H.264 + AAC
- Audio MD5 (coded stream, `ffmpeg -map 0:a -c copy -f md5`):
  `fa41d23dab143bd288692efb277afa85` — **EXACTLY v1's** (and v4's). Audio muxed
  from v1, untouched. Raw-PCM audio MD5 also matches v1 exactly:
  `adee44260957a07bf3a84c74caf273bc`.
- Master (local only, >100MB cap): `assembly/quezada-amv-v4.1-master.mp4`,
  397,419,223 bytes, sha256
  `cd923f4a51e64d95abbdcc8b43804d8c32a6ab2e48b9734cbbe4dbdedfea7be0`,
  3600f verified.
- **86 pieces -> 85 cuts** (v4: 83 pieces / 82 cuts), inside the 60-90 target.
- **New true-motion footage: 1395 frames = 58.12s = 38.75% of runtime**
  (measured from the build PLAN: 30 perf + 1 two-way mirror piece), PLUS 48f
  of held red-wall still (4 x 12f PLAN; measured 11f each in the deliverable —
  see boundary note below). Total new/replaced span: 1443f = 60.12s = 40.08%.

## Round-2 clip gate (concurrence — the report section already stands)
The round-2 gate report was written by the predecessor finisher ~17:31 CT in
`GATE-REPORT-AMV-V4.1-CLIPS.md` (round-2 section). This lane re-read all 18
gate frames own-eyes and CONCURS: **PASS all 6 clips** — 2D anime (cel-shaded,
flat colors, bold outlines), NOT photoreal; real motion (MAD 31.81-53.96 per
the round-2 report file; the clips-report lists 32.88-55.02 — same range,
MAD >5 = clear motion); likeness holds (pale skin, bleached dread tips,
septum ring, full neck tattoo with eye at throat, wisp sides blue LEFT / red
RIGHT, finger marks abstract, eye-print tee with $ pupil + rune marks exactly
as in the gated PERF stills, NO legible words); settings correct (B mirror
room, C/F red wall). Owner-approved ~17:56 CT with the binding trims:
A 0:00-0:08 (192f) - B full 10s (240f) - C full 10s (240f) - D 0:01-0:10 (216f)
- E full 10s (240f) - F 0:02-0:10 (192f). Total usable 1320f of 1440f.
Per-clip unions in the build exactly fill the trims (verified by script check
before the build: OUT-OF-TRIM: none). D needs 245f fresh from a 216f trim, so
one 24f take-return overlap (pD2 d48-95 reuses pD1's d48-71 range) is
unavoidable and is separated in AMV time by pB2+pB3, same class as pD6/pD7/pD8.

## Safety (check_flash.py — WCAG 2.3.1 + Japan broadcast)
| Clip | Frames | Gen/s | Red/s | WCAG | Japan | Verdict |
|---|---|---|---|---|---|---|
| **MASTER (full 3600f)** | 3600 | 1 | 2 | PASS | PASS | **PASS** |
| **DELIVERABLE (full 3600f)** | 3600 | 1 | 1 | PASS | PASS | **PASS** |
Full JSON: `v4.1-work/safety/safety-v41-master.json`,
`safety-v41-deliverable.json`.
- Deliverable: mean luminance 0.2121, peak luminance swing 0.9439, worst 1s
  swing 0.7881 @24.083s, 21 general flashes total max 1/s (worst window
  20.33-21.33s), 7 red flashes total max 1/s (worst window 67.875-68.875s),
  peak saturated red fraction 0.3484 @f1820 (75.833s), max flash area 0.9996
  @f548 (conservative per-pixel-change upper bound, not WCAG area), mean
  frame-to-frame delta 0.0307, longest flash run 0.0s everywhere.
- Master: mean luminance 0.212, 25 general flashes max 1/s (worst window
  15.21-16.21s), 9 red flashes max 2/s (worst window 106.79-107.79s), peak
  saturated red fraction 0.3775 @f1819, max flash area 1.0 @f3141, mean
  frame-to-frame delta 0.0332.
- The deliverable's red rate (1/s) is LOWER than the master's (2/s) — CRF 24
  softened it, the same direction v3/v4 saw.

## Own-eyes gate (44 frames read from the DELIVERABLE)
Frames extracted with ffmpeg `select` (outputs in SORTED frame-number order,
not the order listed — mapping below is the corrected sorted order).
Files: `v4.1-work/gate/v41f_01..44.jpg`.

| # | Frame | Piece | What I saw — verdict |
|---|---|---|---|
| 01 | f216 | pA1 (A jump) | 2D anime jump, arms spread, dreads flying, blue/red wisps, eye-print tee, strap pants, platform boots. PASS |
| 02 | f264 | pA2 (A jump) | Jump continues, likeness held. PASS |
| 03 | f452 | pB1 (B finger-guns) | Mirror room, finger-gun gesture, likeness held. PASS |
| 04 | f849 | pA3 (A + blob/bear) | Jump med, blob + bear sprites floating, legible. PASS |
| 05 | f1289 | pD1 (D crouch) | Low crouch, AMBER grade, likeness held. PASS |
| 06 | f1325 | pB2 (B close) | Finger-gun close, likeness held. PASS |
| 07 | f1361 | pB3 (B + jelly/skull) | Jelly + skull sprites over finger-guns. PASS |
| 08 | f1409 | pD2 (D + bunny) | Crouch point-up, bunny sprite. PASS |
| 09 | f1445 | pB4 (B 2-way MIRROR) | Symmetric mirror split visible, both hands + face fully visible, no seam through the head. PASS |
| 10 | f1524 | pA4 (A + blob) | Jump med, blob sprite. PASS |
| 11 | f1561 | pD3 (D close) | Crouch close, likeness held. PASS |
| 12 | f1596 | pA5 (A + bear/shroom) | Jump, bear + shroom sprites. PASS |
| 13 | f1793 | pD4 (D + skull) | AMBER crouch, skull sprite. PASS |
| 14 | f1841 | pB5 (B + jelly) | AMBER finger-guns, jelly sprite. PASS |
| 15 | f1975 | caption 1 | "Need me in the mosh pit", yellow italic, bottom-center, legible. PASS |
| 16 | f2006 | pD5 (D + blob/bunny) | AMBER crouch, blob + bunny sprites. PASS |
| 17 | f2060 | caption 2 | "Bitch, I'm broke", legible. PASS |
| 18 | f2081 | caption 2 | Same caption, last frame of its span, legible. PASS |
| 19 | f2095 | caption 3 | "I wanna put love in the hill", legible. PASS |
| 20 | f2150 | caption 4 | "I'm gonna take out all your gang", legible. PASS |
| 21 | f2160 | caption 4 | Same caption, legible. PASS |
| 22 | f2195 | caption 5 | "All the gang" over v3 reuse close-up face (s1d2), legible. PASS |
| 23 | f2225 | caption 6 | "Repress, it's a motherfucking gang", legible. PASS |
| 24 | f2230 | caption 6 | Same caption, legible. PASS |
| 25 | f2264 | caption 7 | "Gang, everything I take is on the side", legible. PASS |
| 26 | f2270 | caption 7 | Same caption, legible. PASS |
| 27 | f2330 | caption 8 over hC1 | Caption 8 over the HELD perf-c still — captions draw on held pieces. PASS |
| 28 | f2334 | hC1 held still | PERF-C still, static (identical framing to f2330). PASS |
| 29 | f2350 | caption 9 over pC1 | "I'm down" over red-wall video, legible. PASS |
| 30 | f2362 | pC1 + caption 10 | Red-wall video, caption 10 starts, legible. PASS |
| 31 | f2380 | pC1 + caption 10 | "One day you will see that L. O. J.", legible. PASS |
| 32 | f2412 | pC2 + caption 10 | Red-wall video, caption 10 continues, legible. PASS |
| 33 | f2465 | pA6 (E + bear/blob) | Mirror dance, bear + blob sprites. PASS |
| 34 | f2513 | pD8 (D + bunny/jelly) | Crouch, bunny + jelly sprites. PASS |
| 35 | f2657 | pA7 (E + skull/shroom) | Mirror dance, skull + shroom sprites. PASS |
| 36 | f2687 | hC3 held still | PERF-C still, static. PASS |
| 37 | f2711 | pC3 (C red wall) | Red-wall video; the round-2 gate's C t5 blue-wisp-across-face moment is present here as documented. PASS |
| 38 | f3023 | hC4 held still | PERF-C still, static. PASS |
| 39 | f3049 | pC4 (C red wall) | Red-wall video, likeness held. PASS |
| 40 | f3095 | pC5 (F red wall) | Red-wall video after the F trim (likeness-change first 2s cut), likeness held. PASS |
| 41 | f3175 | hC6 held still | PERF-C still, static. PASS |
| 42 | f3199 | pC6 (F red wall) | Close-up pointing at camera, likeness held. PASS |
| 43 | f3241 | pC7 (F red wall) | Red-wall video, likeness held. PASS |
| 44 | f3285 | pC8 (F red wall) | Red-wall video, likeness held. PASS |

- **Every new-motion piece PASSES the likeness lock**: pale/light skin held,
  bleached/faded dread tips, septum ring, full neck tattoo with eye symbol at
  the throat, branch/twig mark under one eye, eye-print tee, strap pants,
  platform boots. Framing clean: full body / both hands / face in frame.
- **Murakami-esque sprites PASS**: all 6 characters render flat, clean-edged,
  bob + drift reads as floating / kind of 3D, legible at deliverable
  resolution, no flower anywhere.
- **Mirror block PASS**: pB4 symmetric, no seam through the head (v4's fix
  carried into true-motion).
- **Watermark**: small static Dream Girl bunny badge, bottom-right, present on
  all performance pieces.
- **End card**: "ROCKSTARSH!T" on black. No logo card at 0:00 (V2 opens).

## Captions — all 10 verified (yellow italic, bottom-center)
| # | Text | Frames | Checked at |
|---|---|---|---|
| 1 | Need me in the mosh pit | f1961-1998 | f1975 |
| 2 | Bitch, I'm broke | f2053-2082 | f2060, f2081 |
| 3 | I wanna put love in the hill | f2083-2107 | f2095 |
| 4 | I'm gonna take out all your gang | f2143-2185 | f2150, f2160 |
| 5 | All the gang | f2185-2206 | f2195 (over v3 reuse s1d2) |
| 6 | Repress, it's a motherfucking gang | f2206-2262 | f2225, f2230 |
| 7 | Gang, everything I take is on the side | f2263-2279 | f2264, f2270 |
| 8 | Gang, everything I take is on the side | f2316-2340 | f2330, f2334 (over hC1 held still) |
| 9 | I'm down | f2341-2360 | f2350 |
| 10 | One day you will see that L. O. J. | f2361-2417 | f2362, f2380, f2412 |

## Held-still finding (measured, disclosed)
- The 4 held PERF-C stills ARE present and static in the deliverable:
  f2330 vs f2334 (both inside hC1) are visually identical stills — held
  confirmed static mid-piece. Same for hC3 (f2687), hC4 (f3023), hC6 (f3175).
- **1-frame boundary offset at all 4 held heads (measured):** each held piece
  starts 1 frame LATER than PLAN and the preceding piece runs 1 frame longer.
  Deliverable-measured: hC1 f2329-2339 (11f, PLAN f2328-2339), hC3 f2682-2692
  (11f, PLAN f2681-2692), hC4 f3018-3028 (11f, PLAN f3017-3028), hC6
  f3170-3180 (11f, PLAN f3169-3180). Evidence: frame-accurate extraction —
  f2328 = the v3 zoom piece's last frame (close-up face on white), f2329 =
  perf-c still; PIL mean-abs-diff f2328-f2329 = 95.24 vs f2330-f2334 ~ 0;
  f2681-f2692 = 82.88, f3017-f3028 = 76.49, f3169-f3180 = 109.55 (all
  cross-piece diffs, not still-vs-still). The master shows the same +1 at hC1
  (master f2328 AND f2329 are both zoom content — master hC1 starts f2330);
  the deliverable re-encode dropped one frame vs the master before f2329.
  Net effect on the deliverable: 42ms. No content, caption, span, or total is
  affected — total stays exactly 3600f, all pieces in order, all captions on
  time. Cause: concat/mux timestamp rounding on the stream-copy concat (v3's
  exact pattern). The edit map records the measured boundaries. Held-check
  frames: `v4.1-work/gate/held-check/` (s_01..s_09, f*.png, m_01..m_06,
  d_01..d_02).
- The freeze f2278-2279 from v4 is dropped in v4.1 (clip runs through; pD7
  31f absorbs it — 29f in v4 + 2f freeze).

## Disclosed defects (honest list — nothing hidden)
1. **"$" glyph inside the eye-print pupil** on B/C/D/F — clearest on C (all
   three gate frames) and F (pupil + small $ above the eye + $ glyphs in the
   print below at t9). It is IN the gated PERF stills themselves, so the clips
   faithfully reproduce the approved print; the owner did not flag it when
   approving the clips. The owner judges.
2. **Gothic letter-like flourishes under the eye print** on B/E — E t1/t9 read
   as stylized "LMA"-like gothic letters under the eye; part of the print
   design, not legible words. The owner judges.
3. **Face marks on both cheeks in places** (canon is a thin twig under ONE
   eye): A t5 red cross on forehead + mark under left eye; B t1/t9 branch
   marks both cheeks; C t9 small crosses; D t5/t9 small marks; E t9 cross
   marks; F t5/t9 cross/star marks. The PERF stills also carry small marks on
   both cheeks. The owner judges.
4. **Blue wisp crossing the face at C t=5s** — obscures the left half of the
   face for ~0.5s; transient, reads as atmosphere in motion; confirmed present
   in the deliverable at pC3 (f2711). Disclosed at the round-2 gate.
5. **Background poster gibberish text on B** ("RUNTOR ROOM", "MUTOR ROOM") —
   wall-poster text, same class as v4's posters, not tee text.
6. **Finger marks are abstract** (not letters) on all 6 — the v4 defect 1 fix
   holds. **Wisp sides are canon** (blue LEFT / red RIGHT wherever both show)
   — the v4 defect 2 fix holds.
7. **D take-return overlap**: pD2 reuses clip-D frames d48-71 (24f) already
   used by pD1; unavoidable (D needs 245f fresh from a 216f trim), separated
   in AMV time by pB2+pB3. Same class as the pD6/pD7/pD8 take-returns.
8. **1-frame held-still boundary offset** — see the finding above. 42ms,
   invisible in playback, spans unchanged.
9. **Round-1 clips NOT used** (owner-marked UNUSED, photorealistic) — they
   stay on disk in `v4.1-work/clips/` and are never used in any AMV build
   unless he orders it.

## Build deviations (what changed from the first plan, and why)
1. **Duplicate finisher lane**: a second successor lane (same brief, spawned
   ~18:20 CT) reworked `build_v41.py` to the owner trims and launched a build
   ~18:25 CT; its build process was dead when this lane checked (no process
   alive), leaving pA1/pA2/pB1 on disk. This lane resumed from THAT lane's
   checkpoint (resume, never restart), reused its verified pieces
   (pA1/pA2/pB1 ffprobe-verified 48/48/55f, matching the new PLAN), and
   relaunched the build 2026-11-14 ~18:35 CT. Flagged to the parent.
2. **Disk quota wall**: the script's deliverable encode died at 35.7MB ("Disk
   quota exceeded", disk 121-122G/150G, 82% — the flickering quota wall;
   filesystem still showed ~28G avail). Retry loop (6 attempts, 90s apart,
   same ffmpeg CRF 24 command): attempt 1 failed instantly on open; attempt 2
   SUCCEEDED 2026-11-15 01:47 UTC. No files deleted to make room; failed
   partials were overwritten by ffmpeg `-y` on retry. Disk later read 117G
   (79%). v1/v2/v3/v4 files were never touched.
3. **Two service/runtime restarts** during this session: the build process
   survived the first; the first master safety run and the /tmp held-check
   PNGs were lost to restarts and were re-run/redone (safety re-run
   succeeded; held-check redone into `gate/held-check/`).
4. **Effects layering is a follow-up, not part of this build**: the Shorts
   study doc was NOT ready at build start (checkpoint had interim own-eyes
   reads for videos 1-5 only, no AMV effects doc yet) — per the checkpoint's
   own fallback, clip replacement first, effects layered as the study lands.
   v4's existing effects language (flash fl1-fl6, glitch g1-g6, sprites) is
   retained in this build.

## Files
- Deliverable: `assembly/quezada-amv-v4.1.mp4` (staged)
- Master (local only): `assembly/quezada-amv-v4.1-master.mp4`
- This report + `EDIT-MAP-AMV-V4.1.md` (staged)
- Build: `v4.1-work/build_v41.py` (+ `build-v41-run2.log`, `captions/`,
  `safety/`, `gate/`, `CHECKPOINT.md`, `GATE-REPORT-AMV-V4.1-CLIPS.md`)
- Round-2 clips (gated): `v4.1-work/v4.1-round2/clips/` + `gate/` +
  `v4.1-round2/GATE-REPORT-AMV-V4.1-ROUND2-CLIPS.md`

## Carry-forward (owner calls, NOT decided here)
1. Watermark stays per the v3 brief.
2. No logo card at 0:00 — logo only as end card.
3. Shorts-study effects layering (cuts, transitions, screen effects, visual
   overlays from the study doc when it lands) is a follow-up pass, not this
   build.
4. Round-1 clips stay UNUSED unless the owner orders otherwise.
