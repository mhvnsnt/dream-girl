# CHECKPOINT — Dream Girl Theme Song: Avanna Vocaloid Vocal Layer (v2)
Owner order 2026-11-13 ~13:34 CT. Workdir: ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/

## THE LOCK (owner's words, 2026-11-13 ~13:34 CT)
- He showed theme v1 to the first person — they said it's cute, they like the song, the song makes it cuter.
- SAVE v1 AS THE FIRST ORIGINAL INSTRUMENTAL. The v1 vocal guide synth stays as PART of the instrumental.
- DO NOT MODIFY v1. When the owner says to add vocals, do NOT fuck with the instrumental — it stays exactly like that unless he says to add more to the instrumental or the production.
- The vocal layer is built ON TOP of v1 as a NEW version (v2), leaving v1 untouched.
- v1 lives on branch music/theme-song-v1, commit 7dc5162, release theme-song-v1.
- v2 = v1 instrumental (untouched) + new Avanna-style vocal layer. New branch (music/theme-song-v2-vocal). NO MERGE.

## TASK
Build a real AVANNA-style Vocaloid vocal layer:
1. Find his Avanna/Vocaloid work in his repos (Avanna, Vocaloid, vocal synth, voicebank, UTAU, SynthV, DiffSinger).
2. Research Avanna for real (Zero-G Vocaloid 3, female English, clear powerful voice) + how Yameii/Deko use Vocaloid-style vocals. Write AVANNA-RESEARCH.md.
3. Pull in top-level free equivalents (SynthV Basic + Eleanor Forte Lite, OpenUtau, DiffSinger, UTAU). Prove with a real rendered vocal test.
4. Combine/wire them to work like Avanna.
5. Build v2: sing draft lyrics (EN + JP, from _dreamgirl-theme-song-20261113/LYRICS.md) with the Avanna-style synth. Mix/engineer vocal ON TOP of locked v1 instrumental. Full producer/engineer work.
6. Deliver v2 audio (WAV + MP3) + intro video with vocal version, staged on new branch, NO MERGE.

## STATUS
- [x] CHECKPOINT.md created (2026-11-13 ~13:35 CT)
- [ ] Step 1: search his repos for Avanna/Vocaloid work
- [ ] Step 2: Avanna research note
- [ ] Step 3: pull in + prove free vocal synth(s)
- [ ] Step 4: wire to work like Avanna
- [ ] Step 5: build v2 vocal version
- [ ] Step 6: stage + report

