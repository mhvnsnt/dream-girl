#!/usr/bin/env python3
"""Split the v2 EN vocal line into sections and render each with LIEE (DiffSinger).

Why sections: the full 97s line renders as 3 huge phrases (45s + 3s + 45s)
and the 45s phrases take ~60+ min each on this shared 1.5-core VM. Sections
are short (<= 7 bars), checkpointed, and resumable: a section whose output wav
already exists is skipped.

Each section JSON keeps the ORIGINAL `when` (whole notes from bar 0), so every
section render is already aligned to the song timeline (sample 0 = bar 0).
The final vocal stem is the SUM of the section wavs (stitching script below).

Sections (by note-start bar):
  S01 hook        bars 0-4    S02 verse-a1  bars 4-8    S03 verse-a2  bars 8-12
  S04 verse-b     bars 12-16  S05 pre-chor  bars 16-20  S06 chorus-1  bars 20-24
  S07 chorus-2    bars 24-28  S08 break     bars 28-32  S09 bridge-1  bars 32-36
  S10 bridge-2    bars 36-40  S11 fin-ch-1  bars 40-47  S12 fin-ch-2  bars 47-54
  S13 outro       bars 54-62
Usage:
  python3 render_sections.py --list            # show sections
  python3 render_sections.py --section S08     # render one section
  python3 render_sections.py --all             # render all missing sections, sequentially
  python3 render_sections.py --stitch          # sum section wavs -> vocal stem
"""
import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VOCALS = HERE / "dream-girl-theme-v2-vocals.json"
BANK = HERE / "liee-bank" / "Diffsinger LIEE Immortal Idol (JubiLIEE 2025)"
SING = HERE / "lilypond-skill" / "lilypond-music" / "scripts" / "sing.py"
SECTIONS = [
    ("S01", "hook", 0, 4), ("S02", "verse-a1", 4, 8), ("S03", "verse-a2", 8, 12),
    ("S04", "verse-b", 12, 16), ("S05", "pre-chor", 16, 20),
    ("S06", "chorus-1", 20, 24), ("S07", "chorus-2", 24, 28),
    ("S08", "break", 28, 32), ("S09", "bridge-1", 32, 36),
    ("S10", "bridge-2", 36, 40), ("S11", "fin-ch-1", 40, 47),
    ("S12", "fin-ch-2", 47, 54), ("S13", "outro", 54, 62),
]
STEPS = 20


def load_doc():
    return json.loads(VOCALS.read_text())


LINE = 1

def section_json(doc, sid, name, b0, b1):
    notes = [n for n in doc["lines"][LINE-1]["notes"] if b0 <= n["when"] < b1]
    return {
        "score": f"dream-girl-theme-v2-{sid}-{name}{SUFFIX}",
        "tempo": doc["tempo"],
        "lines": [{"line": LINE, "voice": "vocal", "staff": 0, "metres": [],
                   "musicxml": "", "notes": notes}],
    }


SUFFIX = ""

def out_wav(sid, name):
    return HERE / "sections" / f"dream-girl-theme-v2-{sid}-{name}-vocal{SUFFIX}.wav"


def render_section(sid, name, b0, b1, steps=STEPS):
    doc = load_doc()
    sj = section_json(doc, sid, name, b0, b1)
    if not sj["lines"][0]["notes"]:
        print(f"{sid} {name}: no notes, skipping")
        return True
    sec_dir = HERE / "sections"
    sec_dir.mkdir(exist_ok=True)
    js_path = sec_dir / f"{sid}-{name}-vocals.json"
    js_path.write_text(json.dumps(sj, ensure_ascii=False, indent=2))
    out = out_wav(sid, name)
    if out.exists() and out.stat().st_size > 0:
        print(f"{sid} {name}: output exists, skipping ({out.name})")
        return True
    log = sec_dir / f"{sid}-{name}.log"
    print(f"{sid} {name}: rendering {len(sj['lines'][0]['notes'])} notes "
          f"(bars {b0}-{b1}, {len(sj['lines'][0]['notes'])} notes, steps={steps})...")
    cmd = [sys.executable, "-u", str(SING), str(js_path), "--line", str(LINE),
           "--voice", str(BANK), "-o", str(sec_dir), "--steps", str(steps)]
    with open(log, "w") as lf:
        r = subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT)
    # sing.py names output <score>-vocal.wav in the outdir
    produced = sec_dir / f"{sj['score']}-vocal.wav"
    if r.returncode == 0 and produced.exists():
        produced.rename(out)
        print(f"{sid} {name}: DONE -> {out.name} ({out.stat().st_size} B)")
        return True
    print(f"{sid} {name}: FAILED (rc={r.returncode}); see {log.name}")
    return False


def stitch():
    """Sum all section wavs (each aligned to bar 0) into one vocal stem."""
    wavs = []
    for sid, name, b0, b1 in SECTIONS:
        p = out_wav(sid, name)
        if p.exists():
            wavs.append(p)
    if not wavs:
        print("no section wavs to stitch")
        return False
    print(f"stitching {len(wavs)} sections...")
    sr = 44100
    total_s = 99.6 + 1.0
    mix = np.zeros(int(total_s * sr), dtype=np.float64)
    for p in wavs:
        w = wave.open(str(p))
        n = w.getnframes()
        d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
        mix[:len(d)] += d
        w.close()
        print(f"  + {p.name}: {n/sr:.1f}s")
    mix = np.clip(mix, -0.95, 0.95)
    out = HERE / ("vocal-en-liee-raw.wav" if LINE == 1 else "vocal-jp-liee-raw.wav")
    w = wave.open(str(out), "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
    w.close()
    print(f"wrote {out} ({out.stat().st_size} B)")
    return True


def main():
    global LINE, SUFFIX
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--section", metavar="SID")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--stitch", action="store_true")
    ap.add_argument("--steps", type=int, default=STEPS)
    ap.add_argument("--line", type=int, default=1)
    args = ap.parse_args()
    LINE = args.line
    SUFFIX = "" if LINE == 1 else "-jp"
    if args.list:
        doc = load_doc()
        for sid, name, b0, b1 in SECTIONS:
            n = sum(1 for x in doc["lines"][LINE-1]["notes"] if b0 <= x["when"] < b1)
            done = "DONE" if out_wav(sid, name).exists() else "    "
            print(f"{done} {sid} {name:9s} bars {b0:2d}-{b1:2d}  {n:2d} notes")
        return
    if args.section:
        for sid, name, b0, b1 in SECTIONS:
            if sid == args.section:
                render_section(sid, name, b0, b1, steps=args.steps)
                return
        print(f"unknown section {args.section}")
        return
    if args.all:
        ok = True
        for sid, name, b0, b1 in SECTIONS:
            if not render_section(sid, name, b0, b1, steps=args.steps):
                ok = False
                print(f"STOPPED at {sid} (failed); resume with --all later")
                break
        print("ALL SECTIONS DONE" if ok else "SOME SECTIONS FAILED")
        return
    if args.stitch:
        stitch()
        return
    ap.print_help()


if __name__ == "__main__":
    main()
