#!/usr/bin/env python3
"""Split the gecs EN/JP vocal lines into sections and render each with DiffSinger.

Same method as the theme lane's render_sections.py: sections are short
(<= 8 bars), checkpointed, resumable; each section render keeps the ORIGINAL
`when` (whole notes from bar 0), so every section wav is already aligned to
the song timeline (sample 0 = bar 0). The final vocal stem is the SUM of the
section wavs.

Sections (88 bars, 170 BPM, 1 bar = 1.4118s):
  S01 intro       bars 0-4    S02 verse1a   bars 4-12   S03 verse1b   bars 12-20
  S04 chorus1a    bars 20-28  S05 chorus1b  bars 28-36  S06 verse2a   bars 36-44
  S07 verse2b     bars 44-52  S08 breakdown bars 52-60  S09 finchor-a bars 60-68
  S10 finchor-b   bars 68-76  S11 outro     bars 76-88
Usage:
  python3 render_sections.py --list
  python3 render_sections.py --section S04 [--voice <bankdir>] [--line 1|2] [--steps 20]
  python3 render_sections.py --all [--voice <bankdir>] [--line 1|2]
  python3 render_sections.py --stitch [--line 1|2]
Default voice: LIEE (the local bank). Pass --voice to render with CANARY/TIGER.
"""
import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VOCALS = HERE / "dream-girl-gecs-vocals-v2.json"
AVANNA = Path.home() / "workspace" / "_dreamgirl-theme-vocal-avanna-20261113"
DEFAULT_BANK = AVANNA / "liee-bank" / "Diffsinger LIEE Immortal Idol (JubiLIEE 2025)"
SING = AVANNA / "lilypond-skill" / "lilypond-music" / "scripts" / "sing.py"
SECTIONS = [
    ("S01", "intro", 0, 4), ("S02", "verse1a", 4, 12), ("S03", "verse1b", 12, 20),
    ("S04", "chorus1a", 20, 28), ("S05", "chorus1b", 28, 36),
    ("S06", "verse2a", 36, 44), ("S07", "verse2b", 44, 52),
    ("S08", "breakdown", 52, 60), ("S09", "finchor-a", 60, 68),
    ("S10", "finchor-b", 68, 76), ("S11", "outro", 76, 88),
]
STEPS = 20
LINE = 1
BANK = DEFAULT_BANK


def wait_for_wall(tries=240, delay=30):
    """Block until a probe write to the workdir succeeds (quota wall flickers
    open/closed). Renders only start when the wall is open, so a section's
    output wav lands instead of failing on EDQUOT mid-render."""
    import time
    probe = HERE / ".wall-probe"
    for i in range(tries):
        try:
            probe.write_text("ok")
            probe.unlink()
            return True
        except OSError:
            if i % 10 == 0:
                print(f"  [wall] closed, waiting... (attempt {i+1})", flush=True)
            time.sleep(delay)
    return False


def load_doc():
    return json.loads(VOCALS.read_text())


def section_json(doc, sid, name, b0, b1):
    notes = [n for n in doc["lines"][LINE - 1]["notes"] if b0 <= n["when"] < b1]
    return {
        "score": f"dream-girl-gecs-{sid}-{name}",
        "tempo": doc["tempo"],
        "lines": [{"line": LINE, "voice": "vocal", "staff": 0, "metres": [],
                   "musicxml": "", "notes": notes}],
    }


def out_wav(sid, name):
    # Line-specific filenames: EN (LINE=1) and JP (LINE=2) sections MUST be
    # distinct files. Without the -L{LINE} suffix the JP render skipped every
    # section (output already existed from EN) and the JP stitch summed the EN
    # wavs, so vocal-jp-canary-v2-raw.wav was byte-identical to the EN raw
    # (sha256 34464a42...). Fixed 2026-11-16 ~01:00 UTC by watcher lane 9a704ce0.
    tag = "liee" if "LIEE" in str(BANK) else Path(str(BANK)).name.split()[0].lower()
    return HERE / "sections-v2" / f"dream-girl-gecs-{sid}-{name}-{tag}-L{LINE}-vocal.wav"


