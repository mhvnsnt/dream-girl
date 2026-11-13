# DREAM GIRL — SOUND STACK
Workdir: `~/workspace/_anime-studio-stack-20261112/sound/`
Lane: SOUND STACK, 2026-11-12. Owner: Real.
Research basis: `~/workspace/_music-sound-production-20261112/REPORT.md`
(leitmotif map §1.7, free-stack §2.3, SFX §3.6, cue-sheet actions).
Rules honoured: no hand-built substitutes, no purchase list, no card anywhere.
Disk at lane end: 75% used, 38 GB free (was 72% / 43 GB at lane start).

## Status at a glance
| Piece | Status | Proof |
|---|---|---|
| MuseScore 4.7.7 (notation) | ✅ WIRED UP + PROVEN | `scores/tammy-leitmotif.mscx`, `proof/tammy-leitmotif.{pdf,mid,mp3}`, `proof/musescore-gui.png` |
| LMMS 1.2.2 (DAW, Ardour alternative) | ✅ WIRED UP + PROVEN | `proof/lmms-demo-render.wav` (16.6 s render) |
| Audacity 4.0.2 (audio editor) | ✅ WIRED UP + PROVEN | `--version` → `Audacity4 4.0.2` |
| ffmpeg 8.1.2 (system) | ✅ already installed | `/usr/bin/ffmpeg` |
| Ardour (DAW, report's pick) | ❌ BLOCKED — paywalled binary, no clean free route on this VM | §2 below |
| BBCSO Discover (orchestra) | ❌ BLOCKED — owner sign-in + 14-day wait + **Windows/macOS-only plugin** | §3 below |
| Spitfire LABS (textures) | ❌ BLOCKED — owner sign-in + **Windows/macOS-only plugin** | §3 below |
| SFX seed library (16 files, 522 MiB) | ✅ STAGED | `sfx/` + `sfx/SOURCE.md` |
| Freesound CC0 | ⏸️ needs owner account + API key | §4 below |
| 99Sounds packs | ⏸️ needs browser lane (Gumroad $0 checkout) | §4 below |
| Sonniss GDC 2026 full bundle (7.47 GB) | ⏸️ needs browser lane (JS-gated page) | §4 below |

## 1. MuseScore 4.7.7 — WIRED UP ✅
Free notation app (musescore.org), official Linux AppImage.
- Installer: `tools/MuseScore-Studio-4.7.7-x86_64.AppImage` (192,743,928 B)
  from https://github.com/musescore/MuseScore/releases/download/v4.7.7/MuseScore-Studio-4.7.7.261109195-x86_64.AppImage
  — SHA-256 `8597105814359676483807ce4c4051eaf439bd723ebccaa9160632f56c05a02d`,
  **verified against the release's official `checksums.sha256.txt`**.
- Extracted (no /dev/fuse, so no direct AppImage run): `tools/musescore-root/` (571 MB)
  via `./MuseScore-Studio-4.7.7-x86_64.AppImage --appimage-extract`.
- **System-lib gap (fixed, no apt):** the AppImage needs `libpipewire-0.3.so.0`,
  `libOpenGL.so.0`, `libEGL.so.1`, none on this VM. Fix: real Ubuntu 24.04 .debs
  downloaded from archive.ubuntu.com and extracted with `dpkg-deb -x` to
  `tools/syslibs/` (libpipewire-0.3-0t64, libspa-0.2-modules, libegl1,
  libegl-mesa0, libopengl0, libglvnd0, libgbm1, libglapi-mesa — 6.1 MB total,
  .debs kept in `tools/syslibs/*.deb`). No system files were modified.
- **Start command:** `tools/run-musescore.sh [args...]` — sets `LD_LIBRARY_PATH`
  to the syslibs dir and runs under `xvfb-run -a`.
  Verified: `./tools/run-musescore.sh --version` → `MuseScore4 4.7.7`.
- **Proof — Tammy leitmotif sketch** (REPORT §1.7: delicate piano, in sen
  pentatonic on D: D–E♭–G–A–B♭, "dolce, like a page turning"; 4 bars, 4/4, ♩=72):
  - `scores/tammy-leitmotif.musicxml` (3,420 B) — hand-written MusicXML source
  - `scores/tammy-leitmotif.mscx` (8,736 B) — MuseScore native score
  - `proof/tammy-leitmotif.pdf` (30,195 B, 1 page A4)
  - `proof/tammy-leitmotif.mid` (188 B, valid MThd, 1 track)
  - `proof/tammy-leitmotif.mp3` (262,477 B, 16.4 s, 44.1 kHz stereo — MuseScore-rendered piano; 4 bars @72 bpm = 13.33 s + reverb tail)
  - `proof/tammy-leitmotif-lufs14.mp3` (263,277 B) — same audio normalised to the
    show's **−14 LUFS** delivery spec (REPORT §4.2⑪)
  - `proof/musescore-gui.png` (85,972 B, 1280×800) — screenshot of MuseScore Studio
    running with `tammy-leitmotif.mscx` open (first-run theme chooser overlaying
    the score; the staff and ♩=72 are visible). GUI is slow to map on this VM
    (~55 s to first paint, 1.5 CPU / 1.8 GB free RAM); headless CLI conversion
    takes ~5 s and is the reliable path.
  - Note: MuseScore writes sidecar files next to a converted score
    (`scores/META-INF/`, `scores/Thumbnails/`, `audiosettings.json`,
    `score_style.mss`, `viewsettings.json`, `automation.json`) — harmless, left in place.
- **CLI conversions (the repeatable recipe):**
  `./tools/run-musescore.sh -o out.mscx in.musicxml`
  `./tools/run-musescore.sh -o out.pdf  in.mscx`
  `./tools/run-musescore.sh -o out.mid  in.mscx`
  `./tools/run-musescore.sh -o out.mp3  in.mscx`
- **Next musical step:** extend the 4-bar sketch to the full 30-second Tammy
  theme for CUT 000A (REPORT Action 2), then the rest of the leitmotif map
  (Quezada "You Say Run" shape, Ozzie gear-shifts, Montray rhythmic cells,
  Janae chime). MuseSounds (MuseScore 4's built-in orchestral playback) is
  bundled with the AppImage and already rendered the proof MP3.

## 2. Ardour — BLOCKED ❌ (assessed honestly, not installed)
- **What it is:** GPLv2 open-source DAW (recording/mixing/stems, video timeline).
  The REPORT's FOSDEM workflow is MuseScore → Ardour.
- **Exact blocker:** the source is free, but the official ready-to-run Linux
  binary is pay-what-you-want, **minimum US$1**, or a subscription
  ($1 / $4 / $10 / $50 per month, ardour.org). There is **no $0 download path**
  on ardour.org, and no card may be used. A free prebuilt **demo** binary exists
  but ceases playback after time periods — unusable for real work.
  Confirmed from ardour.org pricing + 3 independent sources, Nov 2026.
- **Other routes checked:**
  - Distro package (would be free): **apt is broken on this VM** — not available.
  - Flatpak (Ardour is on Flathub): `flatpak` is **not installed** and installing
    it needs apt. Also flatpak runtimes are large on a 75%-full disk.
  - Snap: `snap` is **not installed** either.
  - Building from source: heavy (waf + a large dev-dependency tree, multi-GB
    build, long compile on 4 CPUs / 1.8 GB free RAM) — not attempted; it is the
    only $0 Ardour route on this VM and it is not viable here.
  - No official Ardour AppImage exists.
- **Best free DAW alternative that IS installed: LMMS 1.2.2 ✅** (below).
  For stem mixing / mastering, Audacity 4.0.2 (below) covers editing; LMMS
  covers MIDI + arrangement + render. When Ardour is wanted later, the route is
  either the owner paying the $1 minimum on his phone, or a build lane with a
  bigger machine.

### 2a. LMMS 1.2.2 — WIRED UP ✅ (the Ardour alternative)
Free open-source DAW (lmms.io), official Linux AppImage.
- Installer: `tools/lmms-1.2.2-linux-x86_64.AppImage` (96,362,536 B)
  from https://github.com/LMMS/lmms/releases/download/v1.2.2/lmms-1.2.2-linux-x86_64.AppImage
- Extracted: `tools/lmms-root/` (240 MB).
- **Launcher bug (fixed):** the AppImage's own `usr/bin/lmms` script computes a
  doubled path (`$DIR/usr/bin/lmms.real` where `$DIR` already ends in `usr/bin`)
  once extracted, so it cannot find the binary. Fixed with
  `tools/run-lmms.sh`, which sets the library paths and execs `lmms.real`
  directly under `xvfb-run -a`. Note: LMMS refuses to run as root without
  `--allowroot` — the wrapper callers must pass it on this VM.
- Verified: `./tools/run-lmms.sh --allowroot --version` →
  `LMMS 1.2.2 (Linux x86_64, Qt 5.9.7, GCC 5.4.0 20160609)`.
- **Proof render:** `./tools/run-lmms.sh --allowroot render
  tools/lmms-root/usr/share/lmms/projects/shorties/Crunk(Demo).mmp -f wav -o
  proof/lmms-demo-render.wav` → `proof/lmms-demo-render.wav`
  (2,930,778 B, 16.6 s, 44.1 kHz) — headless DAW render proven.
- **Known limit:** `lmms render` does NOT accept a raw `.mid` file — it tries to
  decompress it as a project and segfaults (`qUncompress: Z_DATA_ERROR`).
  MIDI must come in through the GUI (File → Import) and be saved as `.mmpz`
  first, then rendered headless. So the Tammy motif path is:
  MuseScore `.mid` → LMMS GUI import → save `.mmpz` → `run-lmms.sh --allowroot render`.
  Carla plugin warnings on startup are harmless (Carla is not installed).
- Render options: `-f wav|flac|ogg|mp3 -o out -s 44100..192000 -b bitrate`.

### 2b. Audacity 4.0.2 — WIRED UP ✅ (audio editor)
Free audio editor (audacityteam.org), official Linux AppImage.
- Installer: `tools/audacity-linux-4.0.2-x86_64.AppImage` (73,726,456 B)
  from https://github.com/audacity/audacity/releases/download/Audacity-4.0.2/audacity-linux-4.0.2-x86_64.AppImage
- Extracted: `tools/audacity-root/` (202 MB).
- **Gap (fixed):** needed `libOpenGL.so.0` from `tools/syslibs/` — fixed with
  `tools/run-audacity.sh` (sets `LD_LIBRARY_PATH`, runs under `xvfb-run -a`).
- Verified: `./tools/run-audacity.sh --version` → `Audacity4 4.0.2`.
- Role: editing / trimming / loudness-normalising SFX and stems (e.g. trimming
  the 3–5-minute 96 kHz ambience beds to cue length, −14 LUFS checks).
  Audacity 4 has no useful headless render CLI; it is a GUI tool.

## 3. BBCSO Discover + Spitfire LABS — BLOCKED on owner sign-in AND on Linux ❌
### What the owner does (on his phone) — the exact free-tier path
1. Go to https://www.spitfireaudio.com/ and **create a free Spitfire Audio account**
   (email + password, no card). This is the owner's step — the lane does not
   create accounts.
2. **BBCSO Discover:** apply for the free version on its product page.
   **Wait: the download link is delivered exactly 14 days after the application
   is completed** (per Spitfire's own manual/FAQ). It is free, but it is not instant.
3. **LABS:** free instruments are listed under LABS on the site / in the app —
   register each free LABS instrument the same way (free account, no card).
4. Download and install the **Spitfire Audio App** ("Library Manager") from
   https://www.spitfireaudio.com/info/library-manager/ and log in with the same
   account. In the app, My Products → BBC Symphony Orchestra Discover → Install
   (~240 MB: 34 instruments + Steinway Model D piano). LABS instruments install
   the same way (each its own free download).
5. The libraries run as a dedicated plugin (VST2/VST3/AU/AAX, standalone) inside
   a DAW. Authorisation happens during the download — no serial number.
6. Tell the lane when the 14 days are up and Discover appears in the app, and
   the lane wires it into LMMS/MuseScore from there.

### Why it is ALSO blocked on this VM (found this lane — the REPORT assumed it would run)
- **BBCSO Discover and LABS are Windows/macOS-only.** Spitfire's plugin ships
  for Win/Mac (Apple Silicon native); there is **no Linux build** of the Spitfire
  plugin or the Spitfire Audio App. Even after the owner's sign-in + 14-day wait,
  it cannot run natively on this Linux VM. It needs a Windows/macOS machine
  (or a Windows VM) to install and render.
- Spitfire Symphony Orchestra Discover (Nov 2025, the other free orchestra,
  ~5.68 GB) additionally needs **Kontakt Player 7.5.2+** (also Win/Mac-only)
  and is gated behind a newsletter subscription.
- **Linux-native free orchestra route (for a follow-up lane, not built here):**
  VSCO 2 Community Edition (~3 GB, public-domain chamber orchestra, SFZ),
  Sonatina Symphonic Orchestra (~1.39 GB, SFZ), or Virtual Playing Orchestra
  (~618 MB, SFZ) + **sfizz** (open-source SFZ player, LV2/VST3; release 1.2.3
  ships macOS/Windows binaries and a source tarball only — Linux needs a build
  from source). LMMS cannot host LV2 directly (needs Carla, not installed);
  Ardour hosts LV2 natively but is blocked (§2). So the Linux orchestra still
  has one integration gap to close after the SFZ libraries land.

## 4. SFX library — seed staged ✅ (16 files, 522 MiB)
`sound/sfx/` + `sound/sfx/SOURCE.md` (per-file source, licence, size, duration,
Dream Girl use). All files ffprobe-verified valid PCM WAV.
- **Licence:** Sonniss GDC bundle licence v2.0 (eff. 2026-08-27) — royalty-free,
  commercial, unlimited projects for life, no attribution; no resale as sounds;
  **no AI training**. NOT CC0. Full text in `sfx/SOURCE.md`.
- **Contents:** Foley (incl. `SBvfe1_Jiggling Belt Buckle 004.wav` — Janae's
  buckle), footsteps (wooden floor/grass/mud/snow), everyday Foley, West Wolf
  quiet school ambiences (classroom room tone 336 s, corridor, classroom door),
  344 Audio residential room tones (Tammy's room bed), dark-pole drone.
- **Download route:** gamesounds.xyz mirror of the Sonniss GDC 2021–2023 bundle
  (harvested by `sfx/harvest.sh`, re-runnable). Official gdc.sonniss.com is
  JS-gated — no direct URLs for curl.
- **Gaps (see SOURCE.md):** no paper/pen-scratch Foley yet, no skateboard SFX,
  no cicadas, no impacts/whooshes (harvest killed mid-run when the mirror's
  "Haunting Ambiences" listing fetch hung 6+ min; re-run `harvest.sh`).
- **Not downloaded:** Freesound (needs free account + API key — owner step),
  99Sounds (downloads via Gumroad $0 checkout — needs a browser lane),
  Sonniss GDC 2026 full bundle 7.47 GB (JS-gated page — browser lane or its
  Google Drive mirror), BBC archive (RemArc — not commercial, reference only),
  Mixkit (Cloudflare-gated for curl on 2026-11-12).

## 5. Workflow the stack now supports (and what is still owed)
- **Now:** write leitmotifs in MuseScore → export MIDI/PDF/MP3 → import MIDI
  into LMMS (GUI) → arrange/render stems → edit/normalise in Audacity/ffmpeg
  → mix to −14 LUFS. SFX seed covers Foley/ambience beds; spot them to the
  konte per cut (REPORT Actions 1, 3, 5: animatic + cue sheet, Foley pass for
  CUT 000A, temp-score 000A/000B).
- **Owed:** full 30-s Tammy theme (CUT 000A); the rest of the leitmotif map;
  the cue sheet; the temp-score pass; paper/pen/skate/cicada Foley (Freesound
  account or browser-lane pulls); impacts/whooshes (re-run harvest); the
  Spitfire owner steps (§3) + a Windows/macOS render route for BBCSO/LABS;
  the Linux SFZ orchestra integration (VSCO2/Sonatina/VPO + sfizz build).

## 6. File inventory (workdir)
- `CHECKPOINT.md` — this lane's step-by-step log (append-only).
- `SOUND-STACK.md` — this file.
- `tools/` (1.4 GB): 3 AppImages + 3 extracted roots + `syslibs/` (.debs +
  extracted libs) + `run-musescore.sh`, `run-lmms.sh`, `run-audacity.sh`.
  NOTE for the coordinator: the AppImages + extracted roots are installers,
  not git material — stage to a release / keep on disk, do not commit 1.4 GB
  of binaries to a repo.
- `scores/` (144 KB): `tammy-leitmotif.musicxml`, `tammy-leitmotif.mscx` +
  MuseScore sidecars.
- `proof/` (3.5 MB): `tammy-leitmotif.{pdf,mid,mp3}`, `tammy-leitmotif-lufs14.mp3`,
  `lmms-demo-render.wav`, `musescore-gui.png`.
- `sfx/` (523 MB): 16 WAVs in 6 subfolders + `SOURCE.md` + `harvest.sh`.
