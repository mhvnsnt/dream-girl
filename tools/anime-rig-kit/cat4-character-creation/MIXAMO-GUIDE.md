# Mixamo Guide — Dream Girl quick-rig + retarget path

**What Mixamo is:** Adobe's free auto-rigger + animation library at https://www.mixamo.com/
— upload a humanoid mesh, Mixamo auto-generates a skeleton + skinning, and you can
download the rigged character plus thousands of free mocap-style animations as FBX.
Verified live 2026-11-14 (HTTP 200). Free; **an Adobe account is required**
(sign-in to upload/download). No installer, no download in this category — this is a
web service, not vendored software.

## When to use it on Dream Girl

- **Quick rig for a base body:** when a rig lane needs a working skeleton on a
  Dream Girl base body fast (blocking test, motion test, background character),
  Mixamo is the fastest free route to a skinned, animatable character.
- **Animation reference / retarget source:** its animation library (walk, idle, fight
  moves) can be retargeted onto our own rigs in Blender as timing/pose reference.
- **NOT for final hero rigs:** Tammy / Janae / Quezada hero rigs are built in Blender
  (MB-Lab base + our own rigging, Rain/CloudRig method as reference). Mixamo rigs are
  generic — no face rig, no corrective shape keys, no likeness controls.

## Step-by-step (base body -> rigged FBX -> Blender)

1. **Prepare the base body in Blender first.**
   - Export the base body as **FBX** (or OBJ). It must be a single humanoid mesh.
   - Pose: **T-pose, arms straight out horizontal, legs straight, feet slightly apart.**
     Mixamo's auto-rigger expects this; an A-pose or relaxed pose will misplace joints.
   - Apply transforms (Ctrl+A > All Transforms), remove any existing armature.
   - Facing: Mixamo expects the character facing +Z in FBX space. Blender's
     default FBX export handles this; verify in the Mixamo preview — if the
     character faces backwards, rotate 180° on Z and re-export.
   - Keep it untextured or simply textured — Mixamo ignores materials; re-apply ours
     in Blender after.
   - **Likeness note:** the mesh you upload is OUR base body built from OUR approved
     refs. Mixamo never sees a face photo or a likeness reference — only the mesh.
2. **Upload at mixamo.com:** sign in with the Adobe account, click **Upload Character**,
   choose the FBX. Wait for the processing preview.
3. **Place the markers:** Mixamo shows the uploaded model and asks you to place
   markers on chin, wrists, elbows, knees, groin. Drag them onto the right spots
   (the auto-placement is usually close; fix the wrists/elbows by eye).
   - Check the skeleton preview: shoulders/elbows/knees must sit on the joints.
     Bad placement = bad skinning = redo, don't patch it later.
4. **Auto-rig:** click through; Mixamo skins the mesh to its 65-bone skeleton.
   Download the result as **FBX for Unity** or **FBX for Unreal** — for Blender use
   **"FBX for Unity" with skin ON** (that is the standard skinned rig).
   - Or download **T-pose FBX (no skin)** if you only want the skeleton.
5. **Animations:** in the Animations tab, pick an animation, preview on your character,
   then **Download** with these settings: format FBX, **"With Skin"** unchecked if you
   only want the motion, **"In Place"** checked if you don't want root motion moving
   the character across the floor. Frame rate 30 (or 24 to match the show — pick 24).
6. **Back in Blender:** File > Import > FBX. The Mixamo rig imports as an armature
   with the mesh skinned. Rename the armature (e.g. `MIX_TammyBase`), set the scene
   frame rate to match (24 fps for Dream Girl), and check the rest pose is T-pose.
7. **Retarget to a Dream Girl rig (optional):** use Blender's built-in retargeting
   or the free **Rokoko Studio** / **Auto-Rig Pro**-style workflow — in practice:
   - If the target is another Mixamo-rigged body, animation FBXs drop straight on
     (same skeleton names).
   - If the target is our own hero rig, map bones by name in Blender (Action editor /
     NLA, or the `blender-mixamo-retarget` community approach: rename Mixamo bones to
     match the target rig, then bake the action). Verify every retarget by eye —
     never ship a retarget you haven't watched play.

## Limits — read before relying on it

- **Account required.** Adobe account sign-in; no anonymous use. No card, no payment —
  Mixamo is free, but the account is the gate.
- **Upload leaves our machine.** The base-body mesh is uploaded to Adobe's servers
  for processing. That is the whole point of the service and it is stated honestly
  here: do not upload anything the owner hasn't cleared for upload. A base body
  mesh contains no photo, no name, no likeness reference — but the upload itself is
  still a real transfer to Adobe, so the owner decides per mesh. Never upload a
  finished hero character or a likeness sheet.
- **T-pose required.** Non-T-pose uploads rig badly or fail outright.
- **Generic skeleton, no face.** 65 bones, body only — no facial rig, no fingers
  beyond basic, no corrective shape keys, no squash-and-stretch controls. Not a
  hero rig.
- **Generic animations.** Library moves are stock mocap; they are timing/pose
  reference and blocking material, not Dream Girl performance. Every animation used
  in the show gets re-timed and re-posed to the show's 12-drawings-per-second
  standard by the animation lane.
- **FBX round-trip quirks.** Scale (Mixamo exports in cm; Blender import may need
  a 0.01 scale fix), bone roll, and root-motion handling all need a check pass on
  first import. Verify the first import by eye before batching.
- **Service risk.** Mixamo is a free Adobe service; Adobe could change terms or
  retire it. It is a convenience route, never a dependency — our hero rigs live in
  Blender and in our repos.

## Which Dream Girl lane uses it

- **cast-basebodies coordinator:** quick rigs for blocking/posing base bodies.
- **tammy-rig-v4-fix / quezada-rig-blender:** animation reference + retarget source
  only; never the hero rig itself.
