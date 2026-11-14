# MANIFEST.md — Category 3: SLIGHT-MOVEMENT ANIMATION (Dream Girl anime rig pull-in)

**Pulled:** 2026-11-14 · **Worker:** research+download lane (category 3) ·
**Target Blender:** 5.2.4 (lane target; every add-on below states its own minimum) ·
**Total size:** 4.9 MB (whole category dir) — far under the 1 GB cap ·
**Money spent:** $0 · **Accounts created:** none · **Blender run:** no (no Blender
binary on this VM; parent does all Blender proofs sequentially)

**How this folder came to be (read first):** a parallel worker on the same task
had already written `TOOL-NOTES.md` and the per-tool folders (`wiggle-2-rtx/`,
`wiggle-bones/`, `jiggle-physics/`, `animaide/`, `easeit/`,
`anim-auto-offset/`, `dynamic-skinning/`) into this dir before this worker
started. I did **not** edit `TOOL-NOTES.md`. I independently re-verified every
hash, manifest, licence, `bl_info` and `py_compile` listed below, and I added
the items that worker had not pulled: **EXea Jiggle 1.1.0** and **Editable
Motion Paths 2.0.5** (in `ext/`), the **Spring Bones** clone, the **AnimAide**
clone, the **Wiggle 2 original-source** clone, and the **mayalhc Wiggle 2 v2.1.5**
release zip (in `github/`). Where the two workers disagree, this manifest says
so — one correction matters: **Spring Bones DOES exist as a free add-on**
(`artellblender/springbones`, updated 2026-11-07, "Updated to Blender 5x");
`TOOL-NOTES.md` §10 says it does not exist under that name. It does, it is
pulled here, and it is alpha-grade (see its row).

**Verification done by this worker on every item below:** zip contents listed
(`unzip -l`); `blender_manifest.toml` read where present; `bl_info`
(name/version/blender) read from `__init__.py` where present; LICENSE file
read where present; `python3 -m py_compile` run on **all** Python files —
**all passed**; SHA-256 computed and, for the 8 extensions-platform zips,
matched exactly against the hash published by extensions.blender.org.

**Install (all extension zips):** Blender 4.2+ → drag the `.zip` onto the
Blender window, or Edit → Preferences → Get Extensions → Install from Disk →
pick the zip. Do NOT unzip first. Legacy single-file add-ons (AnimAide zip,
Spring Bones `.py`) install via Edit → Preferences → Add-ons → Install… →
pick the file.

**Who uses these:** all Dream Girl rig lanes (Tammy / Janae / Quezada / Ozzie /
Valerie / Boochie / Terico / Dion rigs) + all douga / inbetween lanes. Pick
**one** spring solver per rig (recommendation: Wiggle 2 RTX first); never run
two spring solvers on the same bones.

---

## PULLED — installable add-ons

### 1. Wiggle 2: RTX Edition — springy / jiggle bones (PRIMARY PICK)

