# HARMONY CUTOUT METHOD — the standing method for ALL Dream Girl puppet / rig work

**Status:** STANDING METHOD (owner order 12:12 CT Nov 12). Every puppet/rig lane follows this, every time.
**Source:** Toon Boom Harmony — the industry standard for studio 2D production. Harmony itself is paid; the METHOD is what we wire in. Our implementation runs in Blender (free).
**Sources read in full:**
- Harmony 22 Advanced — How to Rig a Cut-out Character — https://docs.toonboom.com/help/harmony-22/advanced/getting-started/character-building.html
- Harmony 24 Premium — About Character Preparation for a Multi-pose Deformation Rig — https://docs.toonboom.com/help/harmony-24/premium/deformation/about-character-prep-multi-pose-deformation-rig.html
- Harmony 22 Essentials — About Rigging Drawings to Deformations — https://docs.toonboom.com/help/harmony-22/essentials/deformation/about-rigging-with-deformers.html
- Toon Boom Help Centre — Character Design 03: Finalizing the character sheets — https://helpcentre.toonboom.com/hc/en-ca/articles/57134612631955-Character-Design-03-Finalizing-the-character-sheets

---

## 1. WHOSE METHOD THIS IS

The owner's method was COMPLETE. We did not follow it. This doc does not replace his method — it builds on it.

**His method (08:28 CT Nov 12, his words):** use GENERATIVE rig pieces, use the Grease Pencil overlay ON THE ORIGINAL thing, then use the rig pieces to FILL IT INTO THE OVERLAY to piece together the character. That is the placement step.

**The Harmony additions** (the parts around his placement step that the Harmony method supplies):
- the hierarchy / pegs and the pivots (so parts move together correctly),
- the draw order (so front-to-back layering is set explicitly),
- the assembly check against the model sheet (the gate that catches double mouths, eye-on-dread, misplaced noses, missing right eye).

His method IS the placement step of the Harmony method: trace the model → break it into pieces → reassemble to match the model. The Harmony method is his method, completed with the rigging structure and the gate around it.

---

## 2. THE WORKFLOW — 10 STEPS, IN ORDER, NO EXCEPTIONS

### Step 0 — SHEETS FIRST
No rig starts without the turnaround.
- **Character turnaround** — the character from all angles (front, 3/4, side, back). If the character needs to be rigged, line up the character's features as accurately as possible on each view. (Toon Boom: "it is important to line up the character's features as accurately as possible on each view.")
- **Expression sheet** — the character's range of expressions, done on the SAME angle of the head for rigging.
- **Lip-sync sheet** — the mouth shapes on each angle of the turnaround (happy / neutral / sad / angry for important characters).
- **Hands and feet sheet** — the hand and foot positions the character needs during animation.
- **Line-up sheet** — size comparison between characters (when more than one character is in the production).
- Minimum sheets for any production: turnaround, expression, lip-sync, hands/feet. (Toon Boom Help Centre.)

### Step 1 — CLEAN NEUTRAL POSE (T-POSE)
The method starts from a CLEAN NEUTRAL POSE (T-pose / arms-out neutral, facing forward). That clean pose is the base you cut the pieces from AND place the pieces on.
- **Get the pieces FROM that clean pose, place them ON that clean pose**, each different piece a SEPARATE individual thing (one thing per piece, nothing baked in).
- **Do not place pieces on a broken assembly — place them on the clean pose.** A posed / action frame is NEVER the base. A broken assembly is NEVER the base. The clean pose is the only base.
- **Overlay on the clean pose, fill the pieces into the overlay, no guessing.** The Grease Pencil overlay is traced on the clean pose, and the pieces are filled into that overlay.
- In Harmony cutout rigging the character is built in its neutral / model pose and the pieces are cut from and placed on that pose. The turnaround's front view IS the clean neutral pose — arms out, facing forward, all features visible, nothing occluded, nothing posed. If the turnaround's front view is not a clean neutral pose, make one first (generate it from the sheet) before any piece is cut.
- The owner told us this earlier this morning and we did not do it. It is a core step, not an option.

