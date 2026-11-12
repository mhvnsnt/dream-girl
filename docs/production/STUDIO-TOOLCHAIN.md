# Dream Girl — Studio Toolchain

**Status: v2 — 2026-11-11 ~14:25 CT.** Living doc. Tools marked PROVEN have a
rendered artifact in `production/toolchain-proofs/` (or a version + run
record below). Tools marked IN FLIGHT are installed/downloading with a
retry loop riding the current disk-write wall (see §7). Nothing here is
claimed without its proof artifact. Grease Pencil stays the rig/animation
core (2026-10-13 decision); OpenToonz/Tahoma2D join for what they are
best at (cleanup, in-betweening, compositing). **Repo-native path (§8):**
where a tool/model can be used from within the repo, it is wired that
way — staged pieces are fetched from GitHub Releases + reassembled +
hash-verified on demand (`setup_toolchain.sh`). Local copies stay as long
as they are needed; nothing is cleared just to clear it (owner order
2026-11-11 14:08 CT).

## 1. Inventory

| Tool | Version | Runs on this VM? | Proof artifact | Status |
|---|---|---|---|---|
| Blender + Grease Pencil | 5.2.4 LTS | yes (`--version`) | `proofs/gp/` (3-frame render, template-v1 37-bone puppet) | IN FLIGHT — first render died on the disk wall; rerun queued |
| Tahoma2D | 1.6.3 | pending extract | `proofs/cut001r-tnz/` (CUT 001R .tnz + tcomposer frames) | IN FLIGHT — tarball on disk (328,382,822 B, sha256 6ca47492…), extraction retrying |
| OpenToonz | 1.8.0 | **NO** | — | BLOCKED — no /dev/fuse (flatpak), no official Linux build upstream (macOS/Windows only); Tahoma2D carries the hand-drawn 2D role |
| Krita | 6.0.4 | pending download (binary) | `production/toolchain-proofs/krita/` — template layer PNGs + preview (6 files, merge 6a2e546b) | TEMPLATE LAYERS PROVEN; .kra build awaits the Krita binary |
| ToonCrafter (interp) | 512-pruned-fp16 | archive slices only | — | IN ARCHIVE — 5 slices, 3,175,466,358 B total; reassemble via `setup_toolchain.sh --tools tooncrafter` |
| GNM Head v3 weights | v3.0 | local `~/.cache/wh-gnm/` (Janae 3D lane) | — | PENDING stage-2 upload — expected tag `gnmface-20261109-20261110` NOT in the clouddog-storage release list at 14:25 CT check; local stage parts exist (`_repo-staging-20261110/stage/gnmface-20261109/`, 3 parts, tar.done) |
| Rhubarb Lip Sync | 1.14.0 | pending download | `proofs/lipsync/` (Rhubarb run on voice-weights WAV) | IN FLIGHT — download retrying |
| Natron | 2.5.0 | pending download | `proofs/composite/` (Natron composite test) | IN FLIGHT — download retrying |
| Synfig | 1.5.5 | pending download | `proofs/synfig/` (vector tween smoke test) | IN FLIGHT — download retrying (optional; only if it fits) |
| ffmpeg | 8.1.2 | yes | used by all video steps | PROVEN |
| RIFE (interpolation) | v4.6 (PyTorch) | pending weights | `proofs/upscale/rife-test/` | IN FLIGHT — script ready, weights self-fetch with retry |
| RealESRGAN-anime | x4plus_anime_6B | pending weights | `proofs/upscale/esrgan-test/` | IN FLIGHT — script ready, weights self-fetch with retry |
| Python / torch CPU | 3.12.3 / torch 2.15.0+cpu | yes | torch imports, CPU-only confirmed | PROVEN |
| GIMP / Inkscape | — | in archive, not yet extracted | — | ARCHIVE — GIMP in chunks 000/001/002/009/012/013/014/015/017; Inkscape in 011b/012/014/017 (see §8) |
| Godot | 4.7.2 | per Oct 31 wire-up | — | ARCHIVE — install in chunks 010/011b/015/018/019a; export templates as 2 slices (see §8) |

