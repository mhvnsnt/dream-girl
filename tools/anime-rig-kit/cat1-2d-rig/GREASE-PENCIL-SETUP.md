# Grease Pencil setup for Dream Girl 2D cutout puppet slight-movement animation

**Scope:** Blender 5.2.0 LTS (the repo's install of record — see
`~/workspace/dream-girl/setup_toolchain.sh`, `BLENDER_VER=5.2.0`).
Grease Pencil is **built into Blender — there is nothing to download**.
This doc is the exact enable/configure procedure for the Dream Girl rig
lanes (`guys-rigs-recut`, `tammy-rig-v4-fix`, `cast-basebodies`).

**Sources:** Blender 5.2 LTS Manual, Grease Pencil chapter —
https://docs.blender.org/manual/en/5.2/grease_pencil/index.html (fetched
2026-11-14) and
https://docs.blender.org/manual/en/5.2/grease_pencil/introduction.html and
https://docs.blender.org/manual/en/5.2/grease_pencil/animation/introduction.html
— plus the show's rig method (2D cutout puppet: separate drawn pieces on
bones, click-to-swap mouths/eyes, coloured bone controls, Gumball puppets
as the model).

## 1. Start from the 2D Animation template

1. `File > New > 2D Animation` (or start Blender with the "2D Animation"
   project template).
2. What the template already gives you (per the manual):
   - **2D Animation** workspace active.
   - Background set to white; color management **Views = Standard**.
   - Drawing plane set to **Front (X-Z)**.
   - **Line** and **Fill** layers plus some stroke materials pre-configured.
   - Timeline auto-creates a new keyframe when you draw on an empty frame.
   - Onion Skinning on, Auto Keyframe on, camera view active.
3. Set the frame rate to the show standard before animating:
   `Output Properties > Frame Rate` — **24 fps**, playback on twos
   (a new drawing every 2 frames = 12 drawings/sec, the show minimum).

## 2. What a Grease Pencil object is

A Grease Pencil object holds strokes (collections of points) in 3D space.
The manual lists its uses as: **traditional 2D animation, cut-out
animation, motion graphics, storyboarding**. Cut-out is a first-class use:
the manual's animation chapter says a Grease Pencil object can be animated
by **inherited animation** — "causing the object to move based on the
movement of another object (e.g. its parent, hook, **armature**, etc.).
**Useful for cut-out animation for example.**"

## 3. Layer plan for a cutout puppet (one character = one .blend)

Build the character as **separate Grease Pencil objects per body piece**,
not one object with everything in it — that is what lets bones drive
pieces independently and lets you swap a mouth/eye without touching the
rest of the face:

| Piece | GP object / layer | Notes |
|---|---|---|
| torso, pelvis, upper/lower arms, hands, upper/lower legs, feet | one GP object each, or one object with a layer per piece | Each piece gets its own armature bone (see §4). |
| head (base) | its own GP object | Parent to the head bone. |
| hair front / hair back | separate GP objects or layers | Hair back sits behind the torso layer; hair front in front of the face. |
| eyes (each set) | **one layer per eye set** inside the head GP object | Swap = hide layer A, show layer B. |
| mouth library (neutral, smile, open, frown, o, etc.) | **one layer per mouth shape** | Same swap mechanism; see §5. |
| brows, blush, extras | one layer each | Toggle per shot. |

Layer order inside a GP object is the draw order (top = front). Keep the
canonical order: `hair_back, torso, arm_L_back, arm_R_back, leg_L, leg_R,
head_base, eyes_*, mouth_*, brows, hair_front, extras`.

- **Materials:** give every piece a Fill material (flat colour) and a Line
  material (ink outline). Keep one shared material set per character so a
  palette fix touches one place.
- **Vertex groups + weights:** in Draw Mode, turn on **Add Weight Data**
  so new strokes inherit the current vertex group/weights — the manual
  calls this out as the cut-out workflow helper ("adding new drawing on
  the same vertex group without the need to creating it afterwards").

## 4. Rigging the pieces to bones (the puppet)

1. Create an **Armature** in Object Mode, front view, one bone per piece
   (spine, neck, head, upper_arm.L, forearm.L, hand.L, thigh.L, shin.L,
   foot.L, … mirrored).
2. For each GP piece object: select piece, Shift-select armature,
   `Ctrl+P > Armature Deform > With Empty Groups`, then assign the piece's
   strokes to its bone's vertex group in **Weight Paint Mode** (or
   `Object Data Properties > Vertex Groups`).
   - Simpler, show-standard alternative: **parent each piece object
     directly to its bone** (`Ctrl+P > Bone`) with no deformation — pure
     rigid cut-out, exactly the Gumball puppet model. Use this first; only
     add vertex-group deformation where a piece genuinely needs to bend
     (e.g. a long skirt, a floppy hair lock).
