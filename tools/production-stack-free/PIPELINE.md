# Dream Girl — Free Production Stack Pipeline

Branch: `tools/production-stack-free` (mhvnsnt/dream-girl). **NO MERGE.**
Binaries: Release `production-stack-free-20261120` (id 452720539).
Updated: 2026-11-20 (AnimLab + Septabee/Scriptboard + sweep pull-in, owner order 2026-11-20 ~08:12 EST).
Prior work: free-equivalents lane 2026-11-14 (run6: A1 FAIL, A3 FAIL, A4 RENDER DONE — see
`FREE-EQUIVALENTS-CATALOG.md`); stage-everything sweep 2026-11-19.

## STANDING RULES
- **Grease Pencil (Blender) stays the rig/animation CORE.** Nothing here replaces it unless
  verified better on our own shots. New tools are candidates for cleanup / hand-drawn 2D /
  compositing / rigging experiments — never presented as a core replacement.
- **Licence NEVER gates pulling/wiring.** Licence + source are logged honestly next to each item.
- **NO-LISTS-WITHOUT-PULLS.** A source never attempted is UNVERIFIED. Honest failures are
  recorded with exact error + date, never faked.
- No purchases, no accounts, no card, no sign-ups. GUI-only tools get extract + file-list
  verification, stated honestly. Headless verification only where the tool can run headless.

## STATUS LEGEND
- **LANDED** — binary on the Release, hash-verified, extracted + file-listed.
- **DOCS-ONLY** — README staged, binary NOT pulled (reason named; usually browser-gated).
- **KNOWN-GAP** — no free equivalent found, or the only option is closed/expired.

---

## STAGE MAP — Draw → Rig/Tween → Interpolate → Composite → Finish → Assembly

### 0. Pre-production (boards / script)
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| Scriptboard (Keves) | v1.0.2 / freeware, not open source | DOCS-ONLY — **Windows-only**; itch curl 429 ~08:21 EST 2026-11-20, file name/size/sha UNKNOWN | https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app | Frame-accurate NLE timeline, custom brush engine, script↔board linking, animatic export. Storyboard Pro equivalent. See `scriptboard/README.md`. Browser download queued in `BROWSER-QUEUE.md`. |
| (prior) Storyboard Pro equiv | — | KNOWN-GAP until Scriptboard lands | — | Scriptboard is the candidate; no other free storyboard app verified. |

### 1. Draw (hand-drawn 2D, cleanup)
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| Krita | 6.0.4 | LANDED (Oct 31) | prior lane | Drawing/painting, cleanup. |
| Tahoma2D | 1.6.3 | LANDED (Oct 31) | prior lane | Cleanup / hand-drawn 2D / compositing. Carries the OpenToonz role on Linux. |
| OpenToonz | 1.8.0 | DOCS-ONLY — **no Linux build exists** (official release: macOS .pkg + Windows .exe only; flatpak needs /dev/fuse, blocked) | prior lane, cape-jones PR #165 | Toonz lineage (the original Toonz open-sourcing). Tahoma2D carries the role. |
| Pencil2D | 0.7.2 / GPL-2.0 | **LANDED** — `pencil2d-linux-amd64-v0.7.2.AppImage`, 60,471,800 B, sha256 `4034b036258b6a13d4540911ebce085f31ee18a9dacf438845ac71998d42ff91` (size-exact; no published sums) | Release `production-stack-free-20261120` | Lightweight raster+vector hand-drawn animation. TVPaint equivalent (lightweight end). Extract exit 0, 154M, `usr/bin/pencil2d`. See `sweep/pencil2d/README.md`. |
| Douga | beta / free (free exports carry small "made with douga.app" watermark; paid key removes it) | DOCS-ONLY — **Windows 10/11 64-bit only**; itch download buttons unreachable by curl (0-byte bodies) 2026-11-20 | https://keihoag.itch.io/douga | Pen-first cel animation with a real dope sheet. PNG/GIF/APNG/H.264 export. One author. Browser download queued. See `sweep/douga/README.md`. |
| Arttista | Evaluation Edition / commercial (licences via Steam/MS Store) | DOCS-ONLY — itch demo claimed fully functional, no time limit, but fetched text cuts off mid-sentence; evaluation limits UNVERIFIED; download browser-gated | https://arttista.itch.io/arttista | Vector + bones/IK, Win/macOS/Linux. **Not free/open-source** — logged honestly. See `sweep/arttista/README.md`. |

