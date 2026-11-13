# RESEARCH — 2D animation landscape for the Dream Girl pipeline (Lane A)

Date: 2026-11-12 ~23:06–23:20 CT | Repo: mhvnsnt/dream-girl (private) | Base: Tahoma2D 1.6.3, branch `tools/tahoma2d`, commit 4854a70
Author lane: A (research only — no binaries downloaded, nothing written to ~/workspace)

## 0. Baseline read first

Checkpoint read: `/tmp/_tahoma2d-pipeline-20261112/CHECKPOINT.md` (Lane B, 2026-11-12 ~23:06 CT) and
`ROUTING.md` in the same dir. Note: the checkpoint did **not** exist when this lane started (first `ls`
returned "No such file or directory"); Lane B created it minutes later, so this report is written
against Lane B's checkpoint as found at ~23:15 CT.

Baseline (per brief + Lane B checkpoint):
- Wired: Tahoma2D 1.6.3 (Xsheet + pegs + easing, vector + raster levels, Rhubarb Lip Sync 1.13.0
  bundled, headless tcomposer, OpenToonz lineage) · Natron 2.5.0 (satsuei) · Krita 6.0.4 ·
  Blender 5.2.4 (3D only — NOT the intro) · Godot 4.7.2 · MuseScore 4.7.7 + LMMS 1.2.2 +
  Audacity 4.0.2 (sound) · JPEXS ffdec + Temurin JDK (FLA) · Rhubarb 1.13.0 · ffmpeg (assembly/encode).
- Pipeline: storyboard → layout → keyframes (genga) → inbetweening (douga) → cleanup → color →
  compositing/satsuei → editing → sound.
- Standing rules: 2D anime only for the intro (Sailor Moon × Hello Kitty, diary/pink, B&W manga intro);
  **AI frame interpolation is BANNED** — tweening, not interpolation: clean solid drawings, no
  warping/smearing/melting; ≥12 drawings/sec measured from the files; no Blender in the intro.
- DISK QUOTA BLOCKER: every write to ~/workspace fails "Disk quota exceeded" (even as root).
  `df` shows ~29G free on /home/hatch — quota wall, not a full disk. This lane downloaded NOTHING
  and wrote only to /tmp.

## 0b. Verification status — read before trusting any line below

- **LIVE-VERIFIED 2026-11-12** (via browser.search, results in hand): Kdenlive 26.08.3, Shotcut
  26.9.27, DaVinci Resolve Free 21.2, Pencil2D 0.7.2, Synfig Studio 1.5.5/1.4.5.
- **NOT LIVE-VERIFIED — search blocked**: the live searches for Storyboarder, AnimeInbet,
  OpenToonz, Olive and Papagayo all failed with the same local worker error
  (`open output dir spool in /home/hatch/workspace/agents/.../tool-output — Disk quota exceeded`,
  os error 122). The source did not fail; the tool spool on the quota-walled ~/workspace did.
  Per instructions those exact searches were NOT retried. Anything marked **[UNVERIFIED-LIVE]**
  below comes from prior knowledge and **must be re-checked live by the wire-up lane before any
  download** (version, URL, size, sha256). No sha256 in this report is claimed from a live fetch
  unless stated; where no hash was found in search results it is marked **sha256: NOT FOUND —
  fetch at wire-up**.
- **FUSE blocker**: this VM cannot mount FUSE, so no AppImage runs directly. Proven route is
  AppImage-extract (`./file.AppImage --appimage-extract` → `squashfs-root/AppRun`). Every
  AppImage target below is viable ONLY via that route; anything that ships ONLY as Flatpak/Snap
  or a .deb is flagged as such.

## 1. Landscape map — per stage

Legend: **WIRED** = already in the repo, do not duplicate. **GAP** = not wired, candidate.
Licences are logged honestly; licence NEVER gates pulling in. Paid tools are reference only —
never a purchase list, never a "must buy".

