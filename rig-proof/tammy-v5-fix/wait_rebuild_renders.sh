#!/bin/bash
# wait_rebuild_renders.sh — Tammy base-fix recovery waiter (workdir, NOT /tmp).
# On gap (0 other Blenders + MemAvailable >= 3.5GB, 180-min window):
#   A. Rebuild v3 blend from pristine copy + reshape_v3.py (lost in /tmp wipe)
#   B. Verify hands unmoved on the rebuilt v3 (check_hands.py)
#   C. Copy v3 blend into work/ (durable)
#   D. Render 2 missing before-stills (render_missing.py, pristine copy)
#   E. Render 5 after-stills (render_after.py, v3 blend)
#   F. Build before/after contact sheet (make_before_after.py, PIL)
# All Blender stdout goes to /tmp logs first, then copied into work/ (quota-tolerant).
# NEVER run Blender into a pressured machine. v003 room waiter + studio watcher
# have priority on gaps — same bar, short invocations, no hogging.
set -u
WORK="/home/hatch/workspace/_tammy-base-fix-v5-20261114/work"
BLENDER="/home/hatch/workspace/_cut001r-v3-20261111/blender-5.2.4-linux-x64/blender"
LOG="$WORK/wait_rebuild_renders.log"
PRISTINE_SHA="aa77ffbf12233a14563fe107e7ef228525098385ed5ef94bc597d6677104f0f5"
MAX_WAIT_MIN=180

log() {
    local line="[$(date '+%H:%M:%S')] $*"
    echo "$line"
    echo "$line" >> "$LOG" 2>/dev/null || echo "$line" >> /tmp/wait_rebuild_renders.log
}

gap_ok() {
    local others avail
    others=$(pgrep -x blender | wc -l)
    avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
    [ "$others" -eq 0 ] && [ "$avail" -ge 3500000 ]
}

wait_gap() {
    local i=0
    while [ "$i" -lt "$MAX_WAIT_MIN" ]; do
        if gap_ok; then
            local avail others
            others=$(pgrep -x blender | wc -l)
            avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
            log "GAP: others=$others avail=${avail}KB"
            return 0
        fi
        i=$((i + 1))
        if [ $((i % 10)) -eq 0 ]; then
            local avail others
            others=$(pgrep -x blender | wc -l)
            avail=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
            log "waiting: check $i/$MAX_WAIT_MIN others=$others avail=${avail}KB"
        fi
        sleep 60
    done
    log "TIMEOUT: no gap in $MAX_WAIT_MIN min — exiting (resume: rerun this script)"
    exit 2
}

run_blender() {
    # $1 = blend file, $2 = python script, $3 = stdout log path (/tmp)
    local blend="$1" script="$2" outlog="$3"
    xvfb-run -a env -u PYTHONPATH "$BLENDER" -b --factory-startup "$blend" --python "$script" > "$outlog" 2>&1
    local rc=$?
    cp "$outlog" "$WORK/$(basename "$outlog")" 2>/dev/null || true
    return $rc
}

log "START wait_rebuild_renders.sh (max ${MAX_WAIT_MIN} min)"

# ---- Step A: rebuild v3 blend ----
wait_gap
echo "$PRISTINE_SHA  $WORK/tammy_v5_fix.blend" | sha256sum -c - >/dev/null 2>&1 \
    && log "pristine sha aa77ffbf VERIFIED" \
    || { log "FATAL: pristine sha MISMATCH — refusing to rebuild"; exit 1; }
log "STEP A: rebuilding v3 blend (reshape_v3.py on pristine copy)..."
run_blender "$WORK/tammy_v5_fix.blend" "$WORK/scripts/reshape_v3.py" /tmp/reshape_v3_run.log
rc=$?
if [ $rc -ne 0 ] || [ ! -s /tmp/tammy_v5_fix_v3.blend ]; then
    log "FATAL: rebuild failed (rc=$rc, blend missing/empty) — see reshape_v3_run.log"
    exit 1
