#!/usr/bin/env bash
# install-tahoma2d.sh — Install Tahoma2D 1.6.3 (free, open source) for the Dream Girl studio.
# Official source: https://github.com/tahoma2d/tahoma2d/releases/tag/v1.6.3
# No account, no licence key, no secrets. Tahoma2D is free software.
#
# What it does:
#   1. Downloads Tahoma2D-linux-clang.tar.gz (328MB) with a resume loop
#      (the VM's egress proxy + disk-quota wall drop writes; resume retries).
#   2. Verifies the sha256.
#   3. Extracts the wrapped AppImage with --appimage-extract (NO FUSE needed).
#   4. Installs to $INSTALL_DIR (default ~/workspace/tools/tahoma2d/Tahoma2D).
#   5. Fixes the missing libOpenGL.so.0 (system has libGL.so.1 only) by
#      reusing the studio stack's syslibs, or pulling it from the Ubuntu
#      libgl1-mesa .deb if the syslibs are gone.
#   6. Creates the Dream Girl project skeleton under tahomastuff/projects/dreamgirl.
#
# The binary itself is NOT committed to git (500MB+). This script reproduces
# it from the official release. The repo holds this script + docs + the test
# project + the proof render.
#
# Usage:  bash tools/tahoma2d/install-tahoma2d.sh [--install-dir DIR] [--tmp-dir DIR]
set -euo pipefail

VERSION="1.6.3"
TARBALL="Tahoma2D-linux-clang.tar.gz"
URL="https://github.com/tahoma2d/tahoma2d/releases/download/v${VERSION}/${TARBALL}"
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

# ---- 1. download (resume loop; the proxy/quota wall drops writes) ----
if [ ! -f "$TARBALL" ] || [ "$(sha256sum "$TARBALL" | cut -d' ' -f1)" != "$SHA256" ]; then
  echo "downloading $URL ..."
  for i in $(seq 1 120); do
    if curl -fsSL -C - -o "$TARBALL" "$URL"; then break; fi
    echo "  attempt $i failed, retrying in 5s ..."
    sleep 5
  done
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
