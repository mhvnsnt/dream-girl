# Dream Girl — Studio Stack

**Status: v1 — 2026-11-13 ~02:00 UTC. Living doc.** Every claim here has a proof
file named next to it or an exact blocker stated plainly. Nothing is claimed
without its proof. This is the full-level anime production studio map: every
tool, what it does in the pipeline, how the owner watches it live, how he
draws on it from his phone, and what is still blocked.

**How the studio is watched:** one live screen — the TigerVNC Xvnc display
`:10`, viewed on the owner's phone through noVNC (`:6080`) — shows Blender,
Grease Pencil, the headed browser, and the terminal as the work happens.
**How the owner draws:** on that same live screen, from his phone browser —
drag on the canvas to draw in Blender Grease Pencil. No app, no purchase, no
card. Stylus pressure is NOT available on this VM (see §2).

**Staging rule for this stack:** docs + scripts + small proofs live in this
repo on branch `tools/anime-studio-stack` (NO merge — merge is the owner's
call). Large installer material (AppImages, extracted roots, Natron install)
and large media (SFX WAVs, 72 proof PNGs) live on disk with their paths
recorded here and belong in a GitHub Release, not in git. See §8.

## 1. The live watch layer (foundation — separate lane, not this branch)

Built by the live-view lane (eb23838d, workdir
`~/workspace/_live-view-novnc-20261112/`). This stack builds ON it.

| Piece | Status | Note |
|---|---|---|
| TigerVNC Xvnc display `:10` | RUNNING | Serves VNC natively on `:5910` (PID 4843 at last check). Blender runs with `DISPLAY=:10` on it. |
| websockify `:6080` → `:5910` | RUNNING | Bridges WebSocket to VNC (PID 4875). noVNC page served here. |
| noVNC client | RUNNING | Phone browser → `http://<VM address>:6080/vnc.html?autoconnect=true` → live desktop. |
| ttyd terminal-over-web `:7681` | RUNNING | Live terminal stream (PID 5448). Shell/FFmpeg work visible live. |
| Terminal on the display | WIRED | Shell work (FFmpeg, scripts) runs in a terminal window on the same `:10` display, visible in the same live view. |
| Headed browser on the display | WIRED | Playwright headed browser on the same display, visible in the same live view. |