| Field | Value |
|---|---|
| What it does | Real-time spring physics on pose bones — hair, dreads, cloth strips, tails, straps lag behind the body, overshoot, settle. Mesh collision, pinning, per-bone limits, disk cache, one-click bake to keyframes, Sim Mix Layers (non-destructive physics layers over a base animation). The direct answer to "hair moving last" — Quezada's dreads, Tammy/Janae wigs following a head tilt. |
| Version | **2.4.0** (Extensions release 28 Sep 2026) |
| File | `wiggle-2-rtx/add-on-wiggle-2-v2.4.0.zip` |
| Source URL | https://extensions.blender.org/add-ons/wiggle-2/ (source: https://github.com/mayalhc/blender-wiggle-2 ; original: https://github.com/shteeve3d/blender-wiggle-2) |
| Licence | **GPL-3.0-or-later** (LICENSE file in zip; manifest `SPDX:GPL-3.0-or-later`) |
| Size | 79,231 bytes |
| SHA-256 | `a9f904decb1ef8a7c65e1e1f7c3a982c26541931d18f87cd59776cd40643ebd9` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.2.0`, no max; changelog fixes a Blender 5.2-specific display bug; description says "Blender 5.0 and beyond". Maintainer: Chamiseul (authors: shteeve3d, Chamiseul). |
| Install | Drag zip onto Blender window / Install from Disk. Panel: 3D Viewport N-panel → Animation tab. Enable Wiggle on scene → armature → per bone. Bake via Global Utilities → Bake. |
| Lanes | All rig lanes (hair/dread/cloth secondary motion) + douga/inbetween lanes (bake, then hand-tune keys). |

### 2. Wiggle Bones — springy / jiggle bones (CLEAN REFACTOR ALTERNATIVE)

| Field | Value |
|---|---|
| What it does | Same job as Wiggle 2 (springy rigid-body bones, live sim, collision with friction/bounce/stickiness, pinning solvers, one-click bake with preroll + loop support) as a partial refactor of the original aimed at Blender 5.0+, physics behaviour kept intact. Properties moved to Property Groups (no stale ID-properties in .blend files); legacy-data cleanup/migration operator; library-link + override support. Simpler/smaller than RTX — no Sim Mix Layers, no disk cache. |
| Version | **1.1.2** (7 Sep 2026) |
| File | `wiggle-bones/add-on-wiggle-bones-v1.1.2.zip` |
| Source URL | https://extensions.blender.org/add-ons/wiggle-bones/ (source: https://github.com/Hans-xwh/wiggle-bones) |
| Licence | **GPL-3.0-or-later** (LICENSE file in zip; manifest confirms) |
| Size | 27,628 bytes |
| SHA-256 | `9f58389c7702d8a4d768fb0d8b53aebc441032363b9269c97bf5736d0561f8a0` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.5.0`; tagline "Refactor of Wiggle 2, fully fixed for Blender 5.0". Maintainer: Hans Xwh. Note: listing says 4.5+, dev README says 5.0+ — 5.2 is inside either range. |
| Install | Drag zip onto Blender window / Install from Disk. Panel: 3D Viewport properties panel → Animation tab. Bone Pairs feature is flagged work-in-progress (experimental) — do not build on it. |
| Lanes | All rig lanes (fallback if RTX proves too heavy/complex) + douga/inbetween lanes. |

### 3. Jiggle Physics — springy / jiggle bones (VERLET-FORK ALTERNATIVE)

