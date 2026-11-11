# Dream Girl — Studio Toolchain

**Status: v1 — 2026-11-11 ~14:10 CT.** Living doc. Tools marked PROVEN have a
rendered artifact in `production/toolchain-proofs/` (or a version + run
record below). Tools marked IN FLIGHT are installed/downloading with a
retry loop riding the current disk-write wall (see §7). Nothing here is
claimed without its proof artifact. Grease Pencil stays the rig/animation
core (2026-10-13 decision); OpenToonz/Tahoma2D join for what they are
best at (cleanup, in-betweening, compositing).

## 1. Inventory

| Tool | Version | Runs on this VM? | Proof artifact | Status |
|---|---|---|---|---|
| Blender + Grease Pencil | 5.2.4 LTS | yes (`--version`) | `proofs/gp/` (3-frame render, template-v1 37-bone puppet) | IN FLIGHT — first render died on the disk wall; rerun queued |
| Tahoma2D | 1.6.3 | pending extract | `proofs/cut001r-tnz/` (CUT 001R .tnz + tcomposer frames) | IN FLIGHT — tarball on disk (328,382,822 B, sha256 6ca47492…), extraction retrying |
| OpenToonz | 1.8.0 | **NO** | — | BLOCKED — no /dev/fuse (flatpak), no official Linux build upstream (macOS/Windows only); Tahoma2D carries the hand-drawn 2D role |
| Krita | 6.0.4 | pending download | `proofs/krita/` (manga page template .kra + preview) | IN FLIGHT — correct URL `krita-6.0.4-x86_64.AppImage` (capital A/I); download retrying |
| Rhubarb Lip Sync | 1.14.0 | pending download | `proofs/lipsync/` (Rhubarb run on voice-weights WAV) | IN FLIGHT — download retrying |
| Natron | 2.5.0 | pending download | `proofs/composite/` (Natron composite test) | IN FLIGHT — download retrying |
| Synfig | 1.5.5 | pending download | `proofs/synfig/` (vector tween smoke test) | IN FLIGHT — download retrying (optional; only if it fits) |
| ffmpeg | 8.1.2 | yes | used by all video steps | PROVEN |
| RIFE (interpolation) | v4.6 (PyTorch) | pending weights | `proofs/upscale/rife-test/` | IN FLIGHT — script ready, weights self-fetch with retry |
| RealESRGAN-anime | x4plus_anime_6B | pending weights | `proofs/upscale/esrgan-test/` | IN FLIGHT — script ready, weights self-fetch with retry |
| Python / torch CPU | 3.12.3 / torch 2.15.0+cpu | yes | torch imports, CPU-only confirmed | PROVEN |
| GIMP / Inkscape | — | not yet verified | — | TODO — inventory still owed |
| Godot | 4.7.2 | per Oct 31 wire-up | — | TODO — re-verify binary runs (Oct 31 record) |

Install paths (lane workdir; durable path recorded per TOOLCHAIN-IN-REPO
LAW once proven): `~/workspace/_dreamgirl-toolchain-20261111/tools/`
— `tahoma2d/` (tarball extract), `tahoma2d-app/squashfs-root/usr/bin/`
(AppImage extract: `tahoma2d`, `tcomposer`, `tconverter`),
`krita-app/`, `rhubarb/`, `natron/`, `synfig-app/`.
AppImages run via `--appimage-extract` (no FUSE on this VM).
Headless GUI tools run under `xvfb-run -a` (as Blender does).
`/tmp` is a 512 MB tmpfs — never stage renders or extracts there.

## 2. What each tool does in OUR pipeline

- **Blender Grease Pencil (core):** puppet rigs (37-bone template-v1),
  key drawings, 3D camera/lighting/compositing in one file, EEVEE
  render. `rig/template-v1` is the rig of record; never rebuild it.
- **Tahoma2D:** GTS-style line cleanup, in-betweening, timesheet/xsheet,
  scene assembly (`.tnz`), headless render via `tcomposer`
  (absolute scene path required). CUT 001R scene proof:
  `proofs/cut001r-tnz/build_cut001r_scene.py` (donor SPEC T-1 generator
  + real approved figure levels + weight-shift/breath keyframes).
- **Krita:** manga page template (A4 300 dpi, 6-panel grid, B&W-over-pink
  palette, lettering + diary-marginalia layers), page assembly +
  lettering. Template builder: `proofs/krita/template_png.py` (layer
  PNGs + preview) + `proofs/krita/build_manga_template_krita.py`
  (Krita Python API → real `.kra`).
- **Rhubarb:** lip sync from voice-weights WAVs (`.tsv` mouth shapes) —
  feeds the Grease Pencil mouth library (10 Preston Blair drawings).
