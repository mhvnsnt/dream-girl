# TAHOMA2D PIPELINE ROUTING — Dream Girl (Lane B)
Date: 2026-11-12 ~23:06 CT | Repo: mhvnsnt/dream-girl (private) | Tahoma2D 1.6.3, branch `tools/tahoma2d`, commit 4854a70
Install: `~/workspace/tools/tahoma2d/Tahoma2D/` (GUI `tahoma2d`, headless `tcomposer`, Rhubarb 1.13.0, bundled ffmpeg)
Project: `~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/` — scenes in `scenes/`, levels in `drawings/`, renders in `outputs/`
Proof: `scenes/ozzie-test.tnz`, 24f @24fps 1280x1280, 12 Ozzie grid-a drawings on twos, own-eyes PASS, pixel-faithful (8/8 sampled pixels).
HARD RULE: `tcomposer` HANGS forever on relative scene paths — ABSOLUTE PATHS ONLY, always via `tools/tahoma2d/render-scene.sh`.

> NOTE ON THE CHECKPOINT: `/tmp/_tahoma2d-pipeline-20261112/CHECKPOINT.md` did not exist when this lane started
> (no such file/dir). It was created by this lane with the baseline below, reconstructed from the task brief +
> the repo state read live (branch `tools/tahoma2d`, HOW-TO-FOR-LANES.md, README.md, WORKFLOW.md).
> DISK NOTE: `df` shows 29G free on /home/hatch, but the brief's disk-quota blocker (writes to ~/workspace
> failing "Disk quota exceeded") is taken as given — this lane wrote NOTHING to ~/workspace, only to /tmp.
> All Tahoma2D outputs must be staged into the repo promptly; local `outputs/` is cache, not storage.

## 1. PIPELINE MAP — where Tahoma2D does best, and where it does NOT belong

Dream Girl pipeline: storyboard/konte → layout → keyframes (genga) → inbetweening (douga) → cleanup → color → compositing/satsuei → editing → sound.

| Stage | Tahoma2D? | Why / which feature |
|---|---|---|
| Storyboard / konte | NO — reference only | Konte stays in docs/storyboard; Tahoma2D reads the timing, doesn't author it. |
| Layout | YES — GOOD | Camera per scene locked to the cut's resolution (1280x1280 intro); pegs for placement. The camera is the framing — if a shot jumps, fix the camera, don't re-crop. |
| Keyframes (genga) | YES — BEST | Xsheet timing + onion skin. Keys placed on twos, onion skin keeps every key on-model vs the approved sheet/portrait. |
| Inbetweening (douga) | YES — BEST | Xsheet on twos + peg easing + squash/stretch + overshoot. This is the smoothness engine. Tweening, NOT interpolation — no RIFE, no AI frame blending, every inbetween a clean solid drawing. |
| Cleanup | YES — GOOD | Vector + raster levels, onion skin. Vector cleanup on levels; transparent backgrounds so scene pink shows through. |
| Color | YES — GOOD | Palettes + paint on levels; diary-pink scene background #FFDCE9 (255,220,233). |
| Compositing / satsuei | NO — NATRON'S JOB | Natron 2.5.0 is already wired and proven (`tools/satsuei/`, graph `cut000b-satsuei-v1.ntp`, 72f proof clip + side-by-side). Tahoma2D has basic FX but it is not the satsuei tool. Do not duplicate Natron's composite in Tahoma2D. |
| Final editing / assembly | NO — NLE / ffmpeg's job | ffmpeg stitches already-rendered frames into the clip and does the final encode. Tahoma2D renders frames; it does not edit the cut. |
| Sound / lip sync | READY, NOT ACTIVE | Rhubarb 1.13.0 is bundled and Tahoma2D applies its phoneme timing to a mouth level — but voices need the owner's decision first. Tool ready, no lane acts on it until then. |
| 3D (mirror/guardian, rigs) | NO — BLENDER'S JOB | Tahoma2D is 2D. No Blender in the intro; Blender stays for the 3D work only. |

Standing rules Tahoma2D does not change: no Blender in the intro (2D douga only); 12 drawings/sec minimum measured from the files, never guessed; no slimming ever (body-check every frame vs the approved sheet); safety check (flash / WCAG + Japan) before showing or staging anything; own-eyes gate every frame before a clip is claimed done; everything lands in the repo (scene + level + frames + clip).

## 2. WHO USES TAHOMA2D FOR WHAT (record)

