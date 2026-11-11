#!/usr/bin/env bash
# Preferred entry point is the repo-root ./setup_toolchain.sh (discover +
# Python venv; pass --download-dcc to land Tahoma2D/Krita/Rhubarb in .toolchain/).
# This script remains callable and defaults to the original box-local dest.
# Dream Girl studio toolchain — stand-up script (local + repo-native paths).
#
# Rebuilds the toolchain from the repo alone. Two sources, both free/open:
#   LOCAL  — fresh downloads from the official upstreams (cheapest per tool).
#   REPO   — staged pieces on GitHub Releases, fetched + reassembled +
#            hash-verified on demand (owner order 2026-11-11 14:08 CT:
#            "use it from within the repo ... where necessary").
#
# Usage:
#   setup_toolchain.sh [--tools tahoma2d,krita,natron,rhubarb,synfig,godot,tooncrafter,gnm]
#                      [--source fresh|archive|auto] [--dest DIR] [--tmpdir DIR]
# Defaults: --tools tahoma2d,krita,natron,rhubarb,synfig --source auto
#           --dest ~/workspace/_dreamgirl-toolchain-20261111/tools
#           --tmpdir ${TOOLCHAIN_TMP:-/var/tmp/toolchain}   (wall-safe;
#           /var/tmp is a 2G tmpfs WIPED ON RESTART — chunks downloaded there
#           are consumed immediately and deleted after extract).
# Local copies stay as long as they are needed; nothing is cleared just to
# clear it (owner order 2026-11-11 14:08 CT). Idempotent: a tool that already
# exists at $DEST and passes its smoke test is skipped.
# No card, no purchase, no cracked software. Every download is verified
# (size and/or sha256) before use; a failed verify aborts that tool.
set -u
DEST="${DEST:-$HOME/workspace/_dreamgirl-toolchain-20261111/tools}"
TMPDIR="${TOOLCHAIN_TMP:-/var/tmp/toolchain}"
SOURCE=auto
TOOLS="tahoma2d,krita,natron,rhubarb,synfig"
while [ $# -gt 0 ]; do case "$1" in
  --tools) TOOLS="$2"; shift 2;;
  --source) SOURCE="$2"; shift 2;;
  --dest) DEST="$2"; shift 2;;
  --tmpdir) TMPDIR="$2"; shift 2;;
  *) echo "unknown arg: $1" >&2; exit 2;;
esac; done
mkdir -p "$DEST" "$TMPDIR" 2>/dev/null || { echo "FATAL: cannot create $DEST or $TMPDIR (disk wall? use --tmpdir /var/tmp/toolchain)" >&2; exit 1; }
echo "dest=$DEST tmpdir=$TMPDIR source=$SOURCE tools=$TOOLS"

# --- verified facts (2026-11-11) -------------------------------------------
# Fresh upstreams (official; sizes/sha where verified on-VM):
#   Tahoma2D 1.6.3 tarball 328,382,822 B sha256
#     6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561
#   Krita 6.0.4 AppImage (note capital A/I in the filename)
#   Rhubarb 1.14.0 zip (87 MB) / Natron 2.5.0 tar.xz (147 MB)
#   Synfig 1.5.5 AppImage (115 MB)
# Archive (mhvnsnt/western-heart, tag tools-archive-2026-10-31):
#   source /home/hatch/workspace/tools (31,294,823,506 B, 251,892 files),
#   21 chunk tarballs + MANIFEST-tools.md/.json (21 MB, per-chunk file lists).
#   Reassembly: chunk-NNN.tar.gz -> gunzip | tar -x at the restore root;
#   .segNN slices -> cat in order. Pull-back tested 2026-11-01 (chunk-020).
#   Per-tool chunk map (verified against MANIFEST-tools.json 2026-11-11):
#     tahoma2d: 017+018 (1,595,428,295 B)   krita: 003+006+009+013+014+015+019b (3,529,609,199 B)
#     natron:   006+014+015+019b (2,264,307,324 B)
#     rhubarb:  014+016+017+018 (3,057,211,959 B)  synfig: 009+012+017 (1,616,662,350 B)
#     godot:    010+011b+015+018+019a (+ export-template slices, see below)
#   HONEST COST: per-tool archive pulls cost 5-35x the fresh download
#   (chunks are mixed bags). Fresh wins for a single tool; the archive wins
#   for a FULL-STACK restore and for archive-only items (Oct 31 WIRING.md +
#   run scripts, krita-ai-diffusion, ToonCrafter checkpoint, Godot templates).
ARCH_REPO=mhvnsnt/western-heart
ARCH_TAG=tools-archive-2026-10-31
CLOUD_REPO=mhvnsnt/clouddog-storage

