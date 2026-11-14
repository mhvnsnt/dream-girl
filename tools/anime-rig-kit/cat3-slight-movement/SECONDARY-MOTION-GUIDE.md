# SECONDARY-MOTION-GUIDE.md — Dream Girl, Category 3: Slight-Movement Animation

**Scope:** how to make Dream Girl *move* like real movement, using stock Blender
plus the Category 3 add-ons in this folder. No Blender was run on this VM to write
this guide; every technique below is a documented stock-Blender feature or a
verified add-on in this folder. Parent proof (on a machine with Blender) must
confirm each step on the real rigs before a shot depends on it.

**The movement bar (lane record):** the show must look like REAL movement, not
photorealism. V3 = a character standing and talking, nothing else. Above V3 =
talking + hair moving in wind, that kind of real. V4 = slight hands, head tilt,
expressions changing, 48fps. Known beats: Quezada point + head tilt, Ozzie ooze
mouth. The rule underneath all of it: **nothing moves in a straight line**
(arcs), **hair moves last** (follow-through / overlap), **easing breathes**
(nothing starts or stops dead).

**Blender Manual references used** (official manual, localized mirrors — same docs):
- Cloth physical properties: https://docs.blender.org/manual/es/3.3/physics/cloth/settings/physical_properties.html
- Cloth examples (cloth on armature, cloth for soft bodies, cloth with wind): https://docs.blender.org/manual/uk/4.4/physics/cloth/examples.html
- F-Curve modifiers: https://docs.blender.org/manual/de/dev/editors/graph_editor/fcurves/modifiers.html
- Graph Editor channels: https://docs.blender.org/manual/id/4.0/editors/graph_editor/channels/introduction.html
- Drivers / shape-key drivers, workflow & examples: https://docs.blender.org/manual/es/4.4/animation/drivers/workflow_examples.html
- Animation introduction: https://docs.blender.org/manual/ru/4.4/animation/introduction.html
- Installing extensions: https://docs.blender.org/manual/pt/dev/editors/preferences/extensions.html
- Installing legacy add-ons: https://docs.blender.org/manual/zh-hans/3.3/editors/preferences/addons.html

---

## (a) Hair / cloth secondary motion in stock Blender

Secondary motion = parts of the character that move *because* the body moved,
a beat later, then settle. For anime hair this is the whole game: stiff hair
reads as a helmet; hair that lags, overshoots and settles reads as alive.

### Option 1 — Bone chains + a spring solver add-on (RECOMMENDED for Dream Girl)
- **What:** the hair (Tammy/Janae wigs, Quezada dreads, Ozzie strands) is rigged
  as chains of small bones; a spring solver add-on drives the chains so they lag
  behind the head, overshoot, and settle. This folder has three solvers that do
  this job: **Wiggle 2 RTX 2.4.0** (primary pick — layered baking, collision,
  5.2-era), **Wiggle Bones 1.1.2** (clean refactor for 5.0+), **Jiggle Physics
  4.5.3** (Verlet solver, stretchier feel, Hair/Rope/Tail presets).
  Also **EXea Jiggle 1.1.0** (jiggle layers per category: Hair / Chest / Clothing /
  Tails) and the original **Spring Bones** single-file add-on (alpha, toy-grade —
  see MANIFEST.md).
- **When to use it:** almost always, for anime hair. It is deterministic
  (bake the sim to keyframes), art-directable per bone (stiffness / damping /
  mass), and cheap. A head tilt keys the head bone; the hair bones follow a few
  frames later. This is the direct answer to "hair moving last."
- **Workflow:** enable the solver at scene level → armature level → per bone
  (head and/or tail of each hair bone). Tune: high stiffness + high damping =
  short, tight follow-through (anime wigs); low stiffness + low damping = loose,
  floaty (long dreads, loose strands). **Bake to keyframes before render** so
  playback speed can never change the result. Never run two spring solvers on
  the same bones.
- **Wind:** add a Wind force field in the scene; the solver reads scene forces,
  so a gentle wind makes hair drift while the character stands still — the
  "talking + hair moving in wind" look above V3.

