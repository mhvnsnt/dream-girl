# DREAM GIRL — INTRO ASSEMBLY v1

**Clip:** `dream-girl-intro-v1.mp4` — 1280×1280, 24fps, 2391 frames, 99.625s, h264, no audio.
**SHA256:** a2bab9db09f7de91b33c9fe151428102b1552c9f06ad0f2eb8af82f450f82786
**Size:** 63,982,325 bytes
**Assembled:** 2026-11-13. Branch `cuts/intro-assembly`. NO MERGE — owner judges first.

## Segments (in order, all DONE + APPROVED)
| # | Segment | Source | Frames | Duration | SHA256 (source) |
|---|---|---|---|---|---|
| 1 | 000A v6 | cuts/cut000a-douga, commit 2bc6c87 | 288 | 12.000s | 72da94e7… (SAFE CUT OF RECORD; v5 UNSAFE, never used) |
| 2 | 000B v1 | cuts/cut000b-douga | 320 | 13.333s | 14753083… (THE INTRO CUT — owner picked v1 over v2 2026-11-13 10:06 CT) |
| 3 | 000C v3 | cuts/cut000c-douga (merged 314b2eaa) | 275 | 11.458s | 2769c236… |
| 4 | 000D v1 | cuts/cut000d-douga (merged 74e92a51) | 432 | 18.000s | 99a5eaf8… |
| 5 | 000E v1 | cuts/cut000e-douga | 432 | 18.000s | 2890a530… (known defects: 6.61 dps structural, silver hoop in a few P-011 frames, 119 drawings not 120) |
| 6 | 000F v1 | cuts/cut000f-douga | 288 | 12.000s | 9e502bb0… (DPS 19.00) |
| 7 | Poster finale v3 | cuts/intro-poster-finale | 356 | 14.833s | c1250371… (portrait 1240×1754, scaled to fit 1280 height + padded to 1280×1280 black bars) |

## Method
- Each segment normalized to 1280×1280, 24fps, h264 yuv420p (poster finale scaled 905×1280 + black pillarbox pad).
- Concatenated with ffmpeg concat demuxer, stream copy. No re-timing, no gaps, no duplicates.
- No audio in any segment; assembled clip has no audio track.
- NO BLENDER in the intro (2D douga only). 000B v2 NOT used. 000A v5 NOT used (unsafe).

## Duration note
Total is 99.625s — ~10s over the 90s target (6 cuts alone = 84.79s; poster finale adds 14.83s). No content was cut to force 90s; the owner judges whether to trim.

## Beats
The poster finale already contains the character entrances (Quezada, Terico, Ozzie base, Ozzie zombie, Boochie, Janae, Tammy) + reveal + logo ending. Valerie and Montray are NOT on the poster (per the finale FRAME-MAP — no placement beat; Montray's skate is a separate intro beat). The separate beat clips (janae-intro-v1, valerie-007-r2, tammy-intro beats, montray-skate v3, ozzie-transformation-v3) were NOT inserted as additional segments — no structure doc places them at specific timestamps, and inserting them would push the total far past 90s.

## Gate
Own-eyes gate: 7 midpoint frames read (one per segment) — all 7 show distinct correct content in order; poster finale properly letterboxed, not squished. Full decode reads 2391 frames (matches the segment sum exactly). I-frame present at every segment boundary.