retry() { # retry <n> <sleep> <cmd...>
  local n="$1" s="$2"; shift 2; local i
  for i in $(seq 1 "$n"); do if "$@"; then return 0; fi; echo "attempt $i failed: $* -- sleeping ${s}s"; sleep "$s"; done
  return 1
}
have() { [ -x "$1" ]; }
smoke() { # smoke <label> <cmd...>
  if "$@" >/dev/null 2>&1; then echo "SMOKE-OK $1"; else echo "SMOKE-FAIL $1 (command: $*)"; return 1; fi
}

fetch_fresh() { # fetch_fresh <file> <url> [minbytes] [sha256]
  local f="$TMPDIR/$1" url="$2" min="${3:-0}" sha="${4:-}"
  if [ -s "$f" ] && [ "$(stat -c%s "$f")" -ge "$min" ]; then echo "have $f"; else
    retry 5 60 curl -fL --max-time 1800 -C - -o "$f" "$url" || return 1
  fi
  [ "$(stat -c%s "$f")" -ge "$min" ] || { echo "SIZE-FAIL $f"; return 1; }
  if [ -n "$sha" ]; then echo "$sha  $f" | sha256sum -c - || { echo "SHA-FAIL $f"; return 1; }; fi
  echo "$f"
}
fetch_archive_chunk() { # fetch_archive_chunk <chunk.tar.gz> — verifies vs live manifest
  local chunk="$1" f="$TMPDIR/$chunk"
  if [ ! -s "$f" ]; then
    retry 5 60 gh release download "$ARCH_TAG" --repo "$ARCH_REPO" --pattern "$chunk" --dir "$TMPDIR" --clobber || return 1
  fi
  local want
  want=$(python3 -c "import json; m=json.load(open('$TMPDIR/MANIFEST-tools.json')); print(m['pieces']['$chunk']['sha256'])" 2>/dev/null)
  if [ -n "$want" ]; then echo "$want  $f" | sha256sum -c - || { echo "SHA-FAIL $f"; return 1; }; fi
  echo "$f"
}
fetch_manifest() {
  if [ ! -s "$TMPDIR/MANIFEST-tools.json" ]; then
    retry 5 60 gh release download "$ARCH_TAG" --repo "$ARCH_REPO" --pattern "MANIFEST-tools.json" --dir "$TMPDIR" --clobber || return 1
  fi
  retry 5 60 gh release download "$ARCH_TAG" --repo "$ARCH_REPO" --pattern "MANIFEST-tools.md" --dir "$TMPDIR" --clobber || true
}
extract_tool_from_chunks() { # extract_tool_from_chunks <tool-glob> <chunk...>
  local glob="$1"; shift
  for chunk in "$@"; do
    local f; f=$(fetch_archive_chunk "$chunk") || return 1
    tar -xzf "$f" -C "$DEST" --wildcards "$glob" 2>/dev/null || tar -xzf "$f" -C "$DEST" "$glob" 2>/dev/null || { echo "EXTRACT-FAIL $chunk ($glob)"; return 1; }
    rm -f "$f"   # chunks are consumed immediately (tmpdir is wiped on restart anyway)
  done
}
appimage_extract() { # appimage_extract <appimage> <destdir> <gate-binary>
  local img="$1" dir="$2" gate="$3"
  mkdir -p "$dir" && (cd "$dir" && "$img" --appimage-extract >/dev/null 2>&1)
  [ -x "$dir/squashfs-root/$gate" ] || { echo "APPIMAGE-FAIL $img (no $gate)"; return 1; }
}