| Lane | Tahoma2D role | Status |
|---|---|---|
| Ozzie v3 (8dc7c052) | PRIMARY build tool — one .tnz per beat, Xsheet on twos, peg easing for wig unfurl | Active step below — this is the flagship Tahoma2D lane |
| Montray v3 (2df2db63) | NOT a rebuild — post-stage proof scene + fix-up tool only. Satsuei (Natron) finishes first, uninterrupted | Small step below, non-blocking, after stage |
| 000B v2 (relaunched 23:00 CT) | NOT a re-route — Natron v2A/v2B finishes first. One parallel comparison scene for the zombie-overlay beat only | Small step below, non-blocking, after v2B stages |
| Future 2D lanes | Same pattern as Ozzie v3: grid → level → scene → Xsheet on twos → headless render → gate → clip → land in repo | Template: `tools/tahoma2d/dreamgirl-project/` + `build_scene.py` |

## 3. VERBATIM BRIEFS — coordinator sends each to its lane as-is

### 3A. OZZIE v3 — lane 8dc7c052 (RUNNING) — Tahoma2D is your build tool

> OZZIE v3 — TAHOMA2D STEP (Lane B routing, 2026-11-12 ~23:06 CT). Tahoma2D is your PRIMARY build tool for v3 — this is the flagship Tahoma2D lane. TASK: build one Tahoma2D scene per beat in the Dream Girl project (`~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/`), starting from the proven test scene `scenes/ozzie-test.tnz` (12 grid-a drawings on twos, 24f, own-eyes PASS — copy its layout, do not start from scratch). FEATURES TO USE: Xsheet timed on twos (each drawing held 2 frames @24fps); peg easing (position/rotation/scale keys with ease-in/out) for the wig unfurl and the transformation beats — squash/stretch + overshoot on the unfurl, anticipation before each change; onion skin ON for every inbetween; camera locked to 1280x1280 for every beat scene; scene background diary pink #FFDCE9. INPUT: your kept grid cells — v2 f1–72 (base front + wig unfurl), v2 f120–168 (Beauway + zombie-change start), v1 f217–252 (Grid C zombie motion, the ending) — plus your fresh 12-drawing grids for the other beats, cropped into numbered level sequences with TRANSPARENT backgrounds, named `ozzie_v3_<beat>.0001.png … .0012.png` in the project's `drawings/` folder. Build scenes with `tools/tahoma2d/build_scene.py` (adapt it; the ozzie-test scene is the working example) or in the GUI. OUTPUT: one `.tnz` per beat in `scenes/` (e.g. `scenes/ozzie-v3-beatA-wig-unfurl.tnz`), rendered frames in `outputs/` via `bash tools/tahoma2d/render-scene.sh <ABSOLUTE scene path> <ABSOLUTE output path> 1 <LAST_FRAME>` — ABSOLUTE PATHS ONLY, relative paths hang tcomposer forever — then one mp4 per beat via ffmpeg, all landed on branch `cuts/ozzie-transformation` (scene + level + frames + clip). RULES: no static hold over ~12f, no piece moves, no Blender, no rig, no slimming — body-check every frame against the approved sheet. PROOF: own-eyes gate per beat before any clip is shown or staged (likeness vs approved sheet, framing, real movement in every drawing); drawings-per-second measured from the rendered files, never below 12; safety check (flash / WCAG + Japan) before staging. Report per beat: scene path, frame count, measured DPS, gate PASS/FAIL.

### 3B. MONTRAY v3 — lane 2df2db63 (RUNNING, satsuei f63/288) — do NOT rebuild; small post-stage step

