# CHECKPOINT — Dream Girl hyperpop song in the style of 100 gecs "hand crushed by a mallet"
Owner order 2026-11-14 ~22:19 CT, sent from the road. Workdir: ~/workspace/_dreamgirl-gecs-song-20261114/

## THE ORDER (his words)
"Need to make a song like this and with lyrics like it but centered around the words dream girl but like this lyrics and mixing and beat and with our vocaloid a new voice for the one we made the intro song with but a new voice in this range a high male voice almost high to be female pitch like this song"
Link: https://music.youtube.com/watch?v=sdvNT8Kkc_M

## THE REFERENCE (verified 2026-11-15 04:21 UTC via page fetch)
- "hand crushed by a mallet" — 100 gecs, Laura Les & Dylan Brady. Album 1000 gecs (2019), Dog Show Records. Hyperpop.
- Laura Les sings it in a very HIGH, pitch-shifted voice — almost female pitch. That is the exact vocal range the owner wants for the new voice.

## THE JOB — NEW original song, NOT a copy, NOT a remix of the theme
1. STUDY the reference for real: BPM, key, structure, beat, mixing, lyrics style. Write the study down. Do NOT copy melody, lyrics, or samples — new original work in that style.
2. LYRICS: draft EN + JP lyrics in the gecs style, centered on "dream girl" + show language (diary pink, B&W manga, Tammy, the pink world). He judges the draft and may write his own after hearing it — same as the theme process.
3. BEAT: build a NEW hyperpop instrumental in the gecs style. DO NOT TOUCH the locked theme v1 (branch music/theme-song-v1) or v2. Separate new song, new branch.
4. NEW VOICE = Male Singer 2 (next open slot — Singer 1 is the theme voice, tenor F3-F#4; Female Singer 1 and Singer 3 still open). HIGH male voice, almost female pitch, like Laura Les on this track. Use the proven pipeline in ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/ (DiffSinger/LIEE + lilypond sing.py + avanna_shape + v19 mix chain) + owner's WORLD pipeline (avanna_style.py — F0/formant shift up). Evaluate: (a) male DiffSinger bank (CANARY baritone / TIGER male) shifted UP with WORLD pitch+formant transform, (b) LIEE shaped higher. Pick what ACTUALLY sounds like a high male near-female voice — prove with a test render + own-ears judgement, do not pick by label. MEASURE the new voice's real range (like Singer 1's tenor numbers) and write the measured range + what it sounds like into the preset description as DATA. Save TWO ways, same as Singer 1: DG-Male-Singer-02-RAW (dry) and DG-Male-Singer-02-MIXED (full vocal chain). Save the song's production as Producer Pack 2 in the same preset-shelf format as Pack 1.
5. RENDER the full song (vocals + beat), mix/master like the reference (loud, maximalist hyperpop), deliver WAV + MP3. Stage on NEW branch music/dream-girl-gecs-song, NO MERGE. Report the playable link when done.

## PIPELINE (proven, from the Avanna lane)
- Venv: ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv (numpy, mido, pyworld, onnxruntime, pyyaml).
- sing.py (lilypond) with write_wav patched: BytesIO in memory + 30 retries x 5s on PermissionError (quota flicker).
- LIEE MM 2.8 bank at liee-bank/ (581M pack, 640M bank). CANARY/TIGER: male DiffSinger banks (need to check if downloaded locally).
- avanna_shape_liee.py (formant x1.2, F-minor autotune, breath x0.5), mix_vocal_v2.sh (v19 chain).
- avanna_style.py (owner's WORLD): F0 x1.682 (+9 st), formant same ratio, breathiness x0.5. avanna_style_autotune_v7.py: pitch x2.73, formant x1.5, snap to key, 55ms glide.
- LONG RENDERS: launch in the FOREGROUND, let the tool background the session (no nohup, no redirect, no head pipe).
- Disk 121G/82% used, 28G free. RAM ~3.9G avail.

## REFERENCE FACTS (verified 2026-11-15 04:21 UTC)
- Link confirmed: "hand crushed by a mallet", 100 gecs, Laura Les & Dylan Brady.
- Key C# minor; tempo ~85 BPM half-time / ~170 BPM double-time feel; duration 2:06; chords C#m, G#m, A, E, F#m (Chordify/ChordU/Gemtracks agree on C#m; BPM 83-85, double-time 169-170).
- Our song: C# minor, 170 BPM, ~2:00-2:10. NOT a copy — new original work in that style.

## PRESET SHELF (branch music/studio-presets, HEAD f5afc79)
- Path: show/production/tooling/studio-presets/ — singers/DG-Male-Singer-01-RAW|MIXED/PRESET.md (format to copy), producers/Dream-Girl-Producer-Pack-01/ (PRODUCER-PACK.md + build_theme.py + stems), producers/DG-Producer-Pack-02/OPEN.md (this song fills it), engineering/ (DG-Vocal-Chain-v2, DG-Vocal-Up-2x/3x, DG-Loudnorm-House, DG-Fade-In-1Bar).
- Singer 1 = LIEE vocal, TENOR, EN F3-F#4, median C4 268 Hz, tessitura A#3-E4. Owner's ear rules: it sounds male, so it IS Male Singer 1.
- Singer 2 = THIS song's voice. Save RAW + MIXED with MEASURED range in the preset description (data, not labels).

## VOICE PLAN (parent's part)
- shape_singer2.py written (WORLD + autotune, C# minor snap): pitch_ratio + formant_ratio params, 55ms glide, breath x0.5. Candidates: (a) LIEE at high MIDI (A4-C5) pitch x1.0 formant x1.2; (b) CANARY male bank shifted up pitch x1.26 (+4st) formant x1.15; (c) CANARY pitch x1.414 (+6st) formant x1.2. Pick by MEASUREMENT (median F0, range, centroid via ~/workspace/_dg-vocal-range-20261113/analyze_vocal_range.py) — the owner is the final ear, no literal playback available to this lane.
- NOTE: owner's original avanna_style.py is NOT on local disk anymore (music-pullin dir gone). The adapted shapers (avanna_shape_liee.py + this shape_singer2.py) carry the WORLD pipeline forward.

## LANES SPAWNED (2026-11-15 ~04:25 UTC)
- ad04a77f: reference study + EN/JP lyrics draft (STUDY.md + LYRICS-draft.md).
- 48ce9681: hyperpop beat + topline MIDI (dream-girl-gecs-beat.wav + topline.mid/.txt + BEAT-README.md). Reads build_theme.py first.
- ea37d9fb: male bank hunt — CANARY + TIGER download + verify (BANKS.md).

## STATUS
- [x] CHECKPOINT.md created (2026-11-15 ~04:21 UTC)
- [x] Step 1: reference study (BPM/key/structure/beat/mix/lyrics style) — STUDY.md written 2026-11-15 ~04:30 UTC. Verified: C# minor, 170 BPM (85 half-time), 2:06, chords C#m–F#m–A–G#, melody F#2–G#5, 0.5 beats/note. Full lyrics studied from eLyrics; structure estimated from lyric/chord layout (8-bar intro, 16-bar verses, 16-bar chorus, 4-bar post-chorus + breakdown, 8-bar outro). Firewall: style borrowed, no line/melody/riff copied.
- [x] Step 2: EN + JP lyrics draft — LYRICS-draft.md written 2026-11-15 ~04:35 UTC. "dream girl (pink ink)", 170 BPM, C# minor, ~2:04, 88 bars: intro, verse 1, chorus, verse 2, breakdown/bridge, final chorus, outro. All lines original, in Dream Girl canon language (diary pink, B&W manga, Tammy, Janae's buckles, Quezada's blue/red guardians, Neptune blue). EN + JP (same melody, romaji + gloss). Softened the reference's profanity to "what the hell" — owner's call to escalate.
- [x] Step 3: new hyperpop beat — DONE (lane 48ce9681). dream-girl-gecs-beat.wav (21,903,718 B, 2:04.17, 44.1kHz stereo, -13.92 LUFS / -0.72 dBTP). build_beat.py re-runnable ~30s. Topline: 165 notes A4-D5, mostly A4-C5, 19-20 phrases, topline.mid + topline.txt. Structure rebuilt to the corrected lyrics map (no pre-chorus).
- [x] Vocals score built (parent): build_vocals_json.py — the lyrics are ~3x denser than the topline (479 syllables vs 165 notes), so each phrase is re-rhythmed onto an eighth-note grid (0.5 beats/note, the reference's density), keeping the topline pitch contour. dream-girl-gecs-vocals.json: EN 498 notes (481 sung + 17 melisma), JP 498 notes (same grid, morae chunked per line), range A4-D5 (69-74), no octave shift. Added bridge-phrase2 (bars 58-59, no topline — fixed pitches B4/A4) for the guardians lines.
- [ ] Step 4: Male Singer 2 voice — bank hunt RUNNING (lane ea37d9fb; CANARY v106 + TIGER v106 confirmed on GitHub, downloading). LIEE TEST DONE (candidate A): S04 chorus1a rendered with LIEE at the high topline in 177s (sections/dream-girl-gecs-S04-chorus1a-liee-vocal.wav, 3,662,938 B, audio in every 2s window 28-40s, peak 0.504). MEASURED (measure_voice.py, YIN, same method as Singer 1): raw median 576.5 Hz = D5, range B4-D#5, tessitura C#5-D5, 85.8% above C5, centroid 2981 Hz. Shaped (shape_singer2.py pitch x1.0 formant x1.2 C# minor snap): median 584.1 Hz = D5, range B4-E5, tessitura C5-D5, 82.8% above C5, centroid 2425 Hz. VERDICT SO FAR: LIEE-high measures as a SOPRANO (median D5) — likely TOO female for "high male almost female pitch". The male-bank test (candidate B) decides: a male bank rendered high should keep male formants (lower centroid) at the same pitch. DO NOT start the full render until the voice is picked. render_sections.py written (11 sections, resumable, --voice flag for CANARY/TIGER).
- [ ] Step 5: full song render + hyperpop mix/master (WAV + MP3)
- [ ] Step 6: stage on branch music/dream-girl-gecs-song (NO MERGE) + playable link

## NEXT STEP
Step 1: reference study — verify BPM/key/structure from the web + listen/analyze; read the preset shelf (Producer Pack 1 / Singer 1) for the save format.

## MALE DIFFSINGER BANK HUNT (subagent lane, 2026-11-15 ~04:25 UTC)
- Official sources confirmed live: spicytigermeat/canary_diffsinger + spicytigermeat/tiger_diffsinger (GitHub releases). Both v106 packs return HTTP 200 (HEAD-checked). v110 CANARY guess 404s — no such tag; v106 is the latest proven tag (Apr 29 2024, Reflow backend, Korean XLS).
- Expected sizes (lilypond pipeline-notes, proven): CANARY v106 ~520 MB, TIGER v102 540 MB (v106 TIGER also 200-OK, size TBD on download).
- License note: TIGER + CANARY are CC BY-NC-ND 4.0 + Commons Clause — free for non-commercial/personal use; commercial use needs a paid license ($35 TIGER on Ko-fi). Flag for parent/owner before any commercial release.
- NEXT: download CANARY v106 first (one at a time, disk 28G free), verify + --inspect, then TIGER v106.
- CANARY v106 DONE (2026-11-15 ~04:51 UTC): pack 545,141,676 B (520 MiB, matches pipeline-notes), zip test clean. Bank extracted to banks/canary/ (559M, 51 files). dsconfig.yaml + acoustic.onnx 327,741,679 B (exact) + dsvocoder/tgm_hifigan_v105.onnx. --inspect CLEAN (exit 0): acoustic/dsdur/dspitch/vocoder all load, interfaces declared; 3 voice modes arc/spark/voltage; EN dict 10,973 entries. NOTE: download hit quota-wall flicker twice (curl exit 23 at 517MB, resumed with -C -; unzip failed twice with "Disk quota exceeded" on acoustic.onnx) — solved with banks/extract_retry.py (per-file in-memory write + 40x5s retries). canary_pack/ deleted after extraction (redundant).
- NEXT: TIGER v106 download (same procedure).
- TIGER v106 DONE (2026-11-15 ~05:45 UTC): pack 555,302,285 B (529.6 MiB), zip test clean — 108 curl -C - resume tries over ~50 min through the quota flicker. Bank extracted to banks/tiger/ (569M, 69 files). dsconfig.yaml v106 + acoustic.onnx 327,741,679 B + dsvocoder/tgm_hifigan.onnx. --inspect CLEAN (exit 0): all models load; 7 voice modes fresh/disco/electric/vinyl/glam/mystic/royal; EN dict 10,973 entries. Note: dsconfig's `dictionary: dsacoustic/dictionary.txt` is a stale reference (file absent; dicts live in dsdur/dspitch, inspect reads them fine). Pack zip + tiger_pack/ deleted after extraction (plugins saved to banks/tiger-plugins/). BANKS.md complete.
- MALE BANK HUNT COMPLETE (2026-11-15 ~05:47 UTC): CANARY ✔ + TIGER ✔, both downloaded from official GitHub releases, extracted, verified, inspect-clean. NEXT for parent: test renders of each (option a) vs LIEE shaped higher (option b), pick by ear. Neither bank publishes a pitch range — measure from test renders. License flag: both CC BY-NC-ND 4.0 + Commons Clause — commercial use needs a paid license; flag owner before any commercial release.
- TIGER v106 IN PROGRESS (2026-11-15 ~05:05 UTC): official URL https://github.com/spicytigermeat/tiger_diffsinger/releases/download/v106/TIGER_DS_v106_PACK.zip (HEAD 200). Download at 104 MB / ~540 MB, resuming in a curl -C - loop — quota-wall flicker cuts each try after a few MB. FREED 520M by deleting the redundant CANARY pack zip (bank already extracted+verified; plugins+readme saved to banks/canary-plugins/). /tmp is tmpfs 512M/196M free — too small for staging. TIGER partial: banks/TIGER_DS_v106_PACK.zip. NEXT: keep resume loop running until complete, then stream-extract (unzip -p inner zip, delete pack, extract_retry.py to banks/tiger/), then --inspect.

## BEAT LANE (2026-11-14 ~22:30 CT)
- Tooling check: Avanna venv has numpy/mido/pyworld but NO scipy; system python3 has numpy 2.5.4 + scipy 1.18.1, no mido — theme's MIDI writer is pure-Python, so build with system python3. ffmpeg present.
- Plan: NEW original hyperpop beat, C# minor, 170 BPM, 88 bars ≈ 124.8s (2:05), 44.1kHz stereo. Sections: intro 4 / verse1 16 / pre 4 / chorus1 16 / verse2 16 / ska bridge 8 / chiptune drop 4 / final chorus 16 / outro 4. Chords C#m-G#m-A-E (+F#m in bridge). Topline high male, mostly A4-C5 (69-72), peaks D5 (74).

## SECTION MAP CORRECTION (2026-11-14 ~22:27 CT, parent order)
- LYRICS-draft.md timing map is canonical; first beat draft used the WRONG plan (pre-chorus bars 21-24, chorus 25-40). Corrected in build_beat.py: NO pre-chorus.
- Corrected map (88 bars, 170 BPM): intro 1-4 / verse1 5-20 / chorus 21-36 (C#m-A-E-G#) / verse2 37-52 / breakdown 53-60 (4 ska + 4 chiptune drop) / final chorus 61-76 / outro 77-88 (12 bars, riff returns, hard stop).
- Chords: verse/breakdown family C#m-F#m-A-G# loop; chorus C#m-A-E-G#. G# is major (dominant) in both.
- Topline re-mapped bar-for-bar to the same map (intro tag + outro tag added). Old RAW render deleted after re-render.

## BEAT LANE — DONE (2026-11-14 ~22:35 CT)
- Rebuilt to corrected lyrics map (no pre-chorus): intro 1-4 / verse1 5-20 / chorus 21-36 (C#m-A-E-G#) / verse2 37-52 / breakdown 53-60 (4 ska + 4 chiptune drop) / final chorus 61-76 / outro 77-88 (12 bars, riff returns, hard stop at bar 88).
- Deliverables: dream-girl-gecs-beat.wav (21,903,718 B, 2:04.17, 44.1kHz stereo, measured -13.92 LUFS / -0.72 dBTP), build_beat.py (re-runnable, system python3 numpy+scipy), topline.mid (7 tracks, 170 BPM, 165 topline notes), topline.txt, BEAT-README.md.
- Topline range A4 (69) to D5 (74), mostly 69-72. 19 phrases, syllable slots in topline.txt.
- Verified: per-section RMS all non-silent; drop thinned (0.099); glitch bar dropout 0.051 -> slam 0.191; MIDI tempo 352941us = 170 BPM; RAW intermediate deleted (disk).
- Did NOT touch locked theme v1/v2. Nothing failed; one fix during build: tempo-meta byte value corrected (0x0562AD), one syntax typo fixed.
- NEXT (other lanes): lyrics fill topline slots; Male Singer 2 voice; full song render + stage on branch music/dream-girl-gecs-song (NO MERGE).
## OWNER MIXING DIRECTION (2026-11-14 ~23:13 CT — governs the mix + preset saving)
1. BEAT-TO-VOCAL LOUDNESS RATIO: theme song (Producer Pack 1) is the baseline ratio. This song has more bass and energy, so the beat may run a LITTLE louder than the theme — but the VOCALS must be AT LEAST as loud as the first song's vocals, at minimum in the intro. Do not let the louder beat bury the vocal.
   - BASELINE (measured by the v2.1 lane with separated buses, DG-Vocal-Chain-v2 + DG-Vocal-Up-3x): 3x EN vocal vs ducked beat — hook -30.7 vs -29.8 dB = vocal -0.9 dB (essentially equal to the beat); chorus1 -29.9 vs -25.7 = -4.2 dB; fin-chorus -4.2 dB. Presence band (2-5 kHz) chorus1: vocal +3.5 dB over ducked beat. Beat duck ~3-4 dB GR while singing.
   - MY FILE CHECK (this lane, window RMS): theme v2 EN vocal bus (PRE vocal-up) hook 0-6.4s = -42.4 dB RMS; the 3x vocal-up stack sits ~+12 dB above that. So the v2.1 vocal-bus target is ~-30.7 dB RMS in the hook window.
   - MY SONG'S TARGET: intro hook vocal bus RMS >= -30.7 dB (theme 3x level) AND vocal-to-beat ratio in the intro >= -0.9 dB (vocal essentially equal to the beat, never buried). Use the v2.1 method to get there (vocal gain + parallel comp + presence lift + broadband sidechain duck on the beat, 2-3 dB GR) — do NOT just crank the vocal gain.
2. MIX INDUSTRY STANDARD: professional mix per this song's genre — loud maximalist hyperpop, done to industry standard, not a rough demo mix.
3. PRESETS LIKE THE FIRST SONG: save everything the way Pack 1 was saved — singer RAW + MIXED, vocal chain preset, full Producer Pack 2 (beat template + stems + mix-bus + engineering presets) in the same shelf format. Nothing half-saved.
- This does not change the voice pick or the song — it governs the mix and preset saving. Do not re-render finished work for this; apply going forward.
STAGING NOTE: written to /opt/ because the workspace disk-quota wall blocked the CHECKPOINT.md append (2026-11-15 ~05:15 UTC, 6 retries failed). Merge into ~/workspace/_dreamgirl-gecs-song-20261114/CHECKPOINT.md when the flicker clears.

## OWNER ENGINEERING DIRECTION, ADDITION (2026-11-14 ~23:15 CT — on top of the 23:13 mixing direction)
Engineer EVERYTHING in the style of the song this one is inspired by (100 gecs "hand crushed by a mallet") and toward that genre's standard — hyperpop. Not just the mix: the vocals mixed, the track mixed and mastered, the engineering and the production, vocally and beat-wise and instrumentally, mix-wise and master-wise, all of it toward the hyperpop genre standard and the reference's sound. Industry standard for THAT genre, professional throughout. This is the bar for the final deliverable, not a rough cut.
- This does not change the voice pick or the song itself. Apply going forward in the vocal mix, the track mix, and the master.
- ENGINEERING CONSEQUENCES (this lane's read, recorded for the mix):
  - Vocals: hard autotune snap (C# minor, 55ms glide — already planned), bright + present + upfront, light saturation for hyperpop character; vocal chain stays DG-Vocal-Chain-v2 based, tuned for hyperpop brightness.
  - Track mix: loud maximalist (beat already -13.92 LUFS), heavy 808 saturation, bright arps, wide stereo, punchy drums — the beat lane built this in.
  - Master: hyperpop genre standard is LOUD (reference is ~-7 dB per Gemtracks) — master the final to ~-9 LUFS integrated / -1 dBTP, NOT the -14 LUFS house spine. DEPARTURE NOTE: the -14 LUFS house spine was set for the dreamy-pink theme (a different genre); the owner explicitly ordered the hyperpop genre standard as the bar for THIS song, so the loud master is the primary deliverable. Keep the -14 LUFS version only if the parent asks — do not ship two masters by default.

## VOICE PICK — MALE SINGER 2 = CANARY (decided 2026-11-15 ~05:50 UTC, by measurement)
- All three banks rendered the S04 chorus (bars 20-28) at the topline and measured with YIN (measure_voice.py, same method as Singer 1):
  - LIEE raw: median D5 (576.5 Hz), centroid 2981 Hz. Shaped (f1.2): median D5, centroid 2425 Hz. = SOPRANO, too female.
  - CANARY raw: median D5 (584.1 Hz), range B4-E5, tessitura C#5-D5, centroid 2124 Hz. Shaped (f1.2): median D5, centroid 1654 Hz. Snap-only (f1.0): median D5 (588 Hz), centroid 1898 Hz.
  - TIGER raw: median D5 (576.5 Hz), range B4-D#5, centroid 2286 Hz. = mid male, brighter than CANARY.
- PICK: CANARY (JAE-03, male baritone, sharp voice, spicytigermeat, CC BY-NC-ND 4.0 + Commons Clause — flag owner before any commercial release). Same high pitch as the others (D5 median — the "almost female pitch"), but the DARKEST (most male) timbre: centroid 2124 raw / 1898 snap-only vs LIEE 2981/2425 and TIGER 2286. That is the "high male" sound.
- SHAPING: snap-only — pitch x1.0, formant x1.0, breath x0.5, C# minor autotune snap (55ms glide). NO pitch shift needed: CANARY sings the topline (A4-D5) natively. The formant-x1.2 variant measured darker (1654 Hz, possibly muffled) — rejected. The WORLD pitch-shift-up path (render low + shift up) is unnecessary.
- Caveat: no literal playback available to this lane; the owner is the final ear. The chorus is the highest part — the full-song median will sit lower (verses A4-C5), measured after the full render.
- NEXT: full EN render with CANARY (11 sections), then JP render with CANARY, then shape + mix + master + stage.

## EN VOCAL RENDER — COMPLETE (2026-11-15 ~06:36 UTC, CANARY)
- All 11 sections rendered with CANARY (line 1, steps=20). Sizes: S01 425,478 B; S02 1,670,654 B; S03 2,666,796 B; S04 3,662,938 B; S05 4,659,078 B; S06 5,655,220 B; S07 6,651,360 B; S08 7,647,502 B; S09 8,643,644 B; S10 9,639,784 B; S11 10,729,314 B. Total timeline 121.65s.
- Verified: every section has audio in its own bar window (RMS 0.08-0.20, peaks 0.54-0.90). Full EN vocal = sum of the 11 section files (each is placed on the timeline with leading silence).
- Incidents: the first --all run was SIGTERM'd mid-S02 (transient, ~05:55 UTC); per-section re-runs completed fine. S08 failed twice (quota flicker Errno 122 on the final write, then SIGBUS rc=-7) — retried after a clear window, completed on the third attempt (295s). Disk 122G/28G free; the quota wall flickers, retry on Errno 122.
- NEXT: JP render (line 2, same 11 sections, CANARY), then assemble + shape (snap-only) + mix + master.

## QUOTA WALL — TIGER BANK REMOVED (2026-11-15 ~07:05 UTC)
- The quota wall went SOLID (~07:00 UTC): 8/8 workspace probes blocked over 160s, JP --all died writing S04 vocals.json (Errno 122), S03 JP failed rc=-7 (SIGBUS). Disk 122G/28G free — the wall's threshold is ~122G.
- REMOVED: banks/tiger/ (569 MB, the losing candidate — CANARY won the voice pick). TIGER is fully documented in BANKS.md and re-downloadable from its official GitHub release URL (https://github.com/spicytigermeat/tiger_diffsinger/releases/download/v106/TIGER_DS_v106_PACK.zip) if ever needed. CANARY bank KEPT (the picked voice). Disk dropped to 121G and workspace writes work again.
- JP status: S01 + S02 done; S03 failed (SIGBUS); S04+ not attempted. Resuming --all (skips existing).

## PIPELINE LOSS — AVANNA WORKDIR DELETED 07:06Z (2026-11-15 ~01:25 CT, quality loop run 107)
- A disk-staging finisher DELETED the shared Avanna workdir ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/ (sing.py, venv, LIEE bank) at 07:06Z, against the HOLD that said not to clear it while song lanes are using it. Verified gone. My own song workdir is INTACT.
- JP RENDER DIED AT S09 on this loss: the JP --all run completed S01-S08, then died starting S09 with FileNotFoundError: /home/hatch/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/bin/python3 no longer exists. JP status: S01-S08 DONE (in sections/), S09-S11 OWED.
- EN status: COMPLETE + stitched (vocal-en-canary-raw.wav, 11,045,796 B). CANARY bank intact in banks/canary/. TIGER bank already removed (quota wall, see above). Voice pick CANARY stands.
- RESTORE: in progress under lane f1877fe9 — downloading the 4 release parts from Release theme-vocal-avanna-workdir-20261114 (mhvnsnt/dream-girl) to ~/workspace/_disk-stage-20261114/restore-avanna/, then hash-verify + reassemble (expected sha a1565101...). ~2.5h at ~16MB/min; may NOT finish before the next VM reboot (~07:50Z, gh download has no resume).
- DO NOT re-run the JP render until the restore completes. Do NOT rebuild the pipeline from scratch; the restore is the path. (I had started my own duplicate download of the same parts minutes before the parent's message — KILLED it + cleaned the partial files to avoid duplicating f1877fe9; the restore lane's own download is confirmed running, pid 58526.)
- The dark feminine successor is blocked on the same restore. The owner has NOT been told (1:30am, driving) — lane-level recovery, not an owner decision.
- NEXT (after restore completes): re-run JP --all (resumes at S09) -> stitch JP -> shape (snap-only) -> mix + master -> stage -> link.

## SUCCESSOR RESUME (2026-11-15 ~04:17 CT, lane 947bf33c)
- Pipeline RESTORED + VERIFIED ~04:14 CT (f1877fe9): workdir back, 2.4G, 4899/4899 entries, tar --compare exit 0, venv python runs. Workdir HELD — do NOT clear.
- Entry point verified: venv/bin/python3 exists; sing.py at lilypond-skill/lilypond-music/scripts/sing.py (NOT at workdir root). render_sections.py (gecs workdir) calls it via sys.executable — run render_sections.py with the AVANNA venv python.
- JP state verified: sections/ top-level S01–S08 canary-vocal.wav are the JP renders (S01 JSON line=2, sizes match EN timeline lengths as expected — same grid). sections/en/ holds all 11 EN wavs (archived). sections/jp/ empty (render_sections.py writes to sections/ top-level, not per-language dirs). S09 log empty — died on the missing venv python, consistent with the pipeline-loss report.
- BLOCKED ON RENDER SLOT: dark feminine lane (5dbd423e) is ACTIVELY rendering right now (pid 40459 sing.py, S06-chorus1b, Hanami --all line 1). RAM available dropped 2427 → 1706 MB. Per the parallel-lane constraint (renders one at a time), JP --all WAITS until its render finishes. Do NOT launch concurrently.
- NEXT: when the slot is free, run: venv/bin/python3 -u render_sections.py --all --voice banks/canary --line 2 (skips existing S01–S08, renders S09–S11). Then stitch JP → shape snap-only → mix + master → stage → link.

## JP VOCAL BROKEN — PHONEME FIX DONE, ROMAJI JSON VERIFIED (2026-11-15 ~04:50 CT, lane 947bf33c)
- FINDING (this lane, ~04:20 CT): JP S01–S08 in sections/ top-level are BROKEN-QUIET (bar-window RMS 0.0016–0.0061, peaks 0.010–0.050 — ~30x quieter than EN). Same broken-quiet signature as the Miyo literal-mode failure. S09–S11 owed. DO NOT ship these; they must be re-rendered.
- ROOT CAUSE (proven from phonemes.py + logs): `phonemes.py lookup()` has `WORD_CLEAN = re.compile(r"[^A-Za-z'’-]+")` — it strips every non-ASCII letter, so a kana word (ドリームガール) becomes "" and returns None before any dictionary/guess is tried. `phonemize()` then assigns a placeholder: the FIRST symbol in the bank's inventory (`voice.symbols and next(iter(voice.symbols))`). CANARY's inventory starts with `<PAD>`, `AP`, `SP` (silence/pad tokens) → near-silence. JP section logs confirm: "no pronunciation at all, sung as a placeholder: ドリームガール" (S01) and all JP words in S02. The EN phonemizer plugin cannot read kana; its G2P alphabet is a-z only.
- THE THEME'S JP IS ALSO PLACEHOLDER (proven ~04:25 CT): theme JP section logs show the same "no pronunciation at all, sung as a placeholder" for every JP word. The theme JP wav is LOUD only because LIEE's first inventory symbol is a real vowel (loud monotone vowel line, not real Japanese). Theme is LOCKED — NOT this lane's problem to fix; it only proves the pipeline has no working kana path.
- FIX (data-level, this song's JSON only — NEVER modify the shared pipeline): convert JP line-2 syllables/words to romaji so WORD_CLEAN keeps them and CANARY's EN phonemizer/G2P maps them to EN phonemes (English-accented Japanese, audible, CANARY voice).
- PER-NOTE WORDS REQUIRED (proven from phonemes.py): the JSON notes carry NO 'syllabic' marks, so phonemize() defaults every group to "syllabic=single" — every syllable-note is its own word and lookup() is called on that note's `word` field. So each note's `word` MUST be its own romaji chunk; a full-word romaji would be sung in full on EVERY note of the word. (Side finding: this is also why the EN line repeats whole words on multi-syllable notes — e.g. 'flip-ping' sings "flipping" on both notes. Pre-existing, EN is DONE, flagged for the parent, NOT re-opened here.)
- ROMAJI CONVERSION (build_jp_romaji.py, pykakasi + draft-romaji ground truth): kana via pykakasi Hepburn; kanji readings fixed against LYRICS-draft.md romaji (the *(...)* lines — the draft DOES have romaji, the checkpoint's earlier "no romaji" note was wrong). 24 single-kanji overrides (verb stems: 描=ega, 開=hira, 閉=to, 踊=odo, 止=ya, 言=i, 知=shi, 会=a, 床=yuka, 時=ji, 潰=tsubu, 楽=tano, 行=i, 住=su, 見=mi, 聞=ki, 思=omo, 眠=nemu, 入=hai, 足=ta, 深=fuka, 逃=noga, 日=nik, 君=kimi, 早=haya) + context-dependent (書=ka/ga by 落書き, 落=raku/o, 光=hika/hikari, 彼=kano/kare, 女=jo/onna, 一=i, 緒=ssho) + whole-chunk (のチ=nocha, ャン=n, へ=e) + trailing っ = geminate consonant of next chunk (t for ch/sh/ts: っち=tchi) + particle は=wa + ・ stripped. Draft "nacchatta" (informal cch) normalised to Hepburn "natchatta" (same sound) for verification only.
- VERIFIED: all 63 JP words match their draft line exactly (chunk romaji concatenated == draft romaji, 0 mismatches, 0 no-draft-line). Output: `dream-girl-gecs-vocals-jp-romaji.json` — 498 line-2 notes, 481 romaji notes, 17 melisma notes untouched, line 1 unchanged, original JSON NOT modified.
- RENDER PREP: render_sections.py needs a --vocals flag (VOCALS is hardcoded to dream-girl-gecs-vocals.json) — to be added. Broken JP S01–S08 top-level wavs (36 MB) to be moved to sections/jp-broken/ so --all re-renders them (it skips existing outputs). Then test S01 with CANARY + romaji JSON, measure bar-window RMS/peak (must be EN ballpark: RMS ~0.08–0.19, peak ~0.5–0.9, no placeholder warnings), then --all S01–S11, stitch, shape, mix/master, stage.
- DARK FEMININE JP WARNING: that lane finished EN (S14) and STARTED its JP --all (line 2, Hanami) ~04:55 CT, now on S06 — it is rendering JP with the SAME broken kana path and will produce broken-quiet JP. It needs the same romaji fix. Flagged here; the parent should brief that lane (do NOT kill its in-progress render).
- RENDER SLOT: still occupied by the dark feminine JP render (pid 50083 sing.py, S06-chorus1b-jp). Do NOT render until it finishes. RAM available ~2111 MB.
- NEXT: add --vocals to render_sections.py → move broken JP wavs to sections/jp-broken/ → wait for slot → test S01 romaji → --all JP S01–S11 → stitch → shape snap-only → mix + master → stage → link.

## RENDER WAITER + FINISHER (2026-11-15 ~04:47 CT, lane d81a7f77)
- JP romaji fix verified by predecessor (63/63 words, romaji JSON 215,508 B loads clean). Broken JP S01–S08 moved to sections/jp-broken/; --vocals flag present in render_sections.py (line 142).
- Slot check ~04:47 CT: dark feminine JP --all (Hanami) ACTIVELY rendering — pid 51822 sing.py on S08-verse2b of 14. Slot OCCUPIED; waiting. RAM avail 1,437 MB (below 3 GB bar — will re-check after their render ends).
- Prep verified: EN vocal complete (vocal-en-canary-raw.wav, 11,045,796 B), beat present, shape_singer2.py present, Avanna venv python + onnxruntime OK.
- NEXT: poll slot every ~5 min → test S01 romaji → --all JP S01–S11 → stitch → shape snap-only → mix + master → stage → link.

## RENDER WAITER + FINISHER — DONE (2026-11-15 ~05:45 CT, lane d81a7f77)
- Slot freed ~04:57 CT (dark feminine JP --all finished S14). S01 romaji test PASSED: RMS 0.10 in active windows (EN ballpark), peak 0.41, G2P produced phonemes for "doriimu"/"gaaru", ZERO placeholder warnings.
- JP --all COMPLETE ~05:10 CT (exit 0, ~10 min): S01 skipped (tested), S02–S11 all DONE. Verified: all 11 sections RMS 0.08–0.20, peaks 0.41–0.94, NO placeholder warnings in any S-log. The romaji fix WORKS end to end.
- Stitched JP: vocal-jp-canary-raw.wav (11,045,796 B, 125.24 s).
- Shaped snap-only (shape_singer2.py 1.0/1.0/0.5): vocal-jp-canary-shaped.wav + vocal-en-canary-shaped.wav (11,046,212 B each).
- Voice measured (YIN, same method as Singer 1): EN median C5 528.1 Hz, JP median C5 534.5 Hz, robust range A4–E5, tessitura C5–D5, centroid ~1.9 kHz (dark male timbre at female pitch).
- EN INTELLIGIBILITY — CONFIRMED DEFECT (proven from phonemes.py + JSON): EN JSON has NO syllabic marks, so every note sings the FULL hyphenated word — 72 spots, 163 notes ("diary" 3x x4, "diary's" 3x x3, "everybody" 4x x2, "Tammy's" 2x x4, "pages" 2x x4...). NOT re-rendered (brief: report only, owner decides). Fix = per-syllable words + re-render, same method as the JP romaji fix.
- Vocal chain (mix_vocal_gecs.sh, DG-Vocal-Chain-v2 @ 170 BPM, delay 265 ms): measured chain loss ~23 dB (comp ~7 dB + amix normalize -6 dB + aecho out-gain -6 dB + chorus) — EXPECTED, level restored by vocal-up gain at mix time. Mixed vocals: vocal-{en,jp}-canary-mixed.wav (22,123,634 B each, 125.42 s, stereo).
- Mix + master (mix_gecs.py): vocal-up +26 dB (set from measurement), sidechain duck threshold -17 dB ratio 2. FINALS: dream-girl-gecs-en.wav/mp3 (-9.85 LUFS / -0.68 dBTP), dream-girl-gecs-jp.wav/mp3 (-9.69 LUFS / -0.80 dBTP). Intro ratio vs ducked beat: -0.6 dB EN / +1.0 dB JP (bar >= -0.9 dB — MET). Intro vocal bus -17.7 dB EN / -16.1 dB JP (bar >= -30.7 dB — MET). Chorus vocal-forward +5.1/+4.9 dB (hyperpop). Duck GR: chorus -3.5 dB, verse -1.6/-1.9 dB, intro -0.3/-0.4 dB.
- PRESETS SAVED: library/singers/DG-Male-Singer-02-RAW/ (PRESET.md + render_sections.py + build_vocals_json.py + build_jp_romaji.py) + library/singers/DG-Male-Singer-02-MIXED/ (PRESET.md + shape_singer2.py + mix_vocal_gecs.sh) + library/producers/DG-Producer-Pack-02/ (PRODUCER-PACK.md, OPEN.md marked FILLED). Library is the local working copy of branch music/studio-presets — stage to the branch.
- MIX-REPORT.md written. NEXT: stage finals + sources to branch music/dream-girl-gecs-song (NO MERGE) + presets to music/studio-presets + playable links (mp3) → owner's verdict.