### Step 2 — MODEL
The approved sheet / turnaround IS the model — and its front view is the clean neutral pose from Step 1. Import it into the scene, scale and position it. It is the reference for everything that follows. (Harmony: "To make a character rig, we must first make sure you have a character model to build on. If you have any drawing of a character available, import it into a new scene, then scale and position it to your liking.")
- The reference is ALWAYS the approved portraits + sheets, never the rig, never a render of the model. If the approved portraits are not enough for a step, STOP and report.

### Step 3 — TRACE / BREAKDOWN (the overlay)
Trace the model to break it into pieces. (Harmony: "The main breakdown technique shown here is to trace your model.")
- Grease Pencil overlay ON THE ORIGINAL thing — on the CLEAN NEUTRAL POSE from Step 1. Overlay FIRST — the overlay is added before any piece is placed, never as a record after the fact.
- One piece per layer. One thing per piece — nothing baked in. Hair / dreads / accessories belong to their OWN pieces, never baked into a face-part piece.
- HEAD BASE has NO mouth / eyes / brows baked in. The features are separate pieces that mount on it. (A head base with a mouth baked in + a separate mouth piece = a double mouth. That is a method violation, not a rendering bug.)
- Standard piece list (Harmony 24): Body; Left Ear / Right Ear; Head; Left Eye / Right Eye; Mouth; Left Eyebrow / Right Eyebrow; Nose; Left Arm / Right Arm; Left Hand / Right Hand; Left Leg / Right Leg; Left Foot / Right Foot. **Every paired feature gets BOTH sides.** One eye is not a pair.

### Step 4 — PIECES
Generative rig pieces, one at a time (a sheet of 3–5 pieces at a time, max 5 per image), conditioned on the official sheet + approved portraits (likeness-only). Do NOT cut pieces from posed / action images. **The pieces are cut FROM the clean neutral pose (Step 1), not from a posed frame.**
- Every piece MUST have a real alpha channel (verify PIL: mode == RGBA + alpha histogram, binary 0/255). Report alpha numbers for every piece.
- Bad pieces are NOT deleted. Mark each UNUSED in the checkpoint + a manifest (file name + specific problem).
- Production grids on every piece / frame: CENTER CROSS + FRAME BORDER + SAFE AREA + FIELD GUIDES + PERSPECTIVE GRIDS.

### Step 5 — PLACEMENT (HIS METHOD)
Use the rig pieces to FILL IT INTO THE OVERLAY to piece together the character.
- Overlay FIRST, then the pieces are placed ON the overlay — on the CLEAN NEUTRAL POSE. The overlay is the placement basis.
- Placements are COMPUTED, not guessed. MediaPipe (Pose 33, Face Mesh 468, Hands 21/hand) on REAL photos gives exact pixel coordinates. Record numbers in the lane CHECKPOINT.md.
- Every overlay (screen flash, glow, eyelid, any placed piece) must be placed at the EXACT angle and degree of its target, MEASURED, not eyeballed. Right size + wrong angle = BAD placement.

### Step 6 — PEGS + HIERARCHY
A peg per piece. (Harmony: pegs are a special layer with no drawing, used strictly to offset and transform drawings under their hierarchy, without transforming the drawings directly. Add a parent peg for each drawing layer — this keeps animation keyframes and drawings on separate layers, so position and exposure can be worked independently, and parts can move together and independently.)
- Blender mapping: a bone (armature) or an empty per piece = the peg. The piece plane is parented to its peg; animation goes on the peg, never on the piece directly.
- Parent / child hierarchy: hand → forearm → upper arm → torso; foot → lower leg → upper leg → hips; torso → neck → head; arms to torso, legs to hips. At minimum a hierarchy for each arm and each leg.
- **Master peg** at the root: connects to ALL parts. Manipulate the entire rig from a single layer — position / scale the character relative to the scene, animate its trajectory. (Blender: a master empty or the armature object itself.)

