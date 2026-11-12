#!/usr/bin/env bash
# Dream Girl — root toolchain stand-up (idempotent).
#
# Discovers existing installs on this machine first (never re-downloads a
# tool that already smokes successfully). Optionally downloads pinned
# official binaries into .toolchain/ (gitignored).
#
# Usage (from repo root):
#   ./setup_toolchain.sh                 # discover + Python venv (CI default)
#   ./setup_toolchain.sh --download-dcc  # also fetch Blender (if missing) / Tahoma2D / Krita / Rhubarb
#   ./setup_toolchain.sh --dest DIR      # override .toolchain
#   ./setup_toolchain.sh --harmony       # also restore + install Toon Boom Harmony 27.1
#                                        # Premium from this repo's release (needs sudo;
#                                        # see docs/production/HARMONY-LINUX.md)
#
# Preferred entry point for a fresh clone. tools/setup_toolchain.sh is an
# earlier lane script that defaults to a box-local dest; this root script
# is the one README and CI document. It can delegate DCC fetches to that
# script with --dest pointing at .toolchain.
set -euo pipefail

REPO="$(cd "$(dirname "$0")" && pwd)"
DEST="${DEST:-$REPO/.toolchain}"
VENV="${VENV:-$REPO/.venv}"
DOWNLOAD_DCC=0
INSTALL_HARMONY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --download-dcc) DOWNLOAD_DCC=1; shift;;
    --harmony) INSTALL_HARMONY=1; shift;;
    --dest) DEST="$2"; shift 2;;
    --venv) VENV="$2"; shift 2;;
    -h|--help) sed -n '2,19p' "$0"; exit 0;;
    *) echo "unknown arg: $1 (try --help)" >&2; exit 2;;
  esac
done
mkdir -p "$DEST"

# --- pinned facts (2026-11-11) --------------------------------------------
# Tahoma2D 1.6.3 official tarball (also recorded in tools/setup_toolchain.sh)
TAHOMA_VER=1.6.3
TAHOMA_SHA=6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561
TAHOMA_URL=https://github.com/tahoma2d/tahoma2d/releases/download/v1.6.3/Tahoma2D-linux-clang.tar.gz
# Krita 6.0.4 official AppImage sha256 from download.kde.org (2026-11-11)
KRITA_VER=6.0.4
KRITA_SHA=4ec9a45892308134b0ff5410f30aa9e68ae58d0dae5fb122666cfd27dfd6de9f
KRITA_URL=https://download.kde.org/stable/krita/6.0.4/krita-6.0.4-x86_64.AppImage
# Rhubarb 1.14.0 — GitHub release published no digest; pin size only.
RHUBARB_VER=1.14.0
RHUBARB_SIZE=87225003
RHUBARB_URL=https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip
# Blender 5.2.0 LTS official Linux x86_64 (the install of record on this box
# is /workspace/dcc/blender-5.2.0-linux-x64/blender). Earlier docs cited 5.2.3 /
# 5.2.4; those binaries were not the ones used for CUT 001R / CUT 101.
# Official digest: https://download.blender.org/release/Blender5.2/blender-5.2.0.sha256
# Repo mirror (so we can restore if blender.org moves the file):
#   gh release download toolchain-dcc-v1 -R mhvnsnt/dream-girl
#   or: ./toolchain/REASSEMBLE.sh --download --install
BLENDER_VER=5.2.0
BLENDER_SHA=96f6c181a30f4950607839dc84d42a354b250d8a0231b098b59b7bc69c351c48
BLENDER_SIZE=384441228
BLENDER_URL=https://download.blender.org/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz
BLENDER_COMMIT=fbe6228777e7
BLENDER_BUILD_DATE=2026-07-14
RHUBARB_SHA=a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667
DCC_RELEASE_TAG=toolchain-dcc-v1
DCC_RELEASE_REPO=mhvnsnt/dream-girl

PATHS_ENV="$DEST/paths.env"
: > "$PATHS_ENV"
set_path() { # set_path KEY value
  printf '%s=%s\n' "$1" "$2" >> "$PATHS_ENV"
  printf '  %s=%s\n' "$1" "$2"
}

echo "== Dream Girl toolchain =="
echo "repo=$REPO dest=$DEST"

# --- discover helpers ------------------------------------------------------
first_exe() {
  local c
  for c in "$@"; do
    if [ -x "$c" ]; then echo "$c"; return 0; fi
  done
  return 1
}

# --- Python venv (required for validators + pipeline smoke) ----------------
echo "--- python ---"
if [ ! -x "$VENV/bin/python" ]; then
  python3 -m venv "$VENV"
fi
"$VENV/bin/pip" install --upgrade pip >/dev/null
"$VENV/bin/pip" install -r "$REPO/requirements.txt"
# smoke
"$VENV/bin/python" -c "import langgraph, jsonschema; print('python-deps-ok langgraph', getattr(langgraph, '__version__', '?'))"
set_path PYTHON "$VENV/bin/python"

