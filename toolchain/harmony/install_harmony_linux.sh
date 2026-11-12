#!/usr/bin/env bash
# Install Toon Boom Harmony 27.1 Premium (Linux, build 27.1.0.25756) from
# this repo's private release, following Toon Boom's official Linux docs:
#   https://docs.toonboom.com/help/harmony-27/installation/installation/basic/linux/install-on-linux.html
#   https://docs.toonboom.com/help/harmony-27/premium/installation/basic/linux/install-dependencies-linux.html
# Full write-up: docs/production/HARMONY-LINUX.md
#
# Usage (root, or via sudo):
#   sudo toolchain/harmony/install_harmony_linux.sh [options]
#
# Options:
#   --tgz PATH        Use this HAR271-PRM-lnx-25756.tgz (default: run fetch_harmony.sh)
#   --workdir DIR     Where to extract (default /var/tmp/harmony-dist)
#   --target DIR      Install dir (default /usr/local/ToonBoomAnimation/harmonyPremium_27.1)
#   --accept-eula     Answer YES to Toon Boom's license prompt. Only pass this
#                     if the license holder has read and agreed to
#                     <extract>/tba/etc/license_agreement_en.txt. Without it the
#                     installer shows the EULA and waits for YES on your terminal
#                     (Toon Boom: "you must still interactively review and agree
#                     to the license agreement on each installation").
#   --desktop         Also create desktop menu shortcuts / .xstage association (-de)
#   --low-disk        Hardlink the files into the target instead of copying them
#                     (same filesystem only; saves ~2.7 GB peak). The extract
#                     dir is then removed, so the install is the only copy.
#   --deps-only       Only install dependencies + compat libs, then exit
#   --skip-deps       Do not touch system packages
#   --keep-extract    Keep the extracted package after install
#
# Prints HARMONY_HOME=... and INSTALL-HARMONY-OK on success.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PKG=harmony-full-27.1.0.25756-linux
TGZ=""
WORKDIR=/var/tmp/harmony-dist
TARGET=/usr/local/ToonBoomAnimation/harmonyPremium_27.1
ACCEPT=0; DESKTOP=0; LOWDISK=0; DEPS_ONLY=0; SKIP_DEPS=0; KEEP=0
COMPAT_DIR=/usr/local/lib/toonboom-compat
while [ $# -gt 0 ]; do
  case "$1" in
    --tgz) TGZ="$2"; shift 2;;
    --workdir) WORKDIR="$2"; shift 2;;
    --target) TARGET="$2"; shift 2;;
    --accept-eula) ACCEPT=1; shift;;
    --desktop) DESKTOP=1; shift;;
    --low-disk) LOWDISK=1; shift;;
    --deps-only) DEPS_ONLY=1; shift;;
    --skip-deps) SKIP_DEPS=1; shift;;
    --keep-extract) KEEP=1; shift;;
    -h|--help) sed -n '2,33p' "$0"; exit 0;;
    *) echo "unknown option $1 (see --help)" >&2; exit 2;;
  esac
done
[ "$(id -u)" -eq 0 ] || { echo "Run as root: sudo $0 $*" >&2; exit 1; }

log(){ echo "--- $* ---"; }

# ---------------------------------------------------------------- deps
# Official list (Rocky Linux 9 / CentOS Stream 9):
#   libX11 libXext libXrandr alsa-lib libSM fontconfig libjpeg libpng libXi
#   libxkbcommon libxkbcommon-x11 libglvnd-opengl mesa-libGLU sdl12-compat
#   pcre2-utf16 xcb-util-keysyms xcb-util-renderutil xcb-util-image xcb-util-wm
#   initscripts/chkconfig (daemons only), newt (whiptail, interactive installer),
#   less (the installer pages the EULA through less even with -nodialog),
#   file (install_fnp.sh uses `file` to pick the 64-bit FlexNet service path),
#   fuse + fuse-libs (FlexNet anchor service dlopens libfuse.so.2 for FlexNetFs)
RHEL_PKGS="libX11 libXext libXrandr alsa-lib libSM fontconfig libjpeg libpng libXi libxkbcommon libxkbcommon-x11 libglvnd-opengl mesa-libGLU sdl12-compat pcre2-utf16 xcb-util-keysyms xcb-util-renderutil xcb-util-image xcb-util-wm newt less file fuse fuse-libs"
# Debian 13 / Ubuntu 24.04+ equivalents, same order:
DEB_PKGS="libx11-6 libxext6 libxrandr2 libasound2t64 libsm6 fontconfig libjpeg62-turbo libpng16-16t64 libxi6 libxkbcommon0 libxkbcommon-x11-0 libopengl0 libgl1 libglu1-mesa libsdl1.2debian libpcre2-16-0 libxcb-keysyms1 libxcb-render-util0 libxcb-image0 libxcb-icccm4 whiptail less file libfuse2t64 fuse3"
# Sonames Harmony 27.1 links against that Debian 13 no longer ships
# (Rocky 9 has ICU 67 and libtiff 4.4 with soname 5). Taken from the signed
# Debian 11 archive and installed side by side in $COMPAT_DIR (distinct
# sonames, so nothing else on the system changes).
COMPAT_DEBS="libicu67 libtiff5 libwebp6"