| Field | Value |
|---|---|
| What it does | Wiggle 2 fork re-implementing the sim with a Verlet algorithm — a different, stretchier feel from the other two. Ships presets: Rope, Hair, Tail, Breast, Stiff. Same use: hair/dreads/cloth follow-through. Supports bone squash/stretch and collision with scaled empties. |
| Version | **4.5.3** (16 Aug 2026) |
| File | `jiggle-physics/add-on-jiggle-physics-v4.5.3.zip` |
| Source URL | https://extensions.blender.org/add-ons/jiggle-physics/ (source: https://github.com/naelstrof/blender-jiggle-physics) |
| Licence | **GPL-3.0-or-later** (LICENSE file in zip; manifest confirms) |
| Size | 33,029 bytes |
| SHA-256 | `3261a5a2744261bc1ebf659a588e911b001340a275a4435a3dc50ad2a9bcdd8d` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.2.0`, no max stated, no explicit 5.2 statement found. Maintainer: naelstrof. Parent proof must confirm it loads + bakes on 5.2.4 before any shot depends on it. |
| Install | Drag zip onto Blender window / Install from Disk. Panel: 3D Viewport N-panel (Animation tab) — select a pose bone, check "Jiggle Bone". |
| Lanes | All rig lanes (fallback / feel comparison vs RTX) + douga/inbetween lanes. |

### 4. EXea Jiggle — springy / jiggle bones (LAYERS ORGANISATION)

| Field | Value |
|---|---|
| What it does | Real-time spring dynamics on bone armatures with a **Jiggle Layers system** — organise bones into named layers (Hair, Chest, Clothing, Tails) with solo/mute per layer and per-layer tuning; one-click chain dynamics with falloff; live viewport sim. Ideal for keeping Tammy's wig, Quezada's dreads and outfit cloth on separate tunable layers. |
| Version | **1.1.0** (6 Sep 2026) |
| File | `ext/exea-jiggle-v1.1.0.zip` (added by this worker; no per-tool folder copy) |
| Source URL | https://extensions.blender.org/add-ons/exea-jiggle/ (source: https://github.com/asnise/EXeaJiggle) |
| Licence | **GPL-3.0-or-later** (LICENSE file in zip; manifest confirms) |
| Size | 60,621 bytes |
| SHA-256 | `682e42d04695ad86eafb60738d8164d9a52ab52ca08a919ae070eeeceef203e9` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.2.0`; `bl_info` in `__init__.py` reads version (1, 1, 0), blender (3, 0, 0). Maintainer: Axnise. No explicit 5.2 statement — parent proof must confirm on 5.2.4. |
| Install | Drag zip onto Blender window / Install from Disk. Panel: 3D Viewport N-panel → EXea Jiggle. Packaging quirk: the zip contains the files both at root and inside a Windows-style `EXeaJiggle_Release\` subfolder (backslash paths); install from the zip as-is, Blender reads the root copy. |
| Lanes | All rig lanes (layered jiggle organisation) + douga/inbetween lanes. |

### 5. Dynamic Skinning — velocity-driven secondary motion (EXPERIMENTAL)

| Field | Value |
|---|---|
| What it does | Secondary motion driven ONLY by bone velocity — soft parts lag during a motion, then oscillate and settle when it stops. No sim setup, no collision object, no cache, no rig or weight changes; works on top of the normal Armature modifier. Implements the research paper *Dynamic Skinning: Kinematics-Driven Cartoon Effects for Articulated Characters* (Rohmer et al., IEEE TVCG 2026). The one-switch "make small moves feel alive" pass. |
| Version | **0.1.2** (3 Nov 2026) |
| File | `dynamic-skinning/add-on-dynamic-skinning-v0.1.2.zip` |
| Source URL | https://extensions.blender.org/add-ons/dynamic-skinning/ (source: https://github.com/drohmer/dynamic_skinning — see `blender_addon/`) |
| Licence | **GPL-3.0-or-later** for the add-on package (LICENSE file in zip; manifest confirms). Note: the GitHub repo overall is MIT; the add-on ships GPL-3.0-or-later. Either way free. |
| Size | 21,918 bytes |
| SHA-256 | `717baf62444623b901b27aa16c9a67c408cc3468573a71f0ba74930402e8c51a` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.4.0`, no max. Maintainer: Damien Rohmer. |
| Install | Drag zip onto Blender window / Install from Disk. **Hard caveat (listing): v0.1.x is a first version — the effect runs in real time so playback speed affects the result, and there is NO BAKE yet for a reproducible final render. Preview/feeling only until a bake path exists; do not build a deliverable on it.** |
| Lanes | Rig lanes (preview/feel pass on head tilts + hand moves) — NOT for final shots until bake exists. |

### 6. AnimAide — graph-editor easing / key manipulation (USE WITH CARE)