def render_section(sid, name, b0, b1, steps=STEPS):
    if not wait_for_wall():
        print(f"{sid} {name}: wall never opened, giving up")
        return False
    doc = load_doc()
    sj = section_json(doc, sid, name, b0, b1)
    if not sj["lines"][0]["notes"]:
        print(f"{sid} {name}: no notes, skipping")
        return True
    sec_dir = HERE / "sections-v2"
    sec_dir.mkdir(exist_ok=True)
    js_path = sec_dir / f"{sid}-{name}-vocals.json"
    js_path.write_text(json.dumps(sj, ensure_ascii=False, indent=2))
    out = out_wav(sid, name)
    if out.exists() and out.stat().st_size > 0:
        print(f"{sid} {name}: output exists, skipping ({out.name})")
        return True
    log = sec_dir / f"{sid}-{name}.log"
    print(f"{sid} {name}: rendering {len(sj['lines'][0]['notes'])} notes "
          f"(bars {b0}-{b1}, steps={steps}, bank={BANK.name})...", flush=True)
    cmd = [sys.executable, "-u", str(SING), str(js_path), "--line", str(LINE),
           "--voice", str(BANK), "-o", str(sec_dir), "--steps", str(steps)]
    with open(log, "w") as lf:
        r = subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT)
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
    total_s = 88 * 4 * 60 / 170 + 1.0  # 88 bars at 170 BPM + 1s tail
    mix = np.zeros(int(total_s * sr), dtype=np.float64)
    for p in wavs:
        w = wave.open(str(p))
        n = w.getnframes()
        d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
        mix[:len(d)] += d
        w.close()
        print(f"  + {p.name}: {n/sr:.1f}s")
    mix = np.clip(mix, -0.95, 0.95)
    if not wait_for_wall():
        print("stitch: wall never opened, giving up")
        return False
    lang = "en" if LINE == 1 else "jp"
    tag = "liee" if "LIEE" in str(BANK) else Path(str(BANK)).name.split()[0].lower()
    out = HERE / f"vocal-{lang}-{tag}-v2-raw.wav"
    w = wave.open(str(out), "wb")
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(sr)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
    w.close()
    print(f"wrote {out} ({out.stat().st_size} B)")
    return True


def main():
    global LINE, BANK, VOCALS
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--section", metavar="SID")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--stitch", action="store_true")
    ap.add_argument("--voice", default=str(DEFAULT_BANK))
    ap.add_argument("--line", type=int, default=1)
    ap.add_argument("--steps", type=int, default=STEPS)
    ap.add_argument("--vocals", default=str(VOCALS),
                    help="vocals JSON to read (default: dream-girl-gecs-vocals.json; "
                         "use dream-girl-gecs-vocals-v2-jp-romaji.json for the JP romaji line)")
    a = ap.parse_args()
    LINE = a.line
    BANK = Path(a.voice)
    VOCALS = Path(a.vocals)
    if a.list:
        for sid, name, b0, b1 in SECTIONS:
            print(f"{sid} {name}: bars {b0}-{b1}")
        return
    if a.section:
        for sid, name, b0, b1 in SECTIONS:
            if sid == a.section:
                sys.exit(0 if render_section(sid, name, b0, b1, a.steps) else 1)
        print(f"unknown section {a.section}")
        sys.exit(2)
    if a.all:
        ok = True
        for sid, name, b0, b1 in SECTIONS:
            done = False
            for attempt in range(3):
                if render_section(sid, name, b0, b1, a.steps):
                    done = True
                    break
                print(f"{sid} {name}: attempt {attempt+1}/3 failed; retrying after wall wait...",
                      flush=True)
            if not done:
                ok = False
        sys.exit(0 if ok else 1)
    if a.stitch:
        sys.exit(0 if stitch() else 1)
    ap.print_help()


if __name__ == "__main__":
    main()