### Option 2 — Cloth simulation (Physics Properties → Cloth)
- **What:** Blender's cloth solver (springs connecting mesh vertices; bending
  model with linear or angular springs; mass, stiffness, damping, internal
  springs for soft-body-like behaviour, pressure for soft-shelled shapes).
- **When to use it:** real cloth — dresses, skirts, capes, loose sleeves, wide
  collars. Pin the top vertices with a pin vertex group so the garment hangs
  from the shoulders; add Collision to the body mesh; set quality steps ~10–15;
  bake the cache to disk. Also usable for *loose/windy hair* made of mesh strips
  (cloth on an armature — see the manual's cloth examples page).
- **When NOT to use it:** anime hair made of solid sculpted locks. Cloth on
  chunky hair meshes fights the art style and is hard to art-direct; bone
  chains (Option 1) hold the drawn shape. Use cloth where the thing is *actually
  cloth*.
- **Determinism:** always bake the cache (Point Cache → Bake) before render;
  an unbaked cloth sim re-solves per playback and can differ.

### Option 3 — Soft Body (Physics Properties → Soft Body)
- **What:** a spring-based soft-body solver with Goal (how strongly the mesh
  holds its shape), stiffness, damping, and edge/spring settings.
- **When to use it:** ooze and squashy bits — **Ozzie's ooze mouth** is the
  textbook case: a soft-body blob with low goal / low stiffness lags and wobbles
  after the jaw moves. Also belly/cheek jiggle on a jump or a head turn, and
  soft props. Tune goal low for a slow, laggy settle.
- **Caveat:** same as cloth — bake the cache before render.

### Option 4 — Shape keys + drivers (no simulation at all)
- **What:** a shape key stores a deformed version of the mesh (Basis + one key
  per change); a driver links the key's Value (0.0–1.0) to a bone's rotation,
  another shape key, or a control. The manual's driver workflow page shows the
  exact pattern: pose the armature so the problem is visible, add the key on top
  of the armature deformation (enable Edit Mode Display + Cage Editing in the
  Armature modifier), then drive its Value from the bone.
- **When to use it:** expressions actually changing (the V4 requirement) —
  mouth open / ooze, blinks, brow, smile, cheek squash on a head tilt. Also
  corrective keys (fix a joint pinching at an extreme pose) and chained relative
  keys (one bone drives Key 1 then Key 2 in succession — e.g. mouth opens, then
  ooze stretches). Key shape keys **on twos** for the anime feel.
- **Why it matters here:** shape keys are the *only* secondary-motion route
  that is 100% keyframed, 100% deterministic, and 100% art-directed — no solver
  can surprise you. For small face moves, prefer keys over sim.

### Option 5 — Dynamic Skinning add-on (velocity-driven, preview-only for now)
- **What:** implements the research paper *Dynamic Skinning: Kinematics-Driven
  Cartoon Effects* (Rohmer et al., IEEE TVCG 2026). Soft parts lag during a
  motion and oscillate/settle when it stops, driven ONLY by bone velocity — no
  sim setup, no collision, no cache, no rig or weight changes; works on top of
  the normal Armature modifier. In this folder: `dynamic-skinning/`
  v0.1.2, GPL-3.0-or-later, Blender ≥ 4.4.0.
- **When to use it:** a one-switch "make small moves feel alive" preview pass —
  cartoon squash-and-settle on a head tilt or hand move.
- **Hard caveat (stated on the listing):** v0.1.x has **no bake yet** — the effect
  runs in real time, so the result depends on playback speed, and there is no
  reproducible final render. Preview/feeling only until a bake path exists.
  Do not build a deliverable on it.

### Which option for which Dream Girl piece

| Piece | Route | Why |
|---|---|---|
| Tammy / Janae wigs | Bone chains + Wiggle 2 RTX | Holds the drawn lock shapes; bakes clean; wind via force field |
| Quezada dreads (bleached tips) | Bone chains + Wiggle 2 RTX or Jiggle Physics | Long chains need the loose Verlet feel or low stiffness; tips must keep moving after the head stops |
| Ozzie hair / ooze | Bone chains + solver for hair; Soft Body for the ooze mouth | Ooze is a soft-body job, not a bone job |
| Dresses / skirts / capes | Cloth sim, pinned, baked | It is actually cloth |
| Faces (mouth, blink, brow, ooze stretch) | Shape keys + drivers, keyed on twos | Deterministic, art-directed, V4 expressions |
| Whole-body "alive" settle | Dynamic Skinning (preview) then bake the chosen solver's result | Preview the feel, ship the bake |

---

## (b) Easing / polish — graph editor, F-curve modifiers, NLA layering

### Graph Editor basics (the core tool)
- Every animated value is an F-Curve (one curve per bone channel). Select keys,
  set interpolation: **Bezier** (smooth, the default for organic moves),
  **Linear** (mechanical — almost never for bodies), **Constant** (holds — the
  anime "held drawing" feel, use deliberately).
- **Handle types:** Auto-Clamped (smooth, never overshoots — safe default),
  Aligned / Free (hand-tuned ease), Vector (snappy, straight in/out — good for
  a sharp point or a snap head-tilt). A head tilt that *settles* wants
  Auto-Clamped or a Free handle pulled long on the settle side.
- **Per-key easing:** with a key selected, Properties → Active Keyframe →
  Easing: Auto / Ease In / Ease Out / Ease In Out. Ease Out on the key *after*
  a fast move = the move decelerates into the pose (the "breathing" settle).
- **The rule for slight movement:** a small move done with linear interpolation
  looks robotic; the same move with an Ease Out tail looks alive. Always check
  the curve shape, not just the poses.

### F-Curve Modifiers (non-destructive, layered top-to-bottom)
From the manual: modifiers add non-destructive effects that can be adjusted at
any time and layered. The ones that matter for slight movement:
- **Noise:** adds gentle random wobble. Use it for *breathing / idle sway* —
  tiny amplitude, slow scale, on chest / head / hand bones, so a standing-talk
  shot is alive even between lines. Keep amplitude small; anime idle is subtle.
- **Cycles:** loops a curve segment — a looping idle (breath cycle, hair sway)
  without hand-keying every loop.
- **Limits:** clamps a curve's min/max — stops a solver or a hand-tweaked
  overshoot from going past the pose.
- **Envelope:** scales a curve's influence over time — fade a secondary layer
  in/out.
- **Smooth (Gaussian):** reduces noise/detail in a curve — cleans a baked
  solver pass that is too jittery. (Must be first in the stack; incompatible
  with Cycles in the same stack.)
- **Generator / Built-in Function:** procedural curves (e.g. a sine sway) when
  a motion is purely periodic.

### Graph-editor add-ons in this folder (free)
- **AnimAide v1.0.39** (`animaide/` + `github/animaide/`): manipulate groups
  of keys across many F-curves at once — Ease To Ease, Ease, Blend Ease, Blend
  Neighbor, Blend Frame, Blend Offset, Anim Offset (freeze time, transform a
  whole animation at once). The "ease a head tilt across 20 bones in one
  gesture" tool. **Caveat:** `bl_info` targets Blender 2.93; last code 2025-04-01;
  community reports mixed results on 4.5+; no verified 5.2 build. Parent proof
  tries it once on 5.2.4; if it fails, drop it.
- **EaseIt 2.0.3** (`easeit/`): one-click easing presets (ease in/out, cubic,
  exponential, bounce, overshoot) on selected keyframes, Graph Editor + Dope
  Sheet sidebar. The fast path for a head-tilt settle or a hand-move overshoot.
- **Animation Auto Offset 1.5.0** (`anim-auto-offset/`): offset-editing mode —
  any transform change is applied as an OFFSET to existing keyframes, with an
  easing window (In / Out / In & Out) to blend the offset into neighbouring
  keys. The "nudge a small movement until it looks real" tool. Note: no effect
  while Auto Keying is on.
- **Editable Motion Paths 2.0.5** (`ext/`): edit a bone's motion path like a
  mesh, right in the 3D view — grab keys and Bezier handles in world space.
  Good for fixing an arc (a hand that moves in a straight line instead of an
  arc) without opening the Graph Editor.

### NLA Editor — layering (the free answer to paid Animation Layers)
- Push each pass to its own action, then to its own NLA strip: base talk →
  head tilt → hand move → hair settle. Blend with strip influence, mute/solo
  per strip, reorder strips, bake the stack down when the timing is locked.
- This is the layering workflow the paid Animation Layers add-on ($30) puts a
  nicer UI on top of. The stock NLA *is* the free equivalent — see
  MANIFEST.md NOT-PULLED section. Do not buy Animation Layers for this.
- **Layering rule for slight movement:** one real movement per strip. If a
  strip carries two moves, split it — otherwise the timing of one move gets
  dragged by the other.

### Polish checklist (run on every slight-movement shot)
1. Arcs: does every moving part travel on a curve, not a straight line? (Fix
   in Editable Motion Paths or by adding a breakdown key.)
2. Follow-through: does the hair / cloth / ooze arrive *after* the body part
   that caused the move, and settle after it stops? (Solver bake or hand keys.)
3. Ease: does every move decelerate into its pose? (Ease Out tail on the
   landing key; no linear interpolation on bodies.)
4. Overlap: do different parts stop at different frames? (Head stops frame 12,
   hair settles frame 16, ooze frame 18 — never everything on the same frame.)
5. Breathing: is there a Noise modifier or a breath strip so a "standing still"
   shot is never actually still?
6. Bake: is every simulation baked to keyframes / cache *after* the scene fps
   is set? (Set 48 fps first for V4, then bake — baking at 24 and switching to
   48 retimes everything.)

---

## (c) How the V3 → V4 bar maps to concrete techniques

| Bar | What the viewer sees | Concrete technique (no hand-waving) |
|---|---|---|
| **V3** — standing + talking, nothing else | A character stands, mouth moves with the line, body otherwise still — but not frozen: the shot breathes | Mouth: shape keys (open/close, ooze stretch) keyed on twos, driven by the line. Body: Noise F-Curve modifier on chest/head bones (tiny amplitude, slow scale) for breath + a Cycles loop for the idle sway. Hair: static or a very low-amplitude solver pass. NLA: base-talk strip only. |
| **Above V3** — talking + hair moving in wind | Same talk, but the hair is alive — drifting, lagging on every head move, settling after | Add: hair bone chains + Wiggle 2 RTX (or Wiggle Bones) with a Wind force field at low strength; bake the solver pass to keyframes. Head moves now drag the hair a few frames behind. Cloth (if any) gets a pinned cloth sim baked. The talk keys do not change — only the secondary layer is added, as its own NLA strip. |
| **V4** — slight hands, head tilt, expressions changing, 48fps | The character points, tilts the head, the face changes mid-line — one real movement per beat, at 48fps | Add, as separate NLA strips: (1) head-tilt strip — keys with Ease Out tails, arc fixed in Editable Motion Paths, hair solver baked over it; (2) hand-move strip — Quezada point, eased with EaseIt overshoot preset or a hand-tuned Free handle, arc checked; (3) expression strip — shape keys (brow, blink, smile, mouth/ooze) keyed on twos, driven or hand-keyed. Scene fps set to **48** in Output Properties → Frame Rate *before* any bake. Each strip carries ONE movement; strips blend by influence. |
| **Known beats** | Quezada point + head tilt | Head-tilt strip + hand-point strip, timed so the head arrives a beat after the hand starts (overlap), hair solver baked over both. |
| | Ozzie ooze mouth | Jaw/mouth shape keys for the open; Soft Body sim on the ooze mesh (low goal, low stiffness) for the lag/wobble; bake the soft-body cache; ooze settles 2–4 frames after the jaw. |

**The one-line version:** V3 is keys + a Noise modifier. Above V3 is V3 plus a
baked hair solver and wind. V4 is V3 plus one NLA strip per small movement,
each eased, each on an arc, each settling at a different frame, all at 48fps.
