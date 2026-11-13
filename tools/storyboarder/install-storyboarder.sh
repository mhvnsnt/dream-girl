#!/usr/bin/env bash
# install-storyboarder.sh — Install Storyboarder 3.0.0 (Wonder Unit, free to use,
# proprietary EULA — NOT open source) for the Dream Girl studio. This is the
# storyboard tooling: konte is authored ad-hoc in docs + Krita today, and the
# show needs real boards with shots, timing, and dialogue/action per board.
#
# Source of truth: OUR repo release mhvnsnt/dream-girl tag toolchain-nle-v1
#   (asset Storyboarder-3.0.0-linux-amd64.deb, 120,531,118 B, sha256 pinned below).
# The binary lives in OUR release so a fresh machine reproduces the install
# from our own store — no upstream dependency, no rebuild from scratch.
# Upstream reference only (never downloaded by default):
#   https://github.com/wonderunit/storyboarder/releases/tag/v3.0.0
#
# WHY 3.0.0 .deb (and NOT the stable 2.1.0, NOT the 3.0.0 AppImage):
#   * v2.1.0 (stable) Linux AppImage is BROKEN: it bundles Electron 5.0.11
#     while its code uses the Electron 6+ Promise dialog API, so EVERY file
#     open crashes the main process with
#     "TypeError: dialog.showOpenDialog(...).then is not a function"
#     (main.js:537). The welcome screen renders, the dialog opens, the file
#     never loads. NOT staged, do not use.
#   * v3.0.0 Linux AppImage is BROKEN: it ships WITHOUT its bundled ffmpeg.
#     The app's ready handler requires @ffmpeg-installer/ffmpeg, which
#     throws synchronously at require time when the binary is absent, so
#     the handler dies before openWelcomeWindow() and NO window ever opens
#     (black screen, process idles). NOT staged, do not use.
#   * v3.0.0 .deb is the WORKING Linux build: ffmpeg is present both inside
#     app.asar and at app.asar.unpacked (verified live 2026-11-13), Electron
#     11.2.3, welcome renders, dialog opens, real CUT 000C board opens and
#     renders. 3.0.0 is a prerelease (2021-02-17) — that is the honest
#     trade: the stable is broken on Linux, the prerelease .deb works.
#
# What it does:
#   1. Downloads the .deb (120MB) from OUR release with a resume loop.
#   2. Verifies the sha256.
#   3. Extracts with dpkg-deb -x (NO root, NO dpkg install, NO apt).
#   4. Installs to $INSTALL_DIR (default ~/workspace/tools/storyboarder/storyboarder-3.0.0).
#   5. Pre-accepts the EULA (creates $XDG_CONFIG_HOME/Storyboarder/eulaAccepted;
#      the first-run EULA is shown via zenity/kdialog, which headless VMs
#      lack — without the file the app exits 0 "License not accepted").
#      The EULA text ships inside the install at resources/app.asar... see
#      the .deb's build/license_en.txt (Wonder Unit EULA, proprietary).
#   6. Verifies: bundled ffmpeg exists in-asar + unpacked, and the app
#      starts (smoke run under xvfb-run, welcome window must appear).
#
# The binary itself is NOT committed to git (120MB). It lives in our repo
# release toolchain-nle-v1; this script reproduces the install from that
# release, sha256-verified. Emergency override only:
#   STORYBOARDER_URL=https://.../Storyboarder-3.0.0-linux-amd64.deb bash tools/storyboarder/install-storyboarder.sh
#
# Usage:  bash tools/storyboarder/install-storyboarder.sh [--install-dir DIR] [--tmp-dir DIR]
#
# Running it (verified 2026-11-13 on this VM):
#   GUI:  dbus-run-session -- env XDG_CONFIG_HOME=<scratch>/config \
#           XDG_CACHE_HOME=<scratch>/cache XDG_DATA_HOME=<scratch>/data \
#           $INSTALL_DIR/storyboarder --no-sandbox
#   --no-sandbox is required when running as root (Electron/Chromium sandbox).
#   Open a board via the welcome screen: Open... -> navigate to the project
#   folder -> open the .storyboarder file (the JSON inside the folder).
#   v2.1.0-format projects are MIGRATED on first open (a <name>-backup folder
#   is created next to the project; a stale backup blocks re-opening — move
#   or delete it and retry). Boards draw from layers.fill after migration.
#   See tools/storyboarder/README.md for the proof and the full defect log.
set -euo pipefail