**Open items on the live layer (parent's call):**
- **Headed Chrome window is DEAD.** The tablet lane's `pkill -f "chrome-linux64/chrome"` killed the live-view lane's headed Chrome (PID 8938) on 2026-11-13 ~01:00 UTC. Xvnc, websockify, ttyd, and the headed Blender are unharmed. The tablet lane did NOT relaunch it — it is the live-view lane's process. Chrome's tab had also been crashing on its own ("Aw, Snap! Error code: 9") under memory pressure. Side effect: with Chrome gone the viewport is fully visible and keyboard reaches Blender through noVNC (focus was stuck on Chrome).
- **Phone-reachable address UNVERIFIED.** The VM's internal `198.19.0.2` is not phone-reachable. Tailscale is installed but NOT connected. The live-view lane publishes the address the owner's phone actually reaches; until then the URL above carries a placeholder host.

## 2. Phone as art tablet — draw in Blender from the phone

Workdir: `~/workspace/_anime-studio-stack-20261112/tablet/` · Doc:
`tools/tablet/TABLET.md` · Proof: `tools/tablet/novnc-stroke-proof.png`,
`novnc-stroke-proof2.png`, `tablet-draw.blend`.

**WHAT WORKS NOW: draw in Blender Grease Pencil from the phone through
noVNC.** Proven with screenshots (read own-eyes by the coordinator):
Blender 5.2.4 in Draw Mode, GPencil active, two black strokes landed in the
viewport — a long diagonal and a zigzag/chevron — drawn from the noVNC web
client (Playwright as the phone stand-in), exactly where dragged, and saved
inside `tablet-draw.blend` (100,260 B). Phone steps: phone browser →
`http://<VM address>:6080/vnc.html?autoconnect=true` → desktop appears → drag
on the canvas to draw. Cosmetic note: strokes render black (the Pencil brush
uses the auto "Black" material, not the WhiteStroke set active).

**Weylus 0.11.4 — BLOCKED on this VM (proven twice).** `/dev/uinput` does
not exist and cannot be created (no `CAP_MKNOD`, no `/lib/modules`, no
`/dev/input`). With uinput on it errors and the client never starts; with
uinput off it segfaults (exit 139) ~1s after client config, twice, before any
frame or pointer event. Video never flowed. `start-weylus.sh` is kept for a
host where `/dev/uinput` exists. VirtualTablet is also blocked: commercial,
not open-source; its server needs `/dev/uinput` (same blocker); its
Bluetooth flavor needs a BT radio this VM lacks.

**Stylus pressure/tilt — BLOCKED on this VM.** Needs a host with
`/dev/uinput`. noVNC drawing is mouse-grade (position only, constant
pressure). If the owner wants real stylus pressure, the next route is a
host/VM with `/dev/uinput` — Weylus would then be the tool, and its scripts
are ready.

## 3. Mobile 3D — Prisma 3D → Blender

Workdir: `~/workspace/_anime-studio-stack-20261112/mobile3d/` · Doc:
`tools/mobile3d/MOBILE3D.md` · Script: `tools/mobile3d/import_prisma.py` ·
Proofs: `tools/mobile3d/proof_*.png`.

Prisma 3D (Android, v3.3.7, Sep 2026) exports `.obj, .fbx, .gltf, .stl,
.ply` plus a native `.prisma` project file (ZIP + `.proj`) that Blender
cannot import directly. **GLB is the recommended first export** — single
file, textures embedded, rig + animation survive. OBJ is static-only;
STL/PLY are geometry-only.

Blender 5.2.4 import operators were ALL verified headless on this exact
build (`import_scene.gltf`, `import_scene.fbx` legacy, `wm.fbx_import` new
native 5.x, `wm.obj_import`, `wm.ply_import`, `wm.stl_import`) — every test
path returned `{'FINISHED'}`. Proofs are Blender-made round-trip fixtures
(red cube + blue sphere + 2-bone armature, 45° keyframed rotation), honestly
labelled NOT Prisma exports: GLB and both FBX paths keep geometry +
materials + armature + animation; OBJ loses armature/animation. Real
findings: GLB import adds a stray unmaterialed Icosphere at origin (proven
importer-generated by parsing the GLB JSON — the file holds only Cube +
Sphere — safe to delete); GLB vert inflation at seams is normal glTF
behaviour.

**Still unproven — needs the owner:** end-to-end proof needs ONE real Prisma
3D export (GLB first, else FBX) from his phone. Drop it in
`mobile3d/incoming/` and run `import_prisma.py`. Texture survival is
unproven (flat-colour fixtures only). The exact in-app export menu path and
whether each format's export is free vs Pro-gated come from secondary
sources, not Prisma's own docs — the owner can confirm in ~30 seconds.
Disk scan found 0 `.prisma` files anywhere; no Prisma-origin file on disk.

## 4. Sound — MuseScore, LMMS, Audacity, SFX library

Workdir: `~/workspace/_anime-studio-stack-20261112/sound/` · Doc:
`tools/sound/SOUND-STACK.md` · Proofs: `tools/sound/proof/`,
`tools/sound/scores/`.

| Piece | Status | Note |
|---|---|---|
| MuseScore 4.7.7 | WIRED | Official AppImage (192,743,928 B, SHA-256 verified), extracted to disk `sound/tools/musescore-root/` (571 MB). 3 missing system libs fixed by extracting real Ubuntu 24.04 `.debs` into `sound/tools/syslibs/` (no apt). Wrapper `sound/tools/run-musescore.sh`. Version re-verified by the coordinator: `MuseScore4 4.7.7`. |
| Tammy leitmotif sketch | PROVEN | Hand-written, in-sen pentatonic on D, 4 bars, ♩=72: `scores/tammy-leitmotif.mscx` (8,736 B) + `.musicxml`, `proof/tammy-leitmotif.pdf`, `.mid`, `.mp3` (262,477 B, 16.4 s MuseScore-rendered piano), −14 LUFS copy, `proof/musescore-gui.png` (GUI screenshot with the score open). |
| LMMS 1.2.2 (DAW) | WIRED | AppImage extracted to disk (240 MB); broken launcher fixed with `run-lmms.sh`. Proven by headless render of a shipped demo → `proof/lmms-demo-render.wav` (16.6 s). Limit: `lmms render` segfaults on raw `.mid` — MIDI goes in via GUI import. |
| Audacity 4.0.2 | WIRED | AppImage extracted to disk (202 MB); libOpenGL gap fixed via syslibs; `--version` verified. |
| SFX seed library | WIRED (seed) | 16 WAVs, 547,674,298 B, all ffprobe-verified, in disk `sound/sfx/` + `tools/sound/sfx/SOURCE.md`. Includes Janae's buckle (`SBvfe1_Jiggling Belt Buckle 004.wav`), footsteps, school ambiences (classroom room tone 336 s), room tones, dark-pole drone. Licence: Sonniss GDC v2.0 — royalty-free commercial, no attribution, no resale as sounds, NO AI training (NOT CC0). Harvested via re-runnable `sound/sfx/harvest.sh` from the gamesounds.xyz mirror (official Sonniss page is JS-gated). |
| Ardour | BLOCKED | Official ready-to-run binary is pay-what-you-want min US$1 / $1–$50/mo subscription — NO $0 path, no card allowed. Free demo stops playback. No flatpak/snap on VM; apt broken; source build too heavy for this box. LMMS is the installed alternative. |
| BBCSO Discover + Spitfire LABS | BLOCKED ×2 | (1) Owner sign-in + free Discover link arrives **exactly 14 days after application** — exact phone steps in `SOUND-STACK.md` §3, no accounts created. (2) Bigger find: both are **Windows/macOS-only** — NO Linux build exists, so they cannot run on this VM even after sign-in. Linux-native follow-up named (VSCO2/Sonatina/VPO SFZ + sfizz), not built. |
| SFX gaps | OPEN | 99Sounds via Gumroad $0 checkout (browser lane needed); Freesound needs owner account + API key; Mixkit Cloudflare-gated for curl. Paper/pen/skate/cicada Foley + impacts/whooshes still owed (harvest hung once — re-run `harvest.sh`). |

Still owed on sound (follow-ups, not this stack): 30-second Tammy theme +
rest of the leitmotif map; cue sheet + temp-score 000A/000B; Freesound
account (owner) for paper/pen/skate/cicadas; Spitfire owner steps + Win/Mac
render route; Linux SFZ orchestra integration.

## 5. Satsuei (compositing) — Natron

Workdir: `~/workspace/_anime-studio-stack-20261112/satsuei/` · Doc:
`tools/satsuei/SATSUEI.md` · Graph: `tools/satsuei/graphs/cut000b-satsuei-v1.ntp`
· Proof: `tools/satsuei/proof/cut000b-v1-satsuei.mp4`,
`proof/side-by-side-000b.png`.

Natron 2.5.0 is pulled in (fresh tarball via the repo's `setup_toolchain.sh`
recorded URL/sha; install at disk `satsuei/tools/`, start with
`satsuei/run-natron.sh`) and verified running headless/under xvfb-run.
**Satsuei pull-in #1 is PROVEN: a real composite on real CUT 000B v1
frames.** 72f @ 24fps, 1280×1280, 3.0s — three 24f hero shots: Quezada Q-08
+ SH-10 flame guardians (mix peak 0.4), Ozzie O-06 + SH-11, Montray M-07 +
SL-01..12 speed lines looped on ones (mix peak 0.75). Layers per spec:
pinkwash plate desaturated 0.45 → white-bordered character panel (push-in
0.88→0.92) → keyed FX → CImgBlur+MergeScreen glow → Grade gamma 1.02 (mix
0.0 for f49–72 — the pink speed-lines panel was NOT re-graded) → SeGrain
0.06. The 72 proof PNGs live on disk (`satsuei/proof/`, 191 MB); the clip +
side-by-side are staged here.

**Coordinator's own-eyes read of the side-by-side:** shot 1 (Quezada) and
shot 3 (Montray) pass — the Montray pink wash is visibly GONE, speed lines
crisp, panel bold. **Shot 2 (Ozzie) does NOT fully pass my read:** the blue
flame covers the left half of his face and his left eye is washed out by it
— the lane's "both eyes legible" is overstated. The lane itself recorded
this as an open item (SH aura is centered; a later lane can offset the FX
per shot or lower the shot-2 SH mix). That is a composition choice for the
next satsuei pass, not a re-do of this proof.

**Two real findings (both proven with diagnostics):**
1. The openfx-misc **Keyer node is a no-op in this build** — in every
   mode/show setting it passes the pale image through ~98% opaque inside its
   bbox. Whole-canvas stats had fooled the lane into thinking the key was
   clean (the image only covers ~7% of the canvas). **The ChromaKeyer
   works** (SL bg 91.6% transparent inside bbox, transparent RGB 0). The
   "Transform destroys alpha" theory was the broken Keyer; the Transform
   preserves a working matte at 2.5×/3.3×.
2. **NatronRenderer range quirk:** a Write node's fixed 1280×1280 format
   holds for the first frame of a process only — frames 2+ render at the
   1920×1080 project format, cropped (top/bottom 100 rows lost). Fix:
   `render-all-single.sh` renders one frame per NatronRenderer invocation
   (~30s/frame, ~24 min for 72f). A clip built from the bad mixed-size
   render was deleted and rebuilt correctly.
3. Natron `-t` exit segfault is cosmetic (work products complete before
   it); NatronRenderer doesn't crash.

## 6. The rest of the studio (audit, 2026-11-12 ~18:10 CT)

| Piece | Status | Note |
|---|---|---|
| Blender 5.2.4 LTS + Grease Pencil (core) | WIRED | Binary verified; runs under xvfb-run; GP is the rig/animation core. |
| ffmpeg 8.1.2 | WIRED | `/usr/bin/ffmpeg` verified. |
| Python / torch CPU | WIRED | torch 2.15.0+cpu, CPU-only confirmed. |
| SFX stack (`tools/sfx/` + docs) | WIRED | On main (PR #82/#85 merged). |
| Voice weights (`weights_registry.json`) | WIRED (partial) | On main (PR #87); no voice fitted, donor clips missing — VOX owed. |
| Krita 6.0.4 | NOT-WIRED | Template layers proven + merged; binary NOT installed (Nov 11 toolchain workdir is gone); fresh AppImage ~350MB. The tablet lane drew in Blender GP, not Krita — Krita-as-drawing-app from the phone is unproven (same noVNC route should work; nobody has run Krita on the live display yet). |
| Tahoma2D 1.6.3 | NOT-WIRED | Tarball was on disk Nov 11, extraction in flight; workdir gone; fresh tarball 328MB. |
| Rhubarb 1.14.0 (lip sync) | NOT-WIRED | Download retrying Nov 11; workdir gone; fresh zip 87MB. |
| Synfig 1.5.5 | NOT-WIRED | Optional; fresh AppImage 115MB. |
| RealESRGAN-anime | NOT-WIRED | Weights self-fetch, in flight Nov 11. |
| Godot 4.7.2 | ARCHIVE | In `tools-archive-2026-10-31` chunks; restore via `setup_toolchain.sh --source archive`. |
| GIMP / Inkscape | ARCHIVE | In tools-archive chunks. |
| GNM Head v3 weights | NOT-WIRED | Stage-2 upload pending; release tag not in clouddog-storage at Nov 11 check. |
| ToonCrafter / RIFE | BLOCKED (owner rule) | Owner banned interpolation/RIFE for Dream Girl — NOT part of the DG studio. |
| OpenToonz | BLOCKED | No `/dev/fuse` (flatpak), no official Linux build; Tahoma2D carries the role — do NOT re-try. |
| Harmony 27.1 Premium (install) | BLOCKED | NOT installed on this VM (the box-correction path was another machine); install + license activation both open (owner's Toon Boom account). |
| Harmony cutout METHOD | BRANCH | `docs/production/HARMONY-CUTOUT-METHOD.md` on `remotes/origin/method/harmony-cutout`, NOT on main. |
| CONSOLIDATED-PIPELINE.md | NOT FOUND | Path `docs/production/CONSOLIDATED-PIPELINE.md` does NOT exist on the local `industry-pullin` ref nor on main (PR #83 claim unverified at that path). |
| Photosensitivity checker (`check_flash.py`) | BRANCH | `tools/photosensitivity/check_flash.py` on `docs/photosensitivity-safety`, NOT on main. |
| Scene-builder skills (9 shows) | BRANCH | Staged on `skills/<show>-scene-builder` branches, unmerged, no PRs. |
| OpenArt pipeline | WIRED-doc | Doc on main (PR #47); sign-in dead in cloud browser, owner uses it on his phone. |
| `setup_toolchain.sh` | WIRED | Exists at repo root + `tools/`; rebuilds the stack fresh or from archive. |

## 7. What the owner needs to do (nothing else moves without these)

1. **Send one real Prisma 3D export (GLB first)** from his phone → the
   mobile-3D lane's `incoming/` → end-to-end proof of the phone-to-Blender
   path.
2. **Spitfire sign-in (his phone):** free Spitfire account + apply for
   BBCSO Discover → link arrives in exactly 14 days. Note: even then it
   needs a Windows/Mac machine to run — it cannot run on this VM.
3. **Freesound account + API key** (his step) for paper/pen/skate/cicada
   Foley.
4. **99Sounds** needs a browser lane ($0 Gumroad checkout).
5. **Live-view phone address:** the live-view lane publishes the address
   his phone actually reaches for `:6080` (noVNC) — until then the URL
   carries a placeholder host.
6. **Chrome relaunch decision:** the live-view lane's headed Chrome is
   dead (tablet lane's pkill) — relaunch is the live-view lane's call.

## 8. Where everything lives

- **This repo, branch `tools/anime-studio-stack` (NO merge):**
  `docs/production/STUDIO-STACK.md` (this file); `tools/tablet/` (TABLET.md,
  proof PNGs, `tablet-draw.blend`, scripts); `tools/mobile3d/` (MOBILE3D.md,
  `import_prisma.py`, fixtures, proof PNGs); `tools/sound/` (SOUND-STACK.md,
  scores, proof files, run wrappers, `sfx/SOURCE.md`, `sfx/harvest.sh`);
  `tools/satsuei/` (SATSUEI.md, graph `.ntp`, `build-graph.py`,
  `render-all-single.sh`, proof clip + side-by-side).
- **On disk only (installer/media material — Release, not git):**
  `~/workspace/_anime-studio-stack-20261112/sound/tools/` (1.4 GB:
  AppImages + extracted MuseScore/LMMS/Audacity roots + syslibs);
  `~/workspace/_anime-studio-stack-20261112/sound/sfx/` (523 MB, 16 WAVs);
  `~/workspace/_anime-studio-stack-20261112/satsuei/tools/` (590 MB: Natron
  install); `~/workspace/_anime-studio-stack-20261112/satsuei/proof/` (191
  MB: 72 PNGs); `~/workspace/_anime-studio-stack-20261112/tablet/` Weylus
  install (94 MB workdir total).
- **Live-view foundation (separate lane/branch):**
  `~/workspace/_live-view-novnc-20261112/`, branch `tools/live-view-novnc`.
- **Workdirs:** `~/workspace/_anime-studio-stack-20261112/` (coordinator
  checkpoint + 4 piece workdirs). Disk at stack close: 74% used, 40 GB
  free.
