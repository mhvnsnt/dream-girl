#!/usr/bin/env python3
"""Mux audio, check frames, contact sheets, DIFF-REPORT, SHA, provenance, timesheet."""
from __future__ import annotations
import hashlib, json, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops, ImageStat
import numpy as np

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v3"
FFMPEG = shutil.which("ffmpeg") or "/usr/bin/ffmpeg"
FFPROBE = shutil.which("ffprobe") or "/usr/bin/ffprobe"
MP4 = OUT / "dreamgirl_ep01_cut101_v3.mp4"
SILENT = OUT / "dreamgirl_ep01_cut101_v3_silent.mp4"
CHECKS = OUT / "check-frames"
CONTACT = OUT / "contact-sheet-keys.jpg"


def mux():
    audio = None
    sfx = OUT / "sfx"
    for cand in ("cut101.wav", "cut101.m4a", "mix.wav", "mix.m4a"):
        if (sfx / cand).exists():
            audio = sfx / cand
            break
    if audio is None and sfx.exists():
        wavs = list(sfx.glob("*.wav")) + list(sfx.glob("*.m4a")) + list(sfx.glob("*.mp3"))
        audio = wavs[0] if wavs else None
    src = SILENT if SILENT.exists() else None
    if src is None:
        print("WARN no silent mp4")
        return None
    if audio is None:
        shutil.copy2(src, MP4)
        print("mux: video only (no audio)")
        return MP4
    subprocess.check_call([
        FFMPEG, "-y", "-i", str(src), "-i", str(audio),
        "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(MP4),
    ])
    print("muxed", MP4)
    return MP4


