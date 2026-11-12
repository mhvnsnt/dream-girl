#!/usr/bin/env python3
"""HYBRID SHOT TEMPLATE builder - 2.5D projected BG + BOOK + 3D toon character through one camera.

  python3 tools/comp/build_hybrid_shot.py 001R                       # e-konte move (truck-in 4%, drift 2% L)
  python3 tools/comp/build_hybrid_shot.py 001R --move parallax_proof # exaggerated move that proves the 2.5D parallax
  python3 tools/comp/build_hybrid_shot.py 001R --rig path/to/tammy_rig.blend [--rig-collection DG_TAMMY_RIG]

Needs the cut's plates (python3 tools/bg/render_plates.py <cut>) - built automatically if missing.
Writes production/comp/hybrid_shot_template/:
  HYBRID_SHOT_TEMPLATE_<cut>.blend   open in Blender 5.2 - PROJECTOR_* camera, SHOT_CAM, PROJ_BG/PROJ_BOOK
                                     materials, CHAR_* (rig link or STAND-IN), CONTACT_SHADOW
  EP01_<cut>_hybrid_<move>_v002.mp4  1920x1080 / 24 fps H.264
  EP01_<cut>_hybrid_<move>_check_*.png  check frames (first / mid / last)
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "bg"))
from bgcommon import blender_bin
OUT = os.path.join(ROOT, "production/comp/hybrid_shot_template")
SHOTS = {  # per-cut staging: character mark (set coords) + camera moves (metres along the plate camera's axes)
    "001R": {"mark": [2.62, 2.35, 0.0], "frames": 96,
             "moves": {"ekonte": {"dolly": 0.12, "truck": -0.04, "pedestal": 0.0},
                       "parallax_proof": {"dolly": 0.45, "truck": -0.35, "pedestal": 0.05}}},
    "104": {"mark": [9.4, 6.4, 0.16], "frames": 96,
            "moves": {"ekonte": {"dolly": 0.25, "truck": 0.0, "pedestal": 0.0},
                      "parallax_proof": {"dolly": 0.8, "truck": 0.9, "pedestal": 0.0}}},
}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cut", nargs="?", default="001R")
    ap.add_argument("--move", default="ekonte"); ap.add_argument("--rig"); ap.add_argument("--rig-collection", default="DG_TAMMY")
    ap.add_argument("--res", default="1920x1080"); ap.add_argument("--no-render", action="store_true")
    a = ap.parse_args()
    plates_p = os.path.join(ROOT, "production/backgrounds/plates.json")
    plates = json.load(open(plates_p)) if os.path.exists(plates_p) else {}
    if a.cut not in plates:
        subprocess.run([sys.executable, os.path.join(ROOT, "tools/bg/render_plates.py"), a.cut], check=True)
        plates = json.load(open(plates_p))
    shot = SHOTS[a.cut]; os.makedirs(OUT, exist_ok=True)
    w, h = map(int, a.res.split("x"))
    tag = f"EP01_{a.cut}_hybrid_{a.move}_v002"
    with tempfile.TemporaryDirectory() as td:
        cfg = {"plate": plates[a.cut], "mark": shot["mark"], "frames": shot["frames"], "move": shot["moves"][a.move],
               "rig": a.rig, "rig_collection": a.rig_collection, "res": [w, h], "frames_dir": td,
               "save": os.path.join(OUT, f"HYBRID_SHOT_TEMPLATE_{a.cut}.blend"), "render": not a.no_render}
        r = subprocess.run([blender_bin(), "-b", "--factory-startup", "--python-exit-code", "1", "-P",
                            os.path.join(HERE, "_hybrid_blender.py"), "--", json.dumps(cfg)], capture_output=True, text=True)
        if r.returncode != 0:
            sys.stderr.write(r.stdout[-3000:] + r.stderr[-3000:]); raise SystemExit("hybrid build failed")
        status = next((l for l in r.stdout.splitlines() if l.startswith("HYBRID_STATUS")), "")
        if a.no_render:
            print(status); return
        mp4 = os.path.join(OUT, tag + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "24", "-i", os.path.join(td, "f_%04d.png"),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", mp4], check=True)
        n = shot["frames"]
        for f in (1, n//2, n):
            shutil.copy(os.path.join(td, f"f_{f:04d}.png"), os.path.join(OUT, f"{tag}_check_f{f:03d}.png"))
        # integration measurers vendored from the owner's finish-gate repo (advisory numbers, owner judges)
        md = os.path.join(td, "masks"); os.makedirs(md)
        for fn in sorted(os.listdir(td)):
            if fn.startswith("m_"): shutil.move(os.path.join(td, fn), os.path.join(md, fn))
        sys.path.insert(0, os.path.join(HERE, "vendor", "finish_gate"))
        from pathlib import Path
        import integration_grade, shadow_match
        rep = {"tool_source": "mhvnsnt/finish-gate@247a41f2bb28 tools/ (vendored: tools/comp/vendor/finish_gate)", "status": status}
        for nm, mod in (("integration_grade", integration_grade), ("shadow_match", shadow_match)):
            try: rep[nm] = mod.analyse(Path(mp4), Path(td) / f"scr_{nm}", md)
            except Exception as e: rep[nm] = {"error": str(e)}
        json.dump(rep, open(os.path.join(OUT, f"{tag}_integration_report.json"), "w"), indent=1)
        print("integration report", json.dumps(rep)[:600])
    print(status); print("wrote", os.path.relpath(mp4, ROOT))

if __name__ == "__main__":
    main()
