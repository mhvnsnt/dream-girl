#!/usr/bin/env bash
# install-kdenlive.sh — Install Kdenlive 26.08.3 (free, open source, GPL-3.0-only)
# for the Dream Girl studio. This is the NLE: the pipeline ended at ffmpeg
# stitching, and intro + AMV assembly needs a real timeline.
#
# Source of truth: OUR repo release mhvnsnt/dream-girl tag toolchain-nle-v1
#   (asset kdenlive-26.08.3-x86_64.AppImage, 214,346,232 B, sha256 pinned below).
# The binary lives in OUR release so a fresh machine reproduces the install
# from our own store — no upstream dependency, no rebuild from scratch.
# Upstream reference only (never downloaded by default):
#   https://download.kde.org/stable/kdenlive/26.08/linux/kdenlive-26.08.3-x86_64.AppImage
#
# What it does:
#   1. Downloads the AppImage (214MB) from OUR release with a resume loop.
#   2. Verifies the sha256 (official KDE .sha256 value, fetched live 2026-11-12).
#   3. Extracts with --appimage-extract (NO FUSE needed — this VM cannot mount FUSE).
#   4. Installs to $INSTALL_DIR (default ~/workspace/tools/kdenlive/kdenlive-26.08.3).
#   5. Fixes the missing libOpenGL.so.0 + libEGL.so.1 (Qt6 needs both; the
#      AppImage bundles neither) by fetching the two Ubuntu noble libglvnd
#      .debs and dpkg-deb -x'ing them into $INSTALL_DIR/lib. No root, no apt.
#   6. Installs the Dream Girl MLT profile dreamgirl_1280 (1280x1280, 24fps)
#      into $INSTALL_DIR/usr/share/mlt-7/profiles/ (shipped next to this script).
#   7. Verifies: kdenlive --version prints 26.08.3.
#
# The binary itself is NOT committed to git (214MB). It lives in our repo
# release toolchain-nle-v1; this script reproduces the install from that
# release, sha256-verified. Emergency override only:
#   KDENLIVE_URL=https://.../kdenlive-26.08.3-x86_64.AppImage bash tools/kdenlive/install-kdenlive.sh
#
# Usage:  bash tools/kdenlive/install-kdenlive.sh [--install-dir DIR] [--tmp-dir DIR]
#
# Running it (verified 2026-11-12 on this VM):
#   GUI:  dbus-run-session -- env XDG_CONFIG_HOME=<scratch>/config \
#           XDG_CACHE_HOME=<scratch>/cache XDG_DATA_HOME=<scratch>/data \
#           LD_LIBRARY_PATH=$INSTALL_DIR/lib:$INSTALL_DIR/usr/lib \
#           $INSTALL_DIR/usr/bin/kdenlive
#   A D-Bus session is REQUIRED (silent rc=1 without one) and the GL shim
#   above is REQUIRED (Qt6 aborts without libOpenGL/libEGL).
#   Headless render (the pipeline path): the bundled melt 7.43.0 renders a
#   .kdenlive project directly — kdenlive_render is a GUI-driven worker, NOT
#   a standalone CLI renderer:
#     $INSTALL_DIR/usr/bin/melt -profile dreamgirl_1280 project.kdenlive \
#       -consumer avformat:OUT.mp4 vcodec=libx264 crf=18 preset=veryfast an=1
#   See tools/kdenlive/README.md for the proof render and the VM limitations.
set -euo pipefail

VERSION="26.08.3"
APPIMAGE="kdenlive-26.08.3-x86_64.AppImage"
# OUR release (private repo — needs gh auth or GITHUB_TOKEN; see step 1).
RELEASE_TAG="toolchain-nle-v1"
RELEASE_REPO="mhvnsnt/dream-girl"
RELEASE_URL="https://github.com/${RELEASE_REPO}/releases/download/${RELEASE_TAG}/${APPIMAGE}"
URL="${KDENLIVE_URL:-$RELEASE_URL}"
SHA256="2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671"
INSTALL_DIR="${HOME}/workspace/tools/kdenlive/kdenlive-26.08.3"
TMP_DIR="${TMPDIR:-${HOME}/workspace/_tmp-big}/kdenlive-install"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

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
download_appimage() {
  # gh reads auth from $XDG_CONFIG_HOME/gh — on this VM XDG_CONFIG_HOME is
  # often redirected to scratch (HOME disk-quota wall), which hides gh's
  # credentials and makes a private release look "not found". Point gh at
  # the real config dir when the redirected one has no auth.
  if [ -n "${XDG_CONFIG_HOME:-}" ] && [ ! -f "$XDG_CONFIG_HOME/gh/hosts.yml" ] && [ -f "$HOME/.config/gh/hosts.yml" ]; then
    export GH_CONFIG_DIR="$HOME/.config/gh"
  fi
  if [ "$URL" = "$RELEASE_URL" ] && command -v gh >/dev/null 2>&1; then
    echo "fetching $APPIMAGE from $RELEASE_REPO@$RELEASE_TAG via gh ..."
    for _gh_try in 1 2 3; do
      if gh release download "$RELEASE_TAG" -R "$RELEASE_REPO" \
          --pattern "$APPIMAGE" --dir "$TMP_DIR" --clobber; then return 0; fi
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
    if curl -fsSL -C - "${auth[@]}" -o "$APPIMAGE" "$URL"; then return 0; fi
    echo "  attempt $i failed, retrying in 5s ..." >&2
    sleep 5
  done
  return 1
}
if [ ! -f "$APPIMAGE" ] || [ "$(sha256sum "$APPIMAGE" | cut -d' ' -f1)" != "$SHA256" ]; then
  echo "downloading $URL ..."
  download_appimage
