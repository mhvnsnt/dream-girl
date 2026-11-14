# GATE REPORT — AMV v3 (Quezada "ROCKSTARSH!T")

**Verdict: PASS.** Built 2026-11-14. The REAL music-video upgrade of "ROCKSTARSH!T"
per `v3-work/EDIT-MAP-AMV-V3.md`: 80 pieces / 79 cuts, 6 glitch bursts, 6 white
flashes, 5 worlds, 14 effect types. Safety PASSES on the CRF 18 master AND the
CRF 24 deliverable (WCAG 2.3.1 + Japan broadcast, runs at 0.0s). Own-eyes gate
read on 25 frames from the deliverable itself. Audio is v1's, bit-identical.

## Files

| File | Size | SHA-256 |
|---|---|---|
| `assembly/quezada-amv-v3.mp4` (deliverable, CRF 24) | 72,077,846 B (~68.7 MiB) | `f3d371e8933757c06863ea67753272429ac62333f593878d60ba00b0de95e143` |
| `assembly/quezada-amv-v3-master.mp4` (master, CRF 18) | 340,264,292 B | `89071e3ec96fe49ba3fc995439037787b0008343a3cc9e2ac01ab45c8868790a` |

Deliverable: 3600f / 150.000s, 1280x1280, 24fps, H.264 + AAC. Target <98MB: met.
Master is NOT staged (340MB > GitHub 100MB file cap — same as v2, whose master
also stayed local); it lives at the path above and in `v3-work/BUILD-CHECKPOINT.md`.

## Specs + audio

- Frames: 3600 (asserted by the build script, by the concat check, and by
  ffprobe on the deliverable). Duration 150.000s. 24fps. 1280x1280.
- Audio MD5 (stream copy, `ffmpeg -map 0:a -c copy -f md5`):
  `fa41d23dab143bd288692efb277afa85` — EXACTLY v1's. Audio muxed by stream copy.
- Cut count: 80 pieces → **79 cuts**, inside the study's 60–90 target.
  (Edit-map flag 3 resolves itself: the ~53-cut estimate is superseded by the
  as-built 79.)

## Safety — PASS (master AND deliverable)

Checker: `~/workspace/_photosensitivity-safety-20261112/check_flash.py`
(WCAG 2.1 §2.3.1 + Japan broadcast limits).

| Clip | General flashes | Red flashes | Longest run | WCAG | Japan | Verdict |
|---|---|---|---|---|---|---|
| Master CRF 18 (`v3-work/safety-master.json`) | 32 total, max 2/s | 12 total, max 2/s | 0.0s | PASS | PASS | **PASS** |
| Deliverable CRF 24 (`v3-work/safety-deliverable.json`) | 32 total, max 2/s | 12 total, max 2/s | 0.0s | PASS | PASS | **PASS** |

Section safety (`v3-work/safety-sections.json`, re-run after the fix):
sec_splitE PASS (gen 2/s, red 0/s, runs 0.0) · sec_splitF PASS (gen 0/s,
red 0/s, runs 0.0) · sec_fx PASS (gen 2/s, red 2/s, runs 0.0) — ALL SECTIONS PASS.

### Safety history — the mirror red run (3 fix attempts, all at section level first)

