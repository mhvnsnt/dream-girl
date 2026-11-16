#!/bin/bash
# CUT 001R proof — 6B waiter/runner (SEVENTEENTH SUCCESSOR rebuild, 2026-11-15 ~20:15 EST).
# Rebuilt from scratch after the 2026-11-15 ~19:59 EST VM restart wiped /var/tmp
# (waiter pid 6763 + Blender 5.2.4 + all 96 character frames lost).
# LAUNCH FROM A FILE via nohup, NEVER via heredoc (heredoc cmdline self-matches
# the gate — the v1 self-block bug). Gate matches the REAL binary only:
#   pgrep -x blender  OR  pgrep -f '[b]lender -b'   (bracket trick, no self-match)
# GATE: no real Blender + MemAvailable >= 3,000,000 kB for 10 consecutive 60s
# polls. 6h timeout from launch. Each Blender launch re-gates first.
# Steps (COMPOSITE-DRIVER.sh, Blender path substituted — driver still points at
# the DEAD ~/workspace/_cut001r-v3-20261111/; every render uses /var/tmp/bl524/):
#   1. character pass 96f -> /var/tmp/cut001r/character/
#   2. FX pass 96f -> /var/tmp/cut001r/fx/
#   3. merge stars -> /var/tmp/cut001r/fx_merged/
#   4. template composite 96f (BG v002, --push-in 1.04, --no-glare, --tod morning,
#      --book-seq, --vignette-mask) -> /var/tmp/cut001r/comp_frames/
#   5. encode 24fps + TEMP BED (worktree sfx/mix.wav) -> /var/tmp/cut001r/*.mp4
#   6. scripted checks (PIL verify comp frames, ffprobe, check_flash.py)
#      -> writes /var/tmp/cut001r/6B-RENDERS-DONE.txt
# Any step failing stops the runner with the failure logged — next lane resumes
# from the checkpoint + this log, never restarts finished steps.
# Plate: v002 (room-detail-upgrade v003 NEVER RENDERED; room lane owner-paused).
# ALL outputs go to /var/tmp/cut001r/ (home disk quota-exceeded, zero bytes).
# /var/tmp is tmpfs — NOT durable. Stage via gh api promptly once renders land.
set -u
BL=/var/tmp/bl524/blender-5.2.4-linux-x64/blender
WD=/home/hatch/workspace/_dg-production-line-v4-20261114
PROOF=$WD/cut001r-proof
RUN=/var/tmp/cut001r
LOG=$RUN/gate_and_run_6b.log
TEMPLATE=$WD/worktree/tools/comp/v4_comp_template.py
MIX=$WD/worktree/episodes/ep01/cut001r-tammy-puppet/cut001r-v2/sfx/mix.wav
FLASH=/home/hatch/workspace/_photosensitivity-safety-20261112/check_flash.py
MEMBAR=3000000
START_EPOCH=$(date +%s)
TIMEOUT_S=21600   # 6h gate timeout

ts() { date -u '+%Y-%m-%d %H:%M:%S UTC'; }

blender_running() {
  if pgrep -x blender >/dev/null 2>&1; then return 0; fi
  if pgrep -f '[b]lender -b' >/dev/null 2>&1; then return 0; fi
  return 1
}

mem_kb() { grep MemAvailable /proc/meminfo | awk '{print $2}'; }

# wait_for_gate: poll every 60s until 10 consecutive quiet polls, or 6h timeout.
# Returns 0 on READY, 1 on timeout.
wait_for_gate() {
  local quiet=0
  while true; do
    local now=$(date +%s)
    local elapsed=$((now - START_EPOCH))
    if [ "$elapsed" -ge "$TIMEOUT_S" ]; then
      echo "$(ts) GATE TIMEOUT after ${elapsed}s (6h) — exiting" | tee -a "$LOG"
      return 1
    fi
    local mem=$(mem_kb)
    if blender_running; then
      quiet=0
      echo "$(ts) blender RUNNING mem=${mem}kB quiet=0/10" | tee -a "$LOG"
    elif [ "$mem" -lt "$MEMBAR" ]; then
      quiet=0
      echo "$(ts) blender ABSENT mem=${mem}kB (< ${MEMBAR}) quiet=0/10" | tee -a "$LOG"
    else
      quiet=$((quiet + 1))
      echo "$(ts) blender ABSENT mem=${mem}kB quiet=${quiet}/10" | tee -a "$LOG"
      if [ "$quiet" -ge 10 ]; then
        echo "$(ts) GATE READY mem=${mem}kB" | tee -a "$LOG"
        return 0
      fi
    fi
    sleep 60
  done
}

fail() { echo "$(ts) FAIL: $*" | tee -a "$LOG"; exit 1; }

echo "$(ts) 6B gate_and_run START pid=$$ (17th successor rebuild)" | tee -a "$LOG"
echo "$(ts) Blender: $BL" | tee -a "$LOG"
[ -x "$BL" ] || fail "Blender binary missing/not executable: $BL"
"$BL" --version 2>&1 | head -1 | tee -a "$LOG"

# ---- STEP 1: character pass 96f ----
wait_for_gate || fail "gate timeout before step 1"
echo "$(ts) STEP 1 character pass starting" | tee -a "$LOG"
xvfb-run -a env -u PYTHONPATH "$BL" -b "$PROOF/cut001r_v2_blinkfix.blend" \
  --python "$RUN/render_character_pass_6b.py" -- --pass character >>"$LOG" 2>&1 \
  || fail "step 1 character pass rc=$?"
