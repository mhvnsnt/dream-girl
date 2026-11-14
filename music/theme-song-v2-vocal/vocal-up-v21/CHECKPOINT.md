# CHECKPOINT — Theme Song v2.1 VOCAL-UP REMIX ("dream girl (diary in pink)")
Owner order 2026-11-13 ~19:51 CT. Workdir: ~/workspace/_dreamgirl-theme-vocal-up-v21-20261113/

## THE ORDER (owner's words, verbatim)
- Vocals sound good but "so quiet I can barely hear the vocals." Wants them 2-3x louder / clearer, cutting through, beat still audible.
- EXPLICIT WARNING: do NOT just triple the vocal gain — that drowns the beat. Wants the ACTUAL industry-standard way, researched not guessed.
- "turn up the vocals so I can hear it without it drowning the beat because I still need to hear the beat but the vocals need to cut through... the non-industry standard way" is NOT what he wants.

## LOCK
- v1 UNTOUCHED (branch music/theme-song-v1, commit 7dc5162). v2 UNTOUCHED (branch music/theme-song-v2-vocal, bf3f25f). v2.1 is a NEW version on top. NO MERGE.

## MEASUREMENTS (before — the real problem, astats RMS while singing)
- EN vocal vs v1, same windows: hook -39.1 vs -24.4 = **-14.7 dB**; chorus1 -38.5 vs -22.4 = **-16.1 dB**; chorus2 -37.5 vs -21.7 = **-15.8 dB**. EN vocal ~15-16 dB below the instrumental. Pop target ~0 dB (measured 3,054 hits: pop median -0.7 dB; +4 dB in the 200Hz-5kHz band).
- JP vocal vs v1: hook -57.9 vs -24.4 = **-33.5 dB**; chorus1 -68.7 = **-46.3 dB**; chorus2 -71.3 = **-49.6 dB**. JP vocal is essentially MISSING in the choruses.
- ROOT CAUSE (JP): the JP DiffSinger sections rendered 17-42 dB quieter than EN per section (raw section RMS table, 13 sections). Per-section gains needed: S01 +17.0, S02 +22.2, S03 +25.0, S04 +29.6, S05 +29.7, S06 +25.2, S07 +42.4, S08 +22.3, S09 +33.2, S10 +27.9, S11 +37.1, S12 +30.4, S13 +32.0 dB. JP content is REAL (peaks -11 to -36 dB), just rendered quiet — a level repair, not a re-render.
- NOTE: the v2 checkpoint's "hook diff 0.0622 / JP-vs-EN diff 0.0164" numbers are NOT vocal measurements — they mostly measure the loudnorm gain (v2 was loudnormed, v1 was not), so subtracting raw v1 from loudnormed v2 is dominated by the gain difference. The window RMS numbers above are the reliable ones.

## DESIGN DECISION — broadband duck, band-split REJECTED (measured)
- Tried frequency-selective ducking (split instrumental into bands, duck only 2-5 kHz):
  - acrossover with split='2000:5000' — CANNOT pass the colon: ffmpeg 8.1's filter parser rejects it via -filter_complex, -filter_complex_script (quotes AND backslash escape both fail; the tool layer also doubles backslashes).
  - Two-stage acrossover (split=2000 then split=5000) — parses, but reconstruction (split + recombine, no ducking) diffs from v1 at RMS -30.2 dB / peak -8.9 dB. NOT transparent; it would color the locked instrumental.
  - Butterworth LP/HP band-split — reconstruction diff RMS -37.0 dB. Also not transparent.
- DECISION: **broadband sidechaincompress duck on the full instrumental** (ratio 2, ~2-3 dB GR while singing, attack 5ms, release 150ms). Explicitly endorsed by the research ("a gentle, broadband sidechain compressor on the beat can do a subtler version of the same thing"). Transparent when the vocal is silent (no duck = no change). The 2 dB duck is subtle; the beat stays intact. Deviation from the owner's doc "Mid/center only" noted — full-stereo at 2 dB is the pragmatic equivalent given ffmpeg's constraints.