### 1.1 UPSTREAM (vertical) — storyboard / writing / layout

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| **Storyboarder** (Wonder Unit) **[UNVERIFIED-LIVE]** | Storyboard panels, timing, shot lists; exports PDF, Final Draft, animatic (Premiere/Avid/ffmpeg). The open-source storyboard standard. | Free / open-source (GitHub wonderunit/storyboarder) | Electron app; Linux builds on GitHub Releases (verify .deb vs AppImage live) | ~100–150 MB (verify live) | **GAP #2** — konte currently lives in docs/storyboard + Krita; nothing authors timed boards |
| Krita storyboard docker | Storyboard docker inside Krita: panels + notes + export | GPL-3.0 | **WIRED** (Krita 6.0.4) | — | WIRED — fallback, not a dedicated board tool |
| Toon Boom Storyboard Pro | Industry-standard boards + animatic | Paid subscription | Linux: NO (Win/mac only) | — | Reference only; also no Linux build |
| Boords / FrameForge | Web/desktop boarding | Paid SaaS / paid | Web / Win/mac | — | Reference only |
| Fountain (plain-text screenplay) | Script format, not a tool to wire | Free (open format) | n/a | — | Note only — scripts can live as text in repo |

### 1.2 ANIMATION CORE (horizontal) — same layer as Tahoma2D

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| **Tahoma2D 1.6.3** | Xsheet, pegs + easing, vector + raster levels, Rhubarb, headless tcomposer | GPL-3.0 (OpenToonz fork) | **WIRED**, branch tools/tahoma2d | — | BASE — the pipeline's animation core |
| **OpenToonz** (1.7.x) **[UNVERIFIED-LIVE]** | The upstream Tahoma2D forked from; Xsheet, GTS scanning, cleanup tools, MyPaint brushes | BSD-3-Clause (DWANGO) | Linux AppImage on GitHub releases (opentoonz/Opentoonz) | ~150–200 MB (verify live) | DUPLICATE — Tahoma2D is the maintained fork with the better UI; wiring OpenToonz would double the same layer. Do NOT wire. Its GTS/scan-cleanup tools are the only non-duplicated piece, and Krita covers cleanup. |
| **Pencil2D 0.7.2** (Mar 2026) | Lightweight hand-drawn frame-by-frame, bitmap + vector layers, onion skin | GPL-2.0 | Linux AppImage, Flatpak; `pencil2d-linux-amd64-v0.7.2.AppImage` | Not captured in live results — confirm at wire-up (~50–90 MB class) | DUPLICATE (subset) — simpler than Tahoma2D, no Xsheet/pegs. Value is only as a quick pencil-test / rough sketch tool. Low priority. |
| **Synfig Studio 1.5.5 dev / 1.4.5 stable** (1.5.5: Mar 2026, 110.2 MB AppImage; 1.4.5: May 2024) | Vector tweening, bone rigs, 2D cutout/puppet animation, SVG, Lottie export | GPL-3.0 | Linux AppImage (official; RPM/DEB dropped) — `SynfigStudio-1.5.5-2026.03.15-linux64-79bf7.appimage`, 110.2 MB | 110 MB | PARALLEL, not duplicate — vector/bone puppet rigging Tahoma2D does not do natively. Possible future cutout-rig lane; NOT needed for the hand-drawn intro. Medium-low priority. |
| **Enve** **[UNVERIFIED-LIVE]** | Vector + raster animation, tweening, effects; "open-source After Effects + Animate" | GPL-3.0 | Linux AppImage on GitHub (Maurycyz/enve) | ~100 MB class (verify live) | PARALLEL — motion-graphics/vector tweening. Overlaps Synfig more than Tahoma2D. Low priority. |
| **Glaxnimate** **[UNVERIFIED-LIVE]** | Vector motion graphics / animation, Lottie + video export; ideal for title cards + logo animation | GPL-3.0 | Linux AppImage on GitHub (glaxnimate/glaxnimate) | ~30–60 MB class (verify live) | **GAP #4** — the Dream Girl logo wordmark + title cards need motion; Tahoma2D can do it, Glaxnimate is vector-native and tiny. |
| Krita animation (6.0.4) | Frame-by-frame raster animation, onion skin, timeline | GPL-3.0 | **WIRED** | — | WIRED — covers raster keys/cleanup; not a replacement for Tahoma2D's Xsheet |
| TVPaint Animation | Industry-standard raster hand-drawn (the anime-studio raster tool) | Paid (~€500–700 licence) | Linux build exists | — | Reference only — paid; Krita + Tahoma2D cover the job free |
| Toon Boom Harmony | Industry-standard vector/raster studio animation (the "Harmony" in most TV anime pipelines) | Paid subscription | Linux: NO (Win/mac only) | — | Reference only; no Linux build in any case |
| Clip Studio Paint EX | Drawing + timeline animation, manga-standard | Paid (one-time/sub) | Linux: NO | — | Reference only |
| Moho (Anime Studio) | Vector rig/bone animation | Paid | Linux: NO | — | Reference only |