# --- ffmpeg (system) -------------------------------------------------------
echo "--- ffmpeg ---"
if command -v ffmpeg >/dev/null 2>&1; then
  FFMPEG="$(command -v ffmpeg)"
  echo "  found $FFMPEG ($($FFMPEG -version 2>&1 | head -1))"
  set_path FFMPEG "$FFMPEG"
else
  echo "  MISSING — install ffmpeg (apt/dnf) or add it to PATH"
  set_path FFMPEG ""
fi

# --- Blender: search, optionally restore the pinned 5.2.0 build ------------
echo "--- blender ---"
BLENDER="$(first_exe \
  /workspace/dcc/blender-5.2.0-linux-x64/blender \
  "$DEST/blender-5.2.0-linux-x64/blender" \
  "$DEST/blender/blender" \
  "$(command -v blender 2>/dev/null || true)" \
  )" || BLENDER=""
if [ -n "${BLENDER:-}" ]; then
  echo "  found $BLENDER"
  "$BLENDER" --version 2>&1 | head -1 | sed 's/^/  /'
  set_path BLENDER "$BLENDER"
elif [ "$DOWNLOAD_DCC" -eq 1 ]; then
  echo "  missing — restoring pinned $BLENDER_VER ($BLENDER_SHA)"
  if [ -x "$REPO/toolchain/REASSEMBLE.sh" ]; then
    bash "$REPO/toolchain/REASSEMBLE.sh" --download --install --dir "$DEST/dcc-dist" --dest "$DEST" \
      || echo "WARN: toolchain/REASSEMBLE.sh failed (see above)"
  fi
  BLENDER="$(first_exe \
    "$DEST/blender-5.2.0-linux-x64/blender" \
    /workspace/dcc/blender-5.2.0-linux-x64/blender \
    )" || BLENDER=""
  if [ -n "${BLENDER:-}" ]; then
    echo "  restored $BLENDER"
    "$BLENDER" --version 2>&1 | head -1 | sed 's/^/  /'
    set_path BLENDER "$BLENDER"
  else
    echo "  STILL MISSING after restore attempt"
    set_path BLENDER ""
  fi
else
  echo "  MISSING — pass --download-dcc or run ./toolchain/REASSEMBLE.sh --download --install"
  echo "  pin: Blender $BLENDER_VER LTS sha256 $BLENDER_SHA"
  echo "  official: $BLENDER_URL"
  echo "  repo release: $DCC_RELEASE_REPO / $DCC_RELEASE_TAG"
  set_path BLENDER ""
fi
set_path BLENDER_VER "$BLENDER_VER"
set_path BLENDER_SHA "$BLENDER_SHA"
set_path BLENDER_URL "$BLENDER_URL"
set_path BLENDER_COMMIT "$BLENDER_COMMIT"

# --- Toon Boom Harmony: discover (install with --harmony; see below) ---
echo "--- toon boom harmony (discover) ---"
HARMONY="$(first_exe \
  "$(command -v HarmonyPremium 2>/dev/null || true)" \
  "$(command -v HarmonyArtist 2>/dev/null || true)" \
  "$(command -v Harmony 2>/dev/null || true)" \
  /usr/local/ToonBoomAnimation/harmonyPremium_27.1/lnx86_64/bin/HarmonyPremium \
  /usr/local/ToonBoomProductionExperience*/full-200*/bin/Harmony* \
  /opt/ToonBoomProductionExperience*/full-200*/bin/Harmony* \
  )" || HARMONY=""
# also a shallow find in common roots if still empty
if [ -z "${HARMONY:-}" ]; then
  HARMONY="$(find /opt /usr/local /home/box /workspace/dcc -maxdepth 5 \
    \( -name HarmonyPremium -o -name 'HarmonyPremium.*' \) -type f -executable 2>/dev/null | head -1 || true)"
fi
if [ -n "${HARMONY:-}" ]; then
  echo "  found $HARMONY"
  set_path HARMONY "$HARMONY"
else
  echo "  NOT FOUND after search of PATH, /opt, /usr/local, /home/box, /workspace/dcc"
  echo "  Install it from this repo's private release: ./setup_toolchain.sh --harmony (docs/production/HARMONY-LINUX.md)"
  set_path HARMONY ""
fi

# --- Tahoma2D / Krita / Rhubarb: discover, optionally download -------------
discover_or_note() {
  local key="$1"; shift
  local found
  found="$(first_exe "$@")" || found=""
  if [ -n "$found" ]; then
    echo "  found $found"
    set_path "$key" "$found"
    return 0
  fi
  echo "  not found yet"
  set_path "$key" ""
  return 1
}