> MONTRAY v3 — TAHOMA2D STEP (Lane B routing, 2026-11-12 ~23:06 CT). VERDICT FIRST: do NOT re-route v3 through Tahoma2D. Your satsuei render is in flight (f63/288) and the pre-satsuei cut already earned the owner's "way better" — the current douga already clears the smoothness bar (v2: 511 drawings, 12.0s, 42.58 dps) and Natron is the right satsuei tool. Interrupting the render or rebuilding finished douga in Tahoma2D would burn finished work for no gain. FINISH FIRST, uninterrupted: satsuei → assemble → safety → own-eyes gate + DPS → stage. THEN, after staging, ONE small Tahoma2D step (non-blocking, does not gate anything): build a single proof scene in the Dream Girl project (`~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/`) from a 24–48f excerpt of your finished Montray frames — your smoothest skate beat — as a level sequence in `drawings/` (e.g. `montray_v3_smooth.<NNNN>.png`), timed on the Xsheet on twos with ONE peg-ease pass (easing + squash/stretch on the board and body), camera 1280x1280, diary pink #FFDCE9, rendered headless via `bash tools/tahoma2d/render-scene.sh <ABSOLUTE scene path> <ABSOLUTE output path> 1 <LAST>` (ABSOLUTE PATHS ONLY). OUTPUT: `scenes/montray-v3-smoothness-proof.tnz` + rendered frames + clip, landed on your branch as the template that proves the Tahoma2D path reproduces your smoothness bar for the NEXT Montray beat. PROOF: own-eyes side-by-side of the Tahoma2D proof frames vs your staged satsuei frames (same beat, same DPS measured from the files) + safety check. SECOND USE: if your gate finds a smoothness defect in a specific beat, Tahoma2D is the fix tool — re-time ONLY that defective beat in Tahoma2D with peg easing rather than re-rendering the whole cut, and report the before/after DPS. If the proof scene cannot reproduce the bar, say so plainly with the exact blocker — do not hand-tool around it.

### 3C. 000B v2 — satsuei rendering now (relaunched 23:00 CT, resuming v2A f247 then v2B) — do NOT re-route; one parallel comparison scene

> CUT 000B v2 — TAHOMA2D STEP (Lane B routing, 2026-11-12 ~23:06 CT). VERDICT FIRST: do NOT re-route v2 through Tahoma2D. Natron already covers the flame/zombie overlays — the satsuei graph is proven (`tools/satsuei/graphs/cut000b-satsuei-v1.ntp`, 72f proof clip) and your v2 render is in flight (v2A f247, then v2B). Rebuilding the in-flight composite in Tahoma2D would duplicate proven Natron work and risk the running render. FINISH FIRST: Natron v2A (blue-flame as-is) + v2B (zombie-overlay fix) → assemble both mp4s → safety → own-eyes gate + DPS → stage to `cuts/cut000b-douga`. THEN, after v2B stages, ONE parallel Tahoma2D comparison scene (non-blocking, does not gate v2): build `scenes/cut000b-v2b-overlay-compare.tnz` in the Dream Girl project (`~/workspace/tools/tahoma2d/Tahoma2D/tahomastuff/projects/dreamgirl/`), testing whether Tahoma2D columns can hold the overlays — column 1: flame level, column 2: zombie-overlay level, camera LOCKED to the cut's resolution so framing cannot jump between versions, diary pink #FFDCE9 where the level is transparent — using ONLY the zombie-overlay beat (the v2b fix layer), rendered headless via `bash tools/tahoma2d/render-scene.sh <ABSOLUTE scene path> <ABSOLUTE output path> 1 <LAST>` (ABSOLUTE PATHS ONLY). OUTPUT: the `.tnz` + rendered frames + comparison clip, landed on `cuts/cut000b-douga`. PROOF: own-eyes frame-for-frame comparison of the Tahoma2D overlay beat vs the Natron v2B frames (framing locked? overlay reads correctly? likeness holds? DPS measured from the files, ≥12) + safety check, with a written verdict: if Tahoma2D matches or beats Natron on this beat, the NEXT overlay beat goes Tahoma2D-first; if not, Natron stays the overlay tool and this comparison is the logged decision record. SECOND USE: if the v2 gate demands any NEW douga re-draws, those frames go through the Tahoma2D Xsheet (on twos, onion skin on) — Tahoma2D owns timing of new drawings, Natron owns compositing them.

## 4. SHARED NOTES FOR ALL THREE LANES

- Scene builder: `tools/tahoma2d/build_scene.py` on branch `tools/tahoma2d` — builds a valid `.tnz` (TOStream 71.1, no XML header, `<fxnodes><terminal>` per column or the render comes out blank). Copy and adapt; ozzie-test.tnz is the working example.
- Render wrapper retries up to 3 times — large PNG writes can hit the disk-quota wall (`libpng error: Write Error`, exit 134) even with free space shown; a re-run completes the render. Stage outputs into the repo promptly; local `outputs/` is cache.
- tcomposer needs an X display even headless — the wrapper runs under `xvfb-run -a`.
- Transparent-background levels are what let the scene pink show through; an opaque cell hides it (the ozzie-test grey-pink border is the source cell's own background, not a render error). If transparency isn't possible, put a solid pink image level on the bottom column.
- No lane spawns a duplicate Tahoma2D lane, kills a running lane, or re-routes in-flight work. Questions/blockers go back through the coordinator, not lane-to-lane.