### 1.3 INBETWEENING (parallel) — the douga aids

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| **AnimeInbet** **[UNVERIFIED-LIVE]** | Research system for anime inbetweening (frame generation between two keys). Paper + code; NOT a shipped product. Needs GPU + Python env; no AppImage, no binary. | Research code (check repo licence live) | Source only, GPU Python | Code small; model weights GB-class (verify live) | **GAP #3** — but as a *research spike*, not a wire-up. No free production-grade auto-inbetweener exists. Interim = Tahoma2D peg tweening + manual douga (already wired, already proven at 42.58 dps on Montray v2). |
| **Ebsynth** **[UNVERIFIED-LIVE]** | Exemplar-based stylisation: paint a few keys, it propagates the style to the rest. Keyframe-based synthesis, NOT warping interpolation. | Free for non-commercial use (licence terms to check live; commercial use is paid) | Win/mac binaries; Linux via Wine/community builds (verify live) | Small binary | CANDIDATE with an owner call — it does not warp/smear like RIFE, but it *generates* frames rather than drawing them. The owner's ban is on interpolation; Ebsynth is adjacent. Do NOT wire without his explicit say-so. |
| CACANi | Commercial auto-inbetweening (vector, anime studios) | Paid | Win/mac | — | Reference only — the paid tool AnimeInbet is chasing |
| RIFE / DAIN / FILM / ToonCrafter | AI frame interpolation (optical-flow / diffusion) | Mixed (research/Apache) | GPU Python | — | **EXPLICITLY EXCLUDED — owner ban.** Note: ToonCrafter checkpoints (`tooncrafter_512_interp-pruned-fp16.safetensors`, ~3.17 GB) already sit in the tools archive release `tools-archive-2026-10-31` (per MANIFEST-tools.md) — they are NOT to be wired into the intro pipeline. |
| Tahoma2D peg tweening | Position/rotation/scale easing, squash/stretch, overshoot on the Xsheet | GPL-3.0 | **WIRED** | — | WIRED — the approved inbetweening method today |

### 1.4 CLEANUP / COLOR (parallel)

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| Krita 6.0.4 (paint/cleanup/color) | Raster paint, palettes, cleanup, G'MIC filters | GPL-3.0 | **WIRED** | — | WIRED — covers this stage |
| Tahoma2D vector cleanup + palettes | Vector cleanup on levels, palette paint | GPL-3.0 | **WIRED** | — | WIRED |
| GIMP 3.x | Raster cleanup, colour, scripting | GPL-3.0 | Linux AppImage/Flatpak | ~100–200 MB | Optional duplicate — Krita covers it; wire only if a lane hits a Krita-specific wall |
| Inkscape | Vector assets (logos, props, title art) | GPL-3.0 | Linux AppImage | ~100 MB class | Optional — vector source art for the logo wordmark; Krita + Glaxnimate cover most of it |
| OpenToonz GTS cleanup | Scan cleanup for paper drawings | BSD-3-Clause | Inside OpenToonz (duplicate layer) | — | Not needed — drawings are digital, not scanned paper |

