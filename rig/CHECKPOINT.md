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
- [ ] 2. STUDY existing stacks (TRIPPEDD SSOT, cape-jones-rig, Mochiichao fresh-start)
- [ ] 3. STUDY industry sources (Blender GP rigging docs, Blender Studio practice) — cite
- [ ] 4. Blender version decision + toolchain stand-up (record below)
- [ ] 5. bpy build script → puppet template (.blend)
- [ ] 6. docs/RIG-SYSTEM.md
- [ ] 7. PROOF renders: turntable (front/3-4/side/back), mouth-swap strip (4+), eye-swap/blink set → rig-proof/
- [ ] 8. Final push + report

## Decisions / state
- Blender version: TBD (archive has 4.0.2 + 5.2.x; pick after checking GP LineArt/action-library support needs)
- Test-puppet art source: TBD (Gumball XFL art extraction preferred; fallback drawn test pieces — record reason)

## Next step
Step 1: parse the Gumball XFL LIBRARY tree.