NCHAR=$(ls "$RUN/character"/char_character_*.png 2>/dev/null | wc -l)
[ "$NCHAR" -eq 96 ] || fail "step 1 produced $NCHAR/96 character frames"
echo "$(ts) STEP 1 DONE 96/96 character frames" | tee -a "$LOG"

# ---- STEP 2: FX pass 96f ----
wait_for_gate || fail "gate timeout before step 2"
echo "$(ts) STEP 2 FX pass starting" | tee -a "$LOG"
xvfb-run -a env -u PYTHONPATH "$BL" -b "$PROOF/cut001r_v2_blinkfix.blend" \
  --python "$RUN/render_character_pass_6b.py" -- --pass fx >>"$LOG" 2>&1 \
  || fail "step 2 FX pass rc=$?"
NFX=$(ls "$RUN/fx"/fx_*.png 2>/dev/null | wc -l)
[ "$NFX" -eq 96 ] || fail "step 2 produced $NFX/96 FX frames"
echo "$(ts) STEP 2 DONE 96/96 FX frames" | tee -a "$LOG"

# ---- STEP 3: merge stars ----
echo "$(ts) STEP 3 merge stars starting" | tee -a "$LOG"
python3 "$RUN/merge_fx_stars_6b.py" >>"$LOG" 2>&1 || fail "step 3 merge stars rc=$?"
NMERGED=$(ls "$RUN/fx_merged"/fx_*.png 2>/dev/null | wc -l)
[ "$NMERGED" -eq 96 ] || fail "step 3 produced $NMERGED/96 merged FX frames"
echo "$(ts) STEP 3 DONE 96/96 merged FX frames" | tee -a "$LOG"

# ---- STEP 4: template composite 96f ----
wait_for_gate || fail "gate timeout before step 4"
echo "$(ts) STEP 4 template composite starting" | tee -a "$LOG"
xvfb-run -a env -u PYTHONPATH "$BL" -b --python "$TEMPLATE" -- \
  --bg "$PROOF/layers/bg_001r_1920.png" \
  --body-seq "$RUN/character" \
  --fx-seq "$RUN/fx_merged" \
  --book-seq "$PROOF/layers/book" \
  --tod morning --start 1 --end 96 \
  --out-dir "$RUN/comp_frames" \
  --push-in 1.04 --vignette-mask "$WD/reel/_plates/vignette-mask.png" \
  --no-glare >>"$LOG" 2>&1 || fail "step 4 template composite rc=$?"
NCOMP=$(ls "$RUN/comp_frames"/comp_*.png 2>/dev/null | wc -l)
[ "$NCOMP" -eq 96 ] || fail "step 4 produced $NCOMP/96 comp frames"
echo "$(ts) STEP 4 DONE 96/96 comp frames" | tee -a "$LOG"

# ---- STEP 5: encode 24fps + TEMP BED ----
echo "$(ts) STEP 5 encode starting" | tee -a "$LOG"
MP4="$RUN/dreamgirl_ep01_cut001r_proof_TEMP.mp4"
ffmpeg -y -framerate 24 -i "$RUN/comp_frames/comp_%04d.png" -i "$MIX" \
  -c:v libx264 -pix_fmt yuv420p -shortest "$MP4" >>"$LOG" 2>&1 \
  || fail "step 5 encode rc=$?"
[ -s "$MP4" ] || fail "step 5 produced empty mp4"
echo "$(ts) STEP 5 DONE $(stat -c %s "$MP4") B mp4" | tee -a "$LOG"

# ---- STEP 6: scripted checks ----
echo "$(ts) STEP 6 checks starting" | tee -a "$LOG"
python3 -c "
from PIL import Image
import glob
bad = []
for p in sorted(glob.glob('$RUN/comp_frames/comp_*.png')):
    try:
        Image.open(p).verify()
    except Exception as e:
        bad.append((p, str(e)))
print(f'PIL verify: {96 - len(bad)}/96 OK' + (f' BAD: {bad}' if bad else ''))
raise SystemExit(1 if bad else 0)
" >>"$LOG" 2>&1 || fail "step 6 PIL verify failed"
ffprobe -v error -show_entries format=duration -show_entries stream=width,height,r_frame_rate,codec_name -of default=noprint_wrappers=1 "$MP4" >>"$LOG" 2>&1 \
  || fail "step 6 ffprobe failed"
python3 "$FLASH" "$MP4" --json "$RUN/check_flash_6b.json" >>"$LOG" 2>&1 \
  || fail "step 6 check_flash rc=$?"
echo "$(ts) STEP 6 DONE checks passed" | tee -a "$LOG"

# ---- DONE MARKER ----
{
  echo "6B-RENDERS-DONE"
  echo "finished: $(ts)"
  echo "plate: v002 (BG v002 + BOOK v002, pre-scaled 1920x1080)"
  echo "blender: /var/tmp/bl524/blender-5.2.4-linux-x64/blender"
  echo "character: 96/96 $RUN/character/"
  echo "fx: 96/96 $RUN/fx/  fx_merged: 96/96 $RUN/fx_merged/"
  echo "comp: 96/96 $RUN/comp_frames/"
  echo "mp4: $MP4 $(stat -c %s "$MP4") B sha256 $(sha256sum "$MP4" | cut -d' ' -f1)"
  echo "bed: TEMP (sfx/mix.wav)"
  echo "checks: PIL verify 96/96, ffprobe OK, check_flash PASS (see check_flash_6b.json)"
} | tee "$RUN/6B-RENDERS-DONE.txt" | tee -a "$LOG"
echo "$(ts) GATE_AND_RUN 6B DONE" | tee -a "$LOG"
exit 0