### 1.5 LIP SYNC (parallel)

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| Rhubarb Lip Sync 1.13.0 | Audio → phoneme timing (mouth shapes) | MIT | **WIRED** (bundled with Tahoma2D) | — | WIRED — ready, awaiting owner's voice decision before any lane acts |
| Papagayo / Papagayo-NG **[UNVERIFIED-LIVE]** | Older phoneme lip-sync (manual word breakdown) | GPL | Python source, Linux OK | Small | DUPLICATE — Rhubarb supersedes it; do NOT wire |
| Annosoft / other auto lip-sync | Commercial lip-sync | Paid | — | — | Reference only |

### 1.6 COMPOSITING / SATSUEI (vertical, downstream)

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| Natron 2.5.0 | Node compositing (satsuei): overlays, flames, zombie overlays, grade | GPL-2.0 | **WIRED** (proven: cut000b-satsuei-v1.ntp, 72f proof) | — | WIRED — owns satsuei |
| DaVinci Resolve Free 21.2 (Fusion page) | Node compositing + grading inside the editor | Free (proprietary); Studio $295 one-time | Linux: Rocky Linux 8.6 only, .run/ZIP installer, ~3 GB download, registration form required | ~3 GB | NOT RECOMMENDED for this VM (see §3) — Fusion duplicates Natron at 10× the weight |
| Blender compositing | Node compositing | GPL | **WIRED** (Blender 5.2.4) | — | Banned for the intro (no Blender in the intro); 3D work only |

### 1.7 EDITING / ASSEMBLY (vertical, downstream) — the big gap

| Tool | What it does | Licence | Linux / packaging | Size | Status vs wired |
|---|---|---|---|---|---|
| **Kdenlive 26.08.3** (7 Nov 2026; 26.08.2: 13 Oct 2026) | Full NLE: multi-track timeline, titles, effects, proxy editing, MLT/FFmpeg engine | GPL-3.0-only | Linux AppImage from download.kde.org + Flatpak `org.kde.kdenlive`; PPA dead since 24.02 | **129 MB** (VideoHelp, 26.08.3 Linux64 AppImage) — but linuxfordevices quotes ~205 MB for the 26.08.0 AppImage; size discrepancy, confirm at download | **GAP #1** — the pipeline's biggest hole: today only ffmpeg stitches frames. AMV + intro assembly need a real NLE. |
| **Shotcut 26.9.27** (28 Sep 2026) | Full NLE on MLT/FFmpeg, multitrack, filters, proxy, speech-to-text subtitles | GPL-3.0-or-later | Linux AppImage + Flatpak + Snap; AppImage `shotcut-linux-x86_64-260927.AppImage`, **207.7 MB** (free-codecs mirror) | 207.7 MB | **GAP #1 FALLBACK** — same gap as Kdenlive, lighter feature set, different MLT build. Wire if Kdenlive fails on this VM. |
| Olive 0.2 **[UNVERIFIED-LIVE]** | NLE rewrite (0.2 alpha); 0.1.2 stable is old | GPL-3.0 | AppImage (0.1.x); 0.2 builds via GitHub | ~100 MB class (verify live) | NOT RECOMMENDED — 0.2 has been alpha for years; Kdenlive/Shotcut are the maintained choices |
| OpenShot 3.x **[UNVERIFIED-LIVE]** | Simple NLE, easy learning curve | GPL-3.0 | Linux AppImage | ~150–200 MB class (verify live) | Second fallback — simpler than Kdenlive, less powerful; only if both above fail |
| DaVinci Resolve Free 21.2 build 6 | Pro NLE + Fusion + Fairlight + colour, free tier | Free (proprietary); Studio $295 | Linux: Rocky Linux 8.6, 32 GB RAM, discrete GPU ≥4 GB VRAM, CUDA 12.8/OpenCL 1.2; ~3 GB installer; registration form; **H.264/H.265 decode on Linux is Studio-only** | ~3 GB | NOT RECOMMENDED for this VM — wrong distro target, 32 GB RAM floor, 3 GB download, registration, and the free Linux build cannot even decode the H.264 the pipeline produces without Studio. Reference only. |
| Flowblade **[UNVERIFIED-LIVE]** | Linux-only NLE | GPL-3.0 | .deb/PPA, no AppImage | — | Skip — no AppImage route, Kdenlive covers it |
| ffmpeg | Stitch frames, encode, quick cuts | LGPL/GPL | **WIRED** (bundled + system) | — | WIRED — the current assembly tool; stays as the render/encode backend under the NLE |

