#!/usr/bin/env python3
"""POSTER WALL GATE — fails when any wall repeats a poster.

Owner (2026-12-18, verbatim): "those posters in the background, you know, there's too many repeated ones.
We made a whole bunch of posters in the repo and rules and stuff for the posters we have made and which
ones get used and which don't. Make more various posters so there's no repeat posters on the wall."

Checks, for every wall in production/backgrounds/textures/POSTER-WALLS.json:
  1. every poster file exists
  2. no poster file twice on a wall
  3. no subject twice on a wall (two files of the same design, e.g. two vinyl records), and no motif
     twice (two moons, two bunnies, two big hearts: different art, same picture to the eye)
  4. no two posters on a wall that LOOK the same (pixel check on 60x85 thumbnails, catches the
     same art saved under two names, like the old poster_0 and poster_6)
  5. no retired stand-in on any wall
  6. no poster shared between two locations
  7. the wall lists at least as many posters as it has slots
  8. tools/bg/ places no poster except through poster_walls.Wall (no "poster_{k%12}" fallbacks)
Self-test: the old Tammy wall (37 slots filled with poster_{k%12}) must FAIL, or the gate is broken.
Writes evidence to production/backgrounds/evidence/poster-wall-gate.txt. Exit 1 on any failure.
"""
import json, os, re, sys
from PIL import Image, ImageChops, ImageStat
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TEX = os.path.join(ROOT, "production/backgrounds/textures")
REG = os.path.join(TEX, "POSTER-WALLS.json")
LOOKALIKE = 6.0   # mean abs difference (0-255) below this = the same picture


def thumb(f):
    return Image.open(os.path.join(TEX, f)).convert("RGB").resize((60, 85), Image.BILINEAR)


def check_wall(name, posters, slots, reg, owner):
    errs = []
    pool, retired = reg["pool"], reg.get("retired", {})
    for f in posters:
        if not os.path.exists(os.path.join(TEX, f)):
            errs.append(f"{name}: {f} missing")
        if f in retired:
            errs.append(f"{name}: {f} is retired ({retired[f]})")
    seen = {}
    for f in posters:
        if f in seen:
            errs.append(f"{name}: {f} repeats on the wall")
        seen[f] = 1
    subj = {}
    for f in set(posters):
        s = pool.get(f, {}).get("subject")
        if s is None and f not in retired:
            errs.append(f"{name}: {f} has no subject in the pool")
        if s and s in subj:
            errs.append(f"{name}: subject '{s}' twice ({subj[s]}, {f})")
        subj.setdefault(s, f)
    mot = {}
    for f in dict.fromkeys(posters):
        ms = pool.get(f, {}).get("motifs")
        if ms is None and f not in retired:
            errs.append(f"{name}: {f} has no motifs in the pool")
        for m in ms or []:
            if m in mot:
                errs.append(f"{name}: motif '{m}' twice ({mot[m]}, {f})")
            mot.setdefault(m, f)
    files = [f for f in dict.fromkeys(posters) if os.path.exists(os.path.join(TEX, f))]
    th = {f: thumb(f) for f in files}
    for i, a in enumerate(files):
        for b in files[i + 1:]:
            diff = sum(ImageStat.Stat(ImageChops.difference(th[a], th[b])).mean) / 3
            if diff < LOOKALIKE:
                errs.append(f"{name}: {a} and {b} look the same (difference {diff:.1f})")
    if len(posters) < slots:
        errs.append(f"{name}: {slots} slots but only {len(posters)} posters")
    for f in set(posters):
        if f in owner and owner[f] != name:
            errs.append(f"{name}: {f} is also on {owner[f]}")
        owner.setdefault(f, name)
    return errs


def scan_sources():
    errs = []
    for fn in ("sets.py", "anime_lib.py"):
        src = open(os.path.join(ROOT, "tools/bg", fn)).read()
        for m in re.finditer(r'f"poster_\{[^"]*\}\.png"', src):
            errs.append(f"tools/bg/{fn}: poster placed by formula {m.group(0)} instead of poster_walls.Wall")
    return errs


def main():
    reg = json.load(open(REG))
    out, fails, owner = [], [], {}
    for name, w in reg["walls"].items():
        e = check_wall(name, w["posters"], w["slots"], reg, owner)
        fails += e
        out.append(f"{name}: {len(w['posters'])} posters for {w['slots']} slots, "
                   f"{len(set(w['posters']))} different files -> {'PASS' if not e else 'FAIL'}")
        out += ["   " + x for x in e]
    e = scan_sources(); fails += e; out += e or ["tools/bg: every poster goes through poster_walls.Wall -> PASS"]
    old = [f"poster_{k % 12}.png" for k in range(37)]
    st = check_wall("tammy_room (old k%12 wall, self-test)", old, 37, reg, {})
    ok_self = bool(st)
    out.append(f"self-test, old Tammy wall must FAIL: {'FAILS as it should' if ok_self else 'PASSED, gate is broken'} "
               f"({len(st)} problems, e.g. {st[0] if st else '-'})")
    if not ok_self:
        fails.append("self-test")
    verdict = "PASS" if not fails else "FAIL"
    out.insert(0, f"POSTER WALL GATE: {verdict}")
    ev = os.path.join(ROOT, "production/backgrounds/evidence"); os.makedirs(ev, exist_ok=True)
    open(os.path.join(ev, "poster-wall-gate.txt"), "w").write("\n".join(out) + "\n")
    print("\n".join(out))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