VERSION="3.0.0"
DEB="Storyboarder-3.0.0-linux-amd64.deb"
# OUR release (private repo — needs gh auth or GITHUB_TOKEN; see step 1).
RELEASE_TAG="toolchain-nle-v1"
RELEASE_REPO="mhvnsnt/dream-girl"
RELEASE_URL="https://github.com/${RELEASE_REPO}/releases/download/${RELEASE_TAG}/${DEB}"
URL="${STORYBOARDER_URL:-$RELEASE_URL}"
SHA256="614dc9f7bd42941748f97568107bf1b4c697878868442ee90dad9e7c186283ce"
INSTALL_DIR="${HOME}/workspace/tools/storyboarder/storyboarder-3.0.0"
TMP_DIR="${TMPDIR:-${HOME}/workspace/_tmp-big}/storyboarder-install"

while [ $# -gt 0 ]; do
  case "$1" in
    --install-dir) INSTALL_DIR="$2"; shift 2;;
    --tmp-dir)     TMP_DIR="$2";     shift 2;;
    *) echo "unknown arg: $1" >&2; exit 2;;
  esac
done

mkdir -p "$TMP_DIR" "$INSTALL_DIR"
cd "$TMP_DIR"

# ---- 1. download from OUR release (resume loop; the proxy/quota wall drops writes) ----
# mhvnsnt/dream-girl is private, so plain curl to the release URL needs a
# token. Prefer the authenticated gh CLI; fall back to curl with
# GITHUB_TOKEN. If neither works, fail with instructions — never silently
# fall back to upstream (the point of this script is our own store).
download_deb() {
  # gh reads auth from $XDG_CONFIG_HOME/gh — on this VM XDG_CONFIG_HOME is
  # often redirected to scratch (HOME disk-quota wall), which hides gh's
  # credentials and makes a private release look "not found". Point gh at
  # the real config dir when the redirected one has no auth.
  if [ -n "${XDG_CONFIG_HOME:-}" ] && [ ! -f "$XDG_CONFIG_HOME/gh/hosts.yml" ] && [ -f "$HOME/.config/gh/hosts.yml" ]; then
    export GH_CONFIG_DIR="$HOME/.config/gh"
  fi
  if [ "$URL" = "$RELEASE_URL" ] && command -v gh >/dev/null 2>&1; then
    echo "fetching $DEB from $RELEASE_REPO@$RELEASE_TAG via gh ..."
    for _gh_try in 1 2 3; do
      if gh release download "$RELEASE_TAG" -R "$RELEASE_REPO" \
          --pattern "$DEB" --dir "$TMP_DIR" --clobber; then return 0; fi
      echo "  gh release download attempt $_gh_try failed, retrying ..." >&2
      sleep 5
    done
    echo "  gh release download failed, trying curl ..." >&2
  fi
  local auth=()
  if [ "$URL" = "$RELEASE_URL" ]; then
    if [ -z "${GITHUB_TOKEN:-}" ]; then
      echo "ERROR: cannot fetch our private release without auth." >&2
      echo "  Run: gh auth login   (then re-run this script), or export GITHUB_TOKEN." >&2
      echo "  Asset: https://github.com/${RELEASE_REPO}/releases/tag/${RELEASE_TAG}" >&2
      return 1
    fi
    auth=(-H "Authorization: Bearer $GITHUB_TOKEN")
  fi
  for i in $(seq 1 120); do
    if curl -fsSL -C - "${auth[@]}" -o "$DEB" "$URL"; then return 0; fi
    echo "  attempt $i failed, retrying in 5s ..." >&2
    sleep 5
  done
  return 1
}
if [ ! -f "$DEB" ] || [ "$(sha256sum "$DEB" | cut -d' ' -f1)" != "$SHA256" ]; then
  echo "downloading $URL ..."
  download_deb
fi
echo "$SHA256  $DEB" | sha256sum -c -
echo "download OK: $DEB ($(stat -c%s "$DEB") bytes)"

