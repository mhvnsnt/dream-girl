#!/bin/bash
# GECS v2 pipeline driver (finisher lane c84a2c94).
# JSONs -> render EN/JP -> stitch -> shape -> vocal chain -> beat loudnorm
# -> mix/master -> measure. Resumable: every step skips if its output
# already exists on home disk. Wall-aware: waits for the wall before
# write-heavy steps; render/mix scripts have their own wait_for_wall.
# Log: /tmp/gecs-v2-pipeline.log (tmpfs — the durable record is
# CHECKPOINT-v2.md, appended at each step when the wall allows).
# If a runtime restart kills this driver, relaunch it: it resumes from disk.
WORK=/home/hatch/workspace/_dreamgirl-gecs-song-20261114
VENV=/home/hatch/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/bin/python3
CANARY=$WORK/banks/canary
LOG=/tmp/gecs-v2-pipeline.log
exec >> "$LOG" 2>&1
cd "$WORK" || exit 1
echo "=== PIPELINE START $(date -u +%FT%TZ) ==="
cp /tmp/gecs-v2-pipeline.sh "$WORK/run_pipeline_v2.sh" 2>/dev/null && echo "driver saved to workdir/run_pipeline_v2.sh"
cp /tmp/verify_vocals_v2.py /tmp/measure_final_v2.py "$WORK/" 2>/dev/null && echo "helpers saved to workdir"

wait_wall() {  # wait up to ~2h for a probe write to succeed
  for i in $(seq 1 240); do
    if echo ok > .wall-probe 2>/dev/null; then rm -f .wall-probe; return 0; fi
    sleep 30
  done
  return 1
}

note() {  # append a progress line to the checkpoint (best effort, fail fast)
  for i in 1 2 3; do
    echo "- $(date -u +%FT%TZ) $1" >> CHECKPOINT-v2.md 2>/dev/null && return 0
    sleep 5
  done
  echo "checkpoint append failed (wall closed): $1"
}

step() { echo "--- $1 $(date -u +%FT%TZ) ---"; note "PIPELINE: $1"; }

note "## Finisher progress (lane c84a2c94, pipeline driver)"
note "Resume: beat v2 RAW + topline + all v2 scripts on home disk; vocals JSONs pending wall; drivers 38421 (beat adjust) + 38629 (vocals build) alive and retrying."

# 0. Wait for vocals JSONs (driver 38629 builds them; build ourselves only if it dies)
step "WAIT vocals JSONs"
for i in $(seq 1 480); do
  if [ -f dream-girl-gecs-vocals-v2.json ] && [ -f dream-girl-gecs-vocals-v2-jp-romaji.json ]; then
    echo "JSONs present"; break
  fi
  if ! kill -0 38629 2>/dev/null; then
    echo "vocals driver 38629 dead; attempting JSON builds"
    $VENV build_vocals_v2.py > /tmp/vocals-v2.log 2>&1 && echo "build_vocals_v2 OK"
    python3 build_jp_romaji_v2.py > /tmp/jpromaji-v2.log 2>&1 && echo "build_jp_romaji_v2 OK"
  fi
  sleep 60
done
[ -f dream-girl-gecs-vocals-v2.json ] && [ -f dream-girl-gecs-vocals-v2-jp-romaji.json ] || { echo "JSONs never landed; giving up"; exit 1; }
note "Vocals JSONs on disk."

# 0b. Verify JSONs (retry a few times in case of a partial read mid-write)
step "VERIFY JSONs"
for attempt in 1 2 3 4 5; do
  if $VENV /tmp/verify_vocals_v2.py dream-girl-gecs-vocals-v2.json dream-girl-gecs-vocals-v2-jp-romaji.json; then
    echo "JSON verify PASS"; break
  fi
  echo "JSON verify attempt $attempt failed; waiting 60s (may be partial read)"
  sleep 60
  [ "$attempt" = 5 ] && { echo "JSON VERIFY FAILED; not rendering"; exit 1; }
done
note "Vocals JSONs verified (0 group errors, range in v2 tenor band)."

# 1-2. Render + stitch EN
step "RENDER EN"
for attempt in 1 2 3; do
  $VENV render_sections_v2.py --all --line 1 --voice "$CANARY" && break
  echo "EN render attempt $attempt failed; retrying"
