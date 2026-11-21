# Lane B Smoke Tests — RESULTS (2026-11-21, local run, UTC)

Branch `tools/smoke-tests-20261120` + Release `smoke-tests-20261120` on
`mhvnsnt/dream-girl`. Kaggle kernel (v1 COMPLETE, v2 blocked on 409):
`marsfmmg/lane-b-smoke-tests-2026-11-20` —
https://www.kaggle.com/code/marsfmmg/lane-b-smoke-tests-2026-11-20

## Verdicts

| Tool | Version | Verdict | What proves it |
|---|---|---|---|
| Synfig Studio | 1.5.5 | **PASS** | CLI renders the .sif inputs to real PNG/MP4 (below) |
| Glaxnimate | 0.5.4+appimage-dc26f367 | **PASS** | CLI renders the Lottie sample to real PNG/MP4 |
| Enve | d919d4d 2022-09-25 (stale, repo archived 2026-02-08) | **PARTIAL PASS** | Binary launches, GUI splash renders (screenshot); no CLI render path; `--version`/`--help` do not exit; audio-init dialog blocks the main window (no audio device in VM) |
| Tahoma2D | 1.6.3 (`tcomposer -version`) | **PASS** | tcomposer renders the repo's real ozzie scene (24 frames) AND the cross-tool Synfig-frames scene (24 frames) |

## Products (all in `lane-b-products/` on this branch)

| File | Size (B) | sha256 | Proves |
|---|---|---|---|
| synfig-shapes-frame24.png | 6,402 | 391c35835e37effe21f4c1e1adbf2d21ff5de2e9aade5db446325fdaf05fd40c | Synfig renders the .sif: pink + white circles crossing, 960x540, frame 24 |
| synfig-shapes-2s.mp4 | 23,949 | dd29e959d33709ea043e613ee6b1367ed11558dcf5487d917ce82058dcc7746b | 49 Synfig frames @24fps, 2 s |
| synfig-refframe-frame24.png | 904,152 | 3a5afb28ed3b7366b824dd5b92d7a4cef896730cfc09bd973095174f84c8ce5b | Synfig imports the real Dream Girl cut001r character frame + slow push-in zoom, frame 24 |
| glaxnimate-frame24.png | 3,679 | 2cf0c8b69de40e000060c2db0c9cdab734e4e5a1850171e36bd4d31b4ada8087 | Glaxnimate renders the Lottie: pink circle + white spinner bar, 480x270, frame 24 |
| glaxnimate-smoke-2s.mp4 | 17,328 | 9128097edcf68d60598086ddd140a9f013b80e10d0fef888bee22a5928a36ee4 | 48 Glaxnimate frames @24fps, 2 s |
| enve-gui-shot.png | 72,438 | af27a66cdf63553d5af6b89b2476e289cf1bc3a381e466c92dc51861c181510c | Enve GUI splash ("enve 0.0.0", "Welcome to enve", "d919d4d 2022-09-25") + audio error dialog |
| ozzie-frame.0001.png | 748,845 | e346c20c5ad054ce3f9aaf075d29493fbb34e04613c52c7b46bea1b16649b3fe | tcomposer renders the repo's real ozzie-test scene, frame 1, 1280x1280, diary-pink bg |
| ozzie-1s.mp4 | 333,954 | eb1914fc0e26ed1185dbf65b9acec15520445978fa61b0b837fe837b1ab2b2cb | All 24 ozzie frames @24fps, 1 s |
| tahoma2d-frame.0001.png | 7,043 | d601edeec540784d20ef89d4f7debad9b630877a18d470a1ff895cdc521df688 | Cross-tool chain: Synfig PNG frames as a Tahoma2D level, rendered by tcomposer, 960x540, diary-pink bg |
| tahoma2d-1s.mp4 | 7,919 | 769470a79c521a49d7412c7eca8435ddd80736d84a9278aa5f3ff54607377fec | All 24 cross-tool frames @24fps, 1 s |
| t2d_scene.tnz | 3,180 | 9f018be5b7d4604f7b21fc6ea9a8f870fe641857acf95f447f6f94eca578d5a8 | The cross-tool .tnz (format 71.1, 12 drawings on twos) |

All PNG/MP4 products were verified own-eyes by the lane agent (not just
claimed by a tool).

## Fixed inputs (re-staged over the branch copies in `lane-b-inputs/`)

- `synfig-shapes.sif` v2, 2,806 B, sha256
  3c3a93eb0b3356376c501b8af0650652bf5571fc5f78b8dc48a8110201146d69 —
  predecessor v1 was non-conformant (bare `<x>/<y>` in `<offset>`,
  `<canvas_interface>`, `<outline_grow>`, `<defs>/<use>` indirection);
  v2 inlines the two circle layers directly under `<canvas>`.