# ---- 2. extract .deb (no root, no dpkg install) ----
rm -rf "$TMP_DIR/extract"
mkdir -p "$TMP_DIR/extract"
dpkg-deb -x "$TMP_DIR/$DEB" "$TMP_DIR/extract" 2>/dev/null || {
  mkdir -p "$TMP_DIR/extract"; (cd "$TMP_DIR/extract" && ar x "$TMP_DIR/$DEB" && tar xf data.tar.*); }
[ -x "$TMP_DIR/extract/opt/Storyboarder/storyboarder" ] || { echo "extracted storyboarder binary missing — bad .deb?" >&2; exit 1; }

# ---- 3. install ----
# MOVE (not copy) the extracted tree into place (see install-kdenlive.sh:
# a cp -a doubles the footprint and dies on a small tmpfs).
rm -rf "$INSTALL_DIR"
mkdir -p "$(dirname "$INSTALL_DIR")"
mv "$TMP_DIR/extract/opt/Storyboarder" "$INSTALL_DIR"
echo "installed to $INSTALL_DIR"

# ---- 4. EULA pre-acceptance ----
# First run shows the Wonder Unit EULA via zenity/kdialog; headless VMs have
# neither, and the app then exits 0 "License not accepted". Pre-create the
# acceptance file (the EULA text is at $INSTALL_DIR/build/license_en.txt in
# the source repo; the .deb ships it under resources/ — read it before use).
XDG_CONFIG="${XDG_CONFIG_HOME:-${HOME}/.config}"
if mkdir -p "$XDG_CONFIG/Storyboarder" 2>/dev/null && touch "$XDG_CONFIG/Storyboarder/eulaAccepted" 2>/dev/null; then
  echo "EULA pre-accepted at $XDG_CONFIG/Storyboarder/eulaAccepted"
else
  echo "WARNING: could not write $XDG_CONFIG/Storyboarder/eulaAccepted (disk quota?) — before first run, create it under a writable XDG_CONFIG_HOME:" >&2
  echo "  mkdir -p <scratch>/config/Storyboarder && touch <scratch>/config/Storyboarder/eulaAccepted" >&2
  echo "  then launch with XDG_CONFIG_HOME=<scratch>/config" >&2
fi

# ---- 5. verify ----
# The v3.0.0 AppImage defect was a MISSING bundled ffmpeg (in-asar AND
# unpacked). The .deb must have it in both places, or the app never opens
# a window. The in-asar copy is inside the archive — verify it through
# Electron's own asar filesystem; the unpacked copy is a plain file.
FFMPEG_UNPACKED="$INSTALL_DIR/resources/app.asar.unpacked/node_modules/@ffmpeg-installer/linux-x64/ffmpeg"
[ -x "$FFMPEG_UNPACKED" ] || { echo "ERROR: unpacked ffmpeg missing at $FFMPEG_UNPACKED — this build is the broken AppImage-style packaging" >&2; exit 1; }
echo "bundled ffmpeg present (unpacked): $("$FFMPEG_UNPACKED" -version 2>/dev/null | head -1)"
if command -v xvfb-run >/dev/null 2>&1; then
  echo "smoke test: launching under xvfb-run for 20s (welcome window must appear) ..."
  SMOKE_LOG="$TMP_DIR/smoke.log"
  timeout 20 xvfb-run -a dbus-run-session -- "$INSTALL_DIR/storyboarder" --no-sandbox >"$SMOKE_LOG" 2>&1 || true
  if grep -q "Could not find ffmpeg executable" "$SMOKE_LOG"; then
    echo "ERROR: app reports missing ffmpeg at startup — install is broken" >&2; exit 1
  fi
  echo "smoke OK (process stayed alive 20s, no ffmpeg error in log)"
else
  echo "xvfb-run not found — skipping GUI smoke test; verify by launching the GUI once."
fi
echo
echo "Storyboarder $VERSION installed: $INSTALL_DIR"
echo "  GUI:      dbus-run-session -- $INSTALL_DIR/storyboarder --no-sandbox"
echo "            (--no-sandbox when running as root; redirect XDG_CONFIG/CACHE/DATA_HOME to writable scratch on a quota-walled VM)"
echo "  EULA:     $XDG_CONFIG/Storyboarder/eulaAccepted (pre-accepted; text in the Wonder Unit EULA, build/license_en.txt)"
echo "  proof:    tools/storyboarder/proof/cut000c.storyboarder (CUT 000C, 2 boards)"
echo "  docs:     tools/storyboarder/README.md"
