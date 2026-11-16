#!/usr/bin/env python3
"""Reassemble the WAI-NSFW-illustrious-SDXL weights (v14.0) from the split pieces
in the dream-girl repo into the full model file, verifying SHA-256.

The pieces live in the repo at models/wai-nsfw-illustrious-sdxl/part-NNNN.safetensors
(10 MB each, 694 of them). This script fetches each piece's blob from the repo
via the GitHub API, concatenates them in order, and verifies the reassembled
file's SHA-256 against the manifest -- so a bad piece can never silently pass.

Usage:
  python3 tools/image-routes/wai_reassemble.py [--out PATH] [--manifest PATH]
  python3 tools/image-routes/wai_reassemble.py --out ./waiNSFWIllustrious_v140.safetensors

The manifest is read from the repo by default (via `gh api`); pass --manifest
to use a local copy instead. The output file is ~6.9 GB -- make sure the disk
has room before running it.
"""

import argparse
import base64
import hashlib
import json
import os
import subprocess
import sys

REPO = "mhvnsnt/dream-girl"
CHUNK_DIR = "models/wai-nsfw-illustrious-sdxl"
DEFAULT_OUT = "waiNSFWIllustrious_v140.safetensors"


def run_gh(args, input_bytes=None, timeout=600):
    cmd = ["gh", "api"] + args
    p = subprocess.run(cmd, input=input_bytes, capture_output=True, timeout=timeout)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def gh_json(args, input_bytes=None, timeout=600):
    rc, out, err = run_gh(args, input_bytes=input_bytes, timeout=timeout)
    if rc != 0:
        raise RuntimeError(f"gh api {' '.join(args)} failed (rc={rc}): {err.strip()[:500]}")
    return json.loads(out) if out.strip() else {}


def load_manifest(manifest_path):
    if manifest_path:
        with open(manifest_path) as f:
            return json.load(f)
    d = gh_json([f"repos/{REPO}/contents/{CHUNK_DIR}/MANIFEST.json",
                 "--jq", ".content"])
    content = d if isinstance(d, str) else d.get("content", "")
    return json.loads(base64.b64decode("".join(content.split())).decode())


def fetch_blob(blob_sha):
    d = gh_json([f"repos/{REPO}/git/blobs/{blob_sha}"], timeout=600)
    content = d.get("content", "")
    if d.get("encoding") != "base64":
        raise RuntimeError(f"blob {blob_sha}: unexpected encoding {d.get('encoding')}")
    data = base64.b64decode("".join(content.split()))
    if len(data) != d.get("size"):
        raise RuntimeError(f"blob {blob_sha}: decoded {len(data)} bytes, want {d.get('size')}")
    return data


def main():
    ap = argparse.ArgumentParser(
        description="Reassemble WAI-NSFW v14.0 weights from the repo's split pieces.")
    ap.add_argument("--out", default=DEFAULT_OUT,
                    help="output path for the reassembled model file")
    ap.add_argument("--manifest", default=None,
                    help="local MANIFEST.json path (default: fetch from the repo)")
    args = ap.parse_args()

    manifest = load_manifest(args.manifest)
    print(f"model: {manifest['model']} v{manifest['version']} "
          f"({manifest['size_bytes']} bytes, {manifest['chunk_count']} chunks)", flush=True)
    print(f"expected SHA-256: {manifest['sha256']}", flush=True)

    out_path = args.out
    if os.path.exists(out_path):
        print(f"ERROR: {out_path} already exists -- remove it or pass --out <other path>.",
              flush=True)
        return 1

    h = hashlib.sha256()
    total = 0
    with open(out_path, "wb") as f:
        for c in manifest["chunks"]:
            i = c["index"]
            print(f"chunk {i}/{manifest['chunk_count']} ({c['file']})...", flush=True)
            if not c.get("blob_sha"):
                raise RuntimeError(f"chunk {i}: manifest has no blob_sha -- "
                                   "the upload did not finish")
            data = fetch_blob(c["blob_sha"])
            if len(data) != c["size"]:
                raise RuntimeError(f"chunk {i}: got {len(data)} bytes, want {c['size']}")
            sha = hashlib.sha256(data).hexdigest()
            if c.get("sha256") and sha != c["sha256"]:
                raise RuntimeError(f"chunk {i}: SHA-256 mismatch "
                                   f"(got {sha}, want {c['sha256']})")
            f.write(data)
            h.update(data)
            total += len(data)
    got = h.hexdigest()
    print(f"reassembled {total} bytes -> {out_path}", flush=True)
    print(f"SHA-256: {got}", flush=True)
    if total != manifest["size_bytes"]:
        print(f"ERROR: size mismatch -- got {total}, want {manifest['size_bytes']}",
              flush=True)
        return 1
    if got != manifest["sha256"]:
        print("ERROR: SHA-256 MISMATCH -- the reassembled file does NOT match the "
              "recorded model SHA. Do not use it.", flush=True)
        return 1
    print("VERIFIED -- the reassembled file matches the recorded model SHA-256.",
          flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
