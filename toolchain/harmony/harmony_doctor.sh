#!/usr/bin/env bash
# Health check for the Toon Boom Harmony 27.1 Premium Linux install.
# Read-only except --start-fnp (starts the FlexNet anchor service if down).
#
# Usage: toolchain/harmony/harmony_doctor.sh [--home DIR] [--start-fnp] [--no-launch]
#
# Checks: install dir + key binaries, ldd on every ELF in lnx86_64/bin (with the
# binaries' own RPATH), compat libs, FlexNet anchor service (FNPLicensingService
# + FlexNetFs), and license state via a real headless batch run of
# HarmonyPremium under Xvfb. Exit 0 = installed and runnable (license may still
# be missing; that is reported as LICENSE=MISSING, not a failure).
set -uo pipefail
HOME_DIR="${HARMONY_HOME:-/usr/local/ToonBoomAnimation/harmonyPremium_27.1}"
START_FNP=0; LAUNCH=1
while [ $# -gt 0 ]; do
  case "$1" in
    --home) HOME_DIR="$2"; shift 2;;
    --start-fnp) START_FNP=1; shift;;
    --no-launch) LAUNCH=0; shift;;
    -h|--help) sed -n '2,12p' "$0"; exit 0;;
    *) echo "unknown option $1" >&2; exit 2;;
  esac
done
BIN="$HOME_DIR/lnx86_64/bin"
FNP=/usr/local/share/FNP/service64/11.19.8/FNPLicensingService
fail=0
ok(){ echo "OK    $*"; }
bad(){ echo "FAIL  $*"; fail=1; }
note(){ echo "NOTE  $*"; }

echo "== Harmony doctor: $HOME_DIR"
[ -d "$HOME_DIR" ] || { bad "not installed (run: sudo toolchain/harmony/install_harmony_linux.sh)"; exit 1; }
for b in HarmonyPremium LicenseWizard Controlcenter Play Stage Scan lmutil; do
  [ -x "$BIN/$b" ] && ok "bin/$b" || bad "bin/$b missing"
done
echo "$PATH" | tr ':' '\n' | grep -qx "$BIN" && ok "on PATH" || note "not on PATH in this shell (source /etc/profile.d/ToonBoom-Harmony.sh)"

echo "== ldd (executables in lnx86_64/bin)"
miss="$(for f in "$BIN"/*; do
  [ -f "$f" ] && head -c4 "$f" 2>/dev/null | grep -q ELF || continue
  ldd "$f" 2>/dev/null | awk -v n="$(basename "$f")" '/not found/{print n": "$1}'
done | sort -u)"
[ -z "$miss" ] && ok "all executables resolve every NEEDED library" || { bad "missing libraries:"; echo "$miss" | sed 's/^/      /'; }

echo "== ldd (core Toon Boom libs, as loaded through the binaries' RPATH)"
miss2="$(for f in "$HOME_DIR"/lnx86_64/lib/libToonBoom*.so.1; do
  LD_LIBRARY_PATH="$HOME_DIR/lnx86_64/lib:$HOME_DIR/lnx86_64/lib/qt" ldd "$f" 2>/dev/null | awk -v n="$(basename "$f")" '/not found/{print n": "$1}'
done | sort -u)"
[ -z "$miss2" ] && ok "libToonBoom*.so.1 resolve" || { bad "core lib gaps:"; echo "$miss2" | sed 's/^/      /'; }
for so in libicuuc.so.67 libtiff.so.5 libGLU.so.1 libSDL-1.2.so.0; do
  /sbin/ldconfig -p | awk -v s="$so" '$1==s{f=1} END{exit !f}' && ok "$so" || bad "$so not in ld cache"
done
[ -e "$HOME_DIR/lnx86_64/lib/libcrypt.so.2" ] || /sbin/ldconfig -p | grep -q 'libcrypt.so.2 ' && ok "libcrypt.so.2" || bad "libcrypt.so.2 alias missing"
note "known vendor leftovers (unused on Rocky 9 too): dangling lib/libfreetype.so(.6) symlinks; legacy openquicktime png/tiff codecs want libpng12/libtiff.so.3"

echo "== FlexNet licensing service"
if [ -x "$FNP" ]; then ok "FNPLicensingService installed ($FNP)"; else bad "FNPLicensingService not installed"; fi
if pgrep -f "$FNP" >/dev/null; then ok "FNPLicensingService running (pid $(pgrep -f "$FNP" | head -1))"
else
  if [ $START_FNP -eq 1 ] && [ -x "$FNP" ]; then
    "$FNP" -r && sleep 2 && pgrep -f "$FNP" >/dev/null && ok "FNPLicensingService started" || bad "could not start FNPLicensingService"
  else
    bad "FNPLicensingService not running (no systemd here; start with: $FNP -r, or rerun with --start-fnp)"
  fi
fi
ls -d /dev/shm/FlexNetFs.* >/dev/null 2>&1 && ok "FlexNetFs mounted ($(ls -d /dev/shm/FlexNetFs.* | head -1))" || note "no /dev/shm/FlexNetFs.* (created by the service on first use)"
[ -d /usr/local/share/macrovision/storage ] && ok "trusted storage /usr/local/share/macrovision/storage" || bad "trusted storage dir missing"

echo "== license state"
if [ -f /usr/local/flexlm/licenses/license.dat ]; then note "license.dat present: /usr/local/flexlm/licenses/license.dat"; fi
[ -n "${LM_LICENSE_FILE:-}${TOONBOOM_LICENSE_FILE:-}" ] && note "LM_LICENSE_FILE=${LM_LICENSE_FILE:-} TOONBOOM_LICENSE_FILE=${TOONBOOM_LICENSE_FILE:-}"
if [ $LAUNCH -eq 1 ]; then
  if ! command -v xvfb-run >/dev/null; then note "xvfb-run missing; skipping launch test"
  else
    js="$(mktemp --suffix=.js)"; out="$(mktemp)"
    echo 'MessageLog.trace("DG-HARMONY-BATCH-OK " + about.getVersionInfoStr());' > "$js"
    ( cd /tmp && timeout 120 xvfb-run -a "$BIN/HarmonyPremium" -batch -compile "$js" ) >"$out" 2>&1; rc=$?
    head -2 "$out" | sed 's/^/      /'
    if grep -q 'DG-HARMONY-BATCH-OK' "$out"; then ok "batch script ran: $(grep -o 'DG-HARMONY-BATCH-OK.*' "$out")"; echo "LICENSE=OK"
    elif grep -q 'Could not find a valid license' "$out"; then
      ok "HarmonyPremium loads and reaches the license check (exit $rc)"
      grep -m1 'FlexNet Licensing error' "$out" | sed 's/^/      /'
      echo "LICENSE=MISSING  -> activate: sudo env DISPLAY=\$DISPLAY $BIN/LicenseWizard (see docs/production/HARMONY-LINUX.md)"
    else bad "HarmonyPremium batch run failed (exit $rc):"; sed 's/^/      /' "$out" | head -20; fi
    rm -f "$js" "$out"
  fi
fi
[ $fail -eq 0 ] && echo HARMONY-DOCTOR-OK || echo HARMONY-DOCTOR-FAIL
exit $fail
