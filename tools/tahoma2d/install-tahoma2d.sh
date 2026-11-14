#!/usr/bin/env bash
# install-tahoma2d.sh — Install Tahoma2D 1.6.3 (free, open source) for the Dream Girl studio.
# Source of truth: OUR repo release mhvnsnt/dream-girl tag toolchain-dcc-v1
#   (asset Tahoma2D-linux-clang.tar.gz, 328,382,822 B, sha256 pinned below).
# The binary lives in OUR release so a fresh machine reproduces the install
# from our own store — no upstream dependency, no rebuild from scratch.
# Upstream reference only (never downloaded by default):
#   https://github.com/tahoma2d/tahoma2d/releases/tag/v1.6.3
# No account, no licence key, no secrets. Tahoma2D is free software.
#
# What it does:
#   1. Downloads Tahoma2D-linux-clang.tar.gz (328MB) from OUR release with a
#      resume loop (the VM's egress proxy + disk-quota wall drop writes).
#   2. Verifies the sha256.
#   3. Extracts the wrapped AppImage with --appimage-extract (NO FUSE needed).
#   4. Installs to $INSTALL_DIR (default ~/workspace/tools/tahoma2d/Tahoma2D).
#   5. Fixes the missing libOpenGL.so.0 (system has libGL.so.1 only) by
#      reusing the studio stack's syslibs, or pulling it from the Ubuntu
#      libgl1-mesa .deb if the syslibs are gone.
#   6. Creates the Dream Girl project skeleton under tahomastuff/projects/dreamgirl.
#
# The binary itself is NOT committed to git (328MB). It lives in our repo
# release toolchain-dcc-v1; this script reproduces the install from that
# release, sha256-verified. The repo holds this script + docs + the test
# project + the proof render. Emergency override only:
#   TAHOMA2D_URL=https://.../Tahoma2D-linux-clang.tar.gz bash tools/tahoma2d/install-tahoma2d.sh
#
# Usage:  bash tools/tahoma2d/install-tahoma2d.sh [--install-dir DIR] [--tmp-dir DIR]
set -euo pipefail

VERSION="1.6.3"
TARBALL="Tahoma2D-linux-clang.tar.gz"
# OUR release (private repo — needs gh auth or GITHUB_TOKEN; see step 1).
RELEASE_TAG="toolchain-dcc-v1"
RELEASE_REPO="mhvnsnt/dream-girl"
RELEASE_URL="https://github.com/${RELEASE_REPO}/releases/download/${RELEASE_TAG}/${TARBALL}"
URL="${TAHOMA2D_URL:-$RELEASE_URL}"
SHA256="6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561"
INSTALL_DIR="${HOME}/workspace/tools/tahoma2d/Tahoma2D"
TMP_DIR="${TMPDIR:-${HOME}/workspace/_tmp-big}/tahoma2d-install"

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
download_tarball() {
  if [ "$URL" = "$RELEASE_URL" ] && command -v gh >/dev/null 2>&1; then
    echo "fetching $TARBALL from $RELEASE_REPO@$RELEASE_TAG via gh ..."
    if gh release download "$RELEASE_TAG" -R "$RELEASE_REPO" \
        --pattern "$TARBALL" --dir "$TMP_DIR" --clobber; then return 0; fi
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
    if curl -fsSL -C - "${auth[@]}" -o "$TARBALL" "$URL"; then return 0; fi
    echo "  attempt $i failed, retrying in 5s ..." >&2
    sleep 5
  done
  return 1
}
if [ ! -f "$TARBALL" ] || [ "$(sha256sum "$TARBALL" | cut -d' ' -f1)" != "$SHA256" ]; then
  echo "downloading $URL ..."
  download_tarball
fi
echo "$SHA256  $TARBALL" | sha256sum -c -
echo "download OK: $TARBALL"

# ---- 2. extract tarball -> AppImage -> squashfs-root (no FUSE) ----
tar xzf "$TARBALL"
APPIMAGE="$TMP_DIR/Tahoma2D.AppImage"
[ -f "$APPIMAGE" ] || { echo "AppImage not found in tarball" >&2; exit 1; }
chmod +x "$APPIMAGE"
rm -rf "$TMP_DIR/extract"
mkdir -p "$TMP_DIR/extract"
cd "$TMP_DIR/extract"
"$APPIMAGE" --appimage-extract >/dev/null 2>&1
[ -d "$TMP_DIR/extract/squashfs-root" ] || { echo "appimage-extract failed" >&2; exit 1; }