done
step "STITCH EN"
$VENV render_sections_v2.py --stitch --line 1 --voice "$CANARY" || { echo "EN stitch FAILED"; exit 1; }
note "EN vocal stitched: vocal-en-canary-v2-raw.wav"

# 3-4. Render + stitch JP
step "RENDER JP"
for attempt in 1 2 3; do
  $VENV render_sections_v2.py --all --line 2 --voice "$CANARY" --vocals "$WORK/dream-girl-gecs-vocals-v2-jp-romaji.json" && break
  echo "JP render attempt $attempt failed; retrying"
done
step "STITCH JP"
$VENV render_sections_v2.py --stitch --line 2 --voice "$CANARY" || { echo "JP stitch FAILED"; exit 1; }
note "JP vocal stitched: vocal-jp-canary-v2-raw.wav"

# 5. Shape both (DEEP-STUDY decision 5: pitch 1.0, formant 1.0, breath 0.5, snap-only)
for lang in en jp; do
  step "SHAPE $lang"
  for attempt in 1 2 3; do
    wait_wall || true
    $VENV shape_singer2_v2.py vocal-$lang-canary-v2-raw.wav vocal-$lang-canary-v2-shaped.wav 1.0 1.0 0.5 && break
    echo "shape $lang attempt $attempt failed; retrying"
    sleep 60
  done
  [ -f vocal-$lang-canary-v2-shaped.wav ] || { echo "shape $lang FAILED"; exit 1; }
  note "Shaped vocal $lang done."
done

# 6. Vocal chain both (DG-Vocal-Chain-v2 @ 170 BPM)
for lang in en jp; do
  step "VOCAL CHAIN $lang"
  for attempt in 1 2 3; do
    wait_wall || true
    ./mix_vocal_gecs_v2.sh vocal-$lang-canary-v2-shaped.wav vocal-$lang-canary-v2-mixed.wav && break
    echo "vocal chain $lang attempt $attempt failed; retrying"
    sleep 60
  done
  [ -f vocal-$lang-canary-v2-mixed.wav ] || { echo "vocal chain $lang FAILED"; exit 1; }
  note "Vocal chain $lang done."
done

# 7. Beat: wait for the adjust driver to settle (max ~6h), then loudnorm RAW -> beat-v2.wav
step "BEAT settle"
for i in $(seq 1 360); do kill -0 38421 2>/dev/null || break; sleep 60; done
if kill -0 38421 2>/dev/null; then
  echo "beat driver still alive after 6h; proceeding with current RAW (UNADJUSTED BEAT - note in report)"
  note "BEAT: adjust driver still alive after 6h cap; proceeding with current RAW (unadjusted)."
else
  echo "beat driver settled"
  note "BEAT: adjust driver settled; using final RAW."
fi
step "BEAT loudnorm"
wait_wall || true
ffmpeg -hide_banner -y -i dream-girl-gecs-beat-v2-RAW.wav -af loudnorm=I=-14:TP=-1:LRA=7 -ar 44100 dream-girl-gecs-beat-v2.wav || { echo "beat loudnorm FAILED"; exit 1; }
note "Beat loudnormed: dream-girl-gecs-beat-v2.wav"

# 8. Mix + master both (vocal-up default 26; re-measure after)
for lang in en jp; do
  step "MIX $lang"
  python3 mix_gecs_v2.py --lang $lang || { echo "mix $lang FAILED"; exit 1; }
  note "Mix+master $lang done."
done

# 9. Measure finals
step "MEASURE finals"
python3 /tmp/measure_final_v2.py dream-girl-gecs-v2-en.mp3 "v2-EN-final"
python3 /tmp/measure_final_v2.py dream-girl-gecs-v2-jp.mp3 "v2-JP-final"
ls -la dream-girl-gecs-v2-en.mp3 dream-girl-gecs-v2-jp.mp3
note "FINALS DONE: dream-girl-gecs-v2-en.mp3 + dream-girl-gecs-v2-jp.mp3 (see MEASURE lines above)."
echo "=== PIPELINE DONE $(date -u +%FT%TZ) ==="
