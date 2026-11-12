#!/usr/bin/env bash
# Signed .deb fetcher for boxes where `apt-get update` is broken (e.g. an
# egress proxy that 500s apt's HTTP client but lets curl through).
# Trust chain is the same as apt's: InRelease is checked with gpgv against
# the Debian archive keyrings in /usr/share/keyrings (sqv, or gpgv), Packages.xz is checked
# against the sha256 in InRelease, and each .deb against the sha256 in Packages.
#
# Usage: debfetch.sh SUITE OUTDIR PKG [PKG...]
#   e.g. debfetch.sh bullseye /var/tmp/debs libicu67 libtiff5 libwebp6
# Prints the verified .deb paths. Does not install anything.
set -euo pipefail
SUITE="$1"; OUT="$2"; shift 2
MIRROR="${DEB_MIRROR:-http://deb.debian.org/debian}"
KEYRING="${DEB_KEYRING:-/usr/share/keyrings/debian-archive-keyring.gpg}"
ARCH=amd64
CACHE="$OUT/.index-$SUITE"; mkdir -p "$CACHE" "$OUT"
if [ ! -s "$CACHE/Packages" ]; then
  curl -fsSL "$MIRROR/dists/$SUITE/InRelease" -o "$CACHE/InRelease"
  # Verify with sqv (Debian 13 default) or gpgv; parse hashes only from the
  # authenticated output.
  if command -v sqv >/dev/null; then
    kr=(); for k in /usr/share/keyrings/debian-archive-*.pgp; do
      case "$k" in *removed*) ;; *) kr+=(--keyring "$k");; esac; done
    sqv "${kr[@]}" --cleartext --output "$CACHE/Release.auth" "$CACHE/InRelease" 2>"$CACHE/verify.log" \
      || { cat "$CACHE/verify.log" >&2; echo "FATAL: InRelease signature check failed for $SUITE" >&2; exit 1; }
  elif command -v gpgv >/dev/null; then
    gpgv --keyring "$KEYRING" --output "$CACHE/Release.auth" "$CACHE/InRelease" 2>"$CACHE/verify.log" \
      || { cat "$CACHE/verify.log" >&2; echo "FATAL: InRelease signature check failed for $SUITE" >&2; exit 1; }
  else
    echo "FATAL: need sqv or gpgv to verify Debian signatures" >&2; exit 1
  fi
  want="$(awk '/^SHA256:/{f=1;next} /^[A-Za-z]/{f=0} f && $3=="main/binary-'$ARCH'/Packages.xz"{print $1}' "$CACHE/Release.auth")"
  curl -fsSL "$MIRROR/dists/$SUITE/main/binary-$ARCH/Packages.xz" -o "$CACHE/Packages.xz"
  got="$(sha256sum "$CACHE/Packages.xz" | awk '{print $1}')"
  [ -n "$want" ] && [ "$got" = "$want" ] || { echo "FATAL: Packages.xz hash mismatch ($SUITE)" >&2; exit 1; }
  xz -dc "$CACHE/Packages.xz" > "$CACHE/Packages"
fi
for pkg in "$@"; do
  rec="$(awk -v p="$pkg" 'BEGIN{RS="";FS="\n"} {for(i=1;i<=NF;i++) if($i=="Package: " p){print; exit}}' "$CACHE/Packages")"
  [ -n "$rec" ] || { echo "FATAL: $pkg not in $SUITE" >&2; exit 1; }
  file="$(printf '%s\n' "$rec" | awk '/^Filename:/{print $2}')"
  sha="$(printf '%s\n' "$rec" | awk '/^SHA256:/{print $2}')"
  dest="$OUT/$(basename "$file")"
  [ -f "$dest" ] && [ "$(sha256sum "$dest" | awk '{print $1}')" = "$sha" ] || curl -fsSL "$MIRROR/$file" -o "$dest"
  [ "$(sha256sum "$dest" | awk '{print $1}')" = "$sha" ] || { echo "FATAL: sha256 mismatch for $dest" >&2; exit 1; }
  echo "$dest"
done