### Step 7 — PIVOTS
Each piece's pivot sits at its joint (shoulder, elbow, wrist, hip, knee, ankle, neck) so rotation happens at the right point. (Harmony: "It is especially important to set the pivot point of these drawings so that the animator can rotate and scale them without issue.")
- A pivot in the wrong place is a placement defect, not a minor offset. Check every pivot against the model sheet before the assembly check.

### Step 8 — DRAW ORDER
The parts are in the correct front-to-back order, set EXPLICITLY. (Harmony: layer order in the Timeline affects render order — layers on top render over layers at the bottom. Nudge a layer's Z-axis position to override the layer order.)
- Blender mapping: object order / Z-offset per piece. Dreads in front of eyes where they hang over them. Hair in front of the face where it hangs over it. Eyes on the face, UNDERNEATH the dreads — never on top of a dread.
- Draw order is a deliberate decision recorded in the piece manifest, not whatever order the pieces happened to load in.

### Step 9 — ASSEMBLY CHECK (THE GATE)
The assembled puppet is compared against the model sheet / turnaround, feature by feature, front + 3/4, own-eyes zoomed. Every feature must match the model.
- **This is the step that was missing.** Pieces were placed and the puppet was called done without checking the assembly against the model sheet. That is how a double mouth, an eye on a dread, a misplaced nose, and a missing right eye all shipped as "PASS".
- FAIL conditions (any one = the puppet is NOT done):
  - a feature the base already has, mounted again as a separate piece (double mouth, double eye);
  - a feature placed on top of another piece it should sit behind (eye on a dread);
  - a feature misplaced or mis-scaled vs the model sheet (nose, eye 5–10px off, 15px too big, 5px too low);
  - a paired feature with only one side made (left eye only, no right eye);
  - a feature that does not match the model sheet in shape, size, or position at any angle.
- The gate runs on renders of the ASSEMBLED puppet (front + 3/4 + stand), never on a single piece in isolation and never on a lane's claim. Zoomed own-eyes reads of the exact regions the owner cares about. A numeric pixel probe runs when a claim is quantitative.
- The assembly check is recorded in the lane CHECKPOINT (what was compared, what passed, what failed, the exact defect + the fix).

---

## 3. BLENDER IMPLEMENTATION

Harmony is paid. The method is wired into Blender (free). Mapping:

| Harmony | Blender (this production) |
|---|---|
| Character model / turnaround | Approved sheet image, imported as reference image plane |
| Trace the model | Grease Pencil overlay, traced ON the original (GPv3 API: `drawing.add_strokes`, `stroke.points[i].position`) |
| Drawing layer per part | Image plane per piece (RGBA, real alpha) |
| Peg | Bone (armature) or Empty per piece; animation on the peg, never the piece |
| Layer hierarchy | Armature bone hierarchy / empty parenting; master peg = master empty or armature object |
| Pivot | Bone head / empty origin at the joint |
| Draw order / Timeline layer order | Object order + Z-offset per piece (recorded in the piece manifest) |
| Drawing substitution (swap eyes/mouths) | Swap the piece image on its plane, or swap the plane; the peg and pivot do not move |
| Kinematic Output (position without deforming) | A bone / empty that carries a part's position without deforming it; never rig a peg directly under a deformer — rig the peg ABOVE the deformation chain |
| Production grids | Grease Pencil frame guides: center cross, frame border, safe area 90%, field guides 10F/8F/6F, perspective rays |

**Tooling (in this repo, `tools/harmony-cutout/`):**
- `harmony_cutout_setup.py` — builds the scaffold in a fresh blend: model reference plane, GP overlay object + frame guides, master peg, the standard bone hierarchy template, the standard piece list. Run headless with `xvfb-run -a blender -b --python harmony_cutout_setup.py -- <args>`.
- `harmony_cutout_audit.py` — the gate script. Audits a puppet blend against the method: piece list vs the Harmony standard list (flags a missing right eye / brow / ear), real-alpha check on every piece (PIL), GP overlay presence, peg + hierarchy + pivot presence, draw-order report. Prints PASS / FAIL per check. Run it before any puppet is called done.
- `PIECE-MANIFEST.json` — the piece-list template (Harmony standard list + draw order + alpha + placement source).
- `ASSEMBLY-CHECKLIST.md` — the per-puppet checklist (the assembly check, step by step).

**Rules that ride on top of the method (standing, from the owner):**
- One thing per piece — nothing baked in.
- Bad pieces are marked UNUSED, never deleted.
- Never use the model as its own reference.
- Likeness is locked: body, faces, hairstyles are locked unless the owner says to change the art style intentionally. (Boochie's dreads stay dreads. The women's hair is wigs — interchangeable.)
- The overlay is added FIRST, then pieces are placed ON it. Never the other way around.
- Render SOLO, one Blender at a time (the VM is memory-pressured). Low res for tests, full res only for the final gate stills.

---

## 4. WORKED EXAMPLE — QUEZADA PUPPET v10 (the first application)

The v10 puppet (PR #86, branch `rig/quezada-puppet-v10`) is the first puppet the method is applied to, via the fix lane. What the assembly check caught on v10 (all defects the old gate missed):
- **Double mouth** — the head base already has a mouth, and a separate mouth piece was mounted on top of it. The pink line the owner saw is the other mouth piece's edge. Fix: head base with no baked-in features; one mouth, not two.
- **Eye on a dread** — the open eye was placed on top of a dread strand. Fix: the eye sits on the face, the dreads hang in front of it (draw order).
- **Misplaced nose** — placed wrong vs the model sheet (owner could not tell if it was a nose). Fix: place from the overlay, verify against the turnaround.
- **Only a left eye** — no right eye was made. Fix: both eyes, left AND right, as separate pieces.
- **Overlay added after placement** — the GP overlay was added to the blend after the clean proof renders, so it did not drive the placement. Fix: overlay FIRST, then place on it. (His method, followed in order.)
- **Placement numbers** (owner, 12:07 CT): the left eye goes over about 5–10 more pixels, scaled down about 15 pixels, moved up about 5 pixels, placed correctly, underneath the dreadlocks, on the face. Those numbers are the starting direction; the final placement is measured from the overlay.

The fix lane's proof (front + 3/4 + stand, assembly check passed against the model sheet) is the first proof under this method. No puppet after v10 is called done without the assembly check.

---

## 5. THE CHECKLIST (short form — the full version is `tools/harmony-cutout/ASSEMBLY-CHECKLIST.md`)

1. Turnaround + expression + lip-sync + hands/feet sheets exist. ☐
2. CLEAN NEUTRAL POSE (T-pose, arms out, facing forward) exists and is the base — pieces cut FROM it, placed ON it. ☐
3. Model imported, scaled, positioned. ☐
4. Overlay traced ON the original clean pose (GP overlay FIRST). ☐
5. Pieces broken down, one per layer, nothing baked in. Head base has NO features baked in. ☐
6. Every piece has real alpha (PIL verified, numbers recorded). ☐
7. Every paired feature has BOTH sides (left AND right eye / brow / ear). ☐
8. Pieces placed ON the overlay (his method), placements computed, numbers recorded. ☐
9. Peg per piece; hierarchy (hand → forearm → upper arm → torso; legs to hips); master peg at the root. ☐
10. Pivots at the joints. ☐
11. Draw order set explicitly (dreads in front of eyes, etc.). ☐
12. ASSEMBLY CHECK: assembled puppet vs model sheet, feature by feature, front + 3/4, own-eyes zoomed. No double features, no feature on top of a piece it should sit behind, no misplaced / mis-scaled feature, no missing side. ☐
13. Proof renders staged; gate recorded in the CHECKPOINT. ☐

A puppet with any box unchecked is NOT done.