The first master FAILED Japan only (WCAG passed throughout): a red-flash run
of 3.625s in the mirror section (global f1490–1577, 6 flashes: m3a tail →
m3b1 → fl3 → m3b2 → m3c), located exactly with `v3-work/locate_red.py`
(reuses the checker's own flash functions). A second near-miss run of 1.875s
sat at f1388–1433 (m2b/m2c). The section test harness
(`v3-work/test_mirror_grade.py`, m3 block f1457–1615 + CRF 24 simulation)
found the fix before any full rebuild:

1. **Attempt 1 — hue s=0.88 on the 10 mirror pieces** (v2's proven split fix):
   master red run 3.625s → 2.167s, red 22 → 16. Still Japan FAIL (> 2.0s).
   Own-eyes: reds still vivid, no visible dulling.
2. **Attempt 2 — hue s=0.88 + noise alls=0** (temporal grain was feeding the
   chain; no-noise alone cut the block run 2.25s → 1.708s): master PASS
   (red run 0.0s) but the CRF 24 deliverable re-formed a 2.25s run at
   f1490–1514 — the v2 lesson in reverse (re-encode adds red flashes).
3. **Attempt 3 — hue s=0.70 + noise alls=0**: block test with CRF 24
   simulation gave ZERO red flashes at CRF 18 and CRF 24. Master PASS
   (red 12, run 0.0s) AND deliverable PASS (red 12, run 0.0s).
   The mirror section's reds are softer (30% desat, ~15s of the video) but
   the blue-vs-red guardian read survives — verified own-eyes at f1445/f1525
   on the deliverable (see below). The red worst window moved to 106.79s
   (fight section f2563) — the mirror is no longer the hotspot at all.

Note: sec_fx FIRST failed (red run 3.083s) partly as a splice artifact — its
concat glues disjoint red neighborhoods together — but the full-master check
confirmed a real run existed, so it was fixed for real, not dismissed.

## Own-eyes gate — PASS (25 frames read from the DELIVERABLE with -ss)

Frames in `v3-work/gate-deliv/` (fNNNN-name.png). Watermark badge static
bottom-right on every picture frame; absent on cards/end card, as required.

| Frame | What it proves | Verdict |
|---|---|---|
| f0048 a1 | Section A, W1 cold blue-black, two-figure mirror shot | PASS |
| f0240 a3 | Fixed close: mirror face + pointing hand + eye shirt centered | PASS |
| f0650 poster | v2 poster reused: Quezada pointing, blue guardian left, red guardian right | PASS |
| f0702 g1 | Glitch: RGB split + tear, desaturated, face readable | PASS |
| f0738 card1 | Plain white ROCKSTARSH!T on black, no CA, no watermark | PASS |
| f1025 fl2 | White 1-frame flash at turnaround start | PASS |
| f1185 t3 | Fixed close: head + pointing hand + torso in frame | PASS |
| f1445 m2c | Mirror, fix 3: blue/red guardians still read, seam through head (source layout, reads deliberate) | PASS |
| f1525 m3b1 | Mirror, fix 3: red guardian muted rose but unmistakably red | PASS |
| f1618 g2 | Glitch: RGB split on pointing shot, face readable | PASS |
| f1966 C1 | Caption 'Need me in the mosh pit', yellow italic on black bar | PASS |
| f2071 C2 | Caption "Bitch, I'm broke", yellow italic over picture (s1c has no bar) | PASS |
| f2151 C4 | Caption "I'm gonna take out all your gang", extreme face close | PASS |
| f2182 G3 | Glitch RGB split + grain, C4 caption carries through | PASS |
| f2278 freeze | Held seg14 f77, amber grade, differs from neighbours only by grain | PASS |
| f2298 card2 | Plain white ROCKSTARSH!T on black, no CA, no watermark | PASS |
| f2322 zoom+C7 | Clean push-in, no ghosting, C7 legible | PASS |
| f2368 C9 | Caption 'One day you will see that L. O. J.' | PASS |
| f2553 f1c1 | Close: both arms out, guardians flanking, eye shirt | PASS |
| f2705 f1f | Close: fight stance, red eyes, both fists | PASS |
| f2744 b2head | WORLD 5 red grade: red eyes, blue skull guardian, red flames | PASS |
| f2888 splE | 3-band horizontal split, three distinct zooms | PASS |
| f3241 bb4 | Close: flaming fists, both guardians, eye shirt | PASS |
| f3440 splF | 3 vertical panels, numbers 1/2/3, ROCKSTARSH!T headline | PASS |
| f3588 endcard | Plain white ROCKSTARSH!T on black, no CA, no watermark | PASS |

Piece-level reads that fed the gate (in `v3-work/gate/`): b2 ramp close f570,
a2 medium f144, m1c f1325, m3c f1565, c1d f1697, s1d1 f2151, b2c f2412, f1c1
f2553, f1f f2705, bb4 f3241, split E f2888, split F f3440, b2head f2744,
card2 f2298, zoom f2322, glitch f2182, captions f1966/f1982/f2071/f2151/
f2231/f2322/f2368/f2412 — all PASS.

## Captions — every line, transcription source only

Source: `v2-work/song-transcription-small.json`. No lyric invented. Style:
yellow italic (LiberationSans-Italic), bottom, one line.

| # | Frames | Text | Source seconds |
|---|---|---|---|
| C1 | f1961–1998 | Need me in the mosh pit | 81.38–83.26 |
| C2 | f2053–2082 | Bitch, I'm broke | 85.54–86.76 |
| C3 | f2083–2107 | I wanna put love in the hill | 86.76–87.78 |
| C4 | f2143–2185 | I'm gonna take out all your gang | 89.30–91.06 |
| C5 | f2185–2206 | All the gang | 91.06–91.90 (spans G3 boundary; shown on s1d2 + b2a only) |
| C6 | f2206–2262 | Repress, it's a motherfucking gang | 91.90–94.26 |
| C7 | f2263–2279 + f2316–2340 | Gang, everything I take is on the side | 94.26–97.52 (split around freeze + card2) |
| C8 | f2341–2360 | I'm down | 97.52–98.34 |
| C9 | f2361–2417 | One day you will see that L. O. J. | 98.34–100.70 |

'My life on every street' (101.90s) EXCLUDED — starts after B2 ends (f2440 = 101.67s).
Verified on deliverable frames: C1 f1966, C2 f2071, C4 f2151 (+ through glitch
f2182), C7 f2322, C9 f2368. (C3/C5/C6/C8 verified at piece level in the build log.)

## Deviations from the edit map (with reasons)

1. **Pixel font → DejaVu Sans Bold** (split-F headline + cards + end card).
   No pixel font exists on this box (DejaVu family only). Closest available.
2. **Preset medium → veryfast** (piece + deliverable encodes; a1–a3 stay medium,
   already built). Box load avg 7.4–17.45 on 4 CPUs with other lanes contending;
   medium ran ~65s/piece (~85 min for 80). CRF 18/24 unchanged; same codec,
   res, fps, pix_fmt; concat unaffected. Safety verified on the actual outputs.
3. **Split E/F: no extra red colorbalance.** Splits keep v2's proven params
   EXACTLY (SPLIT_STD + hue s=0.88); the WORLD 5 red grade applies to the
   beat2 head + full-frame beat3 only, per the map's own grade assignments.
4. **a3 crop override** `crop=640:640:640:240` — center close caught empty room
   + sliver of mirror figure (two-figure mirror shot). Fixed to the mirror
   face + pointing hand; re-verified f240 on the deliverable.
5. **t3 crop override** `crop=640:640:320:160` — center close decapitated the
   turnaround figure. Fixed to head + pointing hand + torso; re-verified f1185.
6. **Freeze plan fix** 77–78 → 77–79: the held piece is 2f, the plan entry was
   1f, so the timeline totaled 3599 and the build assert failed. Plan total
   re-verified 3600f, 80 pieces. (Builder holds PNG of seg14 frame 77.)
7. **Mirror grade fix** (safety, 3 attempts — see Safety history): the 10
   mirror pieces (m1a–m3c) run STD + hue s=0.70, noise alls=0, instead of
   plain STD. Uniform across the section; no grade step inside it.

## Disclosed defects / known issues

1. **Mirror section desaturated 30%** (fix attempt 3, safety). Reds are softer
   there than in the rest of the video; the blue-vs-red read survives.
   Trade accepted to pass Japan broadcast on both master and deliverable.
2. **Match-cut partial:** ramp point arm extends right, 000B fist raises
   up-left — same raised-arm gesture, different angle. Partial match, not exact.
3. **m2c mirror seam cuts through Quezada's head** — inherent to the source
   layout (figure straddles the mirror line); reads as a deliberate mirror.
4. **s1c caption sits over the picture** — s1c has NO black bar, unlike
   s1a/s1b (the bar covers only part of shot 1). Legible; disclosed.
5. **a3 top black strip (~80px in the 1280 frame)** — the crop starts inside
   the source's own letterbox. Minor; framing is otherwise dead-on.
6. **Split-E bottom close band cuts the face at the right edge** — the 2x
   close follows the action-center rule (skeleton hand is the action); the
   face is fully visible in the wide and medium bands above it.
7. **Bleached dread tips are CANON** (owner 2026-11-14 ~08:22 CT), not a defect.
   Fully dark dreads would be the drift. Not flagged, not "fixed".
8. **Peak saturated red 0.3607 at f2141** (s1c→s1d1 boundary, amber section) —
   a single-frame peak, not a run; both safety verdicts PASS with runs at 0.0s.

## Flags (for the parent — NOT decided in the build)

1. **Watermark:** kept per the brief (small static Dream Girl bunny badge,
   bottom-right, absent on cards/end card). The dense study found no watermark
   in any reference frame. Parent to rule if he wants it gone.
2. **Logo card at 0:00:** NOT done — V2 opens per carry-forward. Logo appears
   only as the end card (f3576–3599).
3. **Cut count:** as-built 79 cuts, inside the 60–90 aspiration (see Specs).

## Carry-forward (not broken)

V2 opens (0:00–0:20). NO V4 anywhere. No beat 1 anywhere. V2-at-end NOT done.
Ramp "...you're early." subtitle stays. Shot-1 wrong subtitle stays covered
with the black bar (full 10s). Song tail silent ~13s as v1. v1 and v2 untouched
(hashes re-verified after the build — see below).

## Build notes

- Build script `v3-work/build_v3.py` (resume-safe; skips pieces by frame count).
  Run 1 died at the freeze assert (fixed plan 77–79). Run 2 built all 80 pieces
  then was killed pre-concat to fold in the a3/t3 rebuilds. Run 3 died on
  ffprobe `-count_frames` verification cost at load 17.45 — the verifier now
  reads header `nb_frames` first (a killed encode has no moov → rebuild;
  `count_frames` only as fallback); the concat step still asserts 3600f.
  A service restart SIGTERM'd run 4 mid-deliverable-encode (partial 24MB
  file deleted, rebuilt clean). Checkpoint: `v3-work/BUILD-CHECKPOINT.md`.
- v1/v2 hashes re-verified after the build:
  v1 sha256 `66541d5fb4713f1e06c56ebf772481d18512353c40cea29ac2d579dd5c2b9dd4`
  (unchanged); v2 sha256 `bb2da96f0b58fe7a7906adab71ca0a42c92a1da748684384759e00a09a15bf35`
  (unchanged).
- Staged to branch `cuts/quezada-reel-230`, NO MERGE (deliverable + this report
  + updated edit map; master stays local per the 100MB cap). Verified by API
  read-back (remote HEAD + blob SHA + size match local).

## Tier

V3 — the REAL music-video upgrade: 79 cuts (vs v2's ~10), 6 glitches, 6 flashes,
poster, cards, mirror, splits, zoom, freeze, captioned lyric section, 5 locked
world grades. Meets the intro/non-canon tier as a music-video edit of the
approved v1. Owner verdict owed.
