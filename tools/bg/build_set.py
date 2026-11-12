#!/usr/bin/env python3
"""Build a reusable Blender set for one EP01 location + time of day.

  python3 tools/bg/build_set.py <location> [--tod morning] [--all-tods]
  python3 tools/bg/build_set.py --list

Writes production/backgrounds/sets/<location>/<location>__<tod>.blend (git-ignored build product;
the set is fully defined by tools/bg/sets.py + anime_lib.py + committed donors/textures).
Open the .blend in Blender 5.2: collections SET / BOOK / SKY / GLOW, cameras CAM_<cut>_*.
"""
import argparse, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bgcommon import ROOT, blender_bin
LOC_TODS = {
    "tammy_room": ["interior_morning", "interior_night"], "quezada_room": ["morning"],
    "quickie_mart": ["morning", "night"], "skate_park": ["morning", "late_afternoon"],
    "alley_rooftop": ["golden", "dark_pole", "day"], "town_street": ["day", "late_afternoon", "evening", "night", "dark_pole"],
    "record_shop": ["day", "evening"],
}

def run_blender(loc, tod, extra):
    cmd = [blender_bin(), "-b", "--factory-startup", "--python-exit-code", "1", "-P",
           os.path.join(ROOT, "tools/bg/_blender_build.py"), "--", loc, tod] + extra
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-3000:] + r.stderr[-3000:]); raise SystemExit(f"blender failed: {loc} {tod}")
    return r.stdout

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("location", nargs="?"); ap.add_argument("--tod")
    ap.add_argument("--all-tods", action="store_true"); ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list or not a.location:
        print(json.dumps(LOC_TODS, indent=1)); return
    tods = LOC_TODS[a.location] if a.all_tods else [a.tod or LOC_TODS[a.location][0]]
    for tod in tods:
        out = os.path.join(ROOT, "production/backgrounds/sets", a.location, f"{a.location}__{tod}.blend")
        log = run_blender(a.location, tod, ["--save", out])
        cams = next((l[9:] for l in log.splitlines() if l.startswith("CAMS_JSON ")), "{}")
        json.dump(json.loads(cams), open(os.path.join(os.path.dirname(out), "cameras.json"), "w"), indent=1)
        print("built", os.path.relpath(out, ROOT), f"{os.path.getsize(out)//1024} KB")

if __name__ == "__main__":
    main()