- `glaxnimate-smoke.json` v2, 1,760 B, sha256
  74c774836347791d4d6346cfba5117702679e7a1e29aafc7946099ef01b2174a —
  shapes wrapped in `gr`/`it` groups, Lottie layer order corrected
  (background LAST = bottom), easing arrays expanded per dimension.
- `synfig-refframe.sif`, 1,722 B, sha256
  d78d32b89932ebbb4e77fe24895a54e2d653479616f6e1a6bafd28dcca7e3a4f —
  header comment stripped: it contained `--time` inside `<!-- ... -->`,
  which is an XML fatal error ("Comment must not contain '--'").

## Key findings for the repo

1. **Tahoma2D render needs `scenes.xml`.** `tcomposer` fails with
   "Couldn't find the project" (exit 254) unless a `scenes.xml` file
   sits in the scene's folder (or an ancestor). It must contain
   `<scene>..</scene>` (project = parent of the scenes folder). Verified
   against Tahoma2D source (`TProjectManager::loadSceneProject`,
   `toonz/sources/toonzlib/tproject.cpp`): it walks up from the scene
   dir looking for `scenes.xml`, else falls back to a `sandbox` project
   that this install does not ship. The repo's `tools/tahoma2d/`
   project does NOT include `scenes.xml` — `render-scene.sh` and
   `install-tahoma2d.sh` should create it (one line) or the ozzie render
   fails on a fresh install. Also: `~/.config/Tahoma2D/SystemVar.ini`
   still pointed TAHOMA2DROOT at the deleted
   `~/workspace/tools/tahoma2d/` install (Nov 14) — re-pointed at the
   lane install.
2. **Synfig upstream renamed the 1.5.5 AppImage** to
   `SynfigStudio-1.5.5-2026.03.15-linux64-79bf7.appimage` (same size/sha
   as pinned). The old URL 404s — this killed the Kaggle v1 Synfig
   download. Any script using the old name must be updated.
3. **Kaggle v2 kernel push blocked: 409 Conflict** on SaveKernel
   (twice, 2026-11-21 ~01:51–01:52 UTC). v1 still shows COMPLETE
   (lastRun 00:38:22 UTC) but produced almost nothing. Local run is the
   producer; do not retry the push blindly.
4. **dream-girl GitHub Actions broken repo-wide** (verified 2026-11-21
   ~00:15 UTC): last 25 runs all 3 s failures with zero steps, back to
   ≥Nov 14, incl. the repo's own `ci` on main; control repo
   `mhvnsnt/western-heart` runs fine. Needs owner/admin eyes on repo
   Settings → Actions. Workflow files stay on the branch for re-run.
5. Synfig `bgcolor` renders pure black (0,0,0), not the specified
   (25,25,25) — cosmetic only.
6. Synfig zoom layer: duplicate `<param name="amount">` + a
   `blend_method` warning do not block the render (animated amount wins).
7. Ozzie frame has a grey margin around the diary-pink square — framing
   artifact of the 1280x1280 camera vs the drawing; character + pink bg
   render correctly.

## Tool versions / sources (all public upstream, sha-verified)

- Synfig `SynfigStudio-1.5.5-linux64.appimage`, 115,539,968 B, sha256
  b85aabc26f690a0c150d2143c656c17f358b73abbedf8d01007f15a7a95740e9
  (TYPE 1 AppImage — extracted via 7-Zip + a custom zisofs ISO decoder;
  cannot `--appimage-extract` locally, no FUSE).
- Glaxnimate `glaxnimate-x86_64.AppImage`, 182,682,816 B, sha256
  e0f39cf67b79e80cdbbe8b3d858cab8a7b142e1c17f5944eb09af55fbc4a6347
  (needs Xvfb + `PYTHONHOME=<extract>/usr/`).
- Enve `enve-d919d4d-9_25_22-x86_64.AppImage`, 150,658,760 B, sha256
  00b7081f0dfb8545c6eee31034407305cf63c630a002bd391fa1504eab01b1c0
  (run WITHOUT the extract LD_LIBRARY_PATH; screenshot via ffmpeg
  x11grab while running).
- Tahoma2D `Tahoma2D-linux-clang.tar.gz`, 328,382,822 B, sha256
  6ca474922bfb86cf601b5c0e484461a5b7122000ced96a107a413abbb9cf1561
  (needs libOpenGL.so.0 + `scenes.xml` per finding 1).
