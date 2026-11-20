# DragonBones (Spine cover) — free-equivalents sweep, 2026-11-20

## Verdict
RUNTIMES ALIVE, EDITOR GONE. DragonBones remains the named free Spine
cover in the prior catalog, but the desktop editor can no longer be
pulled — its repo is gone. What survives is MIT runtimes + a web-editor
successor. NO binary pulled (none exists to pull). Spine itself was NOT
pulled — its runtimes/editor are proprietary.

## Facts (verified live via GitHub API, 2026-11-20)
- Org: https://github.com/DragonBones (16 public repos)
- **Editor repo `DragonBones/DragonBonesPro`: HTTP 404 — GONE.**
  Earlier catalog claims of "download the editor from dragonbones.github.io"
  no longer hold: `curl` to https://dragonbones.github.io/ returns a
  0-byte body, and a text fetch of the same URL timed out (2026-11-20).
  Do not cite the old download page as live.
- **Runtimes alive (MIT) — last pushes:**
  - `DragonBonesJS` — pushed 2026-01-23
  - `DragonBonesUnity` — pushed 2026-06-25
  - `DragonBonesCSharp` — pushed 2026-05-08
  - `DragonBonesCPP` — pushed 2025-07-04
  - `Godot-DragonBones` — pushed 2026-03-01
  - `DesignPanel` (old Flash panel) — pushed 2021-04-20
- **Successor editor: LoongBones** (web editor) — doc repo
  `DragonBones/Loongbones-doc`, pushed 2026-11-11; community repo
  `ZhouShiCop/loongbones`. No desktop binary found for it in this sweep.
- Licence: MIT (runtimes; per repo metadata and the format's own docs).

## Stage it serves
2D skeletal/bone animation data + runtimes (JS/Unity/C#/C++/Godot).
Authoring today would go through LoongBones (web) or the surviving
community forks — NOT through a downloadable DragonBonesPro.

## Honest limits
- No editor binary could be verified or pulled in this sweep. Any claim
  that "DragonBonesPro is freely downloadable" is stale as of 2026-11-20.
- The practical Spine cover in this stack is now **Rigby2D v0.5.1**
  (pulled in this sweep — see `../rigby2d/`), which ships a real Linux
  AppImage editor and exports JSON/.skel.
- Grease Pencil stays the rig/animation core.
