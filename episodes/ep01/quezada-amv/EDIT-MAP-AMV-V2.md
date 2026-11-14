# AMV v2 — EDIT MAP (Quezada "ROCKSTARSH!T" music-video edit pass)

Source: AMV v1 master (assembly/quezada-amv-v1.mp4, 3600f / 150.000s @24fps,
1280x1280, staged cuts/quezada-reel-230 @ d726c02). v1 is UNTOUCHED.
v2 is a NEW file: assembly/quezada-amv-v2.mp4, same 3600f / 150.000s,
same audio (song "ROCKSTARSH!T" throughout + V2 room-tone bed 0:00–0:20 only).

Grammar: MUSIC-VIDEO-STUDY.md (8 real music videos: 3 uzielsiilver,
3 itsoktocry, Deko "Midnight Tokyo", YAMEII "MySPACE" — 10-technique grammar).

## 1. Long holds — v1 pacing kept
No new cuts. The owner called v1's pace "good". All 18 v1 section cuts stand.

## 2. Hard cuts on section changes only
Existing 18 hard cuts stand. The 2 lyric cards add 2 hard-cut pairs
(black in / black out). No dissolves, no smooth zoom transitions anywhere.

## 3. Flat-colour cut-out composite — POSTER (hook entrance, NOT the brief's 0:45–1:15)
- f600–719 (0:25–0:30, 120f / 5.0s): the ramp hero (Quezada + Nigi + Ara,
  trio fully formed from seg02 f120) keyed out of the white void and held
  on a FLAT COLD BLUE field (0x1a3a8f), then a hard cut to lyric card 1.
