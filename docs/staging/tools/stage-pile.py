#!/usr/bin/env python3
"""stage-pile.py — generate a staging MANIFEST.json for a Dream Girl pile.

Walks a local pile directory, SHA-256s every file, splits files over the
threshold into 32 MiB parts under ``<file>.split/part-NNNN``, and writes
``MANIFEST.json`` at the pile root in the format defined by
``docs/staging/STAGING-MANIFEST-TEMPLATE.md`` (vault schema verbatim:
``prefix`` / ``source_root`` / ``files`` -> {size, sha256, parts}, plus the
Dream Girl added fields ``generated`` / ``staged_commit`` / ``total_files``
/ ``total_bytes`` / ``verified``).

The vault never shipped this tool — it is written here from the manifest
schema so Dream Girl does not repeat the vault's "manifests exist, no
generator, verification never recorded" failure.

Usage:
    python3 stage-pile.py <pile-dir> [--out MANIFEST.json]
                                     [--prefix NAME]
                                     [--source-root PATH]
                                     [--split-threshold BYTES]
                                     [--part-size BYTES]

Defaults: prefix = pile folder name; source_root = absolute pile path;
split-threshold = 50,000,000 (50 MB — "likely 50 MB, UNPROVEN", bounded
(24.6 MB, 52.7 MB] by the vault's data; see SPLIT-PART-CONVENTION.md);
part-size = 33,554,432 (32 MiB). A threshold <= 0 disables splitting.

Staging is upload-only: the original files are never deleted, moved, or
renamed by this tool. The ``.split/`` part files are written next to the
originals; re-running the tool skips existing ``.split/`` directories and
the manifest itself.

Exit code: 0 on success, 2 on usage/filesystem error.
Standard library only.
"""

import argparse
import hashlib
import json
import os
import sys
from datetime import date

DEFAULT_SPLIT_THRESHOLD = 50_000_000  # 50 MB; likely, UNPROVEN — see docs.
DEFAULT_PART_SIZE = 33_554_432  # 32 MiB exactly.
CHUNK = 1024 * 1024  # 1 MiB read chunks.


def sha256_of_file(path):
    """SHA-256 hex digest of a file, streamed."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(CHUNK)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def split_file(src_path, relpath, prefix, part_size):
    """Split src_path into 32 MiB parts under <src_path>.split/.

    Returns the ordered list of per-part 4-tuples:
    [repo-relative part path, SHA-1 (plain, of the part bytes),
     part size, SHA-256]. The part path carries the pile prefix, matching
    the vault convention (files keys are pile-relative, part paths are
    prefix-qualified).
    """
    split_dir = src_path + ".split"
    os.makedirs(split_dir, exist_ok=True)
    parts = []
    index = 0
    with open(src_path, "rb") as src:
        while True:
            data = src.read(part_size)
            if not data:
                break
            part_name = "part-%04d" % index
            part_path = os.path.join(split_dir, part_name)
            with open(part_path, "wb") as dst:
                dst.write(data)
            repo_part_path = "%s/%s.split/%s" % (prefix, relpath, part_name)
            parts.append([
                repo_part_path,
                hashlib.sha1(data).hexdigest(),
                len(data),
                hashlib.sha256(data).hexdigest(),
            ])
            index += 1
    # Edge case: an empty file reads zero chunks; it is never split
    # (empty files are under any threshold), so parts is never empty here.
    return parts


def collect_files(pile_dir, manifest_abspath):
    """Yield (abspath, relpath) for every file in the pile, sorted.

    Skips the manifest itself and any ``*.split/`` directory (part files
    are derived data, recorded inside their file's ``parts`` array — never
    as top-level manifest entries).
    """
    found = []
    for root, dirnames, filenames in os.walk(pile_dir):
        dirnames[:] = sorted(d for d in dirnames if not d.endswith(".split"))
        for name in sorted(filenames):
            abspath = os.path.join(root, name)
            if os.path.abspath(abspath) == manifest_abspath:
                continue
            relpath = os.path.relpath(abspath, pile_dir).replace(os.sep, "/")
            found.append((abspath, relpath))
    return found


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate MANIFEST.json for a Dream Girl staging pile.")
    parser.add_argument("pile", help="local pile directory to stage")
    parser.add_argument("--out", default=None,
                        help="manifest output path (default: <pile>/MANIFEST.json)")
    parser.add_argument("--prefix", default=None,
                        help="pile name (default: pile folder name)")
    parser.add_argument("--source-root", default=None,
                        help="source_root recorded in the manifest "
                             "(default: absolute pile path)")
    parser.add_argument("--split-threshold", type=int,
                        default=DEFAULT_SPLIT_THRESHOLD,
                        help="split files larger than this many bytes "
                             "(default: 50000000; <=0 disables splitting)")
    parser.add_argument("--part-size", type=int, default=DEFAULT_PART_SIZE,
                        help="bytes per split part (default: 33554432 = 32 MiB)")
    args = parser.parse_args(argv)

    pile_dir = os.path.abspath(args.pile)
    if not os.path.isdir(pile_dir):
        print("error: not a directory: %s" % pile_dir, file=sys.stderr)
        return 2
    prefix = args.prefix or os.path.basename(pile_dir)
    source_root = args.source_root or pile_dir
    out_path = os.path.abspath(args.out) if args.out else os.path.join(pile_dir, "MANIFEST.json")

    if args.part_size <= 0:
        print("error: --part-size must be positive", file=sys.stderr)
        return 2

    files = {}
    total_bytes = 0
    split_count = 0
    for abspath, relpath in collect_files(pile_dir, out_path):
        size = os.path.getsize(abspath)
        whole_sha256 = sha256_of_file(abspath)
        parts = None
        if args.split_threshold > 0 and size > args.split_threshold:
            parts = split_file(abspath, relpath, prefix, args.part_size)
            split_count += 1
            print("split: %s (%d bytes -> %d parts)" % (relpath, size, len(parts)))
        files[relpath] = {"size": size, "sha256": whole_sha256, "parts": parts}
        total_bytes += size

    manifest = {
        "prefix": prefix,
        "source_root": source_root,
        "generated": date.today().isoformat(),
        "staged_commit": None,
        "total_files": len(files),
        "total_bytes": total_bytes,
        "verified": {"status": "not-verified", "date": None, "method": None},
        "files": files,
    }
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
        f.write("\n")

    print("wrote: %s" % out_path)
    print("Stage %s (%d files, %d bytes)" % (prefix, len(files), total_bytes))
    if split_count:
        print("split files: %d (part size %d bytes)" % (split_count, args.part_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