3. **Coloured bone controls:** in Pose Mode, select a bone >
   `Bone Properties > Viewport Display > Custom Shape` (use a simple
   circle/arrow mesh) and set **Bone Color** per control group
   (e.g. head = pink, arms = blue, legs = green, face = yellow) — the
   coloured controls the show method requires. Set
   `Armature Properties > Viewport Display > Show > In Front` so controls
   stay clickable over the art.
4. **Mouth/eye swap drivers (the click-to-swap):** do NOT keyframe layer
   visibility by hand per shot. Instead:
   - Add a custom property on the head bone, e.g. `mouth` (int 0–5) and
     `eyes` (int 0–4).
   - Drive each mouth layer's visibility from the property: right-click
     the layer's visibility (eye icon) in the Outliner / use a driver on
     the layer's `hide` — expression `mouth != 0`, `mouth != 1`, …
     (one driver per layer, comparing to its index).
   - In Pose Mode the animator picks a mouth from the bone's custom
     property slider — one click, no layer hunting. Keyframe the property
     on twos for lip-sync (pair with Rhubarb 1.14.0, already pinned in
     `setup_toolchain.sh`, for the phoneme timing).
   - Same pattern for eye sets (blink = `eyes` 0↔1 for two frames).
5. **Slight-movement (idle/breathe) animation:** keep the puppet rigid
   and animate **only the bones**, never redraw the pieces:
   - Idle: 24-frame loop on twos — torso bone ±1–2° rotation + 1–2 px
     Y bob, head bone counter-rotate, hair-front bone lag 1 frame behind.
   - Breathe: chest bone scale 1.00 → 1.02 → 1.00 over 24 frames.
   - Blink: eye layer swap, 2 frames closed every ~72 frames.
   - All motion is bone keyframes in the Dope Sheet / Graph Editor with
     **Constant or Bezier interpolation** per the show's tweening rule
     (clean solid drawings on a tween curve — no AI frame interpolation,
     no smearing).

## 5. Keyframe workflow (from the manual)

- **Auto Keyframe ON** (timeline header, record button): every stroke
  drawn in Draw Mode on a new frame creates a keyframe on the active
  layer's channel automatically. **Keep it ON for drawn animation,
  OFF when posing bones** (bone poses are keyed with `I` in Pose Mode).
- **Dope Sheet > Grease Pencil mode:** channels in the Dope Sheet
  correspond to the active 2D layer — keyframes live per layer, so a
  mouth-swap keyframe never disturbs a head-pose keyframe.
- **Onion Skinning:** `Overlays > Onion Skinning` (or the ghost button in
  the header). Ghosts of the previous/next drawings show while you draw
  in-betweens. Set before/after frame counts in
  `Object Data Properties > Onion Skinning`.
- **Additive Drawing** (Draw Mode options): new frames start from the
  previous frame's strokes — the fast way to draw an in-between that is a
  small move of the last drawing.
- **Multiframe** (faded-lines button next to the mode selector): draw or
  edit strokes across several frames at once — use it to nudge a piece
  (e.g. shift the whole hair mass) across a whole shot instead of
  frame-by-frame.

## 6. Render / export

- Render from the **2D Animation workspace camera** (orthographic,
  front) — `Render > Render Animation`, PNG sequence, then assemble in
  Tahoma2D 1.6.3 (already pinned) or the repo's video pipeline.
- For a piece to leave Blender as a clean cut-out PNG: hide all other
  layers, `Render > Render Image` with `Film > Transparent` on, or use
  COA Tools 2's sprite export (see MANIFEST.md).
- **Do not** export a single flattened still and pan/zoom it as episode
  content — the show bans still-pan as episode content; every second of
  screen time is drawn frames at 12 drawings/sec minimum.

## 7. Checklist before a rig lane calls its puppet done

- [ ] Template is 2D Animation; 24 fps; Standard view transform.
- [ ] Every piece is its own GP object/layer and parented to one bone.
- [ ] Bone controls are custom-shaped and colour-coded; visible In Front.
- [ ] Mouth library ≥ 6 shapes, eye sets ≥ 3, all on driven layer swaps.
- [ ] One idle loop (24f, on twos) plays clean with no piece sliding off
      its bone.
- [ ] Onion skin + auto-key settings match §5; no keyframes on the wrong
      layer channel.
- [ ] Render test: transparent PNG of one frame reads back with the
      right piece order and no missing layer.

## 8. Where the other Cat-1 tools fit

- **COA Tools 2 (v2.3.0)** — the cutout rigging add-on itself: sprite
  import, mesh deformation, weight tools. Install first, build puppets
  with it (see MANIFEST.md).
- **Bluik 0.7.1** — Krita `.OCA` round-trip: layered Krita files come
  into Blender as separate objects/layers, which is exactly the piece
  set §3 needs. Requires Blender 4.2+.
- **Rigby2D 0.5.1** — standalone 2D skeletal editor (not Blender). Use
  for quick standalone puppet tests / reference; not the show pipeline.
- **Krita 6.0.4 / Tahoma2D 1.6.3** — already pinned in the repo toolchain
  (`setup_toolchain.sh`); Krita draws the pieces, Tahoma2D assembles
  shots. Do not re-download.