- WHY NOT 0:45–1:15: the hook-window douga (M1/M2/M3/Cvar1) is MEASURED
  UNKEYABLE — faces read 249–255, the void reads 245–255 (non-uniform),
  no threshold separates figure from void (a threshold-253 test keyed the
  whole figure out). The turnaround is keyable but faceless. The v11 puppet
  pieces are 30+ different-size cut-outs needing hand rig-assembly (bad
  likeness risk for a 23s hold — not attempted). The ramp hero IS keyable
  (void uniform 252, face/tee/flames all distinct) — colorkey sim 0.03,
  tested own-eyes, trio survives fully. The poster sits at the hook
  entrance on the one keyable shot; the D/C douga stay on their white void,
  which is itself a flat field (per the study's white/blue-gradient example).
- Gate frame: v2-work/gate/poster_f660.png.

## 4. Borrowed-clip collage — BRIDGE (warm amber film grade)
- f1769–2279 (1:13.71–1:35, 511f / 21.3s): seg12 (Cvar2) + seg13 (shot 1)
  + seg14 head (B2 f0–78). Warm amber film grade (colorbalance
  rs=0.25:gs=0.08:bs=-0.18, eq sat 1.15 con 1.04 bright -0.02) + heavier
  grain (noise alls=12 vs 7 elsewhere). Own grade, hard cut in (f1769)
  and out (f2280 = lyric card 2). APPROVED Dream Girl material only
  (another approved Quezada clip) — NOT outside copyrighted footage.
- The amber is clearly its own grade (warm sepia vs the cool white void
  elsewhere). Skin is NOT lightened (brightness -0.02).
- Gate frame: v2-work/gate/bridge_f1900.png.

## 5. Lyric cards on black (2x, 1.5s each)
- CARD 1: f720–755 (0:30–0:31.5, 36f) — replaces the ramp tail.
- CARD 2: f2280–2315 (1:35–1:36.5, 36f) — replaces B2 f79–114.
- Both: pure black, ONE line, DejaVu Sans Bold, white, with red/blue
  chromatic aberration (3x drawtext, red -3px / blue +3px / white 0).
  NO watermark on the cards (black mark + black card = invisible).
- HOOK LINE: **ROCKSTARSH!T** — the song's own title/hook.
  Evidence: faster-whisper SMALL transcription (63 segments,
  v2-work/song-transcription-small.json) hears "Rockstar show" ~15 times
  (intro, 20s, 43s, 64–71s x6, 108s, 132s, 135s) — the repeated hook.
  The song title is ROCKSTARSH!T, so the lyric is "rockstar shit"
  (whisper sanitizes "shit" -> "show"). No published lyrics exist for
  01ZADA "ROCKSTARSH!T" (two web searches returned only other artists'
  "Rockstar" songs). The base model was too garbled to use; the small
  model is the source. If the owner says the line is wrong, it swaps
  in one card rebuild (build_v2.py rebuilds just the 2 card pieces).
- Gate frames: v2-work/gate/card1_f738.png, master_f2298b.png.

## 6. Glitch tear + chromatic aberration (3x, 5f each — ONLY)
- G1: f700–704 (ramp hero, inside the poster, 16f before card 1).
  Moved from the brief's V2 f424 — that frame is a medium/wide mirror
  shot, NOT a close-up face. The ramp hero is a true close-up face.
- G2: f1616–1620 (Cvar1 face, 67.35s onset — the song's energy spike).
- G3: f2180–2184 (shot 1 face, 90.86s onset — inside the bridge).
- Filter: RGB channel split (R +6px / B -6px) + vertical tear
  (right 38% jogged down 8px) + heavy noise (alls=25). 5f, then back to
  the clean shot. Matches the "get a clue!" look (verified own-eyes).
- Gate frames: glitch1_f702.png, glitch2_f1618.png, glitch3_f2182.png.

## 7. Grain / VHS wash — one grain + one grade across the whole 150s
- Standard grade: eq sat 0.95 / con 1.02 + noise alls=7 (temporal).
  Applied to every video piece EXCEPT the cards (pure black) and the
  end black. The bridge gets its own amber grade + heavier grain
  (alls=12) as the collage exception. The split screen gets lighter
  grain (alls=4) for safety (see §9 note). No grade changes per cut.

## 8. Watermark bug — ONE mark, static, 0:00 to end (video only)
- Mark: the Dream Girl bunny mark A (mark-a.png), built into a
  white-circle badge (v2-work/look/wm-badge.png, 84x84) at 85% opacity,
  bottom-right, 24px margin. Static — never animated, never moves.
- WHY A BADGE: the raw black mark at 72px is INVISIBLE on black bars /
  letterbox (only the white dots show). The white badge reads on ALL
  backgrounds (white disc on dark, black bunny on white void).
- On video only (all 28 video pieces). NOT on the lyric cards, NOT on
  the end black.
- Gate frames: wm_dark_f100.png (readable on the black letterbox),
  wm_void_f1300.png (readable on the white void).

## 9. Split screen — last 20s (1:55–2:17.71)
- f2760–3304 (545f / 22.7s): beat 2 tail (f2760–3016) + beat 3
  (f3017–3304). Three horizontal bands of the SAME moment at 3 zooms:
  wide (1280x426 centre band, 1x) / medium (853x284 -> 1280x426, 1.5x) /
  close (640x213 -> 1280x426, 2x), vstacked. Ends on the beat-3 -> beat-4
  hard cut (f3305).
- SAFETY FIX: the first split (close band 3x, full grain) FAILED Japan —
  a 2.583s general flash SEQUENCE (f3046–3108). The close band is now
  2x and the split grain is lighter (alls=4). The split section alone
  re-tested PASS (general run 0.0). See GATE-REPORT-AMV-V2.md.
- Gate frames: split_f2900.png (beat 2), split3_f3100.png (beat 3).

## 10. Camera speed as the drop — fast zoom into the last hook
- f2316–2327 (12f / 0.5s, 1:36.5–1:37): clean fast zoom (zoompan
  1.0 -> 1.5) on B2, into the last hook. Then locked-off for the outro.
- REJECTED: zoompan + tmix (ghosted double face — tmix blends different
  zoom levels / poses). Whip-pan via crop + tmix also ghosted (B2 is a
  moving shot). The clean zoompan (no tmix) is crisp, no ghosting.
- END ON BLACK: f3576–3599 (24f / 1.0s), hard cut to black, no fade-out.
  Gate frame: endblack_f3588.png (pure black).

## Carry-forward rules (owner — NOT broken)
- V2 opens the AMV (0:00–0:20). NO V4 anywhere. No beat 1 anywhere.
  V2 at the end: NOT done (mused, not approved). The ramp's burned-in
  subtitle "...you're early." (~0:20–0:22.5) stays (true line).
  Shot-1's wrong subtitle stays covered with the black bar. Song tail:
  song ends ~2:17, last ~13s is the closing hold (silent) — as v1.

## Files
- Build script: v2-work/build_v2.py (resume-safe; skips cached pieces).
- Pieces: assembly/v2-pieces/ (30 pieces, 3600f total).
- Master (CRF 18): assembly/quezada-amv-v2.mp4.
- Delivery: assembly/quezada-amv-v2-crf23.mp4 (or -crf24 — see gate report).
- Transcriptions: v2-work/song-transcription.json (base),
  v2-work/song-transcription-small.json (small — the hook source).
- Study: MUSIC-VIDEO-STUDY.md.