install_deb_pkgs() {
  local missing=() p
  for p in $DEB_PKGS; do
    dpkg-query -W -f='${Status}' "$p" 2>/dev/null | grep -q 'ok installed' || missing+=("$p")
  done
  [ ${#missing[@]} -eq 0 ] && { echo "all Debian deps present"; return 0; }
  echo "missing: ${missing[*]}"
  if DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends "${missing[@]}"; then return 0; fi
  echo "WARN: apt-get install failed (often a broken 'apt-get update' behind a proxy); using signed debfetch.sh"
  local suite; suite="$(. /etc/os-release; echo "${VERSION_CODENAME:-trixie}")"
  local debdir=/var/tmp/harmony-debs
  # resolve a few library deps that are commonly absent
  local extra=()
  for p in "${missing[@]}"; do
    case "$p" in
      whiptail) extra+=(libnewt0.52 libpopt0 libslang2);;
      file) extra+=(libmagic1t64 libmagic-mgc);;
      fuse3) extra+=(libfuse3-4);;
    esac
  done
  local want=(); for p in "${missing[@]}" "${extra[@]}"; do
    dpkg-query -W -f='${Status}' "$p" 2>/dev/null | grep -q 'ok installed' || want+=("$p"); done
  mapfile -t debs < <("$HERE/debfetch.sh" "$suite" "$debdir" "${want[@]}" | grep '\.deb$')
  dpkg -i "${debs[@]}"
}

install_compat_libs() {
  mkdir -p "$COMPAT_DIR"
  echo "$COMPAT_DIR" > /etc/ld.so.conf.d/toonboom-compat.conf
  ldconfig
  local need=0 so
  for so in libicuuc.so.67 libicui18n.so.67 libicudata.so.67 libtiff.so.5; do
    ldconfig -p | awk -v s="$so" '$1==s{f=1} END{exit !f}' || need=1
  done
  [ $need -eq 0 ] && { echo "compat sonames already resolvable"; return 0; }
  local debdir=/var/tmp/harmony-debs tmp
  mapfile -t debs < <("$HERE/debfetch.sh" bullseye "$debdir" $COMPAT_DEBS | grep '\.deb$')
  mkdir -p "$COMPAT_DIR"; tmp="$(mktemp -d)"
  for d in "${debs[@]}"; do dpkg-deb -x "$d" "$tmp"; done
  cp -a "$tmp"/usr/lib/x86_64-linux-gnu/lib*.so.* "$COMPAT_DIR"/
  rm -rf "$tmp"
  echo "$COMPAT_DIR" > /etc/ld.so.conf.d/toonboom-compat.conf
  ldconfig
  echo "compat libs in $COMPAT_DIR:"; ls "$COMPAT_DIR"
}

# libcrypt.so.2 is Rocky 9's libxcrypt soname. Harmony's ObjectModel libs list
# it as NEEDED but import no crypt symbols (nm -D shows none), and Debian's
# libcrypt.so.1 is the same libxcrypt (same XCRYPT_2.0 symbol versions). An
# alias inside Harmony's own lib dir (found via the binaries' RPATH
# $ORIGIN/../lib) fixes it without touching system library resolution.
fix_crypt_alias() {
  local lib="$1/lnx86_64/lib" sys1
  ldconfig -p | awk '$1=="libcrypt.so.2"{f=1} END{exit !f}' && return 0
  [ -e "$lib/libcrypt.so.2" ] && return 0
  sys1="$(ldconfig -p | awk '$1=="libcrypt.so.1" && /x86-64/{print $NF; exit}')"
  [ -n "$sys1" ] || { echo "WARN: no system libcrypt.so.1 to alias"; return 0; }
  ln -s "$(readlink -f "$sys1")" "$lib/libcrypt.so.2"
  echo "aliased $lib/libcrypt.so.2 -> $(readlink -f "$sys1")"
}

