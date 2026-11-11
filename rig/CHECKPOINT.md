# CHECKPOINT — Dream Girl 2D Cutout-Puppet Rig Lane
Started: 2026-11-10. Branch: rig/template-v1 (mhvnsnt/dream-girl).
Rule: update after EVERY step. Resume from here, never restart.

## Steps
- [x] 0. Branch rig/template-v1 created from main; this checkpoint written.
- [x] 1. STUDY Gumball XFL puppet structure → docs/puppet-structure-gumball.md (PUSHED, see below)
  Key findings: 4 view puppets (master ¾ + FRONT + FLOPPED + BACK, separate drawn sets);
  master = 15 layers, 13 labeled full-body poses on timeline; HEADCOMP 13 layers;
  MOUTH = 444 frames / 133 labels, viseme-labeled sections, swap via instance firstFrame;
  EYES = sandwich (lines/white masks/pupils separate layers), blink tweens in REF/EXTRAS;
  HEAD base shape also swaps (5 shapes). Pivots stored per instance at the joint.
  Full extraction JSON: workdir gumball-structure.json (56 symbols).
- [x] 2. STUDY existing stacks — findings:
  - TRIPPEDD-Animation-Studio (SSOT): its Gumball kit is REFERENCE-ONLY, license UNKNOWN
    (house-style-source-kits/gumball/README.md) → structure may be studied, donor ART may
    NOT ship. → Test-puppet art = drawn test pieces (see decision below).
  - Mochiichao fresh-start (mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start)
    show/production/rigs/RIG-AND-SHEET-SPEC.md + CAST-RIG-SPECS.md: the house construction
    standard, implemented by BlairWitch (mhvnsnt/BlairWitch). Transferable grammar adopted
    for this template: root stack head/arm_front/torso/legs/arm_back; eye assembly =
    eye + pupil_parent + pupil + lid + mask; mouth frames 1-10 = Preston Blair 10-viseme
    order; arms/legs as pose sets; hair as per-view piece sets; back views BUILT not flipped;
    view codes FR/TQ/SD/BK. This lane = the Blender Grease Pencil implementation of that
    same standard for Dream Girl — wiring, not duplication.
  - cape-jones-rig (~/workspace/cj-defwt2/3d-assets/cape-jones-rig): 3D armature rig
    (cape_jones_rigged_w5r.blend) — not a 2D puppet; nothing to duplicate.
- [x] 3. STUDY industry sources — findings (cited in RIG-SYSTEM.md):
  - Blender Manual, Time Offset Modifier: Fixed Frame mode displays a chosen GP frame
    independent of playhead — manual's own example is "switching between predefined mouth
    shapes", "especially useful for cut-out animation". THE swap mechanism.
  - Blender Rhubarb LipSync add-on pattern: keys the Time Offset frame offset, or an int
    property on a pose bone → our driver design (CTRL bone int props MOUTH/EYES/VIEW).
  - Blender Studio Fundamentals (rigging): vertex group named exactly as bone; Armature
    modifier; layer-name = bone-name convention also used by GP tooling (Gp Select ext).
  - Pose/asset libraries: Blender's built-in Pose Library (asset browser) = the Gumball
    labeled-timeline pose system equivalent.
- [x] 4. Blender version decision + toolchain stand-up
  - Archive download was crawling (~130KB/s); found Blender 5.2.3 already restored at
    ~/workspace/_cj_v5_work/blender-5.2.3-linux-x64/blender (another lane's copy, same
    version as archive decision). Using it. Killed the partial download, deleted partials.
  - API probes done (probe0-5.py in workdir): grease_pencil_add; layers.new; frames.new;
    drawing.add_strokes + attributes['position']; set_vertex_weights(name, idx, w);
    GREASE_PENCIL_TIME modifier mode='FIX', driven prop = 'offset'; GREASE_PENCIL_ARMATURE
    modifier; drivers from pose-bone custom props onto modifier offset + hide_render OK;
    bone color palettes OK; GP materials via create_gpencil_data.
