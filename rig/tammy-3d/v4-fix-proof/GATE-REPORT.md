# TAMMY RIG v4 FIX — VISUAL GATE REPORT
Lane: visual-gate (12:0x CT Nov 12). Owner order 11:57 CT: STOP MAKING VIDEOS, improve the rig FIRST, prove it looks better, THEN videos. Gate renders only — NO video. NO merge — the owner judges the renders first.

## Renders (all EEVEE, one invocation per frame, TAA 2, no shadows)
Recipe that works on this VM: `xvfb-run -a env -u PYTHONPATH blender-5.2.4 -b --factory-startup --python scripts/render_gate.py`. Memory was 2052–4737 MB available during the run; no OOM on any of the 7 renders.
- `gate_face_front_faceonly.png` — 320×320, 92,891 B — face front, bare (face-only blend, no hair), raw cage (no subsurf)
- `gate_face_34_faceonly.png` — 320×320, 92,857 B — face 3/4, bare, raw cage
- `gate_face_front_sub1.png` — 320×320, 91,176 B — face front, bare, ONE subsurf level 1 (4x)
- `gate_face_front_nodt.png` — 320×320, 91,176 B — face front, bare, one subsurf, DATA_TRANSFER disabled (pixel-identical to sub1 — see below)
- `gate_face_front_full.png` — 320×320, 120,373 B — face front WITH hair (full fix blend), raw cage
- `gate_body_front.png` — 320×480, 140,888 B — body front, full fix blend, raw cage
- `gate_body_side.png` — 320×480, 128,960 B — body side, full fix blend, raw cage

## FACE GATE — better than v4, NOT yet matching the portraits
IMPROVED (visible in the renders, own-eyes):
- Eyes are DARK BROWN — the grey-iris defect is FIXED.
- Lips FULL, glossy brown, defined cupid's bow — close to the portraits.
- Skin warm medium-brown, blush on cheeks — right.
- Cheeks fuller than v4; chin softer/rounder than v4.
- No grey smear over the outer eye corners at front (lid shadow narrowed to the middle of the lid only).
- Hair intact and good (blue bangs + long hair); cross tattoo under left eye, nose stud, spiked choker all present; brows thin, arched, dark.

STILL WRONG (own-eyes, vs the 9 owner portraits):
1. NOSE — biggest defect. Small, narrow, pointed triangle with tiny nostril dots. NOT broad, NOT rounded tip, NOT as wide as an eye (real: nose_w/face_w ~0.25). The nose TEXTURE widen (528×368) did not fix the rendered nose — the nose MESH is too narrow/pointed. Needs mesh work.
2. EYELIDS — lid line sits high with a gap above the iris; eyes show too much white above the iris and read slightly surprised. Lid arch needs lowering (lid control y -24/-27 → -20/-22, measured lid-margin curve, exact angle/degree — owner 11:31 CT overlay-placement rule).
3. Grey/white smear PERSISTS at 3/4 on the far eye's outer edge (gone at front, present at 3/4).
4. Chin/lower face still slightly long — jaw soften owed.
5. Ears stick out oddly (small wing shapes) — covered by hair in the full render, visible bare.
6. Dark band around the neck in the bare renders — likely toon jaw shadow, not a defect; noted, not chased.

## BODY GATE — fixes visible, body still amateur as a whole
IMPROVED (visible): forearm taper reads (gentle taper, the 3x pinch is gone); hands smaller/proportional (longest finger 0.174/0.165); waist cinch visible front and side; body reads thick/curvy; dress fits; hair long down the back; foot flat.
NOTED: arms rest at ~45° A-pose (rigging convention, not a final pose); boots are scene work (bare feet in the gate); tablet pose is a 001R scene issue, not a rig issue.

## TOPOLOGY AUDIT (scripts/audit_topology.py, measured)
- TAMMY_body: 11,845 verts / 11,862 polys. 98.0% quads (11,622), 2.0% tris (240), 0 ngons. Quad ratio GOOD.
- Valence: 11,230 verts 4-valence (94.8%). Poles: 266 3-valence + 286 5+-valence = 552 (4.7%).
- DEFECTS: 166 non-manifold edges (142–166 by build path) + 24 loose edges. Mapped (scripts/map_boundary_loops.py): exactly TWO closed boundary loops — LOOP 0: 84 edges, ring around the torso at CHEST height (z 1.060–1.101); LOOP 1: 58 edges, ring around the torso at WAIST height (z 0.694–0.725). The torso mesh is OPEN at two horizontal rings. The dress covers exactly z 0.7–1.1, which is why nobody noticed.
- DENSITY: head 3,700 / torso 5,059 / legs 3,086 / arms 626 verts ONLY (sparse — why the forearm pinched). Face front region 3,392 verts (dense, but density is not edge flow).
- Modifiers: ARMATURE + SUBSURF DG_smooth_subd (L1) + DATA_TRANSFER DG_face_normals_xrd + SOLIDIFY DG_outline_hull + SUBSURF v4_smooth (L1). TWO subsurfs = 16x total — that is why full subsurf OOMs. 100% smooth polys, 0 sharp edges.