# FlexNet Publisher anchor service (FNPLicensingService) is what node-locked
# and trial activation write their trusted storage through. Toon Boom's
# installer calls `./install_fnp.sh --nolsb >/dev/null`, but this build's
# install_fnp.sh treats --nolsb as the service path and exits with "Unable to
# locate anchor service" (output hidden). Run it with the real path.
fix_fnp_service() {
  local bin="$1/lnx86_64/bin"
  # install_fnp.sh requires `fusermount` (FUSE 2). Debian 13 ships fuse3, whose
  # `fuse` (2.x) package conflicts with it; FNPLicensingService is setuid root
  # and talks to /dev/fuse through libfuse.so.2 (libfuse2t64), so a
  # fusermount -> fusermount3 alias only satisfies the script's presence check.
  if ! command -v fusermount >/dev/null && command -v fusermount3 >/dev/null; then
    ln -s "$(command -v fusermount3)" /usr/local/bin/fusermount
    echo "aliased /usr/local/bin/fusermount -> $(command -v fusermount3)"
  fi
  local svc=/usr/local/share/FNP/service64/11.19.8/FNPLicensingService
  if [ -x "$svc" ] && pgrep -f "$svc" >/dev/null; then
    echo "FNPLicensingService already installed and running"; return 0
  fi
  ( cd "$bin" && ./install_fnp.sh ./FNPLicensingService/FNPLicensingService ) || echo "WARN: install_fnp.sh failed"
}

if [ $SKIP_DEPS -eq 0 ]; then
  log "dependencies"
  if command -v dnf >/dev/null || command -v yum >/dev/null; then
    PM="$(command -v dnf || command -v yum)"
    "$PM" install -y $RHEL_PKGS
  elif command -v dpkg >/dev/null; then
    install_deb_pkgs
    install_compat_libs
  else
    echo "WARN: unknown package manager; install the equivalents of: $RHEL_PKGS" >&2
  fi
fi
[ $DEPS_ONLY -eq 1 ] && { echo "DEPS-OK"; exit 0; }

# ---------------------------------------------------------------- package
mkdir -p "$WORKDIR"
if [ ! -x "$WORKDIR/$PKG/install" ]; then
  if [ -z "$TGZ" ]; then
    log "fetching from GitHub release"
    out="$(sudo -u "${SUDO_USER:-root}" HARMONY_DIST="$WORKDIR" "$HERE/fetch_harmony.sh")"; echo "$out"
    TGZ="$(echo "$out" | sed -n 's/^HARMONY_TGZ=//p')"
  fi
  [ -f "$TGZ" ] || { echo "FATAL: no tgz ($TGZ)" >&2; exit 1; }
  log "extracting $TGZ"
  tar -xzf "$TGZ" -C "$WORKDIR"
  # The verified tgz can be re-fetched from the release; drop it to save 1 GB.
  [ "$TGZ" = "$WORKDIR/HAR271-PRM-lnx-25756.tgz" ] && rm -f "$TGZ"
fi
cd "$WORKDIR/$PKG"

# ---------------------------------------------------------------- install
ARGS=(-standalone -a -e -t "$TARGET" -nodialog -y)
[ $DESKTOP -eq 1 ] && ARGS+=(-de)
ENVV=()
if [ $LOWDISK -eq 1 ]; then
  # The vendor script copies with `cp --preserve=mode,timestamp -R tba/* $APP_DIR`.
  # A PATH shim turns only that copy into a hardlink copy (cp -l); every other
  # cp call is passed through untouched.
  SHIM="$(mktemp -d)"
  cat > "$SHIM/cp" <<'SHIMEOF'
#!/bin/bash
for a in "$@"; do case "$a" in tba/*) exec /bin/cp -l -P "$@";; esac; done
exec /bin/cp "$@"
SHIMEOF
  chmod +x "$SHIM/cp"
  ENVV=(PATH="$SHIM:$PATH")
fi
log "running ./install ${ARGS[*]}"
echo "EULA text: $PWD/tba/etc/license_agreement_en.txt"
if [ $ACCEPT -eq 1 ]; then
  echo "--accept-eula given: answering YES on behalf of the license holder"
  printf 'yes\n' | env "${ENVV[@]}" TERM=dumb ./install "${ARGS[@]}"
else
  env "${ENVV[@]}" ./install "${ARGS[@]}" </dev/tty
fi

[ -x "$TARGET/lnx86_64/bin/HarmonyPremium" ] || { echo "FATAL: $TARGET/lnx86_64/bin/HarmonyPremium missing after install" >&2; exit 1; }

# ---------------------------------------------------------------- post-install fixes
log "post-install fixes"
# --low-disk hardlinks keep the extractor's ownership; match a normal root install.
[ $LOWDISK -eq 1 ] && chown -R root:root "$TARGET"
fix_crypt_alias "$TARGET"
fix_fnp_service "$TARGET"
if [ $KEEP -eq 0 ]; then rm -rf "${WORKDIR:?}/$PKG"; fi
echo "HARMONY_HOME=$TARGET"
echo "HARMONY_BIN=$TARGET/lnx86_64/bin"
echo "next: toolchain/harmony/harmony_doctor.sh"
echo INSTALL-HARMONY-OK
