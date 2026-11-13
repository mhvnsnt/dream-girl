# FLA tooling — Dream Girl cutout + bank

Wired in 2026-11-12 (FLA tooling lane, owner order 22:12 CT). The tools that
cut clean FLA-style pieces along outlines from the show's sheets, and the
tools that author real `.fla` rigs from those pieces.

## THE HONEST ADOBE NOTE — read this first

**Adobe Animate and Adobe Illustrator are NOT installed on this VM, and
they cannot be installed natively.** They are Windows/macOS only; Adobe
ships no Linux build and no Linux download. Creative Cloud is $20.99/mo
and the owner's CC access is not established — do not ask for credentials,
do not buy anything.

What this lane wired up instead, and what each piece can / cannot do
versus the Adobe original:

| Job | Adobe original | What is wired up here | Can / cannot vs Adobe |
|---|---|---|---|
| Vector outline cutting (Illustrator's job) | Illustrator (Win/Mac) | **Inkscape 1.2.2** (`/usr/bin/inkscape`, apt) + **potrace 1.16** (the trace engine inside Inkscape's Trace Bitmap) | CAN: open a sheet, trace a real outline to a vector path, clip art to the path, export SVG + PNG with real RGBA alpha. CANNOT: open/edit `.ai` files natively, or match Illustrator's Live Trace presets one-for-one. SVG is the interchange format. |
| Real Illustrator on Linux | — | **Neutron** (patched Wine + DXVK + vkd3d-proton, `tooling/neutron/`) — see `neutron/README.md` | Illustrator is Beta "installs and runs" on Neutron's current board. The runtime is NOT yet installed here (needs 32-bit glibc, installing now) and launching Illustrator still needs the owner's Adobe sign-in + subscription, which is not established. NOT claimed as working until it is actually launched and tested. |
| Animation / puppet timeline (Animate's job) | Animate (Win/Mac) | **Tahoma2D 1.6.3** — wired up by the Tahoma2D lane (`~/workspace/_tahoma2d-wirein-20261112/`, branch `tools/tahoma2d`); **Pencil2D** as backup (not yet installed) | CAN: cutout puppet rigs, timeline, onion skin, frame export — the Animate job, natively on Linux. CANNOT: open/edit `.fla` files. |
| Real Animate on Linux | — | Neutron's current board says Animate Beta "runs: canvas, panels and playback all work" — but the @TheLinuxEXP CC 2026 table marked it NOT WORKING. Both are recorded; the board is the newer source. Either way it needs the owner's CC sign-in, so it is NOT claimed as working here. | — |
| `.fla` authoring / SWF bridge | Animate | **JPEXS ffdec 26.4.0 + Temurin OpenJDK 21.0.13+9** (reused from the Animate wire-in lane, `~/workspace/_adobe-animate-wirein-20261112/tools/`) + **XFL direct authoring** (`build_fla.py` / `validate_fla.py`) | CAN: read SWF, export SWF→FLA/XFL, author real `.fla` (XFL ZIP) directly and validate it. CANNOT: open a `.fla` as a live editable project — only Animate does that. Animate-open verification of our `.fla` is still owed. |
| Toon Boom Harmony | Harmony 27 | **NOT installed — corrected record:** Harmony 27 DOES have a Linux version (official Toon Boom docs: CentOS Stream 9 + Rocky Linux 9.5; Harmony 25: CentOS Stream 9 + Rocky Linux 9.4). "May not run or work properly on other distributions." The block was never the platform — it is the LICENSE (subscription-only + internet activation). This VM is Ubuntu 24.04, NOT a supported Harmony distro, so on THIS VM Harmony is doubly blocked: wrong distro + license. A Rocky/CentOS machine would clear the distro half only. | — |

## What is installed on this VM (verified)

- **Inkscape 1.2.2** (b0a8486541, 2022-12-01) — `/usr/bin/inkscape`,
  package `1.2.2-2ubuntu12` (Ubuntu 24.04 noble universe). Installed by apt
  2026-11-12. Note: noble ships 1.2.2; current upstream is 1.4.4
  (2026-05-06) — the AppImage would give 1.4.4, but inkscape.org was
  returning 502 on 2026-11-12, so apt 1.2.2 is what is wired up. Re-try
  the AppImage when inkscape.org recovers (see `install_inkscape.sh`).
- **potrace 1.16** — `/usr/bin/potrace`. The bitmap-to-vector tracer that
  Inkscape's Trace Bitmap dialog runs internally. Inkscape 1.2.2 exposes
  NO trace action on its CLI (`inkscape --action-list` has no trace
  entry), so headless tracing calls potrace directly and Inkscape does
  the clip + export. Same engine, honest split.
- **cabextract** — `/usr/bin/cabextract` (Neutron prereq).
- **Neutron CLI v1.0.0-beta.41 + Mud Hut v0.3.10** — `tooling/neutron/`
  (SHA-256 verified against the published SHA256SUMS). Runtime install
  pending 32-bit glibc — see `neutron/README.md`.
- **ffdec 26.4.0 + Temurin JDK 21.0.13+9** — reused, not re-installed,
  in `~/workspace/_adobe-animate-wirein-20261112/tools/`.

### Install-note: the libpoppler fix (2026-11-12)

`apt-get install inkscape` first failed: `libpoppler-glib8t64`
(archive 24.02.0-1ubuntu9.11) needs `libpoppler134 (=
24.02.0-1ubuntu9.11)`, but the VM image carries `libpoppler134` +
`poppler-utils` at `24.02.0-1ubuntu9.11+hatch2` (a Hatch rebuild, in no
repo). Fix: both hatch2 packages were backed up with `dpkg-repack`
into `tooling/apt-backup/` (reversible with `dpkg -i` on those files),
then downgraded to the archive 24.02.0-1ubuntu9.11. LibreOffice's dep
on libpoppler134 is unversioned, so the downgrade does not break it.
If Inkscape ever needs reinstalling on a fresh VM image with the same
skew, run `install_inkscape.sh` — it documents this step.

## PROOF the cut works (own-eyes, measured)

Script: `tooling/proof/cut_quezada_head.py`. Input: the real sheet
`~/workspace/dream-girl/designs/cast-showcase-v13.png` (1240x1754 RGB).
Target: Quezada's head + raised arm + blue flame + shoulders
(crop 50,240–330,500 → 280x260).

1. Silhouette mask by colour distance from the sheet's pink background
   (a palette of pink-ray colours sampled from the crop border, nearest
   neighbour via cKDTree — one median pink does NOT work, the rays vary).
   Mask: 51.6% figure, bbox x 0–266 y 80–259.
2. Trace the mask outline with potrace → real SVG vector path
   (1141 chars of path data; the traced group keeps potrace's
   y-flip transform so the outline lands on the art).
3. Inkscape: the traced path becomes the `clipPath`; the cropped art is
   clipped to it; export SVG + PNG via the Inkscape CLI.

Outputs in `tooling/proof/`:
- `quezada_head_cut.svg` (1,652 B) — vector outline (`clipPath`) + clipped art.
- `quezada_head_cut.png` (266x180, RGBA, trimmed to drawing) and
  `quezada_head_cut_full.png` (280x260, RGBA, full crop canvas).
- `quezada_head_proof.png` — the cut on white (left) and on a
  checkerboard (right): transparency is real, not white paint.
- `quezada_head_crop.png`, `quezada_head_mask.png`,
  `quezada_head_outline.svg` (potrace path), `quezada_head_mask.pbm`.

Measured on the full-canvas export (PIL probe): mode RGBA, alpha
min 0 / max 255, corners TL 0 / TR 0 / BL 255 / BR 0, 48.0% fully
transparent / 51.2% fully opaque. Own-eyes: head, dreads, raised hand,
blue flame and black tee read cleanly; pink background is gone around
the outline. Two honest blemishes: a small pink sliver survives at the
top-right edge (heart detail) and a tiny pink triangle at the top-left
— mask-threshold edge artifacts, not a toolchain failure. The bottom
edge is flat by design (shoulders cut at the crop line).

### Two wrong turns, recorded so the next lane does not repeat them

1. **First target was Terico (full figure) — rejected.** His plaid
   shirt is drawn with a PINK wash, colour-identical to the sheet's
   pink background rays, so no colour-distance mask can separate shirt
   from background (first mask came out 81% "figure"). Pink-washed
   pieces need hand-guided paths, not auto-masking. Quezada was picked
   because black tee/dreads + blue flame + tan skin are all far from pink.
2. **PBM inversion.** PIL '1'-mode maps 255→white/paper and 0→black/ink,
   so saving the mask directly made potrace trace the BACKGROUND (the
   first export showed pink at the top and the figure transparent).
   The script inverts the mask before saving the PBM. If a future cut
   looks inside-out, check this first.

## HOW TO — cut a piece along an outline (GUI + headless)

### In Inkscape (GUI, on any machine with a display)

1. Open the sheet: `inkscape designs/cast-showcase-v13.png`
   (or File > Open). The sheet lands as an embedded image.
2. Trace the outline: select the image, Path > Trace Bitmap. Use
   "Brightness cutoff" (or "Edge detection" for line art), one scan,
   "Remove background" checked. This runs potrace. The result is a
   vector path sitting exactly on the image.
3. Clean the path: Path > Simplify if it is too dense; delete stray
   speck paths (little islands) with the Node tool.
4. Cut: put the traced path over the art, select path + image,
   Object > Clip > Set. The art is now cut to the outline — the
   background outside the path is gone.
5. Export: File > Export PNG Image. Set the area to "Selection" or
   "Drawing", and confirm the background is transparent (no background
   colour set). Save the `.svg` too — the SVG is the piece (vector
   outline + clipped art), the PNG is the render.

### Headless (this VM, no display) — the proven script

```sh
cd ~/workspace/_fla-cutout-bank-20261112/tooling/proof
python3 cut_quezada_head.py   # change CROP + palette for another figure
```

For a new figure: change `CROP` to the figure's box on the sheet,
re-run, and own-eyes-check the `*_proof.png` (checkerboard must show
through everywhere the background was). If the figure's colours are
close to the pink background (Terico's pink-washed shirt), auto-masking
will fail — draw the outline path by hand in Inkscape instead and use
it as the `clipPath`.

### Inkscape CLI basics (1.2.2)

```sh
inkscape --version
inkscape in.svg --export-filename=out.png --export-area-drawing   # trimmed
inkscape in.svg --export-filename=out.png --export-area-page      # full canvas
inkscape in.svg --export-filename=out.svg --export-plain-svg      # clean SVG
```

## HOW TO — use the FLA side (ffdec + XFL)

Full docs: `~/workspace/_adobe-animate-wirein-20261112/README.md`
(also staged under `tools/fla/` on branch `tools/adobe-animate-fla`).
Short version:

```sh
export JAVA_HOME=~/workspace/_adobe-animate-wirein-20261112/tools/jdk-21.0.13+9
export PATH="$JAVA_HOME/bin:$PATH"
java -jar ~/workspace/_adobe-animate-wirein-20261112/tools/ffdec/ffdec-cli.jar -help
# SWF -> real .fla:
java -jar ~/workspace/_adobe-animate-wirein-20261112/tools/ffdec/ffdec-cli.jar \
  -export fla <outdir> <file.swf>
# Rebuild + re-validate the Quezada rig (XFL direct authoring):
cd ~/workspace/_adobe-animate-wirein-20261112
python3 build_fla.py && python3 validate_fla.py   # expect: 0 errors
```

Re-verified 2026-11-12 by this lane: `validate_fla.py` re-ran clean
(0 errors, 0 warnings, IoU 0.6086); `build_fla.py` re-ran in a scratch
copy to a byte-identical-size `.fla` (9,792,843 B, 47 symbols, 42
media) — the staged rig was NOT touched (sha256 `4ea0ff95...` intact).
ffdec does NOT open a `.fla` as a project (a bare `.fla` argument falls
through to a GUI launch, which fails headless) — the `.fla` is verified
by XFL ZIP inspection + `validate_fla.py`.

## Files in this tooling dir

- `CHECKPOINT.md` — this lane's checkpoint log.
- `install_inkscape.sh` — install script (apt → AppImage → flatpak).
- `README.md` — this file.
- `proof/cut_quezada_head.py` — the proof-cut script.
- `proof/quezada_head_*` — the proof outputs (SVG + RGBA PNGs + mask + proof).
- `proof/build-test/` — scratch rebuild of the Quezada `.fla` (proof that
  `build_fla.py` still runs; the rig itself was not touched).
- `apt-backup/` — dpkg-repack backups of the hatch2 libpoppler packages.
- `neutron/` — Neutron CLI + Mud Hut + `README.md` (the real-Adobe route).
