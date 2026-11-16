# CHECKPOINT — GECS SONG v2 REDO (successor lane, 2026-11-15 ~10:00 EST)
Owner verdict on v1 (2026-11-15 ~08:52-08:58 EST): REJECTED entirely — beats AND vocals, EN and JP.
"Chipmunk on crack, sped up, not legible." Ordered a DEEP-STUDY REDO: actually listen to and
study the reference in full (bass, orchestration, instruments, vocal range, mix) before rebuilding.
Goal: NOT a copy — make OUR song JUST AS GOOD as the reference, sounding KIND OF like it.

## Predecessor (c94de23a) — DEAD, nothing to resume from
- Killed by a runtime restart mid-render. /var/tmp/gecs-v2 wiped (tmpfs). render_driver.py had NO
  home-disk copy — GONE. No durable output. V1 finals intact. Venv intact.
- HARD LESSON: NOTHING in /var/tmp or /tmp ever again. Everything durable lives on HOME disk in
  this workdir. /dev/shm = transient staging only, never the only copy.

## v1 facts (from STUDY.md / CHECKPOINT.md / MIX-REPORT.md — metadata-only study, NO audio analysis)
- Reference: 100 gecs "hand crushed by a mallet" (1000 gecs, 2019). C# minor, ~170 BPM
  (85 half-time), 2:06, chords C#m-F#m-A-G# (chorus C#m-A-E-G#). Owner ref link:
  https://music.youtube.com/watch?v=sdvNT8Kkc_M
- v1 voice: CANARY (Male Singer 2), range A4-D5 — AN OCTAVE above the theme song's tenor ~C4.
  That octave gap IS the chipmunk sound. v1 EN had NO syllabic marks (72 spots / 163 notes:
  whole words sung per note = illegible). v1 beat: wrong bass/orchestration, weak instruments.
- Theme v1 LOCKED — do not touch. v1 finals stay on file as superseded — do NOT delete.
- Branch: music/dream-girl-gecs-song. NO MERGE. Save new voice preset + producer pack with
  MEASURED data.

## 2026-11-15 ~16:57 UTC — SECOND restart loss (this lane)
- Runtime restarted mid-JP-render. /dev/shm wiped AGAIN — lost: DEEP-STUDY.md
  draft, analyze_ref.py, compare_v2.py, ref-analysis.json, compare.json, ALL
  v2 scripts, v2 beat (RAW + loudnormed), topline-v2.mid/txt, vocals-v2.json,
  vocals-v2-jp-romaji.json, EN 11 sections + stitched raw, JP partial render
  (killed SIGTERM after 251 s), EN shaped file (shape was running when it died).
- HARD LESSON RE-LEARNED: /dev/shm is tmpfs too — wiped on restart, same as
  /var/tmp and /tmp. NOTHING durable lives outside HOME disk, period. All v2
  scripts + outputs now built DIRECTLY in this workdir.
- What survived: this checkpoint, DEEP-STUDY.md (re-written to home disk from
  context — all numbers intact), ref webm, v1 files, banks, venv.
- Recovery: rebuild v2 scripts in workdir → beat (measure-adjust loop) →
  vocals JSONs → render EN + JP sections to home disk (sections-v2/) →
  shape → mix → master → finals. Wall OPEN at 16:58 UTC — moving fast.