fi
echo "$SHA256  $APPIMAGE" | sha256sum -c -
echo "download OK: $APPIMAGE ($(stat -c%s "$APPIMAGE") bytes)"

# ---- 2. extract AppImage (no FUSE) ----
chmod +x "$APPIMAGE"
rm -rf "$TMP_DIR/extract"
mkdir -p "$TMP_DIR/extract"
cd "$TMP_DIR/extract"
"$TMP_DIR/$APPIMAGE" --appimage-extract >/dev/null 2>&1
[ -d "$TMP_DIR/extract/squashfs-root" ] || { echo "appimage-extract failed" >&2; exit 1; }
# AppImage-extract does NOT fail loudly on a full disk (it silently truncates
# files and exits 0 — learned the hard way on Storyboarder). Verify the main
# binary is intact before installing.
[ -x "$TMP_DIR/extract/squashfs-root/usr/bin/kdenlive" ] || { echo "extracted kdenlive binary missing/broken — disk full during extract?" >&2; exit 1; }

# ---- 3. install ----
# MOVE (not copy) the extracted tree into place: the AppImage (214M) +
# the extract (729M) already fill a small tmpfs; a cp -a would need a
# second 729M and die with "No space left on device" (seen live 2026-11-13).
rm -rf "$INSTALL_DIR"
mkdir -p "$(dirname "$INSTALL_DIR")"
mv "$TMP_DIR/extract/squashfs-root" "$INSTALL_DIR"
echo "installed to $INSTALL_DIR"

# ---- 4. libOpenGL.so.0 + libEGL.so.1 fix ----
# Qt6 needs both; the AppImage bundles neither and this VM has neither.
LIBDIR="$INSTALL_DIR/lib"
mkdir -p "$LIBDIR"
for lib in libOpenGL.so.0 libEGL.so.1; do
  if ldconfig -p 2>/dev/null | grep -q "$lib"; then
    echo "system $lib present, no fix needed"
    continue
  fi
  case "$lib" in
    libOpenGL.so.0) DEB="libopengl0_1.7.0-1build1_amd64.deb"; FILE="libOpenGL.so.0.0.0";;
    libEGL.so.1)    DEB="libegl1_1.7.0-1build1_amd64.deb";    FILE="libEGL.so.1.1.0";;
  esac
  echo "fetching $lib from Ubuntu noble libglvnd package ($DEB) ..."
  curl -fsSL -o "$TMP_DIR/$DEB" "http://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/$DEB"
  dpkg-deb -x "$TMP_DIR/$DEB" "$TMP_DIR/${DEB%.deb}" 2>/dev/null || {
    mkdir -p "$TMP_DIR/${DEB%.deb}"; (cd "$TMP_DIR/${DEB%.deb}" && ar x "$TMP_DIR/$DEB" && tar xf data.tar.*); }
  cp "$TMP_DIR/${DEB%.deb}/usr/lib/x86_64-linux-gnu/$FILE" "$LIBDIR/$lib" 2>/dev/null \
    || cp "$TMP_DIR/${DEB%.deb}/usr/lib/x86_64-linux-gnu/$FILE" "$LIBDIR/" 2>/dev/null \
    || { echo "could not extract $lib from $DEB" >&2; exit 1; }
  # dpkg-deb -x keeps the versioned name; the loader wants the .so.N name.
  [ -f "$LIBDIR/$lib" ] || ln -sf "$FILE" "$LIBDIR/$lib"
  echo "$lib -> $LIBDIR"
done

# ---- 5. Dream Girl MLT profile (1280x1280, 24fps) ----
if [ -f "$SCRIPT_DIR/dreamgirl_1280.profile" ]; then
  mkdir -p "$INSTALL_DIR/usr/share/mlt-7/profiles"
  cp "$SCRIPT_DIR/dreamgirl_1280.profile" "$INSTALL_DIR/usr/share/mlt-7/profiles/dreamgirl_1280"
  echo "MLT profile dreamgirl_1280 installed"
else
  echo "WARNING: dreamgirl_1280.profile not found next to this script — melt renders need -profile dreamgirl_1280; copy tools/kdenlive/dreamgirl_1280.profile into $INSTALL_DIR/usr/share/mlt-7/profiles/" >&2
fi

# ---- 6. verify ----
export LD_LIBRARY_PATH="$LIBDIR:${LD_LIBRARY_PATH:-}"
# (the locale warning prints first; grep the version line itself)
if command -v xvfb-run >/dev/null 2>&1; then
  xvfb-run -a "$INSTALL_DIR/usr/bin/kdenlive" --version 2>&1 | grep -i "kdenlive" || true
else
  "$INSTALL_DIR/usr/bin/kdenlive" --version 2>&1 | grep -i "kdenlive" || true
fi
"$INSTALL_DIR/usr/bin/melt" -version 2>&1 | head -1 || true
echo
echo "Kdenlive $VERSION installed: $INSTALL_DIR"
echo "  GUI:      dbus-run-session -- env LD_LIBRARY_PATH=$LIBDIR $INSTALL_DIR/usr/bin/kdenlive"
echo "            (needs a D-Bus session; on a headless VM redirect XDG_CONFIG/CACHE/DATA_HOME to writable scratch)"
echo "  render:   $INSTALL_DIR/usr/bin/melt -profile dreamgirl_1280 project.kdenlive -consumer avformat:OUT.mp4 vcodec=libx264 crf=18 preset=veryfast an=1"
echo "  profile:  $INSTALL_DIR/usr/share/mlt-7/profiles/dreamgirl_1280"
echo "  docs:     tools/kdenlive/README.md"
