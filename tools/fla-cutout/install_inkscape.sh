#!/bin/bash
# install_inkscape.sh — install Inkscape (free, open-source vector editor;
# the Illustrator equivalent for clean outline cutting) on this VM.
# Ubuntu 24.04. Tries, in order: apt -> AppImage (official, --appimage-extract
# because /dev/fuse does not exist on this VM) -> flatpak.
# Also installs the Neutron prereqs (libc6:i386 + cabextract) so the Neutron
# Wine route for real Adobe Illustrator can proceed (see neutron/README).
# Usage: bash install_inkscape.sh [--appimage-only] [--with-neutron-prereqs]
set -u
INKSCAPE_VER="1.4.4"
APPIMAGE_URL="https://inkscape.org/release/inkscape-${INKSCAPE_VER}/gnulinux/64-bit/appimage/dl/"
DEST="${INKSCAPE_DEST:-$HOME/workspace/_fla-cutout-bank-20261112/tooling/inkscape}"

log() { echo "[install_inkscape] $*"; }

if command -v inkscape >/dev/null 2>&1; then
  log "inkscape already on PATH: $(command -v inkscape)"
  inkscape --version
  exit 0
fi

# --- Route 1: apt (Ubuntu 24.04 noble ships Inkscape 1.2.2 in universe) ---
if [ "${1:-}" != "--appimage-only" ]; then
  log "Route 1: apt (expect Inkscape 1.2.2 on noble)..."
  if apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y inkscape; then
    log "apt install OK: $(inkscape --version 2>&1 | head -1)"
    exit 0
  fi
  log "apt route failed or too slow — falling through to AppImage."
fi

# --- Route 2: official AppImage (current 1.4.4), extracted (no /dev/fuse) ---
log "Route 2: AppImage ${INKSCAPE_VER} from ${APPIMAGE_URL}"
mkdir -p "$DEST"
cd "$DEST"
if [ ! -f "Inkscape-${INKSCAPE_VER}-x86_64.AppImage" ]; then
  curl -L -o "Inkscape-${INKSCAPE_VER}-x86_64.AppImage" "$APPIMAGE_URL" || {
    log "ERROR: AppImage download failed (inkscape.org was returning 502 on 2026-11-12). Retry later or use apt."
    exit 1
  }
fi
chmod +x "Inkscape-${INKSCAPE_VER}-x86_64.AppImage"
if [ ! -d "$DEST/squashfs-root" ]; then
  "./Inkscape-${INKSCAPE_VER}-x86_64.AppImage" --appimage-extract >/dev/null || {
    log "ERROR: --appimage-extract failed."
    exit 1
  }
fi
INK="$DEST/squashfs-root/usr/bin/inkscape"
if [ ! -x "$INK" ]; then log "ERROR: extracted inkscape binary missing at $INK"; exit 1; fi
ln -sf "$INK" "$DEST/inkscape"
log "AppImage extracted. Version: $("$INK" --version 2>&1 | head -1)"
log "Use it as: $DEST/inkscape  (or add $DEST to PATH)"

# --- Route 3: flatpak (only if flatpak exists; installing flatpak needs apt) ---
# flatpak install -y flathub org.inkscape.Inkscape

# --- Neutron prereqs (for the real-Adobe Illustrator route) ---
if [ "${1:-}" = "--with-neutron-prereqs" ] || [ "${2:-}" = "--with-neutron-prereqs" ]; then
  log "Installing Neutron prereqs (libc6:i386 + cabextract)..."
  dpkg --add-architecture i386
  apt-get update
  DEBIAN_FRONTEND=noninteractive apt-get install -y libc6:i386 cabextract
fi
log "Done."