## Plan
- [x] 1. CHECKPOINT-v2.md written (this file). Wall probe: OPEN at start.
- [ ] 2. Pull reference audio (yt-dlp from owner link sdvNT8Kkc_M) to workdir/ref/.
- [ ] 3. DEEP-STUDY.md: MEASURED numbers from the audio — bass (808/sub character, weight,
      envelope), orchestration (layers, how they sit), mix balance (vocal vs beat, bass level,
      brightness), vocal range (MEASURED pitch track — Laura Les's real notes + formant/timbre),
      structure (bars/sections/drops, measured), tempo feel. New measurement wins over v1 study.
- [ ] 4. Rebuild beat from the study (adapt build_beat.py).
- [ ] 5. Rebuild vocals: range per measurement, near theme tenor, never chipmunk; EN syllabic
      marks on every multi-syllable word; JP romaji fix (build_jp_romaji.py, proven).
- [ ] 6. Mix + master matched to reference balance. Measure loudness/range/intelligibility.
- [ ] 7. Finals dream-girl-gecs-v2-en.mp3 + dream-girl-gecs-v2-jp.mp3 in workdir.
      Commit incrementally to music/dream-girl-gecs-song, NO MERGE. Report back to parent.
      Do NOT upload anything (parent handles delivery links with owner present).

## Environment
- Disk quota wall FLICKERS (Errno 122 / EDQUOT). Re-probe before heavy writes; retry loops.
- Do NOT use Gemini (403 key-wide). Do NOT create a Kaggle legacy key.
- Pipeline: lilypond sing.py + DiffSinger ONNX + LIEE/CANARY banks; avanna_shape_liee.py;
  mix_vocal_v2.sh. Venv: ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/bin/python3
- 2026-11-15T17:37:23Z ## Finisher progress (lane c84a2c94, pipeline driver)
- 2026-11-15T17:37:23Z Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying.
- 2026-11-15T17:37:23Z PIPELINE: WAIT vocals JSONs
- 2026-11-15T17:37:23Z Vocals JSONs on disk.
- 2026-11-15T17:37:24Z PIPELINE: VERIFY JSONs
- 2026-11-15T18:14:18Z WATCHER (lane 9a704ce0): pipeline driver alive, RENDER EN waiting on wall; watcher polling every 5m, relaunches driver if it dies; finals owed.
- 2026-11-15T19:00:26Z ## Finisher progress (lane c84a2c94, pipeline driver)
- 2026-11-15T19:00:26Z Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying.
- 2026-11-15T19:00:27Z PIPELINE: WAIT vocals JSONs
- 2026-11-15T19:00:27Z Vocals JSONs on disk.
- 2026-11-15T19:00:27Z PIPELINE: VERIFY JSONs
- 2026-11-15T19:00:27Z Vocals JSONs verified (0 group errors, range in v2 tenor band).
- 2026-11-15T19:00:27Z PIPELINE: RENDER EN
- 2026-11-15T19:00:43Z WATCHER (lane 9a704ce0): restart #3 wiped /tmp (pipeline driver 41525 + beat wrapper 73650 + wait script dead). Relaunched pipeline from workdir run_pipeline_v2.sh (pid 2160); JSON verify PASS; EN resumed at S04 (S01-S03 skipped, outputs exist). Adjusted beat RAW verified on disk (sha f691d911, written 18:46, differs from unadjusted 6afeacd4); beat driver 38421 dead so pipeline BEAT-settle proceeds immediately with adjusted RAW. Helpers restored to /tmp from workdir copies.
- 2026-11-15T19:19:02Z PIPELINE: STITCH EN
- 2026-11-15T19:19:07Z EN vocal stitched: vocal-en-canary-v2-raw.wav
- 2026-11-15T19:19:07Z PIPELINE: RENDER JP
- 2026-11-15T19:19:08Z PIPELINE: STITCH JP
- 2026-11-15T19:19:12Z JP vocal stitched: vocal-jp-canary-v2-raw.wav
- 2026-11-15T19:19:12Z PIPELINE: SHAPE en
- 2026-11-15T19:24:54Z Shaped vocal en done.
- 2026-11-15T19:24:54Z PIPELINE: SHAPE jp
- 2026-11-15T19:37:18Z Shaped vocal jp done.
- 2026-11-15T19:37:18Z PIPELINE: VOCAL CHAIN en
- 2026-11-15T19:37:28Z Vocal chain en done.
- 2026-11-15T19:37:28Z PIPELINE: VOCAL CHAIN jp
- 2026-11-15T19:37:33Z Vocal chain jp done.
- 2026-11-15T19:37:33Z PIPELINE: BEAT settle
- 2026-11-15T19:37:34Z BEAT: adjust driver settled; using final RAW.
- 2026-11-15T19:37:34Z PIPELINE: BEAT loudnorm
- 2026-11-15T19:38:13Z Beat loudnormed: dream-girl-gecs-beat-v2.wav
- 2026-11-15T19:38:13Z PIPELINE: MIX en
- 2026-11-15T21:00:50Z ## Finisher progress (lane c84a2c94, pipeline driver)
- 2026-11-15T21:00:50Z Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying.
- 2026-11-15T21:00:50Z PIPELINE: WAIT vocals JSONs
- 2026-11-15T21:00:50Z Vocals JSONs on disk.
- 2026-11-15T21:00:50Z PIPELINE: VERIFY JSONs
- 2026-11-15T21:00:50Z Vocals JSONs verified (0 group errors, range in v2 tenor band).
- 2026-11-15T21:00:50Z PIPELINE: RENDER EN
- 2026-11-15T21:00:51Z PIPELINE: STITCH EN
- 2026-11-15T21:00:53Z EN vocal stitched: vocal-en-canary-v2-raw.wav
- 2026-11-15T21:00:53Z PIPELINE: RENDER JP
- 2026-11-15T21:00:54Z PIPELINE: STITCH JP
- 2026-11-15T21:00:55Z JP vocal stitched: vocal-jp-canary-v2-raw.wav
- 2026-11-15T21:00:55Z PIPELINE: SHAPE en
- 2026-11-15T21:01:06Z WATCHER (lane 9a704ce0): restart #4 wiped /tmp (pipeline driver 2160 + wait script dead). Pipeline had reached: EN+JP all 11 sections rendered, both stitched, both shaped, both vocal-chained, beat loudnormed (19:38). MIX + MEASURE owed. Relaunched pipeline from workdir run_pipeline_v2.sh (pid 1877); helpers restored to /tmp; driver re-ran JP stitch, now at SHAPE en. Wait script recreated.
- 2026-11-15T21:34:10Z Shaped vocal en done.
- 2026-11-15T21:34:10Z PIPELINE: SHAPE jp
- 2026-11-15T23:01:37Z ## Finisher progress (lane c84a2c94, pipeline driver)
- 2026-11-15T23:01:37Z Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying.
- 2026-11-15T23:01:37Z PIPELINE: WAIT vocals JSONs
- 2026-11-15T23:01:37Z Vocals JSONs on disk.
- 2026-11-15T23:01:37Z PIPELINE: VERIFY JSONs
- 2026-11-15T23:01:38Z Vocals JSONs verified (0 group errors, range in v2 tenor band).
- 2026-11-15T23:01:38Z PIPELINE: RENDER EN
- 2026-11-15T23:01:41Z PIPELINE: STITCH EN
- 2026-11-15T23:01:46Z EN vocal stitched: vocal-en-canary-v2-raw.wav
- 2026-11-15T23:01:46Z PIPELINE: RENDER JP
- 2026-11-15T23:01:48Z PIPELINE: STITCH JP
- 2026-11-15T23:01:50Z JP vocal stitched: vocal-jp-canary-v2-raw.wav
- 2026-11-15T23:01:50Z PIPELINE: SHAPE en
- 2026-11-15T23:01:52Z WATCHER (lane 9a704ce0): restart #5 = full VM reboot (uptime 2min at 23:01). Pipeline driver 1877 + wait script dead. Found TWO truncated outputs (ffprobe): vocal-en-canary-v2-mixed.wav 98.1s (should be ~125s, written 22:43, likely OOM-killed mid-write) and dream-girl-gecs-v2-en-mixed.wav 75.3s (19:38 partial). DELETED both partials so the driver's existence-checks fail closed and force clean re-renders. Inputs intact (shaped EN 125.2s, JP mixed 125.4s full, beat 124.8s full). Relaunched pipeline (pid 2205); helpers restored; driver at RENDER JP. Dark-fem JP render still running (pid 1764) — memory tight (~1GB avail), OOM risk remains. Wait script recreated.
- 2026-11-16T01:01:54Z ## Finisher progress (lane c84a2c94, pipeline driver)
- 2026-11-16T01:01:54Z Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying.
- 2026-11-16T01:01:54Z PIPELINE: WAIT vocals JSONs
- 2026-11-16T01:01:54Z Vocals JSONs on disk.
- 2026-11-16T01:01:54Z PIPELINE: VERIFY JSONs
- 2026-11-16T01:01:54Z Vocals JSONs verified (0 group errors, range in v2 tenor band).
- 2026-11-16T01:01:54Z PIPELINE: RENDER EN
- 2026-11-16T01:01:55Z PIPELINE: STITCH EN
- 2026-11-16T01:01:56Z EN vocal stitched: vocal-en-canary-v2-raw.wav
- 2026-11-16T01:01:56Z PIPELINE: RENDER JP
- 2026-11-16T01:02:13Z WATCHER (lane 9a704ce0): restart #6 = full VM reboot (uptime 1min at 00:59). Pipeline driver 2205 + wait script dead. FOUND REAL BUG: vocal-jp-canary-v2-raw.wav was BYTE-IDENTICAL to the EN raw (sha256 34464a42... for both) — the JP render never rendered: out_wav() had no line in the filename, so the JP render skipped every section (output existed from EN) and the JP stitch summed EN wavs. v1 raws differ (406e9cfe vs efdef148), so v1 did not have this bug. FIX: added -L{LINE} to out_wav() in render_sections_v2.py; renamed the 11 existing EN section wavs to -L1- names (they are EN content); relaunched pipeline (pid 2845) — JP S01 is genuinely RENDERING now (not skipping). JP sections ~30min, then stitch/shape/chain/MIX/MEASURE. Wait script recreated.
- 2026-11-16T01:54:50Z ## Finisher progress (lane c84a2c94, pipeline driver)
- 2026-11-16T01:54:50Z Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying.
- 2026-11-16T01:54:50Z PIPELINE: WAIT vocals JSONs
- 2026-11-16T01:54:50Z Vocals JSONs on disk.
- 2026-11-16T01:54:50Z PIPELINE: VERIFY JSONs
- 2026-11-16T01:54:50Z Vocals JSONs verified (0 group errors, range in v2 tenor band).
- 2026-11-16T01:54:50Z PIPELINE: RENDER EN
- 2026-11-16T01:54:51Z PIPELINE: STITCH EN
- 2026-11-16T01:54:52Z EN vocal stitched: vocal-en-canary-v2-raw.wav
- 2026-11-16T01:54:52Z PIPELINE: RENDER JP
- 2026-11-16T01:55:08Z WATCHER (lane 9a704ce0): restart #7 = full VM reboot (uptime 2min at 01:54). Pipeline driver 2845 + wait script dead. JP L2 S01 survived (rendered 01:02); S02-S11 owed. Relaunched pipeline (pid 1857); helpers restored; EN re-stitched from L1, JP S01 skipped (exists), S02 genuinely rendering. Wait script recreated.
- 2026-11-16T02:18:21Z PIPELINE: STITCH JP
- 2026-11-16T02:18:24Z JP vocal stitched: vocal-jp-canary-v2-raw.wav
- 2026-11-16T02:18:24Z PIPELINE: SHAPE en
- 2026-11-16T02:21:02Z Shaped vocal en done.
- 2026-11-16T02:21:02Z PIPELINE: SHAPE jp
- 2026-11-16T02:22:48Z Shaped vocal jp done.
- 2026-11-16T02:22:48Z PIPELINE: VOCAL CHAIN en
- 2026-11-16T02:22:49Z Vocal chain en done.
- 2026-11-16T02:22:49Z PIPELINE: VOCAL CHAIN jp
- 2026-11-16T02:22:50Z Vocal chain jp done.
- 2026-11-16T02:22:50Z PIPELINE: BEAT settle
- 2026-11-16T02:22:50Z BEAT: adjust driver settled; using final RAW.
- 2026-11-16T02:22:50Z PIPELINE: BEAT loudnorm
- 2026-11-16T02:22:55Z Beat loudnormed: dream-girl-gecs-beat-v2.wav
- 2026-11-16T02:22:55Z PIPELINE: MIX en
- 2026-11-16T02:23:17Z Mix+master en done.
- 2026-11-16T02:23:17Z PIPELINE: MIX jp
- 2026-11-16T02:23:43Z Mix+master jp done.
- 2026-11-16T02:23:43Z PIPELINE: MEASURE finals
- 2026-11-16T02:24:10Z FINALS DONE: dream-girl-gecs-v2-en.mp3 + dream-girl-gecs-v2-jp.mp3 (see MEASURE lines above).
