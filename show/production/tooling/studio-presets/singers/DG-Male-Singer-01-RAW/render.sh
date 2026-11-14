#!/bin/bash
# Re-render DG-Male-Singer-01-RAW — the dry LIEE vocal.
# The voicebank (640 MB) and the sing.py engine live in the v2 workdir, NOT
# in this repo. This script points at them; override with env vars if they
# moved. The score JSON + section driver in THIS folder are the preset.
#
#   BANK=/path/to/liee-bank SING=/path/to/sing.py VENV=/path/to/venv ./render.sh [--line 1|2] [--section S01] [--all] [--stitch]
#
# Defaults (this machine, as built 2026-11-13):
#   BANK  = ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/liee-bank/Diffsinger LIEE Immortal Idol (JubiLIEE 2025)
#   SING  = ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/lilypond-skill/lilypond-music/scripts/sing.py
#   VENV  = ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/bin/python
#   SCORE = ./dream-girl-theme-v2-vocals.json (this folder)
#   DRIVER= ./render_sections.py (this folder)
# Full line: ./render.sh --all && ./render.sh --stitch
#   -> vocal-en-liee-raw.wav (line 1, EN) or vocal-jp-liee-raw.wav (line 2, JP)
# Pace: ~1.3 min per second of audio at 20 steps. One render at a time (RAM).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
BANK="${BANK:-$HOME/workspace/_dreamgirl-theme-vocal-avanna-20261113/liee-bank/Diffsinger LIEE Immortal Idol (JubiLIEE 2025)}"
VENV="${VENV:-$HOME/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/bin/python}"
[ -d "$BANK" ] || { echo "BANK not found: $BANK"; echo "LIEE MM 2.8 bank (640 MB) is not in the repo — point BANK at the working copy."; exit 1; }
[ -x "$VENV" ] || { echo "VENV python not found: $VENV"; exit 1; }
"$VENV" "$HERE/render_sections.py" "$@"