# ---- 3. install ----
rm -rf "$INSTALL_DIR"
mkdir -p "$INSTALL_DIR"
cp -a "$TMP_DIR/extract/squashfs-root/." "$INSTALL_DIR/"
echo "installed to $INSTALL_DIR"

# ---- 4. libOpenGL.so.0 fix ----
# tcomposer needs libOpenGL.so.0; this VM only has libGL.so.1.
LIBDIR="$INSTALL_DIR/lib"
mkdir -p "$LIBDIR"
if ldconfig -p 2>/dev/null | grep -q "libOpenGL.so.0"; then
  echo "system libOpenGL.so.0 present, no fix needed"
elif [ -f "${HOME}/workspace/_anime-studio-stack-20261112/sound/tools/syslibs/root/usr/lib/x86_64-linux-gnu/libOpenGL.so.0" ]; then
  cp "${HOME}/workspace/_anime-studio-stack-20261112/sound/tools/syslibs/root/usr/lib/x86_64-linux-gnu/libOpenGL.so.0" "$LIBDIR/"
  echo "libOpenGL.so.0 copied from studio-stack syslibs -> $LIBDIR"
else
  echo "fetching libOpenGL.so.0 from Ubuntu libgl1-mesa package ..."
  DEB_URL="http://archive.ubuntu.com/ubuntu/pool/main/m/mesa/libgl1-mesa-glx_23.2.1-1ubuntu3.1~22.04.2_amd64.deb"
  curl -fsSL -o "$TMP_DIR/libgl1.deb" "$DEB_URL" \
    || curl -fsSL -o "$TMP_DIR/libgl1.deb" "http://archive.ubuntu.com/ubuntu/pool/main/m/mesa/libgl1_23.2.1-1ubuntu3.1~22.04.2_amd64.deb"
  dpkg-deb -x "$TMP_DIR/libgl1.deb" "$TMP_DIR/libgl1" 2>/dev/null || {
    mkdir -p "$TMP_DIR/libgl1"; (cd "$TMP_DIR/libgl1" && ar x "$TMP_DIR/libgl1.deb" && tar xf data.tar.*); }
  cp "$TMP_DIR/libgl1/usr/lib/x86_64-linux-gnu/libOpenGL.so.0" "$LIBDIR/" 2>/dev/null \
    || cp "$TMP_DIR/libgl1/usr/lib/x86_64-linux-gnu/libOpenGL.so.0.0.0" "$LIBDIR/libOpenGL.so.0"
  echo "libOpenGL.so.0 extracted from .deb -> $LIBDIR"
fi

# ---- 5. Dream Girl project skeleton ----
STUFF="$INSTALL_DIR/tahomastuff"
mkdir -p "$STUFF/projects/dreamgirl"/{inputs,drawings,scenes,extras,outputs,palettes,stopmotion,scripts}
if [ ! -f "$STUFF/projects/dreamgirl/tahomaproject.xml" ]; then
  cp "$STUFF/sandbox/tahomaproject.xml" "$STUFF/projects/dreamgirl/tahomaproject.xml" 2>/dev/null \
    || cp "$(dirname "$0")/dreamgirl-project/tahomaproject.xml" "$STUFF/projects/dreamgirl/tahomaproject.xml"
fi
# Point the Tahoma2D config at this install (so the GUI finds it too).
mkdir -p "${HOME}/.config/Tahoma2D"
cat > "${HOME}/.config/Tahoma2D/SystemVar.ini" <<EOF
[General]
TAHOMA2DROOT=$STUFF
EOF

# ---- 6. verify ----
export LD_LIBRARY_PATH="$LIBDIR:${LD_LIBRARY_PATH:-}"
"$INSTALL_DIR/usr/bin/tcomposer" -version 2>&1 | head -2 || true
"$INSTALL_DIR/usr/bin/rhubarb" --version 2>/dev/null || "$INSTALL_DIR/usr/bin/rhubarb" -v 2>/dev/null || true
echo
echo "Tahoma2D $VERSION installed: $INSTALL_DIR"
echo "  GUI:      $INSTALL_DIR/usr/bin/tahoma2d"
echo "  renderer: $INSTALL_DIR/usr/bin/tcomposer   (use tools/tahoma2d/render-scene.sh)"
echo "  lip sync: $INSTALL_DIR/usr/bin/rhubarb  (Rhubarb Lip Sync, bundled)"
echo "  project:  $STUFF/projects/dreamgirl"
echo "  docs:     tools/tahoma2d/README.md"