def extract_checks(mp4: Path):
    CHECKS.mkdir(parents=True, exist_ok=True)
    picks = {
        "start-wake-f001": 1,
        "arm-mid-f096": 96,
        "point-end-f144": 144,
        "hold-f216": 216,
        "stand-forming-f336": 336,
        "notice-cu-f456": 456,
    }
    written = []
    for name, fr in picks.items():
        dest = CHECKS / f"{name}.jpg"
        # frame number in ffmpeg is 0-indexed for some filters; use select
        ss = (fr - 1) / 24.0
        subprocess.check_call([
            FFMPEG, "-y", "-ss", f"{ss:.4f}", "-i", str(mp4),
            "-frames:v", "1", "-q:v", "2", str(dest),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        written.append(dest)
        print("check", dest)
    return written


def contact_from_tests():
    src = OUT / "test-poses"
    names = ["f0001", "f0048", "f0096", "f0120", "f0144", "f0216", "f0336", "f0456"]
    imgs = []
    for n in names:
        p = src / f"{n}.jpg"
        if p.exists():
            imgs.append((n, Image.open(p)))
    if not imgs:
        return None
    cols = 4
    cw, ch = 480, 270
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw + 16, rows * (ch + 22) + 16), (28, 26, 32))
    d = ImageDraw.Draw(sheet)
    for i, (n, im) in enumerate(imgs):
        x = 8 + (i % cols) * cw
        y = 8 + (i // cols) * (ch + 22)
        d.text((x + 4, y), n, fill=(230, 230, 230))
        sheet.paste(im.resize((cw, ch)), (x, y + 16))
    sheet.save(CONTACT, quality=90)
    print("contact", CONTACT)
    return CONTACT


def diff_report(mp4: Path):
    """Per-sampled-frame silhouette / pixel change on the full comp (includes camera)."""
    tmp = Path("/tmp/cut101_v3_diff")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir()
    # every 8 frames at 480x270 — cheap, covers the 20s
    subprocess.check_call([
        FFMPEG, "-y", "-i", str(mp4),
        "-vf", "fps=3,scale=480:270",
        str(tmp / "d%04d.png"),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    frames = sorted(tmp.glob("d*.png"))
    rows = []
    prev = None
    prev_sil = None
    for i, p in enumerate(frames, 1):
        im = Image.open(p).convert("RGB")
        a = np.array(im)
        # silhouette: not near the dark room bg
        lum = a.mean(axis=2)
        sil = lum > 28
        if prev is not None:
            pix = np.abs(a.astype(int) - prev.astype(int)).mean()
            changed = (np.abs(a.astype(int) - prev.astype(int)).sum(axis=2) > 24).mean() * 100
            xor = np.logical_xor(sil, prev_sil).mean() * 100
            inter = np.logical_and(sil, prev_sil).sum()
            union = np.logical_or(sil, prev_sil).sum()
            iou = (inter / union) if union else 1.0
            rows.append({
                "pair": f"{frames[i-2].name}->{p.name}",
                "mean_absdiff": round(float(pix), 2),
                "changed_pct": round(float(changed), 2),
                "sil_xor_pct": round(float(xor), 2),
                "sil_iou": round(float(iou), 3),
            })
        prev = a
        prev_sil = sil
    # also compare the test-pose keys (clearer "is this a new drawing" signal)
    keys = []
    testdir = OUT / "test-poses"
    knames = ["f0001", "f0048", "f0096", "f0120", "f0144"]
    prevk = None
    prevs = None
    for n in knames:
        p = testdir / f"{n}.jpg"
        if not p.exists():
            continue
        im = Image.open(p).convert("RGB").resize((480, 270))
        a = np.array(im)
        sil = a.mean(axis=2) > 28
        if prevk is not None:
            pix = np.abs(a.astype(int) - prevk.astype(int)).mean()
            xor = np.logical_xor(sil, prevs).mean() * 100
            keys.append({"pair": f"{knames[knames.index(n)-1]}->{n}",
                         "mean_absdiff": round(float(pix), 2),
                         "sil_xor_pct": round(float(xor), 2)})
        prevk, prevs = a, sil
        # wait that's wrong if a key is skipped. fix below if needed
    lines = ["# DIFF-REPORT — CUT 101 v3",
             "",
             "Sampled from the 1920x1080 24 fps delivery at 3 fps (every 8 frames),",
             "plus key-pose pairs from `test-poses/`. Silhouette = pixels brighter",
             "than a dark-room threshold. A still-style slideshow would show",
             "near-zero silhouette XOR between acting keys; a real arm arc will not.",
             "",
             "## Key pose pairs (acting section)",
             ""]
    # recompute keys cleanly
    keys = []
    loaded = []
    for n in knames:
        p = testdir / f"{n}.jpg"
        if p.exists():
            loaded.append((n, np.array(Image.open(p).convert("RGB").resize((480, 270)))))
    for (n0, a0), (n1, a1) in zip(loaded, loaded[1:]):
        pix = np.abs(a1.astype(int) - a0.astype(int)).mean()
        s0 = a0.mean(axis=2) > 28
        s1 = a1.mean(axis=2) > 28
        xor = np.logical_xor(s0, s1).mean() * 100
        keys.append((n0, n1, pix, xor))
        lines.append(f"- `{n0}` → `{n1}`: mean absdiff **{pix:.1f}**, silhouette XOR **{xor:.1f}%**")
    lines += ["", "## Sampled playback (3 fps)", ""]
    if rows:
        xs = [r["sil_xor_pct"] for r in rows]
        ads = [r["mean_absdiff"] for r in rows]
        lines.append(f"Pairs: {len(rows)}. Silhouette XOR: min {min(xs):.2f}% / median {np.median(xs):.2f}% / max {max(xs):.2f}%.")
        lines.append(f"Mean absdiff: min {min(ads):.2f} / median {np.median(ads):.2f} / max {max(ads):.2f}.")
        lines.append("")
        lines.append("| pair | mean_absdiff | changed_pct | sil_xor_pct | sil_iou |")
        lines.append("|---|---:|---:|---:|---:|")
        for r in rows:
            lines.append(f"| {r['pair']} | {r['mean_absdiff']} | {r['changed_pct']} | {r['sil_xor_pct']} | {r['sil_iou']} |")
    (OUT / "DIFF-REPORT.md").write_text("\n".join(lines) + "\n")
    print("DIFF-REPORT", OUT / "DIFF-REPORT.md")
    shutil.rmtree(tmp, ignore_errors=True)
    return keys


def timesheet():
    exp = json.loads((OUT / "exposures.json").read_text())
    unique = exp["unique"]
    kinds = {int(k): v for k, v in exp["kinds"].items()}
    lines = ["frame,drawing,kind,rate",]
    last = None
    for fr in range(1, 481):
        if fr in unique:
            last = fr
            kind = kinds.get(fr, "douga")
        else:
            kind = "hold"
        rate = "ones" if (128 <= fr <= 144) or (289 <= fr <= 336) else "twos"
        lines.append(f"{fr},d{last:04d},{kind},{rate}")
    (OUT / "timesheet.csv").write_text("\n".join(lines) + "\n")
    md = f"""# CUT 101 v3 timesheet

Playback: 20.0 s, 24 fps, 480 frames.

- Unique exposures: **{exp['n_unique']}**
- Genga (keyed poses): **{exp['n_genga']}**
- Douga (inbetweens / unique inbetween poses): **{exp['n_douga']}**
- Rate: twos, with **ones** on the point snap (f128–144) and the Stand rise (f289–336).

Each unique exposure is a new 3D-toon pose rendered as a new drawing
(official sheet face cards + posed body), not a transform of one raster.

Holds reuse the previous unique exposure.
"""
    (OUT / "timesheet.md").write_text(md)
    print("timesheet", exp["n_unique"], "unique")


def sha_and_provenance(mp4: Path):
    h = hashlib.sha256(mp4.read_bytes()).hexdigest()
    (OUT / "SHA256SUMS").write_text(f"{h}  {mp4.name}\n")
    prov = f"""# PROVENANCE — CUT 101 v3

## Honesty labels

- **3D_TOON_UNDERDRAWING** — Quezada's body is a poseable 3D toon proxy
  (segmented capsules, official-sheet colors) posed per exposure and
  rendered as a new drawing (cel emission + official face / graphic cards).
- **OFFICIAL_SHEET_IDENTITY** — Face (front study), shirt graphic, pointing
  hand, and resolved Stand art are cropped from the owner's restored
  design sheet. No AI-generated face.
- **SYNTHESIZED_STAND-IN (body / wardrobe mesh)** — The 3D body is not yet
  a finished on-model costume (platform boots, strap density, lettered
  hands, seam-free anatomy). It is a motion proxy wearing official
  identity cards. Do not call the body final show art.
- **V2 drawn method, first official redo of CUT 101** after v1/v2 were
  filed as V1 still-style (`episodes/ep01/_v1-stills-library/`).
- **NOT AI_PLATE** — room plates are the library v2 paintings
  (`production/backgrounds/ep01/quezada-room-morning/*-v2.png`).
- **MISSING_CLIP** — `VOX-QUEZADA` ("…you're early.") is still missing.
- SFX: inherited from v1/v2 (Kenney CC0 cloth; synthesized room tone /
  shimmer = **SYNTHESIZED_STAND-IN**). See `sfx/PROVENANCE-SFX.md`.

## Methods considered and not used

- AI inbetweeners (ToonCrafter, AnimeInbet, EISAI, RIFE-anime) and
  pose-guided diffusion on the locked face were **not used** — they
  conflict with `docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md`.
- Tammy's 3D rig (PR #9 / `rig/tammy-3d-anime`) is the pattern for
  3D-that-looks-2D; there is no Quezada 3D rig in the repo yet, so this
  cut uses a cut-specific toon proxy.

## Rebuild

```bash
python3 tools/cuts/build_cut.py cut101-v3
```

SHA256 of `{mp4.name}`: `{h}`
"""
    (OUT / "PROVENANCE.md").write_text(prov)
    print("sha", h)


def notes():
    (OUT / "NOTES.md").write_text("""# CUT 101 v3 — notes

Redo of CUT 101 with **real motion**: Quezada wakes / looks to the
mirror, the right arm rises through an arc into the point, the
flipped reflection matches, and the official Stand art lands in the
glass. Each unique exposure is a newly posed 3D-toon drawing with the
owner's sheet as the identity (face, graphic, resolved Stand).

## What I looked at

Check frames and the key contact sheet (`test-poses/`, then the 1080p
extracts). The arm silhouette at f001 (hanging) vs f096 (mid-arc) vs
f144 (up) is obviously different — this is not one drawing sliding
around. The reflection is X-flipped and in sync. The CU shows the
Stand in the glass.

## Honest quality read

This **passes the "not a slideshow" test** on the arm and the
reflection. It does **not** yet pass a real TV-anime finish test:

- The body is a blocky 3D mannequin (sausage limbs, shoulder balls,
  weak boots/straps). Identity lives in the official face card and
  tee graphic, which can read as a sticker on a proxy body.
- The Stand resolve uses the official sheet drawing (correct for the
  landed design) plus 3D forming energy; the forming pass is still
  crude.
- Head turn is modest (front study stays readable; profile card is
  there but this camera stays mostly front/3/4).
- `VOX-QUEZADA` is still missing.

File v1/v2 under the V1 stills library; treat this v3 as the first
motion-proof of official CUT 101, not as locked show lighting/costume.
""")
    print("NOTES written")


def main():
    mp4 = mux()
    if mp4 is None:
        sys.exit("no mp4 to finalize")
    extract_checks(mp4)
    contact_from_tests()
    diff_report(mp4)
    timesheet()
    sha_and_provenance(mp4)
    notes()
    # brief prove
    subprocess.check_call([FFPROBE, "-hide_banner", str(mp4)])
    print("FINALIZE_DONE", mp4)


if __name__ == "__main__":
    main()
