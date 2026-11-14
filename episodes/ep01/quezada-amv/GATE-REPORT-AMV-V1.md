# GATE REPORT — Quezada AMV v1 ("ROCKSTARSH!T")
**Date:** 2026-11-13 ~22:51–23:05 CT (America/Chicago)
**Lane:** AMV fill lane (subagent ee5d5b07)
**File:** `assembly/quezada-amv-v1.mp4`

## Master file
- **3600 frames / 150.000 s @ 24 fps, 1280×1280, h264 + aac**
- Size: **98,215,504 B** (93.7 MiB — under GitHub's 100 MB per-file limit)
- sha256: `66541d5fb4713f1e06c56ebf772481d18512353c40cea29ac2d579dd5c2b9dd4`
- ffprobe: video `h264 1280×1280 r_frame_rate 24/1 nb_frames 3600 duration 150.000000`;
  audio `aac duration 150.000000 nb_frames 7033`.

## Segment map (19 segments, frame timeline governs)
| # | Segment | Frames | Time | Source |
|---|---------|--------|------|--------|
| 1 | CUT101 V2 opening | 480 | 0:00–0:20.00 | `dreamgirl_ep01_cut101_v2.mp4` (1280×720, black letterbox) |
| 2 | video-ramp v1 | 276 | 0:20–0:31.50 | 553f @48fps decimated to 276f |
| 3 | douga v1 | 124 | 0:31.50–0:36.67 | 248f @48fps decimated to 124f |
| 4 | Stand AI demo | 50 | 0:36.67–0:38.75 | `quezada-stand-awakening-v1.mp4` |
| 5 | Stand Blender demo | 48 | 0:38.75–0:40.75 | `quezada-stand-blender-v1.mp4` |
| 6 | 000B point beat | 47 | 0:40.75–0:42.71 | first 47f of `cut000b-v1.mp4` (clean, before printed panel numbers) |
| 7 | turnaround v10 | 192 | 0:42.71–0:50.71 | |
| 8 | D formation moment 1 | 120 | 0:50.71–0:55.71 | 240f @48fps decimated |
| 9 | D formation moment 2 | 120 | 0:55.71–1:00.71 | 240f @48fps decimated |
| 10 | D formation moment 3 | 120 | 1:00.71–1:05.71 | 240f @48fps decimated |
| 11 | C point variation 1 | 192 | 1:05.71–1:13.71 | |
| 12 | C point variation 2 | 192 | 1:13.71–1:21.71 | |
| 13 | B shot 1 (talk-warn) | 240 | 1:21.71–1:31.71 | `talk-warn-shot1-final.mp4`, black bar over subtitle zone, full 10s |
| 14 | B2 talk-turn-point (this lane) | 240 | 1:31.71–1:41.71 | douga grids, `scenes/fill-in-12s/b2-talk-turn-point/` |
| 15 | fill-in 12s (this lane) | 288 | 1:41.71–1:53.71 | douga grids, `scenes/fill-in-12s/` |
| 16 | beat 2 (Ara joins) | 288 | 1:53.71–2:05.71 | `beat2-ara-joins-12s.mp4` |
| 17 | beat 3 (final hit) | 288 | 2:05.71–2:17.71 | `beat3-final-hit-12s-v2.mp4` |
| 18 | beat 4 (closing hold) | 288 | 2:17.71–2:29.71 | `beat4-closing-hold-12s-v2.mp4` |
| 19 | beat-4 final frame hold | 7 | 2:29.71–2:30.00 | last frame of beat 4, held +7f |

## Audio — verified by per-second RMS
- **Song "ROCKSTARSH!T" continuous 0:00–2:17.07**, final mix tracks the source within
  −0.5…−0.8 dB per second (AAC + amix scaling).
- **V2 room tone/sfx bed mixed under the song, 0:00–0:20 only**, at native level
  (~28 dB below the song). Nothing else audible.
- **Talking-shot voice ABSENT by construction** — the only audio inputs to the mux were
  the song and the V2 bed; every video segment was encoded with no audio (`-an`).
- t=137s: the final hit's tail decaying (−45.7 dB RMS). **t=138–149s: digital silence
  (−120 dB)** — the closing hold rides the final hit, then silence, as briefed.

## Safety — PASS
`~/workspace/_photosensitivity-safety-20261112/check_flash.py` on the 150 s master,
exit 0, log `assembly/flash-check-v1.log`:
- **WCAG 2.3.1: PASS. Japan broadcast: PASS. Verdict: PASS.**
- 3600 frames, mean luminance 0.4119, worst 1 s luminance swing 0.8036 at 112.25 s
  (the fill's white dip into beat 2).
- General flashes: 15 total, max 2/s (limit 3/s), worst window 33.21–34.21 s.
- Red flashes: 11 total, max 2/s (limit 3/s), worst window 117.29–118.29 s (beat 2
  red flames); peak saturated-red fraction 0.0683 at f2826 (t=117.75 s).
- (First run of the checker was killed by a runtime SIGTERM cycle at ~370 s with no
  output; re-run completed cleanly in ~100 s.)

## Own-eyes gate — PASS
55 frames read from the master (`assembly/gate-frames/`, INDEX.txt):
19 segment midpoints + all 36 boundary pairs (last frame of each segment / first
frame of the next). Contact sheets `sheet1/2/3.png`.
- **All 18 cuts are clean hard cuts** — no scrambled, mixed, or torn frames at any
  boundary; no segment out of order.
- **V2 letterbox reads** — the 1280×720 dark-room opening sits centered with black
  bands top/bottom; the bands blend into the dark scene.
- **Shot-1 black bar verified** — full-res crop of the bottom band (y1140–1280) at the
  shot-1 midpoint: solid black below y1180, full width, **no subtitle text peeking**.
  The wrong line ("Turn back now…") never appears.
- **B2 → fill handoff reads** — B2 ends on the toward-camera point; the fill opens on
  the trio side-point. A cut, not a match-cut, as designed.
- **Fill white dip → beat 2 reads** — the fill's final pure-white frame bridges into
  beat 2's fight lunge.
- **Beat-4 hold is invisible** — the hold frames are identical to beat 4's last frame.
- Likeness holds across the master: black tee + pink eye print, beaded bracelet,
  septum ring, full neck tattoo, black dreads; Nigi blue left / Ara red right; red
  eyes only on Ara beats.

## Owner rulings applied
- CUT101 **V2** is the opening (V3 out — owner doesn't like it). **No V4 anywhere**
  (verified by grep: only `cut101-v2` referenced; V4 was never in the source list).
- B block: **shot 1 only** for the first 10 s; shot 2 NOT used; B2 (new 10 s
  talk-turn-point, this lane) fills the second 10 s; shot 1 NOT repeated.
- **No beat 1 anywhere** (evil doppelganger twin, never Quezada).
- **V2 at the end: NOT done** — owner mused about it, not approved; would play the
  same 20 s clip twice. Open question, see below.
- Audio rule: song throughout; only the V2 bed kept under it; everything else muted.

## Disclosed notes (owner judges)
1. **Ramp subtitle — the one new thing this gate found.** The banked video-ramp v1
   source carries a burned-in subtitle **"…you're early."** at the bottom, visible
   **0:20.0–~0:22.5 (~2.5 s)** at the start of the ramp, fading out on its own
   (verified by bottom-band strips at 8 times across the ramp + 4 fade samples).
   This was NOT in the brief — nobody had measured the ramp's subtitle before.
   It is the **TRUE line** (he actually says "you're early" + a sigh — the owner's
   own correction), not the wrong line that got shot 1 barred. The audio is muted
   anyway, so it reads as a 2.5 s caption, then it's gone. **Left as-is, disclosed
   here** — a bar over the ramp's first ~2.5 s would pop on/off mid-pan and cover
   the shirt; re-cutting the ramp would break the 3600f timeline. If the owner
   wants it gone, say so and it gets barred like shot 1.
2. **Douga v1 red shirt.** One beat inside the banked douga v1 clip (its Ara-red
   moment) shows the shirt reading red, not black. Banked source, used as-is.
3. **Forearm glyphs** read as invented kanji-like marks in the douga phases —
   inherited from the reference art, same as moment-3 / C-var-1, which the owner
   graded GOOD.
4. **Style ramps** (line-art douga → more shaded/rendered) in the fill and B2, and
   across the master as a whole — the AMV's honest tier is Lane D / V2-level
   intro-usable material, NOT V5/V4.
5. **000B pink letterbox bands** are inside the source file (the sketch up-point
   beat plays as a centered strip with pink bands top/bottom).
6. **V2's 1280×720** (not 1920×1080 as an old record said) — letterboxed, verified.

## Assembly history (for the record)
- Run 1 (~21:40 CT): FAILED on disk quota at seg02 (ffmpeg exit 134 / −122). Freed
  661 MB of this lane's own regenerable PNG intermediates; re-ran.
- Run 2 (~21:45 CT): all 19 segments OK, but the concat produced **3222f, not 3600f**.
  Root cause: the `select`-decimated segments still declared 48 fps, so they played
  at double speed in the concat (lost 380f). Fixed by switching the decimation to
  `fps=24` and adding a per-segment duration assert.
- Run 3 (~22:24 CT): **SUCCEEDED — 3600f / 150.000 s.** Script: `assemble_amv.py`.

## Still owed
- **Owner verdict on the AMV as a whole** (his eyes overrule every gate here).
- **V2 at the end?** — open question, NOT done without his explicit yes.
- **Ramp subtitle** (note 1 above) — bar it if he wants it gone.
- The 8 s AMV preview link and CUT101 v2 link are the parent's to deliver (separate).