echo "--- tahoma2d ---"
discover_or_note TCOMPOSER \
  "$DEST/tahoma2d-app/squashfs-root/usr/bin/tcomposer" \
  "$HOME/workspace/_dreamgirl-toolchain-20261111/tools/tahoma2d-app/squashfs-root/usr/bin/tcomposer" \
  "$(command -v tcomposer 2>/dev/null || true)" || true

echo "--- krita ---"
discover_or_note KRITA \
  "$DEST/krita-app/squashfs-root/usr/bin/krita" \
  "$HOME/workspace/_dreamgirl-toolchain-20261111/tools/krita-app/squashfs-root/usr/bin/krita" \
  "$(command -v krita 2>/dev/null || true)" || true

echo "--- rhubarb ---"
# zip layout is Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb
discover_or_note RHUBARB \
  "$DEST/rhubarb/rhubarb" \
  "$DEST/rhubarb/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb" \
  "$HOME/workspace/_dreamgirl-toolchain-20261111/tools/rhubarb/rhubarb" \
  "$(command -v rhubarb 2>/dev/null || true)" || true

if [ "$DOWNLOAD_DCC" -eq 1 ]; then
  echo "--- download-dcc via tools/setup_toolchain.sh --dest $DEST ---"
  if [ -x "$REPO/tools/setup_toolchain.sh" ]; then
    bash "$REPO/tools/setup_toolchain.sh" \
      --tools tahoma2d,krita,rhubarb \
      --source fresh \
      --dest "$DEST" \
      --tmpdir "${TOOLCHAIN_TMP:-/var/tmp/toolchain}" || echo "WARN: tools/setup_toolchain.sh reported a failure (see above)"
    # re-discover after the attempt
    discover_or_note TCOMPOSER "$DEST/tahoma2d-app/squashfs-root/usr/bin/tcomposer" || true
    discover_or_note KRITA "$DEST/krita-app/squashfs-root/usr/bin/krita" || true
    discover_or_note RHUBARB \
      "$DEST/rhubarb/rhubarb" \
      "$DEST/rhubarb/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb" || true
  else
    echo "FATAL: tools/setup_toolchain.sh missing" >&2
    exit 1
  fi
  # Record official pins used by that script / this file
  printf 'TAHOMA_VER=%s\nTAHOMA_SHA=%s\nKRITA_VER=%s\nKRITA_SHA=%s\nRHUBARB_VER=%s\nRHUBARB_SIZE=%s\nRHUBARB_SHA=%s\n' \
    "$TAHOMA_VER" "$TAHOMA_SHA" "$KRITA_VER" "$KRITA_SHA" "$RHUBARB_VER" "$RHUBARB_SIZE" "$RHUBARB_SHA" >> "$PATHS_ENV"
else
  echo "--- skipping DCC download (pass --download-dcc to fetch Blender if missing, plus Tahoma2D/Krita/Rhubarb) ---"
fi

# --- Toon Boom Harmony 27.1 Premium (optional, proprietary) ------------------
# Installer lives on this repo's private release toolchain-harmony-27.1-v1
# (split .tgz parts + SHA256SUMS). Never re-download from Toon Boom.
HARMONY_HOME_DEFAULT=/usr/local/ToonBoomAnimation/harmonyPremium_27.1
if [ -x "$HARMONY_HOME_DEFAULT/lnx86_64/bin/HarmonyPremium" ]; then
  set_path HARMONY_HOME "$HARMONY_HOME_DEFAULT"
  set_path HARMONY_BIN "$HARMONY_HOME_DEFAULT/lnx86_64/bin/HarmonyPremium"
elif [ "$INSTALL_HARMONY" -eq 1 ]; then
  echo "--- installing Harmony via toolchain/harmony/install_harmony_linux.sh ---"
  echo "    (Toon Boom requires the license holder to agree to the EULA; pass"
  echo "     HARMONY_ACCEPT_EULA=1 only if the owner has agreed to it)"
  h_args=(--low-disk)
  [ "${HARMONY_ACCEPT_EULA:-0}" = "1" ] && h_args+=(--accept-eula)
  if sudo "$REPO/toolchain/harmony/install_harmony_linux.sh" "${h_args[@]}"; then
    set_path HARMONY_HOME "$HARMONY_HOME_DEFAULT"
    set_path HARMONY_BIN "$HARMONY_HOME_DEFAULT/lnx86_64/bin/HarmonyPremium"
  else
    echo "WARN: Harmony install failed; see docs/production/HARMONY-LINUX.md"
  fi
else
  echo "  HARMONY: not installed (optional; ./setup_toolchain.sh --harmony)"
fi
if [ "$INSTALL_HARMONY" -eq 1 ] && [ -x "$HARMONY_HOME_DEFAULT/lnx86_64/bin/HarmonyPremium" ]; then
  "$REPO/toolchain/harmony/harmony_doctor.sh" || echo "WARN: harmony_doctor reported problems"
fi

echo
echo "paths written to $PATHS_ENV"
echo "SETUP-TOOLCHAIN-DONE"