## DECISIVE TESTS
- SUBSURF: one subsurf L1 (4x) renders fine and is visibly SMOOTHER than the raw cage — but the nose/lid/ear SHAPE defects persist. Subdivision smooths; it does not fix cage shape. All earlier renders (v4 lane, 001R v4, this lane) were raw cage (no subsurf) — part of the "faceted" look the owner saw was the missing subdivision, but subdivision alone does not reach the bar.
- DATA TRANSFER / PROXY: TAMMY_head_normal_proxy (1,490 verts, offset (0,-1.562,-0.393)) was NOT updated after the face fix (head median nearest-dist 0.0164, chin 0.0743). BUT render WITH vs WITHOUT the data transfer is PIXEL-IDENTICAL (0/102,400 pixels differ). The skin material's output is EMISSION — an Emission output ignores normals entirely. The Xrd proxy normals have NO effect on the rendered face. The proxy is dead weight in the current material setup. The "faceted" look is NOT a normals issue — it is the GEOMETRY.
- QUADRIFLOW: refused — "The mesh needs to be manifold and have face normals that point in a consistent direction." The operator ran, warned, and left the mesh UNCHANGED. Auto-retopo cannot run on this cage until it is manifold.
- CLEAN TEST: merge-by-distance 0.001 removed 0 verts; normals recalculated; non-manifold stayed 166. Merging does NOT fix open rims. They need bridging/welding or a rebuild.

## TOPOLOGY VIDEOS STUDIED (owner direction 12:04 CT)
- Julien Kaspar (Blender Studio) — "The Puzzle of 'Good' Retopology" — https://www.youtube.com/watch?v=OLwtul3ngB8
- Julien Kaspar — "Stylized Character Workflow" — https://studio.blender.org/training/stylized-character-workflow/
- "Blender Face Retopology Tutorial – Clean Edge Flow for Animation & Deformation" — https://www.youtube.com/watch?v=xzZFQgLdKWk
- "EASY and COMPLETE Character RETOPOLOGY Tutorial | Blender 5.1" — https://www.youtube.com/watch?v=RneUcVxeqRg
- CG Boost retopology walkthrough — https://www.youtube.com/embed/X2GNyEUvpD4
- Bran Sculpts — "Head Retopology" part 4 — summary https://youtubesummary.com/summary/3zyOG5cmYXc
- Kumo — "How to make Anime girl in Blender" — https://www.youtube.com/watch?v=NZQtsomXNNo
- minusT — "Blender Character Modeling for Natural Light and Shadow" — https://www.youtube.com/embed/zrmuxEk3l48
- Rules: https://github.com/73k-y/3D-Workflow-Pipeline/blob/HEAD/TOPOLOGY_REFERENCE.md and https://michael-vl.github.io/learning-wiki/blender/topology/
- Distilled: loops follow deformation (3 concentric eye loops, 3 elliptical mouth loops, poles only at corners); limb loops perpendicular to joint axes; density where the form bends; auto-remesh is a start, never the finish for a hero face.

## QUALITY JUDGMENT (honest, under the owner bar)
The face fix and body fixes are REAL and visible. But the body as a whole is still ~10% of tutorial quality: coarse cage + broken topology (2 open torso rings, sparse arms, face loops that do not produce the right nose/lid shapes) + a material whose Emission output ignores normals. PATCHING CANNOT REACH THE BAR. The nose/lid/jaw shape patches (FIX #3/#4/#5) were deliberately NOT applied to this cage — that would present a patched amateur body as improved, which the owner forbade. The shape fixes belong in the REBUILD.

## REBUILD PLAN (for the successor lane)
1. Use the current fixed mesh as the SHRINKWRAP REFERENCE SURFACE (proportions verified by MediaPipe; face textures verified) — do not remodel proportions from scratch.
2. Retopologize with pro loops from the videos above: 3 concentric eye loops, 3 elliptical mouth loops, nose loop, jaw loop, limb loops perpendicular to joint axes, denser arms/hands. Target ~25k quads (2x current cage), ~0 non-manifold, >98% quads.
3. Re-UV + re-weight (transfer weights from the old mesh) + re-bind to TAMMY_rig.
4. Apply the held shape fixes IN the rebuild: nose mesh widen + round tip, lid arch lower (measured lid-margin curve), jaw soften.
5. Render the rebuilt cage WITH one subsurf (4x) and gate own-eyes vs the 9 portraits before any video. Method: Shonzo + Kumo tutorial method + the retopology videos above (Julien Kaspar first).

## Files in this staging (branch rig/tammy-3d-anime-v4-fix, second commit)
- `rig/tammy-3d/v4-fix-proof/GATE-REPORT.md` (this file)
- `rig/tammy-3d/v4-fix-proof/CHECKPOINT.md` (updated, full record)
- `rig/tammy-3d/v4-fix-proof/gate-renders/gate_face_front_faceonly.png` + `gate_face_34_faceonly.png` + `gate_face_front_sub1.png` + `gate_face_front_nodt.png` + `gate_face_front_full.png` + `gate_body_front.png` + `gate_body_side.png`
- `rig/tammy-3d/v4-fix-proof/scripts/render_gate.py` + `audit_topology.py` + `inspect_normals_nm.py` + `check_proxy_stale.py` + `retopo_test.py` + `clean_test.py` + `map_boundary_loops.py` + `inspect_nose_lid_jaw.py`
- `rig/tammy-3d/v4-fix-proof/audit_topology.log` + `inspect_normals_nm.log` + `check_proxy_stale.log` + `retopo_test.log` + `clean_test.log` + `map_boundary_loops.log`