install_tahoma2d() {
  have "$DEST/tahoma2d-app/squashfs-root/usr/bin/tcomposer" && { smoke tahoma2d "$DEST/tahoma2d-app/squashfs-root/usr/bin/tcomposer" --help; return 0; }
  if [ "$SOURCE" != archive ]; then
    local f; f=$(fetch_fresh Tahoma2D-linux-clang.tar.gz \
      https://github.com/tahoma2d/tahoma2d/releases/download/v1.6.3/Tahoma2D-linux-clang.tar.gz \
      300000000 6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561) \
    && { rm -rf "$DEST/tahoma2d"; mkdir -p "$DEST/tahoma2d"; tar -xzf "$f" -C "$DEST/tahoma2d" --strip-components=1 && rm -f "$f"; } \
    && appimage_extract "$DEST/tahoma2d/Tahoma2D.AppImage" "$DEST/tahoma2d-app" usr/bin/tcomposer \
    && smoke tahoma2d "$DEST/tahoma2d-app/squashfs-root/usr/bin/tcomposer" --help && return 0
    echo "fresh tahoma2d failed; trying archive path"
  fi
  fetch_manifest || return 1
  extract_tool_from_chunks 'tahoma2d/*' chunk-017.tar.gz chunk-018.tar.gz || return 1
  appimage_extract "$DEST/tahoma2d/Tahoma2D.AppImage" "$DEST/tahoma2d-app" usr/bin/tcomposer \
  && smoke tahoma2d "$DEST/tahoma2d-app/squashfs-root/usr/bin/tcomposer" --help
}
install_krita() {
  have "$DEST/krita-app/squashfs-root/usr/bin/krita" && { smoke krita "$DEST/krita-app/squashfs-root/usr/bin/krita" --version; return 0; }
  if [ "$SOURCE" != archive ]; then
    local f; f=$(fetch_fresh krita-6.0.4-x86_64.AppImage \
      https://download.kde.org/stable/krita/6.0.4/krita-6.0.4-x86_64.AppImage 300000000) \
    && appimage_extract "$f" "$DEST/krita-app" usr/bin/krita \
    && smoke krita "$DEST/krita-app/squashfs-root/usr/bin/krita" --version && return 0
    echo "fresh krita failed; trying archive path"
  fi
  fetch_manifest || return 1
  extract_tool_from_chunks 'krita/*' chunk-003.tar.gz chunk-006.tar.gz chunk-009.tar.gz chunk-013.tar.gz chunk-014.tar.gz chunk-015.tar.gz chunk-019b.tar.gz || return 1
  # archive already holds the extracted squashfs-root; move it into place
  [ -d "$DEST/krita/squashfs-root" ] && { mkdir -p "$DEST/krita-app"; mv "$DEST/krita/squashfs-root" "$DEST/krita-app/squashfs-root"; }
  smoke krita "$DEST/krita-app/squashfs-root/usr/bin/krita" --version
}
install_rhubarb() {
  have "$DEST/rhubarb/rhubarb" && { smoke rhubarb "$DEST/rhubarb/rhubarb" --help; return 0; }
  if [ "$SOURCE" != archive ]; then
    local f; f=$(fetch_fresh Rhubarb-Lip-Sync-1.14.0-Linux.zip \
      https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip 80000000) \
    && { rm -rf "$DEST/rhubarb"; mkdir -p "$DEST/rhubarb"; unzip -q -o "$f" -d "$DEST/rhubarb" && rm -f "$f"; } \
    && smoke rhubarb "$DEST/rhubarb/rhubarb" --help && return 0
    echo "fresh rhubarb failed; trying archive path"
  fi
  fetch_manifest || return 1
  extract_tool_from_chunks 'rhubarb/*' chunk-014.tar.gz chunk-016.tar.gz chunk-017.tar.gz chunk-018.tar.gz || return 1
  smoke rhubarb "$DEST/rhubarb/rhubarb" --help
}
install_natron() {
  have "$DEST/natron/bin/Natron" && { smoke natron "$DEST/natron/bin/Natron" --version; return 0; }
  if [ "$SOURCE" != archive ]; then
    local f; f=$(fetch_fresh Natron-2.5.0-Linux-x86_64-no-installer.tar.xz \
      https://github.com/NatronGitHub/Natron/releases/download/v2.5.0/Natron-2.5.0-Linux-x86_64-no-installer.tar.xz 140000000) \
    && { rm -rf "$DEST/natron"; mkdir -p "$DEST/natron"; tar -xJf "$f" -C "$DEST/natron" --strip-components=1 && rm -f "$f"; } \
    && smoke natron "$DEST/natron/bin/Natron" --version && return 0
    echo "fresh natron failed; trying archive path"
  fi
  fetch_manifest || return 1
  extract_tool_from_chunks 'natron/*' chunk-006.tar.gz chunk-014.tar.gz chunk-015.tar.gz chunk-019b.tar.gz || return 1
  smoke natron "$DEST/natron/bin/Natron" --version
}
install_synfig() {
  have "$DEST/synfig-app/squashfs-root/usr/bin/synfigstudio" && { smoke synfig "$DEST/synfig-app/squashfs-root/usr/bin/synfigstudio" --version; return 0; }
  if [ "$SOURCE" != archive ]; then
    local f; f=$(fetch_fresh SynfigStudio-1.5.5-linux64.appimage \
      https://github.com/synfig/synfig/releases/download/v1.5.5/SynfigStudio-1.5.5-2026.03.15-linux64-79bf7.appimage 100000000) \
    && appimage_extract "$f" "$DEST/synfig-app" usr/bin/synfigstudio \
    && smoke synfig "$DEST/synfig-app/squashfs-root/usr/bin/synfigstudio" --version && return 0
    echo "fresh synfig failed; trying archive path"
  fi
  fetch_manifest || return 1
  extract_tool_from_chunks 'synfig/*' chunk-009.tar.gz chunk-012.tar.gz chunk-017.tar.gz || return 1
  [ -d "$DEST/synfig/extracted" ] && { mkdir -p "$DEST/synfig-app"; mv "$DEST/synfig/extracted" "$DEST/synfig-app/squashfs-root"; }
  smoke synfig "$DEST/synfig-app/squashfs-root/usr/bin/synfigstudio" --version
}
install_godot() {
  # Archive-only value here is the export templates (slices) + the Oct 31 install.
  fetch_manifest || return 1
  extract_tool_from_chunks 'godot/*' chunk-010.tar.gz chunk-011b.tar.gz chunk-015.tar.gz chunk-018.tar.gz chunk-019a.tar.gz || return 1
  echo "godot extracted; export templates are slices — reassemble with install_tooncrafter's pattern if needed"
}
install_tooncrafter() {
  # ToonCrafter 512 interp checkpoint, 3,175,466,358 B, 5 slices on the archive release.
  local base="file__tooncrafter__checkpoints__tooncrafter_512_interp-pruned-fp16.safetensors"
  local out="$DEST/tooncrafter_512_interp-pruned-fp16.safetensors"
  [ -s "$out" ] && [ "$(stat -c%s "$out")" -eq 3175466358 ] && { echo "have $out"; return 0; }
  for seg in seg00 seg01 seg02 seg03 seg04; do
    retry 5 60 gh release download "$ARCH_TAG" --repo "$ARCH_REPO" --pattern "$base.$seg" --dir "$TMPDIR" --clobber || return 1
  done
  cat "$TMPDIR/$base".seg0{0,1,2,3,4} > "$out" && rm -f "$TMPDIR/$base".seg0{0,1,2,3,4}
  [ "$(stat -c%s "$out")" -eq 3175466358 ] || { echo "SIZE-FAIL $out"; return 1; }
  echo "tooncrafter checkpoint reassembled: $out"
}
install_gnm() {
  # GNM Head v3 weights — PENDING stage-2 upload (2026-11-11 14:25 CT check):
  # expected tag gnmface-20261109-20261110 on mhvnsnt/clouddog-storage was
  # NOT in the release list; local stage parts exist at
  # ~/workspace/_repo-staging-20261110/stage/gnmface-20261109/ (3 parts, tar.done).
  # This stub reports the live state and does NOT claim success.
  echo "GNM: checking release gnmface-20261109-20261110 on $CLOUD_REPO ..."
  if gh api "repos/$CLOUD_REPO/releases/tags/gnmface-20261109-20261110" --jq '.assets | length' 2>/dev/null | grep -qx '[1-9][0-9]*'; then
    retry 5 60 gh release download gnmface-20261109-20261110 --repo "$CLOUD_REPO" --pattern "gnmface-20261109.tar.part-*" --dir "$TMPDIR" --clobber || return 1
    echo "GNM parts downloaded to $TMPDIR — reassemble per the stage MANIFEST, verify sha256, then install to ~/.cache/wh-gnm/"
  else
    echo "GNM: release not yet uploaded (stage-2 lane owns the upload). Local stage parts: ~/workspace/_repo-staging-20261110/stage/gnmface-20261109/"
    return 1
  fi
}

echo "NOTE: WAI model release wai-nsfw-illustrious-v150-20261111 on $CLOUD_REPO has 0 assets (never uploaded) — NOT a source. Use the local copy at ~/workspace/_dreamgirl-wardrobe-redo-20261111/models/waiNSFWIllustrious_v150.safetensors."
IFS=',' read -ra WANT <<< "$TOOLS"
for t in "${WANT[@]}"; do
  echo "=== $t (source=$SOURCE) ==="
  case "$t" in
    tahoma2d) install_tahoma2d;;
    krita) install_krita;;
    natron) install_natron;;
    rhubarb) install_rhubarb;;
    synfig) install_synfig;;
    godot) install_godot;;
    tooncrafter) install_tooncrafter;;
    gnm) install_gnm;;
    *) echo "unknown tool: $t" >&2;;
  esac
done
echo "SETUP-TOOLCHAIN-DONE dest=$DEST"