fi
log "STEP A DONE: /tmp/tammy_v5_fix_v3.blend $(stat -c%s /tmp/tammy_v5_fix_v3.blend)B"
grep -E "MEASURE|chain radial|z-band|nose|jaw|shoulder lift|trapezius" /tmp/reshape_v3_run.log | tail -20 >> "$LOG" 2>/dev/null || true

# ---- Step B: verify hands unmoved on rebuilt v3 ----
wait_gap
log "STEP B: verifying hands unmoved on rebuilt v3 (check_hands.py)..."
run_blender /tmp/tammy_v5_fix_v3.blend "$WORK/scripts/check_hands.py" /tmp/check_hands_v3b.log
rc=$?
if [ $rc -ne 0 ]; then
    log "FATAL: check_hands.py failed (rc=$rc)"
    exit 1
fi
if grep -q "z=0.80 full-band x w=1.199" /tmp/check_hands_v3b.log && grep -q "z=0.85 full-band x w=1.152" /tmp/check_hands_v3b.log; then
    log "STEP B DONE: hands UNMOVED (z=0.80 w=1.199, z=0.85 w=1.152 EXACT)"
else
    log "FATAL: hands MOVED on rebuilt v3 — values differ from pristine:"
    grep "full-band" /tmp/check_hands_v3b.log >> "$LOG" 2>/dev/null || true
    exit 1
fi

# ---- Step C: durable copy of v3 blend into work/ ----
cp /tmp/tammy_v5_fix_v3.blend "$WORK/tammy_v5_fix_v3.blend" \
    && log "STEP C DONE: work/tammy_v5_fix_v3.blend $(stat -c%s "$WORK/tammy_v5_fix_v3.blend")B" \
    || { log "WARN: copy to work/ failed (quota flicker?) — v3 lives in /tmp only, stage ASAP"; }

# ---- Step D: 2 missing before-stills ----
wait_gap
log "STEP D: rendering 2 missing before-stills (render_missing.py)..."
run_blender "$WORK/tammy_v5_fix.blend" "$WORK/scripts/render_missing.py" /tmp/render_missing_run.log
rc=$?
ls -la "$WORK/renders/before_face_34.png" "$WORK/renders/before_hand_R.png" >> "$LOG" 2>/dev/null || true
[ $rc -eq 0 ] && [ -s "$WORK/renders/before_face_34.png" ] && [ -s "$WORK/renders/before_hand_R.png" ] \
    && log "STEP D DONE" \
    || { log "FATAL: missing before-stills failed (rc=$rc)"; exit 1; }

# ---- Step E: 5 after-stills ----
wait_gap
log "STEP E: rendering 5 after-stills (render_after.py on v3)..."
run_blender "$WORK/tammy_v5_fix_v3.blend" "$WORK/scripts/render_after.py" /tmp/render_after_run.log
rc=$?
ls -la "$WORK/renders/after_"*.png >> "$LOG" 2>/dev/null || true
n_ok=0
for f in "$WORK/renders/after_front.png" "$WORK/renders/after_34.png" "$WORK/renders/after_face_front.png" "$WORK/renders/after_face_34.png" "$WORK/renders/after_hand_R.png"; do
    [ -s "$f" ] && n_ok=$((n_ok + 1))
done
[ $rc -eq 0 ] && [ "$n_ok" -eq 5 ] \
    && log "STEP E DONE: 5/5 after-stills" \
    || { log "FATAL: after-stills failed (rc=$rc, $n_ok/5 present)"; exit 1; }

# ---- Step F: before/after contact sheet ----
log "STEP F: building before/after contact sheet..."
python3 "$WORK/scripts/make_before_after.py" > /tmp/make_before_after.log 2>&1
rc=$?
cat /tmp/make_before_after.log >> "$LOG" 2>/dev/null || true
[ $rc -eq 0 ] && [ -s "$WORK/renders/before_after_step1.png" ] \
    && log "STEP F DONE: before_after_step1.png ready — GATE STEP 1" \
    || { log "FATAL: contact sheet failed (rc=$rc)"; exit 1; }

log "ALL DONE: v3 rebuilt + verified + 2 before + 5 after + contact sheet. Ready for own-eyes Step 1 gate."
exit 0