- [x] 5. bpy build script → puppet template (.blend) — DONE (resumed lane, 2026-11-10)
  rig/build_puppet_template.py (575 lines) builds DG_PUPPET_TEMPLATE.blend
  (placeholder art) + DG_TEST_PUPPET.blend (test art) deterministically.
  Verified against spec by structural dump: 37 bones (Gumball tree +
  CTRL_MOUTH/EYES/VIEW/GAZE), 24 drivers, mouth objects = 10 drawings
  (Blair order) behind GREASE_PENCIL_TIME in FIX mode driven by the
  CTRL_MOUTH int prop; eye sandwich (white/pupil/lines/lid × L/R) =
  4 state drawings behind FIX-mode Time Offset driven by CTRL_EYES;
  POSES_LIBRARY action markers STD_STAND@1/WAVE@10/AKIMBO@20/HEAD_TILT@30;
  view sets FR/TQ/BK as separate GP object sets (built, not flipped).
  FIX DURING RESUME: GP armature deformation ignores the armature
  object's own transform → template now parents armature + all GP
  objects to a PUPPET root empty (the spin handle). Rebuild verified
  transform-neutral (rest-pose renders pixel-identical pre/post fix).
- [x] 6. docs/RIG-SYSTEM.md — DONE: piece-cut checklist, pivots, naming,
  swap scheme, gaze/blink, views, bones/controls, GPv3 gotchas (incl.
  new §6.5 spin-root gotcha), production flow, full citations.
- [x] 7. PROOF renders → rig-proof/ (18 PNGs + 4 contact sheets), ALL
  eye-checked by the resumed lane:
  (a) turntable: base TQ / FRONT cut / SPIN 40° / SPIN 90° (edge-on
      side) / BACK cut — NOTE: the pre-resume run's 45°/90° frames were
      INVALID (pixel-identical to base; armature-only rotation no-op).
      Archived in workdir proof_v1_invalid/, replaced by true spins.
  (b) mouth strip ×6 (REST/BMP/NSTD/O1/O2/SMILE) — CTRL_MOUTH only. PASS.
  (c) eye set OPEN/HALF/BLINK/HAPPY + gaze-right — CTRL_EYES/GAZE. PASS.
  (d) bonus poses WAVE@f10 / AKIMBO@f20 from POSES_LIBRARY. PASS.
  Corrected full-set script ships as rig/render_proof.py.
- [x] 8. Final push to rig/template-v1 + report — DONE (see git log on
  branch; deliverables: rig/build_puppet_template.py, rig/render_proof.py,
  rig/DG_PUPPET_TEMPLATE.blend, rig/DG_TEST_PUPPET.blend,
  docs/RIG-SYSTEM.md, rig-proof/*, rig/CHECKPOINT.md).

## Decisions / state
- Blender version: **5.2.3** (from owner's tools archive, chunks 005+006). Why: newest in
  the archive and the version that opens the 5.x files other lanes hit; Grease Pencil v3
  (layers tree) + Time Offset modifier + drivers + pose/asset libraries all present; the
  manual pages cited are the 5.x manual. Runs headless: xvfb-run -a env -u PYTHONPATH.
- Test-puppet art source: **drawn test pieces** (procedurally drawn GP strokes via the
  build script). Why NOT Gumball XFL art: (1) the donor art is vector DOMShape geometry,
  not raster/vector files that import into GP without a full Flash-shape→GP converter;
  (2) owner's own SSOT marks the Gumball kit REFERENCE-ONLY, license UNKNOWN — donor art
  must not ship in the dream-girl repo. The test puppet still validates the Blender rebuild
  against the Gumball structure piece-for-piece (same tree, same swaps, same views).

## Next step
Lane complete. Follow-ups for production (not this lane): per-character
settei → pieces loaded into a template copy per RIG-SYSTEM.md §7; a drawn
pure-side (SD) set does not exist in the Gumball donor or the house
grammar as implemented — side reads are spins/cuts (RIG-SYSTEM.md §4);
add one only if a future brief orders it explicitly.
