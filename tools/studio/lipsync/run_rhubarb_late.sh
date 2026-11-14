#!/bin/sh
# run_rhubarb_late.sh — the LATE-stage lip-sync step (Dream Girl method).
#
# Owner order (2026-11-14 ~14:27 CT): Dream Girl is visuals first, voices
# last. The full episode is built and SEEN first, mouths moving, before
# anyone cares what they say. Lip-sync / mouth replacement comes LATER to
# make them say the final lines (more or fewer syllables — swap the mouths
# to fit). VOICES ARE LAST.
#
# Rhubarb Lip Sync 1.14.0 is the LATE-stage system — not an early tool.
# Dialogue may be pre-recorded early as an acting/timing reference (the
# Orange/Beastars pre-score method — Goodville's method), but the Rhubarb
# mouth-cue pass and the mouth-swap onto the drawings happen late, once the
# visuals exist and have been judged. Do not run this early and let its
# output drive the drawings.
#
# Usage: sh run_rhubarb_late.sh <FINAL-LINE.wav> [OUT.json]
#   FINAL-LINE.wav: the final recorded line (48 kHz / 24-bit WAV, room-tone
#     tail kept; recorded and cleaned in Audacity per the sound pipeline).
#   OUT.json: mouth cues (shapes A-H + X rest, with start/end times).
#   The cues drive the mouth library: Blender GP mouth swaps / OpenToonz
#   mouth level. Rhubarb gives TIMING, not drawings — you still draw and
#   rig the mouths.
#
# Proof (2026-11-14): rhubarb 1.14.0 run on a speech WAV produces a valid
# mouth-cue JSON — see proof/rhubarb-cues.json in this folder.
set -eu
RHUBARB="${RHUBARB:-/home/hatch/workspace/tools/tahoma2d/Tahoma2D/rhubarb/rhubarb}"
WAV="${1:?usage: sh run_rhubarb_late.sh <FINAL-LINE.wav> [OUT.json]}"
OUT="${2:-rhubarb-cues.json}"
if [ ! -x "$RHUBARB" ]; then
  echo "Rhubarb binary not found at $RHUBARB"
  echo "It lives in the pull-in catalog (cat1-2d-rig/rhubarb-lip-sync)."
  exit 1
fi
"$RHUBARB" -f json -o "$OUT" "$WAV"
echo "Wrote $OUT: mouth cues (A-H + X) for $WAV."
echo "Next: drive the mouth library from these cues — Blender GP mouth swaps"
echo "or the OpenToonz mouth level. LATE stage only — the episode must be"
echo "seen and judged before this runs on a Dream Girl line."