### 2. Rig / Tween (cutout + skeletal)
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| Blender Grease Pencil | 5.2.4 (also 4.0.2/4.5.3) | LANDED (Oct 31) — **THE CORE** | prior lane | Rig/animation core. Harmony cutout method lives here: T-pose base, GP overlay first, pieces placed into overlay, full piece set, assembly check. |
| AnimLab (Keves) | **v0.2.25** desktop (Web v0.2.23) / freeware, **NOT open-source** (no public source repo found) | DOCS-ONLY — itch $0 purchase flow won't complete from curl (5 variants failed `{"errors":["Please select a valid payment method"]}` 2026-11-20); Cloudflare 429s. Live files: Web zip 4.8 MB, Win .exe 127 MB, Android .apk 47 MB, Linux arm64 .deb 67 MB, Linux x86_64 AppImage 192 MB (new), Linux x86_64 .deb 71 MB, .rpm 71 MB, macOS .dmg 81 MB | https://kevesdev.itch.io/animlab | Vector drawing, pegs, rigging (Bone / Game Bone / Curve / Envelope deformers), node-graph compositing, multi-camera timeline, audio mixer (per-track EQ + master limiter), 3D primitives, MP4 + PNG-sequence export. **Candidate for rigging/compositing experiments only — GP stays core.** Web demo verified live (HTTP 200). GUI-launch UNTESTED. Browser download queued (`.deb` 71 MB + web zip 4.8 MB). See `animlab/README.md`. |
| Rigby2D | 0.5.1 / Apache-2.0 | **LANDED** — `Rigby2D_0.5.1_amd64.AppImage`, 96,979,448 B, sha256 `27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee` (**OK vs published SHA256SUMS**) | Release `production-stack-free-20261120` | Skeletal/mesh/IK/physics editor, JSON/.skel. The live Moho/Spine cover. Extract exit 0, 280M, `usr/bin/rigby2d`. See `sweep/rigby2d/README.md`. |
| DragonBones | runtimes MIT (active: JS 2026-01-23, Unity 2026-06-25, C# 2026-05-08, Godot 2026-03-01) | KNOWN-GAP — **editor GONE**: `DragonBones/DragonBonesPro` = 404; dragonbones.github.io 0-byte/timeout 2026-11-20. Successor is LoongBones web editor. No binary to pull. | — | Spine cover via runtimes only; Rigby2D is the practical Spine cover now. Spine itself NOT pulled (proprietary). See `sweep/dragonbones/README.md`. |
| Synfig | 1.5.5 | DOCS-ONLY (cape-jones PR #165) | prior lane | Vector tweening. Smoke test CLOSED per 2026-11-14 runtime refusal — not re-attempted. |
| Enve | — | KNOWN-GAP — archived/discontinued | — | Recorded, not chased. |
| KinemIQ | — | KNOWN-GAP — **free exports ENDED Nov 18 2026** (expired) | — | Recorded, not chased. |

### 3. Interpolate
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| RIFE | — | DOCS-ONLY (cape-jones PR #165) | prior lane | Frame interpolation. NOTE: owner law = tweening, NOT ghostly AI interpolation — use only where directed. |

### 4. Composite
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| Natron | 2.5.0 | LANDED (Oct 31) | prior lane | Node compositing. |
| Blender (compositor + EEVEE) | 5.2.4 | LANDED (Oct 31) | prior lane | Compositing + render. |
| AnimLab node graph | v0.2.25 | DOCS-ONLY (see §2) | — | Node-graph compositing inside the animation app (candidate). |
| AniCraft | 0.2.1 / Apache-2.0 | **LANDED** — `anicraft-0.2.1-linux-x86_64.AppImage`, 19,024,376 B, sha256 `352456384d1e82f373d836dcbcd9f1473b1603c5c9c7b185d763218470091b31` (**OK vs published SHA256SUMS**) | Release `production-stack-free-20261120` | Clean-room Adobe Animate reimplementation in pure Rust (XFL/FLA/SWF-compatible per project description). Extract exit 0, 44M, `usr/bin/anicraft` + `anicraft-cli`. **FLA-compat test against a real .fla still owed.** See `sweep/anicraft/README.md`. |
| OpenToonz/Tahoma2D | — | See §1 | — | Compositing role carried by Tahoma2D on Linux. |

### 5. Finish (edit + sound + music)
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| Kdenlive | 26.08.3 / GPL-3.0 | **LANDED** — `kdenlive-26.08.3-x86_64.AppImage`, 214,346,232 B, sha256 `2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671` (**OK vs KDE published hash**) | Release `production-stack-free-20261120` | Primary NLE. Extract exit 0, `usr/bin/kdenlive`, `kdenlive_render`, bundled ffmpeg. See `sweep/kdenlive/README.md`. Uploaded via streaming curl --http1.1 direct to uploads.github.com (gh api streaming died; lesson: never delete before verifying the asset is listed). |
| Olive | 0.2.0-nightly (8ac191ce) / GPL-3.0 | **LANDED** — `Olive-8ac191ce-Linux-x86_64.AppImage`, 154,107,880 B, sha256 `30a6c0d18dfb4ff77addd06984348656fd69d153cfa913eb3cde56a60aa14160` (no published sums) | Release `production-stack-free-20261120` | Alpha secondary NLE. **PAUSED upstream** (last code 2023-09-24, site is a "will return" placeholder) — do NOT cut deadline work in it. See `sweep/olive/README.md`. |
| ffmpeg | 8.1.2 | LANDED (Oct 31) | prior lane | Encode/mux. |
| Rhubarb | 1.14.0 | LANDED (Oct 31) | prior lane | Lip-sync. |
| Septabee (Lost Robot) | B31 TEST (`B_T31`) / free-as-in-beer, **NOT open source** | DOCS-ONLY — download host `downloads.septabee.com` returns **HTTP 403** (Cloudflare), 3 variants tried ~08:21 EST 2026-11-20; Wayback down same day. Expected Linux hashes recovered from community Nix pin (`JuxGD/septabee-nix`): online `c9a30f68a0b56677608982aa258928d7dc17a3c2f7be8f8e721ae34d62cf0a05`, offline `49b834c8309835250ee1a89c11359896976962dc21e6127a6e35b7fcaa68fa1c` | https://septabee.nekoweb.org | Free modular DAW: node dataflow DSP, unlimited oscillators, microtonal piano roll, SF2 playback, sample-accurate modulation. **"Violently unfinished" early access, solo dev, no VSTs, no macOS, no source.** Experimental music/SFX candidate — do NOT oversell. Runtime deps JACK2/PipeWire/Vulkan. Browser download queued. See `septabee/README.md`. |

### 6. Assembly (episode assembly, delivery)
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| ffmpeg | 8.1.2 | LANDED (Oct 31) | prior lane | Final encode (24 fps + temp bed), checks. |
| Blender | 5.2.4 | LANDED (Oct 31) | prior lane | Composite/encode path (6B chain). |

### Cross-cutting
| Tool | Version / Licence | Status | Source | Serves |
|---|---|---|---|---|
| Material Maker (Substance equiv) | — | CLOSED — 2026-11-14 runtime refusal; NOT re-attempted | — | Substance equivalent stays undone per refusal. Do not re-delegate. |
| ZBrush equivalent | — | COVERED — Blender sculpt covers it | — | One line, no duplication. |
| Toon Boom Harmony / TVPaint / Moho / Spine decomp or recomp | — | KNOWN-GAP — **none found** for Harmony/TVPaint/Moho/Spine (searched 2026-11-20). One lineage exists: OpenToonz = the Toonz open-sourcing (see §1). AniCraft = clean-room Animate reimplementation (see §4). | — | Recorded honestly, nothing invented. See `sweep/decomp-recomp/README.md`. |

---

## WHAT THIS PULL-IN ADDED (2026-11-20)
- **5 binaries LANDED on Release `production-stack-free-20261120`** (all hash-verified, extracted + file-listed):
  AniCraft 0.2.1, Pencil2D 0.7.2, Rigby2D 0.5.1, Olive 0.2.0-nightly, Kdenlive 26.08.3.
- **New coverage:** primary NLE (Kdenlive), lightweight hand-drawn tool (Pencil2D), live skeletal
  rigging cover (Rigby2D — the practical Spine/Moho cover), clean-room Animate reimplementation
  (AniCraft — FLA compat test still owed), alpha second NLE (Olive).
- **Docs-only, browser-gated:** AnimLab v0.2.25 (Harmony challenger, freeware), Septabee B31
  (modular DAW), Scriptboard v1.0.2 (Storyboard Pro equiv, Windows-only), Douga (cel tool,
  Windows-only, watermarked free exports), Arttista (evaluation edition, commercial).
- **Known-gaps closed as KNOWN:** DragonBones editor gone (404), no Harmony/TVPaint/Moho/Spine
  decomp exists, KinemIQ free exports expired Nov 18 2026, Olive paused upstream, Enve archived.
- **12 sweep docs + 3 AnimLab/Septabee/Scriptboard docs staged** under
  `tools/production-stack-free/` (all read back sha/size verified). Branch HEAD 38b3e420
  (from base 2a7455ef). No merge.

## BROWSER QUEUE (needs a live-browser lane — generic subagents cannot do this)
- `tools/production-stack-free/BROWSER-QUEUE.md` (Septabee + Scriptboard downloads, exact URLs + expected hashes)
- `tools/production-stack-free/sweep/BROWSER-QUEUE.md` (Douga + Arttista downloads)
- AnimLab: `animlab/BROWSER-QUEUE.md` in workdir `~/workspace/_free-anim-stack-20261120/animlab/`
  (download `AnimLab-Linux-v0.2.25-x86_64.deb` 71 MB + `AnimLab-Web-v0.2.23.zip` 4.8 MB;
  if the $0 checkout demands an email, STOP and report rather than entering one unapproved)
- On success: upload verified binaries to Release `production-stack-free-20261120` with
  `--clobber`, update the staged READMEs with landed size/hash.

## FOLLOW-UPS OWED (not done here)
- AniCraft FLA-compat test against a real .fla; `anicraft-cli` / Rigby2D MCP headless probing.
- Kdenlive/Olive GUI smoke on a real machine (probes here were extract + file list only).
- AnimLab headless/GUI launch test once the binary lands; Harmony-cutout-method equivalence
  test on our own shots before any core-role claim.
- Worker B scope stays CLOSED (2026-11-14 refusal): nijigenerate, Inochi, Synfig smoke tests,
  Umamo, Ayatsuri2D, Material Maker, PD Toon Kit, CEB SAM, KinemIQ, HY-Motion runbook,
  paid coverage map — do NOT re-delegate.
- 3D Blender work PAUSED per owner 2026-11-14 — resume only when he calls it back.
