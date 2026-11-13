#!/bin/bash
# Harvest a small targeted seed of Sonniss GDC SFX from the gamesounds.xyz
# community mirror (Directory Lister browsable mirror of the free GDC
# bundles 2015-2023). Official Sonniss page (gdc.sonniss.com) is JS-gated
# and exposes no direct download URLs to curl, so the mirror is the
# clean curl route. License: Sonniss GDC bundle licence v2.0 (2026-08-27)
# — royalty-free, commercial use, no attribution, no resale as sounds,
# no AI training. See sfx/SOURCE.md.
# Usage: ./harvest.sh   (downloads into sfx/ subfolders, capped sizes)
set -e
BASE="https://gamesounds.xyz"
BUNDLE="Sonniss.com - GDC 2021-2023 - Game Audio Bundle"
UA="Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
OUT="$(cd "$(dirname "$0")/.." && pwd)/sfx"
mkdir -p "$OUT"

fetch_list() { # $1 = library dir name -> prints wav hrefs (relative)
  local dir="$1"
  curl -sL --max-time 90 -A "$UA" "$BASE/?dir=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))" "$BUNDLE/$dir")" \
    | grep -o -E 'href="[^"]*\.wav"' | sed 's/href="//; s/"$//' | sort -u
}

dl_one() { # $1 = relative href, $2 = dest subdir
  local href="$1" sub="$2"
  local name; name="$(basename "$href")"
  mkdir -p "$OUT/$sub"
  if [ -f "$OUT/$sub/$name" ]; then echo "have $sub/$name"; return; fi
  curl -sL --max-time 180 -A "$UA" "$BASE/$href" -o "$OUT/$sub/$name"
  local sz; sz=$(stat -c%s "$OUT/$sub/$name" 2>/dev/null || echo 0)
  echo "got $sub/$name ($sz B)"
}

# --- Foley Essentials: take the belt-buckle + door-handle files (Janae buckle!) ---
for f in $(fetch_list "Sonic Bat - Videogame Foley Essentials Vol. I"); do
  case "$f" in *Buckle*|*Door*Handle*) dl_one "$f" "foley";; esac
done
# --- Footsteps: first 4 files ---
fetch_list "RYK-Sounds - Footstep" | head -4 | while read -r f; do dl_one "$f" "foley-footsteps"; done
# --- Everyday Life 01: paper/page/pen/pencil/book/cloth/fabric first, else first 4 ---
# NOTE: "pen" must be a whole word — "Open" contains "pen" and mis-filed
# two files on the first run (fixed by hand 2026-11-12; dupes removed).
fetch_list "SmartSoundFX - Everyday Life 01" > /tmp/sfx-everyday.txt
grep -i -E "paper|page|\bpen\b|pencil|book|cloth|fabric" /tmp/sfx-everyday.txt | head -6 | while read -r f; do dl_one "$f" "foley"; done
head -4 /tmp/sfx-everyday.txt | while read -r f; do dl_one "$f" "foley-everyday"; done
# --- Quiet School Ambiences: first 3 ---
fetch_list "West Wolf - Quiet School Ambiences" | head -3 | while read -r f; do dl_one "$f" "ambience-school"; done
# --- Room Tones: first 2 ---
fetch_list "344 Audio - UK Residential Room Tones" | head -2 | while read -r f; do dl_one "$f" "ambience-roomtone"; done
# --- Haunting Ambiences (dark pole): first 2 ---
fetch_list "344 Audio - Haunting Ambiences Vol. 2" | head -2 | while read -r f; do dl_one "$f" "ambience-dark"; done
# --- Epic Impacts: first 3 ---
fetch_list "344 Audio - Epic Impacts Vol. 1" | head -3 | while read -r f; do dl_one "$f" "impacts"; done
# --- Whooshes: first 3 ---
fetch_list "CB Sound Design - Whoosh And Push" | head -3 | while read -r f; do dl_one "$f" "whooshes"; done

echo "--- SEED LIBRARY ---"
find "$OUT" -type f | sort
du -sh "$OUT"