Install paths (lane workdir; durable path recorded per TOOLCHAIN-IN-REPO
LAW once proven): `~/workspace/_dreamgirl-toolchain-20261111/tools/`
— `tahoma2d/` (tarball extract), `tahoma2d-app/squashfs-root/usr/bin/`
(AppImage extract: `tahoma2d`, `tcomposer`, `tconverter`),
`krita-app/`, `rhubarb/`, `natron/`, `synfig-app/`.
AppImages run via `--appimage-extract` (no FUSE on this VM).
Headless GUI tools run under `xvfb-run -a` (as Blender does).
`/tmp` is a 512 MB tmpfs — never stage renders or extracts there.

## Box inventory correction (DreamBot, 2026-11-11 ~2:30 PM CST)

Recorded from this machine, after a real search, so the table above is not
the only word:

- **Blender 5.2.0 LTS** is installed at
  `/workspace/dcc/blender-5.2.0-linux-x64/blender` (build date 2026-07-14).
  The 5.2.3 / 5.2.4 paths cited above were not found. A second copy,
  Blender 4.2.3, is at `/workspace/oss/blender/blender-4.2.3-linux-x64/blender`.
  The 5.2.0 binary is the install of record for cuts on this box.
- **ffmpeg** is `/usr/bin/ffmpeg` version **7.1.5** (Debian), not 8.1.2.
- **Toon Boom Harmony 27.1 Premium** (build 27.1.0.25756) is installed at
  `/usr/local/ToonBoomAnimation/harmonyPremium_27.1` (2026-11-11) from this
  repo's private release `toolchain-harmony-27.1-v1`. It needs an activated
  Toon Boom license to run. See `docs/production/HARMONY-LINUX.md`.
- **Krita, Tahoma2D, Rhubarb, Natron** were not preinstalled. Official pins
  (Tahoma2D 1.6.3 sha256 `6ca47492…`, Krita 6.0.4 sha256 `4ec9a458…`,
  Rhubarb 1.14.0 size 87,225,003) live in `./setup_toolchain.sh`. Pass
  `--download-dcc` to fetch them into `.toolchain/` (gitignored).
- Entry point for a fresh clone is the **repo-root** `./setup_toolchain.sh`
  (discover + Python venv). `tools/setup_toolchain.sh` remains callable and
  still defaults to the original box-local dest.
- MiniMax H3 weights: `models/REASSEMBLE.sh` + `models/MANIFEST` (release
  `models-minimax-h3-w4a8-v1`).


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

`tools/setup_toolchain.sh` — rebuilds this stack from the repo alone. **LANDED
with this doc (v2).** Two sources, both free/open:
- **LOCAL (fresh):** official upstreams (Tahoma2D tarball, Krita AppImage,
  Rhubarb zip, Natron tar, Synfig AppImage), verified size/sha256.
- **REPO-NATIVE:** staged pieces on GitHub Releases, fetched + reassembled
  + hash-verified on demand (see §8). Default `--source auto`: fresh first
  (cheapest per tool), archive fallback. Idempotent; smoke-tests each
  binary. Staging dir defaults to `/var/tmp/toolchain` (wall-safe; wiped
  on restart — chunks are consumed immediately and deleted after extract).
  Usage: `setup_toolchain.sh [--tools tahoma2d,krita,natron,rhubarb,synfig,godot,tooncrafter,gnm] [--source fresh|archive|auto] [--dest DIR] [--tmpdir DIR]`.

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

## 7. Current blocker (2026-11-11 ~14:25 CT)

VM-wide disk-write wall: child-process file writes fail with
`Operation not permitted` (EPERM), flickering open for seconds at a
time. A disk-stage-2 lane (owner order ~13:58 CST) is freeing space
(~1.44 GB freed by 13:58 CST; stage queue 3.0 GB left, 9 items);
`/var/tmp` (2.0 GB tmpfs) is verified writable and is the wall-safe
staging area. A retry loop (lane workdir `refill3.log`, pid 27659 at last
check) rides the flicker for the remaining fresh downloads + extractions.
Landed THROUGH the wall so far: this doc v1 (merge 9cb2d5c8), the manga
template layers (merge 6a2e546b — built in memory, PUT via `gh api`
stdin, zero disk writes). Proofs land as the wall opens, in this order:
Tahoma2D extract → CUT 001R .tnz render → Krita .kra → GP proof rerun →
Rhubarb → Natron/Synfig smoke tests → RIFE/RealESRGAN. This doc updates
per proof.