- **Natron:** node compositing (bg plates, multiplane, fx layers) where
  the Blender compositor is not the better fit; Blender compositor
  stays the default for puppet cuts.
- **Synfig:** vector tweening for simple motion graphics / logo moves —
  optional; drops honestly if it does not fit a live cut.
- **RIFE:** frame interpolation on rendered cuts (24 fps → smoother
  motion where the cut calls for it).
- **RealESRGAN-anime:** 2x upscale of line art / rendered frames.
- **ffmpeg:** assembly, encoding, `minterpolate` fallback when RIFE
  cannot run (fallback, never presented as RIFE).

## 3. Pipeline routing (live consumers)

- **Manga pages:** drawn (Horde/built-in per the manga lane's brief) →
  cleaned in Tahoma2D (GTS-style line cleanup) → assembled + lettered
  in Krita (template above) → landed by the manga lane.
  Consumer: manga board lane (EP1 Part 1 pages; Act 3 resumed 13:46 CT).
- **Animation cuts:** Grease Pencil puppet + key drawings →
  Tahoma2D cleanup/in-between/composite (`.tnz` scene) → Blender
  compositor for the final composite where it fits better (puppet cuts
  stay in Blender; hand-drawn in-between passes go through Tahoma2D).
  Consumer: CUT 001R recovery lane (puppet pieces) + integration lane.
- **Lip sync:** voice-weights lane's WAVs → Rhubarb → mouth-shape TSV →
  Grease Pencil mouth library. Consumer: voice-weights lane.
- **Upscale/interpolation:** real rendered frames → RIFE / RealESRGAN-anime
  → back into the cut. Consumer: any cut lane with rendered frames.
- **Compositing:** Natron for multiplane bg/fx stacks; Blender compositor
  for puppet cuts. Consumer: integration lane.

A tool with no live consumer is not "wired up" — every tool above names
one. Handoffs (working command + path) are delivered to each lane's
checkpoint when its tool's proof lands.

## 4. Stand-up script

`setup_toolchain.sh` — rebuilds this stack from the repo alone
(downloads from the official URLs in §1, verifies sizes/sha256, extracts
AppImages, smoke-tests each binary). **Pending:** lands with the first
full proof set; until then the lane workdir + this doc are the record.

## 5. Proof commands (verified patterns)

- Blender GP proof: `xvfb-run -a env -u PYTHONPATH <blender-5.2.4> -b
  <blend> --python proofs/gp_proof.py` (3 frames; EEVEE llvmpipe is
  minutes/frame — budget accordingly).
- Tahoma2D render: `xvfb-run -a <tools>/tahoma2d-app/squashfs-root/usr/bin/tcomposer
  <ABSOLUTE scene.tnz> -frame N -o <out.png>` (SystemVar.ini with
  TAHOMA2DROOT must exist at `~/.config/Tahoma2D/`).
- Krita template: run `build_manga_template_krita.py` in Krita's Scripter
  (Tools → Scripts → Scripter); CLI headless route TBD at proof time.
- Rhubarb: `<tools>/rhubarb/rhubarb -f tsv <wav> -o <out.tsv>`.
- RIFE/RealESRGAN: `.venv-ai/bin/python proofs/upscale/rife_esrgan_test.py`
  (weights self-fetch; needs network + disk).

## 6. What could NOT be made to run

- **OpenToonz 1.8.0 — BLOCKED, 3 ways confirmed 2026-11-11:** flatpak
  binary absent + `/dev/fuse` absent; raw flatpak-tree binaries segfault
  under xvfb-run (with full LD_LIBRARY_PATH) and again with
  QT_QPA_PLATFORM=offscreen; no official Linux build exists upstream.
  Next route: none on this VM — Tahoma2D (same codebase family) carries
  the role. A Qt5 source build is out of scope (hours, dev deps).
- **Local SDXL floor — NOT runnable as-is:** model file exists (6.9 GB)
  but this VM has no torch GPU and no local torch at check time
  (torch CPU exists in the lane venv, but the floor needs its own
  diffusers setup). Horde remains the working generation route.

## 7. Current blocker (2026-11-11 ~14:10 CT)

VM-wide disk-write wall: child-process file writes fail with
`Operation not permitted` (EPERM), flickering open for seconds at a
time. A disk-stage-2 lane (owner order ~13:58 CST) is freeing space;
a retry loop (lane workdir `refill3.log`, pid 27659 at last check)
rides the flicker for the remaining downloads + extractions. Proofs
land as the wall opens, in this order: Tahoma2D extract → CUT 001R
.tnz render → Krita template → GP proof rerun → Rhubarb → Natron/Synfig
smoke tests → RIFE/RealESRGAN. This doc updates per proof.
