#!/usr/bin/env python3
"""LAW SCAN — tweening, never interpolation.

Fails if any script under tools/, episodes/ or production/ calls an AI frame-interpolation tool
(RIFE, FILM, DAIN, ffmpeg minterpolate, Flowframes, ToonCrafter, AnimeInbet, EISAI).
Only code is scanned (.py .sh .js .ts); a doc that names a tool to say it is NOT used is fine.
Blender keyframe "interpolation" (bezier/linear/constant on our own keys) is tweening and is allowed.
Self-test: a planted line that calls minterpolate must be caught, or the scan is broken.
Exit 1 on any hit.
"""
import os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CALLS = re.compile(
    r"minterpolate|rife[-_]?ncnn|import\s+rife|from\s+rife|rife_model|RIFE_HDv|flowframes|"
    r"film_net|frame_interpolation|import\s+dain|tooncrafter|animeinbet|eisai", re.I)
EXT = (".py", ".sh", ".js", ".ts")
SKIP = {os.path.abspath(__file__)}
# Files allowed to NAME a tool without using it on a shot. Each needs a reason; anything else is a hit.
ALLOW = {
    "tools/setup_toolchain.sh": "archive restore only: it can reassemble the ToonCrafter checkpoint from the "
                                "archive release so the file isn't lost; no cut script may load it",
}


def code_lines(path):
    """Lines outside docstrings and comments (so a note saying 'RIFE not used' isn't a hit)."""
    in_doc = False
    for n, line in enumerate(open(path, errors="ignore"), 1):
        s = line.strip()
        q = s.count('"""') + s.count("'''")
        if in_doc:
            if q % 2:
                in_doc = False
            continue
        if q % 2 and path.endswith(".py"):
            in_doc = True
            continue
        if s.startswith("#") or s.startswith("//"):
            continue
        yield n, line


def scan(paths):
    hits = []
    for p in paths:
        for n, line in code_lines(p):
            if CALLS.search(line):
                hits.append(f"{os.path.relpath(p, ROOT)}:{n}: {line.strip()[:120]}")
    return hits


def main():
    files = []
    for top in ("tools", "episodes", "production"):
        for d, dirs, fs in os.walk(os.path.join(ROOT, top)):
            dirs[:] = [x for x in dirs if x not in (".git", "node_modules", "__pycache__")]
            files += [os.path.join(d, f) for f in fs if f.endswith(EXT) and os.path.join(d, f) not in SKIP]
    hits = scan([f for f in files if os.path.relpath(f, ROOT) not in ALLOW])
    for rel, why in ALLOW.items():
        if os.path.exists(os.path.join(ROOT, rel)):
            print(f"allowed: {rel} ({why})")
    tmp = os.path.join(ROOT, ".law_scan_selftest.sh")
    open(tmp, "w").write('ffmpeg -i a.mp4 -vf "minterpolate=fps=48" b.mp4\n')
    try:
        selftest = scan([tmp])
    finally:
        os.remove(tmp)
    bad = len(hits) + (0 if selftest else 1)
    for h in hits:
        print("INTERPOLATION CALL:", h)
    print(f"LAW SCAN: {len(files)} scripts, interpolation calls {len(hits)}; self-test {'caught the planted call' if selftest else 'MISSED the planted call (scan broken)'}")
    print(f"LAW SCAN DONE problems={bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