### 1.8 SOUND (vertical, downstream) — wired, no gap

MuseScore 4.7.7 (score) + LMMS 1.2.2 (sequencing/beats) + Audacity 4.0.2 (record/edit/mix) are
all wired. Nothing to add. (Optional later: Ardour for full DAW mixing — free/GPL, AppImage via
ardour.org — but Audacity + LMMS cover the show's needs today; do not wire speculatively.)

### 1.9 DELIVERY / ENCODE

ffmpeg (wired) + HandBrake (free/GPL, AppImage — optional transcode GUI) + MKVToolNix (free —
optional). No gap; ffmpeg is the encode backend.

## 2. Gaps ranked by value to the Dream Girl pipeline

| Rank | Gap | Why this rank | Wire-up target |
|---|---|---|---|
| **#1** | **Video editing / assembly (NLE)** | The pipeline today ends at ffmpeg stitching. The intro + AMVs need cuts, titles, timing, transitions, audio lay-in and export in one timeline — none of that exists in-repo. Every cut (000A–000F, Ozzie, Montray) will hit this wall at assembly. Blocks finished deliverables, not just polish. | **Kdenlive 26.08.3** (primary); Shotcut 26.9.27 (fallback). §3. |
| **#2** | **Storyboard tooling** | Konte is authored ad-hoc (docs + Krita). A timed board tool gives shot lists, panel timing and animatics, which is exactly what the 842-drawing opening needs to stay scheduled. Upstream of everything, so it pays off across all cuts. | **Storyboarder** (Wonder Unit) — but live verification was blocked; wire-up lane must confirm version/URL/size/sha256 live before downloading. §3. |
| **#3** | **Inbetweening aids** | The owner ordered ALL inbetweens for the whole opening (842 drawings) shown a couple at a time — the heaviest labour in the pipeline. A working aid would be the highest-leverage tool in the show. **But no free production-grade auto-inbetweener exists**: AnimeInbet is research code (GPU, source-only), CACANi is paid (reference only), and interpolation is banned. Ranked #3 because the gap is real but the honest answer is a research spike, not a binary. Interim (already wired): Tahoma2D peg tweening + manual douga. | **AnimeInbet research spike** — confirm repo + licence + weights live; run one 2-key test on GPU; report whether it produces clean solid drawings or warping. Do NOT present it as a pipeline tool until the spike passes the owner's movement/likeness gate. §3. |
| **#4** | Title / logo motion graphics | The logo wordmark ('dream girl' + Japanese) and title cards need motion; doing it in Tahoma2D works but is hand-built per card. A vector motion tool makes it repeatable. Small, cheap, no risk. | Glaxnimate (verify live). |
| **#5** | Backup NLE | If Kdenlive fails on this VM (Qt6/KDE Frameworks deps, AppImage-extract quirks), the edit stage is blocked again. A verified fallback removes that single point of failure. | Shotcut 26.9.27 — fully live-verified in §3. |
| — | (Not gaps) | Lip sync (Rhubarb wired), compositing (Natron wired), sound (wired), cleanup/color (Krita + Tahoma2D wired), core animation (Tahoma2D wired). OpenToonz/Pencil2D/Papagayo are duplicates — do not wire. Resolve is the wrong fit for this VM. | — |

## 3. Top wire-up targets (concrete)

### 3.1 GAP #1 — Kdenlive 26.08.3 (primary NLE)

- **What**: full non-linear video editor (MLT + FFmpeg engine, multitrack timeline, title editor,
  effects, proxy editing, audio meters). The AMV/intro assembly tool.
- **Version**: 26.08.3 (released 7 Nov 2026; 26.08.2 was 13 Oct 2026). Next feature release 26.12
  is in testing (26.11.70 dev) — stay on stable 26.08.3.
- **Licence**: GPL-3.0-only (KDE; some components LGPL/MIT/BSD/CC). Free, no account, no watermark.
- **Download URL**: official download page is kdenlive.org (download section → Linux AppImage).
  AppImages live on KDE's server under the pattern verified verbatim in live results:
  `https://download.kde.org/stable/kdenlive/23.08/linux/kdenlive-23.08.5-x86_64.AppImage`
  → the 26.08.3 asset follows the same layout under
  `https://download.kde.org/stable/kdenlive/26.08/linux/kdenlive-26.08.3-x86_64.AppImage`
  (**confirm the exact filename from the download page / directory listing at wire-up — the
  pattern is verified, the 26.08.3 filename itself was not fetched live**).
  Flatpak alternative: `org.kde.kdenlive` on Flathub (needs Flatpak runtime — heavier; AppImage
  is the preferred route on this VM).
- **Size**: 129 MB per VideoHelp (26.08.3 Linux64 AppImage); linuxfordevices quotes ~205 MB for
  the 26.08.0 AppImage. Discrepancy noted — confirm the real byte count at download.
- **sha256**: NOT FOUND in live search results. KDE publishes checksums alongside releases on
  download.kde.org — the wire-up lane MUST fetch the `.sha256` / directory listing and record
  the hash before staging. Do not stage an unverified binary.
- **Install route (FUSE-safe)**: download AppImage → `--appimage-extract` → run
  `squashfs-root/AppRun` (or stage the extracted tree into the repo like Tahoma2D). No FUSE,
  no root, no install. Needs Qt6/KDE Frameworks 6 bundled inside the AppImage (it is).
- **System needs**: 64-bit Linux, 4 GB RAM (SD) / 8 GB (HD) / 16 GB (4K); OpenGL 2.0 GPU.
  Far lighter than Resolve.
- **Repo target**: `tools/kdenlive/` on a `tools/kdenlive` branch (mirror the Tahoma2D layout),
  with a `render`/`extract` note + a smoke test (open, cut 24f of Ozzie frames, export mp4).

### 3.2 GAP #2 — Storyboarder (Wonder Unit) [UNVERIFIED-LIVE — verify before downloading]

- **What**: storyboard panels + shot timing + animatic export (PDF, Final Draft, Premiere/Avid/ffmpeg).
- **Version / URL / size / sha256**: NOT live-verified — the search for it failed on the disk-quota
  spool error (see §0b). Prior knowledge: free/open-source, GitHub `wonderunit/storyboarder`,
  Electron app, Linux builds on GitHub Releases. **The wire-up lane must fetch the Releases page
  live and record: latest version, Linux asset name, byte size, and sha256 (GitHub does not
  publish sha256 for release assets — compute it after download and record it in the manifest).**
- **Licence**: free / open-source (confirm the exact licence file live — do not assert MIT vs GPL
  from memory).
- **Install route**: Linux build from GitHub Releases; if it ships as AppImage → AppImage-extract;
  if .deb only → extract with `dpkg-deb -x` (no install, no root). Electron apps sometimes need
  system libs — record any missing-lib blocker plainly.
- **Why second, not first**: it pays off across all cuts, but the edit wall (#1) blocks finished
  deliverables today while boards can still be authored in Krita/docs in the meantime.

### 3.3 GAP #1 FALLBACK — Shotcut 26.9.27 (verified, wire if Kdenlive fails)

- **What**: full NLE (MLT + FFmpeg + Qt), multitrack, filters, proxy editing, speech-to-text
  subtitles, OpenFX/VST2 filters (26.6+).
- **Version**: 26.9.27 (released 28 Sep 2026; 26.2.26 was Feb 2026 — monthly cadence, actively maintained).
- **Licence**: GPL-3.0-or-later. Free, no account, no watermark, no paid tier.
- **Download URL** (verbatim from live results, v26.06.25 asset — the naming pattern is
  `shotcut-linux-x86_64-<YYMMDD>.AppImage`):
  `https://github.com/mltframework/shotcut/releases/download/v26.06.25/shotcut-linux-x86_64-260625.AppImage`
  → the 26.9.27 asset follows the same pattern as
  `.../releases/download/v26.9.27/shotcut-linux-x86_64-260927.AppImage`
  (**confirm the exact asset name on the GitHub Releases page at wire-up**).
  Also on Flathub (`org.shotcut.Shotcut`) and Snap.
- **Size**: 207.7 MB (26.9.27 Linux AppImage, per free-codecs mirror).
- **sha256**: NOT FOUND in live search results — fetch from the GitHub release assets / compute
  after download and record before staging.
- **Install route**: AppImage-extract (FUSE-safe). Note: running the AppImage directly needs
  `libfuse2` on Ubuntu 22.04+ — extraction avoids that entirely.
- **Why fallback, not primary**: Kdenlive's title editor, effect stack and KDE integration fit the
  anime-title workflow better, and Kdenlive is the lighter download (129 vs 208 MB). Shotcut is
  the proven spare if Kdenlive's AppImage-extract or Qt6 bundle misbehaves on this VM.

### 3.4 GAP #3 — AnimeInbet research spike (not a binary wire-up)

- **What**: research anime-inbetweening system (paper + code). No binary, no AppImage.
- **Licence / repo / version / weights**: NOT live-verified (search blocked, §0b). Wire-up lane:
  find the paper + GitHub repo live, record licence, code commit, model-weight size/location,
  GPU requirements, and whether it runs on the available GPU routes (Kaggle/Colab/etc.).
- **Spike definition**: take ONE finished 2-key pair (e.g. two adjacent Ozzie keys), run the model,
  own-eyes gate the generated inbetween for (a) clean solid drawing, (b) no warping/smearing/
  melting, (c) likeness hold. If it warps, the spike FAILS and the verdict is logged — the gap
  stays open and manual douga + Tahoma2D tweening remain the method. If it passes, it goes to
  the owner for a call before any pipeline use (it generates frames; the interpolation ban's
  boundary needs his word).
- **Clean-room note**: if no free tool reaches this job, the standing order is to study how the
  paid tool (CACANi) works from public docs/papers and build our own version in original code —
  never crack a subscription, never steal. That is a later lane's job, only if the spike shows
  the approach is sound.

## 4. What NOT to wire (explicit)

- **OpenToonz** — duplicates Tahoma2D (same lineage, less-maintained fork). No value.
- **Pencil2D** — subset duplicate; only a pencil-test toy next to Tahoma2D. Skip unless a lane
  specifically asks for a rough-sketch tool.
- **Papagayo** — superseded by bundled Rhubarb. Skip.
- **Olive 0.2** — perpetual alpha; Kdenlive/Shotcut are maintained. Skip.
- **DaVinci Resolve Free** — wrong fit for this VM (Rocky 8.6 target, 32 GB RAM floor, ~3 GB
  download, registration form, free Linux build cannot decode H.264 without Studio). Revisit
  only if the VM ever becomes a Rocky workstation with a discrete GPU.
- **Toon Boom Harmony / TVPaint / Clip Studio / Moho / CACANi / Storyboard Pro** — paid,
  reference only. No purchase list. Free equivalents above cover every one of these jobs
  except production auto-inbetweening, where the honest answer is "nothing free ships yet"
  (§3.4).
- **RIFE / DAIN / FILM / ToonCrafter interpolation** — BANNED by the owner. ToonCrafter weights
  already in the tools archive are not to be wired into the intro pipeline.

## 5. Method + limits of this report

- Web research via browser.search only (browser.open not needed — search results carried the
  facts). 5 of 10 searches succeeded; 5 failed on the local disk-quota spool error, all flagged
  [UNVERIFIED-LIVE] above. No search was retried after failing, per instructions.
- No binaries downloaded, no ~/workspace writes (quota blocker). Report written to
  /tmp/_tahoma2d-pipeline-20261112/RESEARCH.md only.
- Versions/dates are as of 2026-11-12 (search crawl dates 2026-11-12/13). The wire-up lane must
  re-confirm the latest version at download time — Kdenlive 26.12 and Shotcut monthly releases
  move fast.
- sha256 values are deliberately NOT invented. Where a hash was not found in live results it is
  marked NOT FOUND with instructions to fetch/compute it at wire-up. A staged binary without a
  recorded hash is a violation of the repo's own verification standard (cf. MANIFEST-tools.md).