| Field | Value |
|---|---|
| What it does | Free add-on for manipulating groups of keys across multiple F-curves at once: Ease To Ease, Ease, Blend Ease, Blend Neighbor, Blend Frame, Blend Offset, Anim Offset (freeze time, transform a whole animation at once), key scaling. The "easing that breathes" tool — ease a head tilt or hand move across many bones in one gesture instead of dragging Bezier handles one curve at a time. |
| Version | **v1.0.39** (release 1 Apr 2025; master HEAD commit `d247d7181ab5ab083d66e95649e4055c66fecda1`, 2025-04-01, merge of PR #97 `blender4_fixes`) |
| Files | `animaide/animaide-v1.0.39.zip` (57,564 bytes; source zip of tag `v1_0_39`, top folder `animaide-1_0_39/`) + `github/animaide/` (shallow clone of master, same commit, 316,557 bytes incl. `.git`) |
| Source URL | https://github.com/aresdevo/animaide (docs: https://aresdevo.github.io/animaide/) |
| Licence | **NONE DECLARED** — no LICENSE file in the repo/zip, no SPDX id on the GitHub repo page, no licence header found in `__init__.py` or README. Logged honestly: unknown/unlisted. (Old Blender add-ons distributed this way are conventionally GPL-compatible, but that is not a licence statement.) |
| Size | 57,564 bytes (zip) |
| SHA-256 | `3960fb28d02df5248469f29d08872defe0a2f5011f2b8f31e739a939bcf83755` (zip; no published hash exists to match — GitHub source zip) |
| Blender | `bl_info` reads version **(1, 0, 38)** (tag is v1.0.39 — the in-file version was never bumped) and `blender: (2, 93, 0)`. Dev stopped active work; community reports: AnimOffset broke in 4.1, community fixes exist for 4.2/4.3, mixed reports on 4.5, and a separate Blender-5-only fork circulates as a forum attachment (not a repo — NOT pulled, could not be verified). **No verified AnimAide build for 5.2.** Parent proof tries v1.0.39 once on 5.2.4; if it fails, drop it — EaseIt + Animation Auto Offset cover the easing job with current code. |
| Install | Edit → Preferences → Add-ons → Install… → pick `animaide-v1.0.39.zip`. Panels in the Graph Editor sidebar. If Blender refuses the zip, extract it and install the inner `animaide-1_0_39` folder. |
| Lanes | Douga/inbetween lanes (easing passes) + rig lanes (offset edits) — only if the 5.2.4 proof passes. |

### 7. EaseIt — one-click easing presets (MODERN AnimAide REPLACEMENT)

| Field | Value |
|---|---|
| What it does | Graph Editor + Dope Sheet sidebar panel that applies professional easing curves to selected keyframes in one click — ease in/out, cubic, exponential, bounce, overshoot, etc. The fast path to "easing that breathes" on small moves (head-tilt settle, hand-move overshoot, mouth-open ease) without hand-tweaking Bezier handles per key. |
| Version | **2.0.3** (4 Sep 2026) |
| File | `easeit/add-on-easeit-v2.0.3.zip` |
| Source URL | https://extensions.blender.org/add-ons/easeit/ (source: https://github.com/andycuccaro/easeit-addon) |
| Licence | **GPL-3.0-or-later** (manifest `SPDX:GPL-3.0-or-later`) |
| Size | 66,960 bytes |
| SHA-256 | `9beae6f595258fca61bf82e9764baabfe4355603c14a182169f9618798a0c67c` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.2.0`, no max stated, no explicit 5.2 statement. Maintainer: AndyCuccaro. Parent proof must confirm on 5.2.4. |
| Install | Drag zip onto Blender window / Install from Disk. Panel in Graph Editor and Dope Sheet sidebar. |
| Lanes | Douga/inbetween lanes (easing passes on every slight move) + rig lanes. |

### 8. Animation Auto Offset — offset-editing with easing (MODERN AnimAide COMPANION)

| Field | Value |
|---|---|
| What it does | A new animation-editing mode: any transform change you make is applied as an OFFSET to existing keyframes, so you can re-pose a head tilt or shift a hand move without hand-editing keys in the Graph Editor. Includes an easing window (blend the offset into neighbouring keys, In / Out / In & Out) with a gradient overlay. Covers the AnimOffset half of AnimAide with a maintained, current implementation. |
| Version | **1.5.0** (5 Nov 2026) |
| File | `anim-auto-offset/add-on-anim-auto-offset-v1.5.0.zip` |
| Source URL | https://extensions.blender.org/add-ons/anim-auto-offset/ (source: https://github.com/marekzajac97/anim-auto-offset) |
| Licence | **GPL-3.0-or-later** (LICENSE file in zip; manifest confirms) |
| Size | 20,208 bytes |
| SHA-256 | `7a550ce15522c60bf1eaad619437578c36c2a47a63ed3c4c822d2d2c10241d34` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.4.0`, no max stated. Maintainer: Marek Zajac. Parent proof must confirm on 5.2.4. |
| Install | Drag zip onto Blender window / Install from Disk. Toggle "Offset Editing" in the Graph Editor or Dope Sheet header. NOTE: has no effect while Auto Keying is on. |
| Lanes | Douga/inbetween lanes (nudge-until-real workflow) + rig lanes. |

### 9. Editable Motion Paths — edit animation in the 3D view (GRAPH-EDITOR ALTERNATIVE)

| Field | Value |
|---|---|
| What it does | Edit animation like a mesh, right in the 3D view: the motion of a bone or object becomes a curve you can grab — keys are points, handles are Bezier handles; G/R/S, snapping, proportional editing, extrude, knife and bevel work on it as in Edit Mode. Every change goes straight into the F-Curves. Works on any rig (bones, constraints, IK, drivers, controls) with no setup and nothing to bake; writes only ordinary keys/handles, so files open fine without the add-on. Good for fixing an arc (a hand moving in a straight line instead of a curve) without opening the Graph Editor. Free, and stays free (per the listing). |
| Version | **2.0.5** (12 Nov 2026) |
| File | `ext/editable-motion-paths-v2.0.5.zip` (added by this worker; no per-tool folder copy) |
| Source URL | https://extensions.blender.org/add-ons/editable-motion-paths/ (source: https://github.com/J4m1ns/Editable-Motion-Paths) |
| Licence | **GPL-3.0-or-later** (manifest confirms) |
| Size | 397,503 bytes |
| SHA-256 | `9f50c3199f5153e3f7903810056aa7803af7ca09bfc712123f27533bb1c30683` (matches Extensions published hash) |
| Blender | Manifest `blender_version_min = 4.4.0`; `bl_info` in `__init__.py` reads name "Editable Motion Paths", version (2, 0, 5), blender (4, 4, 0). Maintainer: Jamin. Permission declared: files — "Save view renders when a script asks for one (render_view)". Tested on Blender Studio's production rig Rain. |
| Install | Drag zip onto Blender window / Install from Disk. |
| Lanes | Douga/inbetween lanes (arc fixes, motion-path polish) + rig lanes. |

### 10. Spring Bones — spring / bouncy bone dynamics (ALPHA — EVALUATED, PULLED)

| Field | Value |
|---|---|
| What it does | Adds simple spring/bouncy dynamic motion to bones (position and/or rotation), with Bouncy/Speed/collision parameters and an animation-mode start that supports baking via NLA Bake. The add-on literally named "Spring Bones". |
| Version | master HEAD commit `77ee0fb0de80c6b580d18a664b700e36c0a4a23d` (30 Mar 2026, "Updated to Blender 5x"); repo updated 2026-11-07 per GitHub API |
| File | `github/springbones/` (shallow clone, `--depth 1`; 986,028 bytes incl. `.git`; the add-on itself is the single file `spring_bones.py`, 34,961 bytes) |
| Source URL | https://github.com/artellblender/springbones |
| Licence | **NONE DECLARED** — no LICENSE file in the repo, no SPDX id on the GitHub repo page, no licence text found in README. Logged honestly: unknown/unlisted. |
| Size | 34,961 bytes (`spring_bones.py`) |
| SHA-256 | `356ef16521ed79228d8210cfe53c7da57a05769e290cf11db9e0dc74d7818645` (`spring_bones.py`) |
| Blender | `bl_info` reads name "Spring Bones", version (1, 10, 10), `blender: (2, 80, 0)` — declared minimum is old, but HEAD commit message is "Updated to Blender 5x" (2026-03-30). Author: Artell. **README caveat, verbatim in spirit: "currently in a very early state, alpha-proof of concept… not production ready, it's mainly a toy to play with… User support is not granted."** Treat as an evaluated alternative, not a primary pick. |
| Install | Edit → Preferences → Add-ons → Install… → pick `spring_bones.py`. Panel: Pose Mode → Bone tools → "Spring Bones". Click "Enable Bone" on a child bone, "Start" for interactive or "Start - Animation Mode" for frame-change (supports baking via F3 → Bake → NLA Bake). |
| Lanes | Rig lanes (evaluation / toy-grade fallback only) — the three maintained solvers above are the picks. |
| Correction note | `TOOL-NOTES.md` §10 states no free add-on called "Spring Bones" exists. That is incorrect: this repo exists, is free, and was updated for Blender 5x in 2026. What is true is that it is alpha and not production-ready. |

### 11. Wiggle 2 — source references (NOT the install pick)

| Field | Value |
|---|---|
| What it does | Source reference for the Wiggle 2 lineage. The **install pick is §1 (RTX 2.4.0)** — do not install these. |
| Files | `github/wiggle-2-source/` (shallow clone of https://github.com/shteeve3d/blender-wiggle-2, HEAD `02c4f0f1175cff5a6798229e0a5383dfe00f1221`, 18 Apr 2024; 2,586,903 bytes incl. `.git` + images; `wiggle_2.py` 57,189 bytes, SHA-256 `7333687ae3b6fd20feae8afda649faed1d99bc7b98e92622a8993c09061deac1`; LICENSE = GPL-3.0; `bl_info` version (2, 2, 4), blender (3, 0, 0)) + `github/wiggle2-blender5-v2.1.5.zip` (mayalhc release v2.1.5, 30 Apr 2026, 28,147 bytes, SHA-256 `b219a5d9548865d366be473e9d9c9cdf79f7ad0e7900cef53769364382dbd735`, manifest id `wiggle_2`, version 2.1.5, "Wiggle 2 (5.0 Patched)", GPL-3.0-or-later, Blender ≥ 4.2.0) |
| Licence | **GPL-3.0** (original) / **GPL-3.0-or-later** (mayalhc fork) |
| Status | Original shteeve3d repo is DEAD — last code push 2024-04-18, last release v2.2.3 (Aug 2023, Blender 3.x); breaks on Blender 4.2+. The mayalhc v2.1.5 release is superseded by the Extensions listing v2.4.0 (§1). Kept as source reference only. |

---

## NOT-PULLED — paid / gated / not-found (do not buy, do not subscribe)

### Rokoko plugin — FREE PLUGIN, ACCOUNT-GATED, NO DIRECT ZIP FOUND
- What it is: official Rokoko Blender plugin — live mocap streaming from Rokoko Studio + retargeting of FBX/BVH mocap onto a rigged character. The free retargeting route for Mixamo / Rokoko Motion Library clips.
- Why not pulled: **no direct no-account download link exists.** The plugin is distributed from Rokoko's site and requires a **free Rokoko account** to sign in inside Blender (confirmed in Rokoko's own workflow guide). No GitHub repo or public zip was found (checked 2026-11-14: extensions.blender.org has no Rokoko listing — 404; web search found only the integrations page and tutorials).
- Pull-back path: https://www.rokoko.com/integrations/3d-character-animation-in-blender — create a free Rokoko account there, download the plugin + Rokoko Studio (free Starter tier). No card for Starter. Note: per the parallel worker's research in `TOOL-NOTES.md` §9, Starter's free AI allowance is 30s/month of video-to-motion and live streaming to Blender is a paid feature — treat as a seed-motion source, not a pipeline, until the owner decides.
- Free equivalent already in hand: Mixamo FBX clips retargeted in Blender with the stock tools + the §1–§4 solvers layered on top (no plugin needed for file-based retarget).

### Cascadeur — FREE TIER REAL, NOT VENDORED (installer too large + export lock-in)
- What it is: standalone AI-assisted keyframe animation software (physics tools, inbetweening, AutoPosing, animation unbaking). Current version **2026.2.3** (1 Oct 2026), per the official download page checked 2026-11-14.
- Free tier verified from the official plans page (https://cascadeur.com/plans, fetched 2026-11-14): **Free $0, no time limits** ("for those who get to know Cascadeur. No time limits apply!"). Indie $19/mo monthly / $96 yearly; Pro $49/mo monthly / $396 yearly.
- Why not vendored: installer is **493.52 MB (Windows) / 554.33 MB (Linux) / 497.15 MB (Mac)** — over the ~200 MB vendor cap — and download requires an account. Recorded here as the pull-back path instead.
- Why not a pipeline anyway: Free exports **.casc format only** — no FBX, DAE, USD or glTF — and Free is **non-commercial use only** (confirmed by third-party checks of the same plans page, Sep–Nov 2026). Work cannot get into Blender without the Indie plan, and the owner needs money-first commercial output. Learning/evaluation only; do not build shots in it.
- Pull-back path: https://cascadeur.com/download (official; account required, no card for Free).

### Animation Layers — PAID $30, NOT PULLED
- Price verified 2026-11-14 from the Superhive listing: **$30 single licence** (studio $200), GPL, Blender 3.2–5.1. Turns the NLA editor into a Maya-style layers workflow.
- Free equivalent (already in hand, $0): stock Blender **NLA Editor** layering (see `SECONDARY-MOTION-GUIDE.md` §b) + **Animation Auto Offset 1.5.0** (§8). No gap remains. Cheaper paid layers alternatives also NOT pulled: AnimLayer $9.99, AnimL $15.00 (Superhive, Nov 2026).

### Auto-Rig Pro — PAID ~$50, NOT PULLED (brief price; rigging/retarget)
- Per the brief: ~$50, rigging/retarget tool. Not re-priced in this pass. Free equivalents **Rigify + CloudRig are covered by other categories** — just logged here per the brief. Do not buy for Category 3; nothing in slight-movement animation needs it (retarget of mocap clips can be done with stock Blender + the Rokoko free plugin route above).

### Hair Tool — PAID, NOT PULLED
- Paid hair-card / shell / curve hair generator (Geometry Nodes + Python; 30+ procedural presets, baking, rig with jiggle physics). Prices seen in Nov 2026 sources conflict ($26+ licence start per one guide; $50+ per a comparison table) — logged as paid, exact tier not verified in this pass; either way not free.
- Free equivalent (already in hand, $0): stock Blender hair curves + **Wiggle 2 RTX / Wiggle Bones bone chains** for the anime-hair secondary motion this category needs. No gap remains for Dream Girl's drawn-lock hair.

### Other paid spring/jiggle tools — EVALUATED, NOT PULLED
- **Pegaso Springify** — $8.50, Blender 3.0–4.4 only (not 5.2-compatible). Rotation-based springs, no sim. Free equivalent: §1–§4 solvers. (Researched by the parallel worker; price/version from its listing.)
- **SpringFX** — $15. Free equivalent: §1–§4 solvers. (Researched by the parallel worker.)
- **BoneDynamics Pro** — $15, Blender 4.2–5.2, jiggle + collision physics for bones. Free equivalent: §1–§4 solvers. (Price/version from a Nov 2026 roundup.)

### Additive Keyer — FREE BUT DEAD, NOT PULLED
- Old free layers add-on (`artellblender/additive_keyer`, GitHub, last push 2017-08-17, Blender 2.79). Cannot run on Blender 5.2.4. Noted only so nobody re-finds it. (Researched by the parallel worker.)

### Plask / DeepMotion — FREE TIERS EXIST, NON-COMMERCIAL, NOT PULLED
- Plask Freemium: 15s of motion capture/day, FBX/GLB/BVH export, but ToS limits free use to personal/non-commercial. DeepMotion free plan: 25 credits/month, but also personal/non-commercial only. Both need accounts. Neither can ship into a money-making show on the free tier. (Researched by the parallel worker in `TOOL-NOTES.md` §9; not re-verified by this worker.) Mixamo (free Adobe ID, royalty-free incl. commercial) remains the most immediately usable free mocap-clip source for V3/V4 base motion — no installer, website only: https://www.mixamo.com

---

## Verification log (this worker, 2026-11-14)

- Extensions-platform API (`extensions.blender.org/api/v1/extensions/`, full
  catalog, 1 page, 1,654 items) queried for all 8 extension zips: id, version,
  `blender_version_min`, licence, `archive_size` and `archive_url` recorded;
  downloaded bytes match `archive_size` exactly and SHA-256 matches the
  published `archive_hash` for all 8.
- GitHub API checked for `shteeve3d/blender-wiggle-2` (GPL-3.0, updated
  2026-11-08, HEAD code 2024-04-18), `mayalhc/blender-wiggle-2` (updated
  2026-11-04; releases v2.1.5 / 2.1.4 / 2.1.1 / 2.1.0), `aresdevo/animaide`
  (no licence declared, updated 2026-11-12, releases to v1_0_39),
  `Lauloque/animaide` (fork, updated 2024-12-17 — older, not pulled),
  `artellblender/springbones` (no licence declared, updated 2026-11-07).
- `unzip -l` + extract + `blender_manifest.toml` read for all 9 zips.
  `bl_info` read from `__init__.py` where present (Editable Motion Paths,
  EXea Jiggle, AnimAide, Spring Bones, Wiggle 2 original); the other extension
  zips carry identity in the manifest only (no `bl_info` — normal for the
  extensions format).
- `python3 -m py_compile` on **all** Python files in the folder: **exit 0,
  no errors** (this includes every `.py` in the 9 extracted zips and the 3
  clones; `__pycache__` dirs left by the check were removed afterwards).
- Cascadeur plans page (https://cascadeur.com/plans) and download page
  (https://cascadeur.com/download) fetched 2026-11-14: Free $0 no time limit;
  current 2026.2.3 (1 Oct 2026); installers 493–554 MB.
- Rokoko integrations page
  (https://www.rokoko.com/integrations/3d-character-animation-in-blender)
  fetched 2026-11-14: no direct zip link exposed; plugin is free but needs a
  free Rokoko account sign-in.
- Animation Layers $30 verified from the Superhive listing (Nov 2026).
- No Blender was run (no binary on this VM). No purchase, no subscription, no
  account, no card at any point.

## Files in this folder (final)

| File | Size | SHA-256 |
|---|---|---|
| `wiggle-2-rtx/add-on-wiggle-2-v2.4.0.zip` | 79,231 | `a9f904decb1ef8a7c65e1e1f7c3a982c26541931d18f87cd59776cd40643ebd9` |
| `wiggle-bones/add-on-wiggle-bones-v1.1.2.zip` | 27,628 | `9f58389c7702d8a4d768fb0d8b53aebc441032363b9269c97bf5736d0561f8a0` |
| `jiggle-physics/add-on-jiggle-physics-v4.5.3.zip` | 33,029 | `3261a5a2744261bc1ebf659a588e911b001340a275a4435a3dc50ad2a9bcdd8d` |
| `ext/exea-jiggle-v1.1.0.zip` | 60,621 | `682e42d04695ad86eafb60738d8164d9a52ab52ca08a919ae070eeeceef203e9` |
| `dynamic-skinning/add-on-dynamic-skinning-v0.1.2.zip` | 21,918 | `717baf62444623b901b27aa16c9a67c408cc3468573a71f0ba74930402e8c51a` |
| `easeit/add-on-easeit-v2.0.3.zip` | 66,960 | `9beae6f595258fca61bf82e9764baabfe4355603c14a182169f9618798a0c67c` |
| `anim-auto-offset/add-on-anim-auto-offset-v1.5.0.zip` | 20,208 | `7a550ce15522c60bf1eaad619437578c36c2a47a63ed3c4c822d2d2c10241d34` |
| `ext/editable-motion-paths-v2.0.5.zip` | 397,503 | `9f50c3199f5153e3f7903810056aa7803af7ca09bfc712123f27533bb1c30683` |
| `animaide/animaide-v1.0.39.zip` | 57,564 | `3960fb28d02df5248469f29d08872defe0a2f5011f2b8f31e739a939bcf83755` |
| `github/wiggle2-blender5-v2.1.5.zip` | 28,147 | `b219a5d9548865d366be473e9d9c9cdf79f7ad0e7900cef53769364382dbd735` |
| `github/springbones/spring_bones.py` | 34,961 | `356ef16521ed79228d8210cfe53c7da57a05769e290cf11db9e0dc74d7818645` |
| `github/wiggle-2-source/wiggle_2.py` | 57,189 | `7333687ae3b6fd20feae8afda649faed1d99bc7b98e92622a8993c09061deac1` |
| `github/animaide/` (clone, master @ d247d718) | 316,557 (incl. `.git`) | — (source tree; per-file hashes not listed) |
| `github/springbones/` (clone, master @ 77ee0fb0) | 986,028 (incl. `.git`) | — (source tree) |
| `github/wiggle-2-source/` (clone, main @ 02c4f0f) | 2,586,903 (incl. `.git` + images) | — (source tree) |
| `TOOL-NOTES.md` (parallel worker's notes — not edited by this worker) | 25,054 | — |
| `SECONDARY-MOTION-GUIDE.md` (this worker) | — | — |
| `MANIFEST.md` (this file) | — | — |

**Total: 4.9 MB.**