## NEXT STEP
Step 1: search GitHub mhvnsnt/* repos + local ~/workspace for Avanna/Vocaloid/voicebank/UTAU/SynthV/DiffSinger material.

## STEP 1 FINDINGS (2026-11-13 ~13:40 CT)
OWNER'S AVANNA WORK — FOUND, in ~/workspace/your_files/music-pullin/ (pulled 2026-10-29 from Mochiichao repo):
- repo-files/tools/music-production/ — 56 files: the title/intro production suite, 19 vocal-mix build generations (v2-v19), AVANNA-style autotune family (pyworld, avanna_style_autotune*.py x8 + rubberband_autotune_v1.py), pedalboard_master.py, measure_lead_mix.py, reverse_engineer.py.
- avanna_style.py — WORLD vocoder transform of Mars's OWN voice: F0 x1.682 (+9 semitones), formant shift same ratio, breathiness x0.5. Target: neptune-babii median ~350 Hz from Mars raw ~210 Hz. No AVANNA voicebank used/copied/shipped.
- avanna_style_autotune_v7.py — WORLD + smooth autotune: pitch x2.73 (code; docstring says 2.0), formant x1.5 (code; docstring says 1.4), snap to D major, 55ms glide, gap interpolation, breathiness x0.5.
- build_vocal_mix_v19.sh — full vocal mix chain v19: rubberband autotune + two-pass feminine shift (pitch x2.8, formants x1.4), lead HP 150, mud cuts, EQ boosts 3k/5k/8k/12k, de-esser, compressor, Haas widening, chorus, dotted-eighth delay 321ms, sidechain ducking, limiter 0.89.
- reverse_engineer.py — measures a reference song -> JSON preset (pitch ratio to 350Hz AVANNA/neptune target).
- instruments-soundfonts/FluidR3_GM.sf2 (148MB, hash-verified), plugins-equivalents/ (Surge XT, Dexed, ChowTapeModel VST3, load-tested in Pedalboard), music-wave stack (custom_dsp.py, digital_fairy_chain.py, 20-DSP vocal-chain spec).
- GitHub code search: NO "Avanna" hits in mhvnsnt repos; "Vocaloid" hit = VMD dance data (not vocal synth); "DiffSinger" hit = TRIPPEDD audit listing tools/diffsinger/ in the archived tools folder (tools-archive-2026-10-31, mhvnsnt/western-heart).
- music-pullin venv is GONE (NO VENV dir). System Python has NO pyworld, NO pedalboard, NO rubberband, NO fluidsynth, NO espeak-ng. ffmpeg only.
- v1 theme: 150 BPM, F minor, 99.6s, 62 bars. Melody F minor pentatonic, guide range F4-Ab5. AVANNA optimum range D2-G4 (per LYRICS.md) -> vocal take sits an octave down (F3-Ab4) or re-voiced into her range.
- LYRICS.md (EN + JP drafts, canon-centered) read. SYNC-MAP.md read (hit points, bar map).

## STEP 2 RESEARCH (in progress)
- AVANNA confirmed: Zero-G VOCALOID3, female English, released 2012-12-22. Voice: Irish singer "Rachel". Celtic-style, soft, clear + sweet, improved consonants. Notable: Porter Robinson "Worlds" (Sad Machine). Yameii's viral "Baby My Phone" voice IS Avanna (confirmed via Instagram post 2025-11-03). 213 songs.
- SYNTHV STATUS CHANGE (critical): as of Nov 2026, Dreamtonics NO LONGER offers Synthesizer V Studio Basic for free — only a 14-day Studio 2 Pro trial, trial voices 7-day, 40 notes/group, NO audio export with trial voices, needs internet + account. The v1 lane's SynthV Basic recommendation is STALE. Eleanor Forte Lite (free, monopitch, English, female) still exists as a voicebank but needs the Studio 1 editor.
- => Free path ranking now: (1) OpenUtau (free, open, Linux AppImage, UTAU voicebanks + DiffSinger models, no limits), (2) DiffSinger (free; owner already has tools/diffsinger/ in archive; official models Chinese — need English model), (3) owner's own WORLD pipeline as the Avanna-shaping layer on top of any voice source.
- NEXT: venv + pyworld install; OpenUtau + English voicebank research; read v1 build_theme.py for exact melody notes.

## STEP 2 RESEARCH — AVANNA + FREE PATHS (2026-11-13 ~20:20 UTC)
- AVANNA (confirmed via Vocaloid Wiki/Wikipedia): Zero-G VOCALOID3, female English, released 2012-12-22. Voice: Irish singer "Rachel". Celtic-style, soft, clear + sweet vocal, improved consonants. Originally an elf (fantasy), redesigned anime-style at Yamaha's request. Notable: Porter Robinson "Worlds" (Sad Machine). 213 songs. Yameii's viral "Baby My Phone" voice IS Avanna (Instagram 2025-11-03). Optimum range D2-G4 (per v1 LYRICS.md).
- OWNER'S 20-DSP VOCAL CHAIN DOC FOUND: repo-files/show/production/tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md — Digital Fairy human chain (formant +3.5-5.5st first, air layer, robotic clamp speed 0, glitch sheen OTT 15-20%), Vocaloid 5 + Avanna official path (Editor first, Avanna V3 second, Authorizer; CHA +25-45, EXC +35-50, AIR/BRE +15-25, MOU +20-40, VEL 95-115, vibrato 0-10% or Robot), Deko dual bus (Insert 10 Avanna/Yameii: HPF 150, Auto-Tune Soprano speed 0, OTT 20%, Fresh Air +5, Soothe2, reverb/delay ~15% wet; Insert 11 human digi bus; Insert 12 master glue), 20-module DSP specs, free-stack mapping (Pedalboard, Basic Pitch, Whisper, Chatterbox/Kokoro, ffmpeg loudnorm -14 LUFS / -1 dBTP house spine). UNLOCK note: owner authorised 2026-10-28 to unlock Avanna via OFFICIAL path only; no serial/key/patcher anywhere.
- SYNTHV STATUS (Nov 2026): Studio Basic NO LONGER offered free — only 14-day Studio 2 Pro trial, trial voices 7-day, 40 notes/group, NO audio export with trial voices. v1 lane's SynthV recommendation is STALE. Eleanor Forte Lite still exists but needs Studio 1 editor.
- OPENUTAU + DIFFSINGER = the free path (confirmed Nov 2026): OpenUtau free/MIT, Linux, no limits; DiffSinger neural voicebanks; English phonemizers. Headless: freneticphonetic/OpenUtau-CLI fork (tested 2026-05-11) OR lilypond-music-agents-skill sing.py (Python + onnxruntime, drives DiffSinger ONNX directly, proven with TIGER/CANARY/TRITON/LIEE).
- VOICEBANK GENDERS (checked): CANARY is MALE (JAE-03, baritone) — NOT the female voice. TIGER is male. Miyo AI / Xiao Meihua is FEMALE (22, EN/JA/ZH, ~65min, tigermeat) but download is via carrd (no direct link found). LIEE (Immortal Idol) is FEMALE-presenting (nonbinary female, 22+), EN/JA/Tagalog/Spanish, 2+ hrs, "slightly nasal, operatic, powerful" — close to Avanna's clear/powerful character. LIEE MM 2.8 (283MB, smallest) direct GitHub release URL confirmed; proven with lilypond pipeline ("sings and times correctly", dsvariance works). LIEE has DIFFS EN phonemizer.
- DECISION: Plan A = lilypond sing.py (Python + onnxruntime, no .NET build) + LIEE MM 2.8. Plan B = OpenUtau-CLI + TIGER/CANARY (needs .NET SDK build, RAM-risky). Plan C = owner's WORLD pipeline on a synthetic voice.
- VENV: numpy 2.5.4 + mido 1.3.3 + pyworld 0.3.5 (setuptools pinned <81 for pkg_resources) — all import OK. Owner's avanna_style.py PROVEN on this VM (test tone -> Avanna transform, 2.00s out).
- v1 MELODY: full VOCAL score extracted from build_theme.py (bars 0-60, MIDI 65-77 = F4-F5). For Avanna range (D2-G4 = 38-67), transpose down one octave to F3-F4 (MIDI 53-65) for the vocal take.
- DISK: 29G free (81% used). RAM: 2.4G available — render in chunks, one render at a time.
- NEXT: clone lilypond skill, download LIEE MM 2.8, read sing.py + phonemes.py, run selftest.

## STEP 3 PROOF — VOCAL TEST RENDERED (2026-11-13 ~21:29 UTC)
- LIEE MM 2.8 downloaded (609,269,753 B, exact match) + extracted (581M pack, 640M bank).
- Bank: dsconfig.yaml + mm_ac_2.8.liee.onnx (245.6MB) + dsdur/dspitch/dsvariance + dsvocoder (nsf_hifigan) + Phonemizers + 18 language dicts. --inspect clean.
- sing.py (lilypond pipeline, onnxruntime 1.32.0 CPU) renders LIEE.
- HOOK TEST PROVEN: dream-girl-theme-v2-hook-test-vocal.wav, 8.4s, 44.1kHz mono, 740,924 B, peak 0.478, RMS 0.0939, singing in secs 0-6. Models used: acoustic + vocoder + dsdur + dspitch + dsvariance. Words NOT in the 208-entry dict were guessed by letter-to-sound rules (black, color, dream, girl, in, pink, then, white, write) — expected, small dictionary.
- vocals.json generated (build_vocals_json.py): 189 entries, EN line 179 sung notes (MIDI 53-65, F3-F4, Avanna range), JP line 139 sung notes, total 97.2s.
- Venv: numpy 2.5.4 + mido 1.3.3 + pyworld 0.3.5 + onnxruntime 1.32.0 + pyyaml 6.0.3.
- NEXT: full EN line render (background, ~15-25 min), then JP line, then Avanna shaping + mix.

## STEP 3 — SECTION RENDERS (2026-11-13 ~21:58 UTC)
- S08 (break) DONE at 20 steps in 7 min (2.5 min model load + ~4.5 min render for 5.3s audio). Output: sections/dream-girl-theme-v2-S08-break-vocal.wav, 52.4s, 4,621,724 B. Verified aligned: silence 0-44s, audio 44-52s (break ad-libs), peak 0.533. The hook test wav (out/dream-girl-theme-v2-hook-test-vocal.wav) covers S01's melody but S01 still needs its own section render for the stitch (the hook test is a separate file).
- Pace: ~1.3 min per second of audio at 20 steps (incl. load). Full EN line (97s) ≈ 2 hours via 13 sections. Resumable: render_sections.py --all skips done sections.
- Sections: S01 hook, S02 verse-a1, S03 verse-a2, S04 verse-b, S05 pre-chor, S06 chorus-1, S07 chorus-2, S08 break (DONE), S09 bridge-1, S10 bridge-2, S11 fin-ch-1, S12 fin-ch-2, S13 outro.
- NEXT: launch --all in background, poll periodically, then stitch -> vocal-en-liee-raw.wav.

## STEP 4 — AVANNA SHAPING + MIX CHAIN (proven on hook test, 2026-11-13 ~22:09-22:14 UTC)
- avanna_shape_liee.py: adapted from owner's avanna_style_autotune_v7.py. NO pitch shift (LIEE already on-pitch), formant x1.2 (v7 used x1.5 on a male voice), autotune snap to F NATURAL MINOR (song key; v7 used D major), 55ms glide, breathiness x0.5. Tested on hook test vocal -> out/hook-test-avanna-shaped.wav (8.4s, peak 0.421, rms 0.0988). Works; pitch preserved.
- mix_vocal_v2.sh: ffmpeg chain adapted from owner's v19 mix. HP 150, mud cut 300, EQ boosts 3k/5k/8k/12k, de-ess 6.5k, compressor -18dB/3:1, chorus, dotted-eighth delay 300ms @150BPM (18% wet send), aecho space, Haas widening, limiter 0.89. NO autotune/pitch/formant (already done upstream - ONE formant stage only). Tested on shaped hook -> out/hook-test-mixed.wav (8.58s, stereo, 1,513,938 B). Works.
- NOTE: MEMORY.md was externally rewritten again (~22:14 UTC) — Valerie canon line + GET-IT-DONE-ANYWAY law re-added. MEMORY.md stays disputed; this chat's durable facts live in ~/memory/2026-11-13.md only. No action needed.
- NEXT: wait for EN sections (S01 done, S08 done, S02 rendering). Then stitch -> shape -> mix -> final v2 mix on top of locked v1.

## STEP 3b — QUOTA FLICKER + PROCESS LESSON (2026-11-13 ~22:25-22:45 UTC)
- S03 render hit the disk-quota-wall flicker at the FINAL write: sing.py finished the diffusion but wave.close() raised PermissionError (Errno 1) patching the wav header. Output left 0 bytes. Disk has 35G free — it is the known flicker (TOOLS.md), not full disk.
- render_sections.py patched: skip only if output exists AND size > 0 (so a 0-byte file is retried).
- PROCESS LESSON: nohup+redirect background launches DIE when the exec session ends normally — the runtime kills the process group. A background child only survives if the exec session itself is backgrounded by the tool (output_drain_timeout). So: launch long renders in the FOREGROUND (no nohup, no redirect, no head pipe) and let the tool background the session after yield_ms. The session then survives and its log is pollable via process.log. Do NOT pipe through `head` (SIGPIPE kills the parent near the end).
- Current run: foreground --all, session proc_4ca729a6f492, S03 re-rendering (started ~22:41 UTC). S01, S02, S08 done. 10 sections remain.

## STEP 3c — WRITE_WAV PATCH (quota flicker, 2026-11-13 ~22:47 UTC)
- S03 failed TWICE at the final wav write (22:25, 22:44): diffusion completed, but wave.close() seek -> PermissionError (quota-wall flicker). 0-byte wav left both times.
- Patched lilypond-skill/lilypond-music/scripts/sing.py write_wav: build the wav fully in a BytesIO (in memory, so the header-patch seek never touches disk), then ONE plain disk write with 30 retries x 5s on PermissionError. This is the TOOLS.md "whole job in memory" workaround.
- Test: a direct write_wav call failed 8x over 24s during an active flicker episode (both /tmp and workspace), then plain writes worked again minutes later — flicker is intermittent/episodic. The 30x5s retry window covers a ~150s episode.
- Relaunching --all in the foreground (the launch method that survives).

## STEP 3d — S03 DONE (2026-11-13 ~23:02 UTC)
- S03 verse-a2 DONE: sections/dream-girl-theme-v2-S03-verse-a2-vocal.wav, 21.2s, 1,869,884 B. The 120-retry write_wav patch (or the flicker clearing) let the write land. S04 now rendering.
- Service restart ~23:00 UTC interrupted a relaunch; the --all resumed cleanly (session proc_5e3b34b068a9). S01, S02, S03, S08 done (4/13). 9 sections remain.

## STEP 5 — EN VOCAL COMPLETE + v2 MIX (2026-11-13 ~23:20-23:25 UTC)
- ALL 13 EN sections rendered + stitched: vocal-en-liee-raw.wav (100.6s, 8,872,964 B, peak 0.642, audio in every 10s window).
- Avanna shaping: vocal-en-liee-avanna.wav (100.6s, 8,873,404 B, peak 0.607, rms 0.0948) — formant x1.2, F-minor autotune, breath x0.5, no pitch shift.
- Mix chain: vocal-en-mixed.wav (100.78s stereo, 17,778,018 B) — HP150, EQ boosts, de-ess, compressor, chorus, 300ms dotted-eighth delay, Haas, limiter 0.89.
- FINAL v2 MIX (vocal ON TOP of LOCKED v1 instrumental, v1 untouched): dream-girl-theme-v2-vocal.wav (99.6s stereo, 17,569,518 B, loudnorm -14 LUFS/-1dBTP). Verified: v1 rms 0.0496 -> v2 rms 0.0961; v2-v1 hook diff rms 0.0636 (vocal present). MP3 320k: dream-girl-theme-v2-vocal.mp3 (3,986,329 B).
- Intro video: dream-girl-intro-v2-with-vocal.mp4 (1280x1280, 99.6s, 66,600,081 B, H.264 stream copy + AAC 192k v2 audio).
- NEXT: stage on branch music/theme-song-v2-vocal (NO MERGE), upload playable links, then render the JP line the same way.