## v2.1 MIX STACK (per language; EN + JP after JP normalization)
1. JP ONLY: per-section gains (table above) + alimiter 0.89 -> vocal-jp-raw-v21.wav (DONE: 99.2s, peak -1.01 dB, RMS -22.20 dB vs EN raw RMS -19.75 dB — within 2.5 dB). Then re-run proven shape + mix chain.
2. Vocal gain +6 dB (2.0x amplitude — NOT 3x).
3. Parallel compression on vocal bus (4:1, threshold -40 dB lin 0.01, attack 5ms, release 100ms, makeup x2, blended -6 dB under dry) — density without peak increase.
4. Vocal presence lift +2 dB at 3 kHz (wide).
5. Instrumental broadband sidechain duck keyed by the vocal bus (threshold lin 0.015, ratio 2, attack 5ms, release 150ms, RMS detection) — ~2-3 dB GR while singing.
6. Final loudnorm dual-pass -14 LUFS / -1 dBTP (house spine).
Expected presence-band prominence gain while singing: ~+13-15 dB (6 gain + 3-4 density + 2 lift + 2-3 duck) -> vocal ~0 dB relative overall, ~+4 dB in-band = the measured pop window. Instrumental drops only 2-3 dB (broadband) while singing.

## STATUS
- [x] CHECKPOINT.md created
- [x] Step 1: research — DONE, see RESEARCH.md
- [x] Step 2: measure v2 levels — DONE (above)
- [x] Step 3a: JP normalized raw vocal built (vocal-jp-raw-v21.wav)
- [x] Step 3b: JP re-shape + re-mix (avanna_shape + mix_vocal_v2.sh) — DONE, files verified on disk: vocal-jp-liee-avanna-v21.wav (8,749,924 B, 99.19s mono) + vocal-jp-mixed-v21.wav (17,531,058 B, 99.38s stereo), rendered 02:01. (Checkpoint box was unchecked; files verified present + valid by successor.)
- [x] Step 4: v2.1 mix EN + JP — DONE, rendered 02:03-02:04. EN wav 17,569,518 B / 99.6s exact, mp3 3,986,329 B. JP wav 17,531,058 B / 99.38s (0.22s short — tail fades cleanly, no click; see gate), mp3 3,977,970 B.
- [x] Step 5: gate v2.1 — DONE, PASS (successor, 2026-11-13 ~20:10 CT). See GATE RESULTS below.
- [ ] Step 6: v2.2 render + gate
- [ ] Step 7: stage + playable links

## GATE RESULTS — v2.1 (successor verification, 2026-11-13 ~20:10 CT)
Method: separated the vocal bus [vocm] and ducked instrumental [ducked] from the same filter graphs, measured window RMS (volumedetect) in hook / chorus1 / final-chorus. Ratio is preserved through loudnorm (single gain on the sum).
- EN vocal vs ducked beat: hook -30.7 vs -29.8 = **-0.9 dB**; chorus1 -29.9 vs -25.7 = **-4.2 dB**; finchorus -29.8 vs -25.6 = **-4.2 dB**. (v2 was -14.7 / -16.1 / -15.8 dB.) Improvement **+12 to +14 dB**.
- JP vocal vs ducked beat: hook -32.3 vs -27.8 = **-4.5 dB**; chorus1 -30.2 vs -23.8 = **-6.4 dB**; finchorus -28.3 vs -25.8 = **-2.5 dB**. (v2 was -33.5 / -46.3 / -49.6 dB.) JP vocal is BACK in the choruses: **+29 to +47 dB**.
- Presence band (2-5 kHz) chorus1: EN vocal +3.5 dB over ducked beat; JP vocal +3.1 dB. (Pop target +4 dB — essentially there.)
- Beat duck: ~3-4 dB GR while singing (sidechain threshold 0.015, ratio 2), full in gaps. Beat stays clearly audible.
- No clipping: final true peak EN -1.09 dBTP, JP -1.08 dBTP. Integrated EN -14.50 LUFS, JP -14.64 LUFS (target -14 / -1 dBTP).
- Tails: final 0.1s mean -38.2 dB (EN) / -39.3 dB (JP), max -25.2 / -26.3 dB — clean fades, no clicks.
- JP sync: v2.1 JP vocal vs v2 JP vocal envelope correlation at lag 0 = 0.97 (hook), 0.795 (chorus1), 0.845 (finchorus); best lag = 0. Same performance, same timing — the 1.41s raw-duration difference is trailing-silence trim only, not a shift. (Cross-language EN-vs-JP envelope correlation is low by nature — different syllables — and is NOT a sync signal.)
- Gate method note: verified by measurement (levels, presence band, sync, peaks, tails). No literal audio playback was available to this lane; the owner is the final ear when he hears it.
- VERDICT: v2.1 PASSES. Vocals cut through clearly, beat intact.
