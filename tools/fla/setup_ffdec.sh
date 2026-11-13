#!/bin/bash
# Setup ffdec (JPEXS Free Flash Decompiler 26.4.0) on this VM.
# Needs: a JDK 21 on PATH (Temurin 21 from Adoptium, see tools/fla/README.md).
# Usage: bash setup_ffdec.sh [path-to-ffdec_26.4.0.zip]
set -e
ZIP="${1:-ffdec_26.4.0.zip}"
DIR="$(cd "$(dirname "$0")" && pwd)"
if ! command -v java >/dev/null 2>&1; then
  echo "ERROR: no java on PATH. Install Temurin 21 first (see README.md)." >&2
  exit 1
fi
java -version 2>&1 | head -1
mkdir -p "$DIR/ffdec"
unzip -q -o "$ZIP" -d "$DIR/ffdec"
java -jar "$DIR/ffdec/ffdec-cli.jar" -help 2>&1 | head -3
echo "ffdec ready at $DIR/ffdec"
echo "Try: java -jar $DIR/ffdec/ffdec-cli.jar -export fla <outdir> <file.swf>"
