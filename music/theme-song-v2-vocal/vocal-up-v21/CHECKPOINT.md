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
- [x] Step 6: v2.2 render + gate — DONE, PASS (successor, ~20:12 CT). See GATE RESULTS v2.2 below.
- [x] Step 7: stage + playable links — DONE. Branch music/theme-song-v2-vocal: dbc9210 (v2.1+v2.2 audio+docs), c89fae1 (vocal-levels/ six-mix set), 8cfad33 (3x EN ORIGINAL/FADEIN rename). Release theme-song-v2-vocal: 34 assets (12 v2 + 22 new). NO MERGE. v1 + v2 untouched.
- [x] Step 8: fade-in on 3x EN — DONE, PASS. See FADE-IN below. 3x EN FADEIN is the current intro version.
- [x] Step 9: six-mix labeled save + ORIGINAL/FADEIN rename — DONE. See SIX-MIX SAVE below.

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

## GATE RESULTS — v2.2 (successor verification, ~20:12 CT)
Same method. EN vocal vs ducked beat: hook -5.4 dB; chorus1 -8.6 dB; finchorus -8.4 dB. JP vocal vs ducked beat: hook -7.6 dB; chorus1 -9.5 dB; finchorus -6.5 dB. Presence band chorus1: EN -1.1 dB, JP -0.4 dB. Final: EN -15.18 LUFS / -1.09 dBTP; JP -14.99 LUFS / -1.04 dBTP. Tails clean (mean -37.9 / -38.8 dB). v2.2 sits between v2 and v2.1 as designed (~4-5 dB below v2.1, ~7-8 dB above v2 EN) — a real audible difference for A/B comparison. VERDICT: v2.2 PASSES.

## 2x JP "FIGHT NOISES" FLAG (owner feedback, measured)
- Owner verdict on 3x JP: too loud, sounds like "Japanese fight noises" / "expressions of a fight" rather than singing. 3x JP is OWNER ONLY.
- Measured: JP vocal crest factor (peak − RMS) in chorus1 is ~21.5 dB (v2.1) / ~21.4 dB (v2.2) vs EN ~14.8–14.9 dB — JP consonant attacks stick out ~6–7 dB more than EN's. The 2x gain is 2 dB gentler, so the attacks are quieter in absolute terms, but the crest factor is UNCHANGED between 2x and 3x — the shouty character is inherent to the JP DiffSinger rendering, not the mix level. The owner said 2x JP "will probably be bearable" — that is his call by ear. If it still sounds like fight noises to him, it is the rendering, not the mix level.

## FADE-IN — 3x EN (owner ask, 2026-11-13 ~20:31 CT)
- Research: FADEIN-RESEARCH.md. Owner's "count 1-2-3-4 then on 5 it hits 100%" IS the standard: phrase-matched 1-bar fade (4 beats = 1.6s at 150 BPM), logarithmic/equal-power curve (ffmpeg afade curve=qsin), from silence to full, vocal bus only.
- Applied: mix_v21fi_en.txt — afade t=in st=0 d=1.6 curve=qsin on the vocal bus after comp+presence, before the sidechain split. Output dream-girl-theme-vocal-3x-en-fadein.mp3/.wav (99.6s).
- Gate: vocal bus 0.4s bins — t=0: -45.3 vs unfaded -31.5 (-13.8 dB, emerging from silence); t=0.4: -5.1 dB; t=0.8: -2.0 dB; t=1.2: -0.2 dB; t=1.6: identical (fade complete at beat 5). 2.0s onward identical to unfaded (-30.5 vs -30.5). Final -14.51 LUFS / -1.09 dBTP, tail clean. VERDICT: PASS.
- The fade-in does NOT replace the original. Both kept, explicitly labeled ORIGINAL vs FADEIN (owner order). FADEIN is the current intro version.

## SIX-MIX SAVE + RENAME (owner orders, 2026-11-13)
- Branch music/theme-song-v2-vocal/vocal-levels/: all six mixes + fade-in variant, labeled 1x/2x/3x + language, mp3+wav each, plus README.md (build + levels + verdicts), RESEARCH.md, FADEIN-RESEARCH.md, mix_v21fi_en.txt. Commit c89fae1.
- Rename commit 8cfad33: 3x EN original → dream-girl-theme-vocal-3x-en-ORIGINAL.*; fade-in → dream-girl-theme-vocal-3x-en-FADEIN.*. Same for videos in the Release.
- Release theme-song-v2-vocal: 34 assets total (12 v2 + 22 new: 14 level-named audio + 5 videos + 3 JP v2.1 stems). The 6 old-named 3x EN assets were deleted and re-uploaded under the explicit ORIGINAL/FADEIN names (asset IDs deleted: 746020472, 746021555, 746020261, 746020471, 746021677, 746021925).
- Videos (all 2391f / 99.625s, verified, NO -shortest flag): 3x-en-FADEIN (current intro), 3x-en-ORIGINAL, 2x-en, 2x-jp, 3x-jp-OWNER-ONLY. The earlier -shortest muxes (2387f) were deleted, never staged.
- 3x JP OWNER-ONLY: labeled in filename + README + checkpoint. Use only when owner says.

## PLAYABLE LINKS (Muse storage, expire 2026-11-16 ~02:13–02:45 UTC)
- 2x EN audio: https://muse.ai/files/1299464149925011/2205069917024309/uftb47prmjtvo005xhkztewd/dream-girl-theme-v2.2-vocal.mp3
- 2x JP audio: https://muse.ai/files/1299464149925011/2143495073221944/tqvfzzuekgjqir5pygd1u9go/dream-girl-theme-v2.2-vocal-jp.mp3
- 2x EN video: https://muse.ai/files/1299464149925011/1161809993027012/1yitjyyhdcvk60ki1yzx45dc/dream-girl-intro-v2.2-with-vocal.mp4
- 2x JP video: https://muse.ai/files/1299464149925011/2158256874898707/5ts6synewq0vo2ljzgasnfgj/dream-girl-intro-v2.2-with-vocal-jp.mp4
- 3x EN ORIGINAL audio: https://muse.ai/files/1299464149925011/1783647409390891/f1regmwztftjwhuenetf8kcx/dream-girl-theme-vocal-3x-en-ORIGINAL.mp3
- 3x EN FADEIN audio: https://muse.ai/files/1299464149925011/2473223659754326/grzwlk1qlg1e67c57mt581eq/dream-girl-theme-vocal-3x-en-FADEIN.mp3
- 3x EN ORIGINAL video: https://muse.ai/files/1299464149925011/1525229566325364/yh8a4dw3ihd0djw8mid75oiu/dream-girl-intro-3x-en-ORIGINAL.mp4
- 3x EN FADEIN video (CURRENT INTRO): https://muse.ai/files/1299464149925011/1475607654508127/rbl0a7z41cilzs4ooxrme30n/dream-girl-intro-3x-en-FADEIN.mp4
- 3x EN (predecessor upload, old name, same audio as ORIGINAL): https://muse.ai/files/1299464149925011/1450094966542875/pau0r7kqj2nbr9iwrw57sifv/dream-girl-theme-v2.1-vocal.mp3
- 3x JP (predecessor upload, OWNER ONLY): https://muse.ai/files/1299464149925011/1845441596591266/jj82170fvhla7c0ydv6lb385/dream-girl-theme-v2.1-vocal-jp.mp3
- Branch: music/theme-song-v2-vocal @ 8cfad33. Release: theme-song-v2-vocal (34 assets). NO MERGE. v1 + v2 untouched.
