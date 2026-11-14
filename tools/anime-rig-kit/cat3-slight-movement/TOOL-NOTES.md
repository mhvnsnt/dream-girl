# Cat 3 — Slight-Movement Animation: TOOL NOTES

**Pulled:** 2026-11-14 · **Target:** Blender 5.2.4 · **Worker:** research+download lane
**Rule followed:** FREE only — no card, no payment, no account sign-up that needs a card.
No accounts were created. No Blender was run (parent does all Blender proofs sequentially).
Every Extensions zip below was hash-checked against the SHA-256 published on
extensions.blender.org — all six matched exactly.

**How to judge "good" here (owner's bar):** NOT photorealism — the MOVEMENT looking
real. V3 = standing talking, nothing else moving. More than V3 = talking + hair in wind
looking kind of real. V4 = slight hand movements, head tilt, expressions actually
changing, 48fps. Model scenes: Quezada point + head tilt, Ozzie mouth opening with
ooze — one real movement per scene. Tools must serve: arcs (nothing moves in a
straight line), hair moving last (follow-through/overlap), easing that breathes.

---

## 1. Wiggle 2: RTX Edition — springy/jiggle bones (PRIMARY PICK)

- **What it does:** Real-time spring physics on pose bones — hair, dreads, cloth strips,
  tails, straps lag behind the body, overshoot, and settle. Collision with meshes,
  pinning, per-bone limits, disk cache, one-click bake to keyframes, and Sim Mix
  Layers (non-destructive physics layers blended over a base animation, with a
  composite "Bake Result C"). This is the direct answer to "hair moving last" and to
  Quezada's dreads + Tammy/Janae wigs following a head tilt.
- **Source URL:** https://extensions.blender.org/add-ons/wiggle-2/
  (docs: https://mayalhc.github.io/Wiggle2-RTX/ · source:
  https://github.com/mayalhc/blender-wiggle-2)
- **Version downloaded:** **2.4.0** (28 Sep 2026), file `add-on-wiggle-2-v2.4.0.zip`
  (79,231 bytes). SHA-256 matches the Extensions listing exactly:
  `a9f904decb1ef8a7c65e1e1f7c3a982c26541931d18f87cd59776cd40643ebd9`.
- **Licence:** GPL-3.0-or-later (LICENSE file inside the zip; manifest confirms
  `SPDX:GPL-3.0-or-later`).
- **Blender compatibility: YES for 5.2.** Manifest `blender_version_min = 4.2.0`, no
  max stated. The v2.2.9 changelog explicitly fixes a **Blender 5.2-specific** display
  bug ("Total Limit could show a broken field… on 5.2"), and v2.4.0 fixes a playback
  crash on 4.x/5.0.x. Description says "Blender 5.0 and beyond". This is the most
  actively maintained Wiggle fork (GitHub pushed 2026-11-04; Extensions release
  2026-09-28). NOTE: the GitHub repo's own Releases page still shows v2.1.5
  (30 Apr 2026) — the Extensions listing is the newer source; use the downloaded
  2.4.0, not the older GitHub release.
- **History note:** the original Wiggle 2 by shteeve3d
  (https://github.com/shteeve3d/blender-wiggle-2, GPL-3.0) is DEAD — last push
  2024-04-18, last release v2.2.3 (Aug 2023, Blender 3.x). Do NOT use the original;
  it breaks on Blender 4.2+. The RTX Edition is its maintained successor.
- **Install:** Blender 4.2+ → drag `add-on-wiggle-2-v2.4.0.zip` onto the Blender
  window, or Edit → Preferences → Get Extensions → Install from Disk → pick the zip.
  Enable in the 3D Viewport N-panel → Animation tab → enable Wiggle on the scene,
  then on the armature, then per bone. Bake via Global Utilities → Bake.

## 2. Wiggle Bones — springy/jiggle bones (CLEAN REFACTOR ALTERNATIVE)

- **What it does:** Same job as Wiggle 2 (springy rigid-body bones, live sim, collision
  with friction/bounce/stickiness, pinning solvers, one-click bake with preroll and
  loop support) but a partial refactor of the original aimed at Blender 5.0+ with the
  physics behaviour kept intact. Properties moved to Property Groups (no more stale
  ID-properties left in .blend files), legacy-data cleanup/migration operator,
  library-link + override support. Simpler and smaller than the RTX Edition — no
  Sim Mix Layers, no disk cache. Best if the RTX Edition proves too heavy/complex.
- **Source URL:** https://extensions.blender.org/add-ons/wiggle-bones/
  (source: https://github.com/Hans-xwh/wiggle-bones)
- **Version downloaded:** **1.1.2** (7 Sep 2026), file
  `add-on-wiggle-bones-v1.1.2.zip` (27,628 bytes). SHA-256 matches the Extensions
  listing exactly: `9f58389c7702d8a4d768fb0d8b53aebc441032363b9269c97bf5736d0561f8a0`.
- **Licence:** GPL-3.0-or-later (LICENSE file in zip; manifest confirms).
- **Blender compatibility: YES for 5.2 (stated).** Manifest
  `blender_version_min = 4.5.0`; tagline is "Refactor of Wiggle 2, fully fixed for
  Blender 5.0". Based on the Labhatorian/jurassicjordan fork lineage of the original
  Wiggle 2. NOTE: the Extensions listing says 4.5+ while the developer README says
  5.0+ — either way 5.2 is inside the stated range.
- **Install:** Same drag-and-drop / Install-from-Disk as #1. Panel: 3D Viewport
  properties panel → Animation tab. Bone Pairs feature is flagged work-in-progress
  (experimental) — do not build on it.

## 3. Jiggle Physics — springy/jiggle bones (VERLET-FORK ALTERNATIVE)

- **What it does:** Another Wiggle 2 fork, this one re-implementing the simulation with
  a Verlet algorithm, giving a different (stretchier) feel from the other two. Ships
  presets: Rope, Hair, Tail, Breast, Stiff. Same use: hair/dreads/cloth follow-through.
- **Source URL:** https://extensions.blender.org/add-ons/jiggle-physics/
  (source: https://github.com/naelstrof/blender-jiggle-physics)
- **Version downloaded:** **4.5.3** (16 Aug 2026), file
  `add-on-jiggle-physics-v4.5.3.zip` (33,029 bytes). SHA-256 matches the Extensions
  listing exactly: `3261a5a2744261bc1ebf659a588e911b001340a275a4435a3dc50ad2a9bcdd8d`.
- **Licence:** GPL-3.0-or-later (LICENSE file in zip; manifest confirms).
- **Blender compatibility: LIKELY, needs proof.** Manifest
  `blender_version_min = 4.2.0`, no max stated, and no explicit 5.2 statement was
  found in the listing. Version is current (Aug 2026). Parent proof must confirm it
  loads and bakes on 5.2.4 before any shot depends on it.
- **Install:** Same drag-and-drop / Install-from-Disk as #1.
- **Proof note:** three spring-bone solvers were pulled on purpose (RTX, Wiggle Bones,
  Jiggle Physics) because they feel different. The parent proof should pick ONE for
  the Dream Girl rigs (recommendation: RTX Edition first — newest, explicitly 5.2
-fixed, layered baking) and keep the other two as fallbacks. Do NOT run two
  spring solvers on the same bones at once.

## 4. AnimAide — graph-editor easing / key manipulation (USE WITH CARE)

- **What it does:** Free add-on for manipulating groups of keys across multiple
  F-curves at once: Ease To Ease, Ease, Blend Ease, Blend Neighbor, Blend Frame,
  Blend Offset, Anim Offset (freeze time and transform a whole animation at once),
  key scaling, and more. The "easing that breathes" tool — lets an animator ease a
  head tilt or hand move across many bones in one gesture instead of dragging
  Bezier handles one curve at a time.
- **Source URL:** https://github.com/aresdevo/animaide
  (docs: https://aresdevo.github.io/animaide/)
- **Version downloaded:** **v1.0.39** (1 Apr 2025), file `animaide-v1.0.39.zip`
  (57,564 bytes; source zip of tag `v1_0_39`). SHA-256:
  `3960fb28d02df5248469f29d08872defe0a2f5011f2b8f31e739a939bcf83755`.
  NOTE: the `bl_info` inside still reads version (1, 0, 38) — the tag is v1.0.39,
  the in-file version string was never bumped. The zip's top folder is
  `animaide-1_0_39/` and contains `__init__.py`.
- **Licence:** No licence file found in the repo/zip and no SPDX id on the GitHub
  repo page — licence is UNSTATED. (Blender add-ons distributed via the old
  install path are conventionally GPL-compatible, but that is not a licence
  statement. Logged honestly: unknown/unlisted.)
- **Blender compatibility: NOT STATED — needs proof, treat as at-risk.** `bl_info`
  says `blender: (2, 93, 0)`. The developer stopped active work; community reports
  say AnimOffset broke in Blender 4.1, community fixes exist for 4.2/4.3, and
  forum users in 2025–2026 report mixed results on 4.5 and a separate fork "only
  works in Blender 5" (distributed as a forum attachment, not a repo — NOT pulled
  in, could not be verified). There is NO verified AnimAide build for 5.2. The
  parent proof must try v1.0.39 on 5.2.4 and, if it fails, fall back to #5/#6 below
  (both current and 5.2-era).
- **Install:** Edit → Preferences → Add-ons → Install… → pick
  `animaide-v1.0.39.zip`. Panels appear in the Graph Editor sidebar. If Blender
  refuses the zip, extract it and install the inner `animaide-1_0_39` folder.

## 5. Easeit — one-click easing presets (MODERN AnimAide REPLACEMENT)

- **What it does:** Graph Editor + Dope Sheet sidebar panel that applies professional
  easing curves to selected keyframes in one click — ease in/out, cubic,
  exponential, bounce, overshoot, etc. The fast path to "easing that breathes" on
  small moves (head tilt settle, hand-move overshoot, mouth-open ease) without
  hand-tweaking Bezier handles per key.
- **Source URL:** https://extensions.blender.org/add-ons/easeit/
  (source: https://github.com/andycuccaro/easeit-addon)
- **Version downloaded:** **2.0.3** (4 Sep 2026), file `add-on-easeit-v2.0.3.zip`
  (66,960 bytes). SHA-256 matches the Extensions listing exactly:
  `9beae6f595258fca61bf82e9764baabfe4355603c14a182169f9618798a0c67c`.
- **Licence:** GPL-3.0-or-later (manifest confirms `SPDX:GPL-3.0-or-later`).
- **Blender compatibility: LIKELY, needs proof.** Manifest
  `blender_version_min = 4.2.0`, no max stated, version current (Sep 2026). No
  explicit 5.2 statement found. Parent proof must confirm on 5.2.4.
- **Install:** Same drag-and-drop / Install-from-Disk as #1. Panel in Graph Editor
  and Dope Sheet sidebar.

## 6. Animation Auto Offset — offset-editing with easing (MODERN AnimAide COMPANION)

- **What it does:** A new animation-editing mode: any transform change you make is
  applied as an OFFSET to existing keyframes, so you can re-pose a head tilt or
  shift a hand move without hand-editing keys in the Graph Editor. Includes an
  easing window (blend the offset into neighbouring keys, In / Out / In & Out)
  with a gradient overlay. Directly serves the "nudge a small movement until it
  looks real" workflow, and covers the AnimOffset half of AnimAide with a
  maintained, current implementation.
- **Source URL:** https://extensions.blender.org/add-ons/anim-auto-offset/
  (source: https://github.com/marekzajac97/anim-auto-offset)
- **Version downloaded:** **1.5.0** (5 Nov 2026), file
  `add-on-anim-auto-offset-v1.5.0.zip` (20,208 bytes). SHA-256 matches the
  Extensions listing exactly:
  `7a550ce15522c60bf1eaad619437578c36c2a47a63ed3c4c822d2d2c10241d34`.
- **Licence:** GPL-3.0-or-later (LICENSE file in zip; manifest confirms).
- **Blender compatibility: LIKELY, needs proof.** Manifest
  `blender_version_min = 4.4.0`, no max stated, version current (Nov 2026). No
  explicit 5.2 statement found. Parent proof must confirm on 5.2.4.
- **Install:** Same drag-and-drop / Install-from-Disk as #1. Toggle "Offset Editing"
  in the Graph Editor or Dope Sheet header. NOTE: has no effect while Auto Keying
  is on.

## 7. Dynamic Skinning — velocity-driven secondary motion (NEW, EXPERIMENTAL)

- **What it does:** Adds secondary motion to a rigged character driven ONLY by bone
  velocity — soft parts lag during a motion, then oscillate and settle when it
  stops. No simulation to set up, no collision object, no cache, no rig or weight
  changes; works on top of the normal Armature modifier. Implements the research
  paper "Dynamic Skinning: Kinematics-Driven Cartoon Effects for Articulated
  Characters" (Rohmer et al., IEEE TVCG 2026). For Dream Girl this is the
  "cartoon squash-and-settle on a head tilt / hand move" effect with zero setup —
  the closest thing to a one-switch "make small moves feel alive" pass.
- **Source URL:** https://extensions.blender.org/add-ons/dynamic-skinning/
  (source: https://github.com/drohmer/dynamic_skinning — see `blender_addon/`)
- **Version downloaded:** **0.1.2** (3 Nov 2026), file
  `add-on-dynamic-skinning-v0.1.2.zip` (21,918 bytes). SHA-256 matches the
  Extensions listing exactly:
  `717baf62444623b901b27aa16c9a67c408cc3468573a71f0ba74930402e8c51a`.
  (Same release is also on GitHub as `dynamic_skinning-0.1.2.zip`.)
- **Licence:** Mixed — log honestly: the GitHub repo overall is MIT; the Blender
  add-on package itself ships GPL-3.0-or-later (LICENSE file in zip; manifest
  `SPDX:GPL-3.0-or-later`). Either way free.
- **Blender compatibility: LIKELY, needs proof.** Manifest
  `blender_version_min = 4.4.0`, no max stated, version current (Nov 2026).
  **Caveats, stated on the listing:** v0.1.x is a FIRST version — the effect runs
  in real time so playback speed affects the result, and **there is no bake yet**
  for a reproducible final render. That means: great for previewing/feeling the
  motion, NOT yet usable for a final rendered shot unless the parent proof finds a
  bake workaround (e.g. bake via the Wiggle bake path or keyframe the deformed
  mesh per frame). Do not build a deliverable on it until bake exists.
- **Install:** Same drag-and-drop / Install-from-Disk as #1. Example files (rigged
  cylinder, Spot the cow) are in the GitHub repo, not in this zip.

---

## 8. BUILT-IN BLENDER — no download (the wire-in for secondary motion)

Nothing to install. Blender 5.2.4 already ships everything below; the add-ons above
sit on top of it. Documented here so the parent proof can wire the pipeline without
a download step.

- **Cloth simulation (Physics Properties → Cloth):** real cloth for dresses, skirts,
  capes, loose sleeves. Pin the top vertices (pin group), set quality steps ~10–15,
  add Collision to the body mesh, cache + bake to disk. Use for Tammy/Janae outfits
  where cloth should lag and settle after a move. Bake the sim to shape keys / point
  cache before render so playback is deterministic.
- **Hair curves (Geometry Nodes / Curves):** hair as curves with a Cloth or Soft Body
  sim, or simpler — hair as a bone chain driven by Wiggle 2 (#1). For Dream Girl's
  anime look, bone-chain + Wiggle is the recommended route (deterministic, art-directable,
  bakes to keyframes); curve-cloth is the fallback for loose/windy hair.
- **Soft Body (Physics Properties → Soft Body):** for ooze (Ozzie's mouth ooze),
  squashy bits, jiggle on soft body parts. Goal/length/stiffness tuned low = slow
  laggy settle. Bake to cache.
- **Graph Editor / F-Curves (built-in easing):** the core "easing that breathes" tool.
  Key interpolation modes (T → Ease), Bezier handle types (Auto-Clamped for no
  overshoot, Vector for snappy), F-Curve Modifiers: **Noise** (breathing/idle sway —
  tiny amplitude, slow scale, on chest/head/hand bones for the "alive while standing"
  feel), **Cycles** (looping idle), **Limits** (clamp overshoot). **Bake Sound to
  F-Curves** exists for lip-sync-driven mouth motion. Keyframe easing is per-key
  (Properties → Active Keyframe → Easing: Auto / Ease In / Ease Out / Ease In Out).
- **NLA Editor (built-in layers):** the free answer to "Animation Layers" — push each
  pass (base talk, head tilt, hand move, hair settle) to its own NLA strip, blend
  with strip influence, mute/solo per strip, bake the stack down. This is the layering
  workflow; the paid Animation Layers add-on is only a nicer UI on top of this.
- **Shape Keys + Drivers:** expressions actually changing (V4 requirement) — mouth
  open/ooze, blinks, brow, smile. Drive shape keys from bone transforms or a small
  control rig; key them on twos for the anime feel. Corrective Smooth modifier on
  the mesh helps joints hold volume during small moves.
- **Dope Sheet → Action Editor + Pose Library:** store the Quezada point pose, the
  head-tilt pose, the Ozzie mouth-open pose as pose assets; blend between them.
- **48 fps note (V4):** set scene fps to 48 in Output Properties → Frame Rate. All
  the above tools are fps-agnostic; bake caches AFTER setting 48fps or the timing
  will be wrong.

---

## 9. RESEARCH ONLY — Cascadeur / Rokoko / Plask (NOT downloaded, NO accounts created)

Checked live 2026-11-14 from the vendors' own pricing pages (via current
third-party pricing trackers cross-checked against vendor pages). No installers
downloaded, no accounts created, no cards involved.

### Cascadeur — Free plan: REAL but TRAPPED (not usable as a pipeline)
- **What it is:** standalone keyframe animation software with physics tools,
  inbetweening, AutoPosing, animation unbaking. Genuinely good for hand-making
  realistic slight movement.
- **Free tier:** $0 forever, complete animation/rigging/physics/inbetweening toolset,
  non-commercial use only. **Export is .casc format ONLY** — no FBX, DAE, USD or
  glTF on Free. Nothing else reads .casc, so work cannot get into Blender without
  the Indie plan ($19/mo monthly or $8/mo billed yearly, revenue under $100k/yr).
- **Account needed?** Yes — download requires an account (no card for Free).
- **Verdict:** NOT usable here. It is a learning/evaluation licence, not a pipeline
  — and the owner needs money-first commercial output, which Free explicitly
  forbids. Learn the workflow in it if ever useful; do not build shots in it.
  Source: https://cascadeur.com/plans (checked via pricing trackers Nov 2026).

### Rokoko Studio — Starter plan: FREE, but needs hardware or tiny AI allowance
- **What it is:** motion-capture hub (Smartsuit Pro II, Smartgloves, Face Capture)
  + Vision AI (video-to-motion from a phone video) + Text-to-Motion, with a free
  Blender live-stream plugin.
- **Free tier (Starter):** $0 free forever. Unlimited mocap recording + FBX export
  **from Rokoko hardware** (which the owner does not own — a Smartsuit is ~$2k+,
  NOT free). Without hardware, the only free motion source is Vision AI:
  **30 seconds of video processing per month**, 5 Text-to-Motion scene imports/mo,
  1 month cloud storage. Live streaming to Blender is a PAID feature; custom
  character import/retarget starts on Basic ($10/mo billed yearly).
- **Account needed?** Yes — Rokoko account + Studio desktop app (Windows 10 64-bit
  or Apple-silicon Mac). No card for Starter.
- **Verdict:** MARGINAL. The 30s/month of video-to-motion is real and its FAQ says
  video/text-to-motion data can be used commercially — so one 30-second phone clip
  of a real head tilt / hand move per month could seed a base motion, exported as
  FBX and cleaned in Blender. But 30s/mo is a drip, and no live Blender link on
  Free. Worth one test clip someday; not a pipeline. The free Blender plugin alone
  is useless without hardware or a paid plan.
  Source: https://www.rokoko.com/pricing · https://www.rokoko.com/products/studio

### Plask — Freemium: FREE, but a 15-second daily drip and non-commercial
- **What it is:** browser-based AI motion capture — film a take on a phone, it
  estimates full body + hands, clean up in its editor, export FBX / GLB / BVH.
- **Free tier (Freemium):** $0, no subscription. **15 seconds of motion capture per
  day**, 1 GB storage, FBX/GLB/BVH export included. Standard is $18/mo billed
  yearly (10 min/mo); Pro $50/mo (1 hr/mo).
- **Account needed?** Yes — Plask account (no card for Freemium). ToS limits the
  service to **personal, non-commercial use** outside the paid Commercial plan —
  so free-tier clips cannot go into a money-making show without a paid plan.
- **Verdict:** NOT usable for shipped Dream Girl work (non-commercial + 15s/day).
  Usable only as a free TEST of the video→FBX workflow, or for non-commercial
  practice. 15 seconds a day is actually enough to capture one Quezada-style head
  tilt or one hand move — but the licence blocks shipping it.
  Source: https://plask.ai/pricing (via pricing trackers, last check 2026-11-13).

### Bonus free mocap finds (same research, no accounts created)
- **Mixamo (Adobe):** FREE with a free Adobe ID — no Creative Cloud subscription,
  no card. Library of ready-made idle/talking/gesture clips, auto-rig any bipedal
  humanoid, export FBX. Royalty-free for personal AND commercial projects
  (including games). Limits: bipedal humanoids only; only your last uploaded
  character is stored. **This is the most immediately usable free mocap source for
  V3/V4 base motion** (standing-talk idle, slight hand gestures) — download a clip,
  import FBX into Blender, retarget, layer Wiggle hair on top. No installer; it is
  a website: https://www.mixamo.com
- **DeepMotion (Animate 3D):** FREE plan, no credit card — 25 credits/month
  (1 credit = 1 second, clips up to 20s), retarget onto your own character, export
  FBX/BVH/GLB. BUT free plan is **personal, non-commercial use only**. Same licence
  trap as Plask. Test only. https://www.deepmotion.com

---

## 10. COULD NOT BE OBTAINED FREE (honest list)

- **Animation Layers add-on — PAID, $30, NOT free.** The well-known layers add-on
  (Tal Hershko, Superhive/Blender Market, GPL, Blender 3.2–5.1) costs $30 single
  seat. There is NO legitimate free version. Pirated copies circulate on crack
  sites (e.g. aeblender "free download" posts) — those were NOT downloaded and are
  NOT a legitimate free source. Free replacement that WAS pulled in: Blender's
  built-in NLA Editor (§8) + Animation Auto Offset (§6). Cheaper paid layers
  alternatives (also NOT pulled in): AnimLayer, $9.99 on Superhive.
- **"Spring Bones" as a standalone free add-on — DOES NOT EXIST under that name.**
  No free add-on called "Spring Bones" was found on GitHub or extensions.blender.org.
  The paid tools in this space are SpringFX ($15, Superhive — free trial limited
  to rotation springs on 10 bones) and Pegaso Springify ($8.50, Blender 3.0–4.4
  only, so not 5.2-compatible). The free tools that do the same job ARE the three
  spring solvers pulled in above (§1–§3). No gap remains.
- **Additive Keyer — free but DEAD, not usable on 5.2.** The old free layers add-on
  (artellblender/additive_keyer, GitHub, last push 2017-08-17, Blender 2.79).
  NOT downloaded — it cannot run on Blender 5.2.4. Noted only so nobody re-finds it.
- **Cascadeur Free / Plask Freemium — free but not shippable** (see §9): export
  lock-in (.casc only) and non-commercial licence respectively. Research only.
- **Rokoko Starter — free but hardware-gated** (see §9): unlimited recording needs
  a Smartsuit the owner does not own; the free AI allowance is 30s/month.

---

## 11. WHAT NEEDS A BLENDER PROOF DECISION (parent)

1. **Pick ONE spring solver** for the Dream Girl rigs. Recommended order: (a) Wiggle 2
   RTX 2.4.0 — newest, explicitly 5.2-fixed, layered baking; (b) Wiggle Bones 1.1.2
   if RTX proves too complex; (c) Jiggle Physics 4.5.3 if the Verlet feel fits the
   hair better. Proof: load each on 5.2.4, enable on a hair/dread bone chain, scrub
   a head tilt, bake, check the bake is clean (no explosions, no frozen sim).
   Do not run two solvers on the same bones.
2. **AnimAide v1.0.39 on 5.2.4: does it load at all?** `bl_info` targets Blender
   2.93. If it fails, drop it — Easeit + Animation Auto Offset cover the easing
   job with current code. Do not spend more than one attempt on it.
3. **Easeit 2.0.3 / Anim Auto Offset 1.5.0 on 5.2.4:** both state min 4.2/4.4 with
   no max — confirm they register and their panels appear.
4. **Jiggle Physics 4.5.3 on 5.2.4:** same — confirm it registers and bakes.
5. **Dynamic Skinning 0.1.2:** confirm it runs on 5.2.4 AND decide whether the
   no-bake limitation (real-time only, playback-speed-dependent) blocks it for
   final shots. Until a bake path exists, treat as preview-only.
6. **Built-in path proof:** cloth sim + Wiggle hair + NLA layers + Noise-modifier
   breathing on a standing-talk test (V3 scene), then a head-tilt + hand-move test
   (V4 scene) at 48fps. This is the actual deliverable the tools serve.
7. **Mocap seed decision (optional, no account created yet):** is one 30s/mo Rokoko
   Vision clip or a Mixamo idle clip worth testing as base motion for the V3
   standing-talk scene? Mixamo needs only a free Adobe ID; Rokoko needs an account
   + desktop app. Owner call — do not create accounts without it.

---

## Files in this folder

| File | Size | SHA-256 (first 12) |
|---|---|---|
| `wiggle-2-rtx/add-on-wiggle-2-v2.4.0.zip` | 79,231 | `a9f904decb1e…` |
| `wiggle-bones/add-on-wiggle-bones-v1.1.2.zip` | 27,628 | `9f58389c7702…` |
| `jiggle-physics/add-on-jiggle-physics-v4.5.3.zip` | 33,029 | `3261a5a27442…` |
| `animaide/animaide-v1.0.39.zip` | 57,564 | `3960fb28d02d…` |
| `easeit/add-on-easeit-v2.0.3.zip` | 66,960 | `9beae6f59525…` |
| `anim-auto-offset/add-on-anim-auto-offset-v1.5.0.zip` | 20,208 | `7a550ce15522…` |
| `dynamic-skinning/add-on-dynamic-skinning-v0.1.2.zip` | 21,918 | `717baf624446…` |

Full SHA-256 values are in the per-tool sections above. The six Extensions zips
match their published hashes exactly; AnimAide is a GitHub source zip (no
published hash to match against).