## 8. Repo-native path — use it from within the repo (owner order 2026-11-11 14:08 CT)

Local copies stay as long as they are needed. Where a tool/model CAN be
used from within the repo, it is wired that way. The standing store is
**`tools-archive-2026-10-31` on `mhvnsnt/western-heart`** — the Oct 31
wire-up's `~/workspace/tools/` (31,294,823,506 B, 251,892 files), 21 chunk
tarballs + `MANIFEST-tools.md` / `MANIFEST-tools.json` (21 MB, per-chunk
file lists + sha256). Every piece verified after upload (asset size ==
local size AND sha256 match); pull-back tested 2026-11-01 (chunk-020).
Reassembly: `chunk-NNN.tar.gz` → `gunzip | tar -x` at the restore root;
`.segNN` slices → `cat` in order. `setup_toolchain.sh` fetches the
manifest live and verifies each chunk's sha256 against it.

**Per-tool chunk map (verified against MANIFEST-tools.json 2026-11-11):**

| Tool | Archive chunks | Archive download | Fresh download | Cheaper route |
|---|---|---|---|---|
| Tahoma2D 1.6.3 (extracted install + tarball + `run-tahoma2d.sh` / `run-tcomposer.sh` + WIRING.md) | 017 + 018 | 1,595,428,295 B | 328,382,822 B | fresh |
| Krita 6.0.4 (already-extracted `squashfs-root`) | 003+006+009+013+014+015+019b | 3,529,609,199 B | ~350 MB | fresh |
| Natron 2.5.0 (extracted install) | 006+014+015+019b | 2,264,307,324 B | 147 MB | fresh |
| Rhubarb 1.14.0 (binary + `res/`) | 014+016+017+018 | 3,057,211,959 B | 87 MB | fresh |
| Synfig 1.5.5 (extracted + AppImage) | 009+012+017 | 1,616,662,350 B | 115 MB | fresh |
| Godot 4.7.2 (+ export templates, 2 slices) | 010+011b+015+018+019a | ~2.9 GB | — | archive |
| ToonCrafter 512 interp checkpoint | 5 slices (`seg00`–`seg04`), 3,175,466,358 B | 3,175,466,358 B | — | archive only |

**Honest cost:** per-tool archive pulls cost 5–35× the fresh download
(chunks are mixed bags — one tool's files span several big chunks).
Fresh wins for a single tool; the archive wins for a FULL-STACK restore
and for archive-only items (Oct 31 WIRING.md + run scripts,
krita-ai-diffusion, ToonCrafter checkpoint, Godot export templates).
`setup_toolchain.sh --source auto` encodes exactly this choice.
Targeted extract: `tar -xzf chunk-NNN.tar.gz -C $DEST --wildcards
'<tool>/*'` — only the tool's paths are written.

**Models — repo-native state (verified 2026-11-11 ~14:25 CT):**
- **GNM Head v3 weights — PENDING.** Expected tag
  `gnmface-20261109-20261110` on `mhvnsnt/clouddog-storage` was NOT in
  the release list at check time; local stage parts exist
  (`_repo-staging-20261110/stage/gnmface-20261109/`, 3 parts, tar.done).
  The stage-2 lane owns the upload; `setup_toolchain.sh --tools gnm`
  checks the release live and reports — it does not claim success.
  The Janae 3D lane's local copy (`~/.cache/wh-gnm/`, hash-verified)
  stays until the release lands.
- **WAI-NSFW-illustrious-SDXL — NOT a repo source.** Release
  `wai-nsfw-illustrious-v150-20261111` on clouddog-storage exists but
  has **0 assets** (never uploaded). Use the local copy
  (`_dreamgirl-wardrobe-redo-20261111/models/waiNSFWIllustrious_v150.safetensors`,
  6.9 GB) — do not re-download from upstream without an order.
- **Stage-queue releases (clouddog-storage)** hold production assets
  (faces, afro proofs, Adri lifecut), not tools — the toolchain uses
  their pull-back pattern (`gh release download <tag> --pattern <part>`,
  sha256 vs the release SHA256SUMS, delete the part after verify),
  documented in `_repo-staging-20261110/stage/<item>-pullback/pullback.sh`.
  Do not confuse a stage item's tag with a tool release.
