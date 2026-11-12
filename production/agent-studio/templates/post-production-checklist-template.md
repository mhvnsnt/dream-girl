# POST-PRODUCTION CHECKLIST TEMPLATE — Dream Girl
<!-- Deep-wire 2026-11-11. Per-cut post checklist (gap-audit §18: post +
delivery specs were PARTIAL — 24 fps + MP4 named, everything else missing).
The editor owns this checklist (production/agent-studio/roles/editor.yaml).
TOOLCHAIN POINTER: the compositing/timing backbone (OpenToonz/Tahoma2D vs
Blender-only, per audit rank 9) and the install/proof of every post tool
are owned by the dedicated toolchain lane (owner order 2026-11-11 13:42 CT):
docs/production/STUDIO-TOOLCHAIN.md + setup script + proofs. That doc does
NOT exist on main yet — when it lands, this checklist's tool lines point at
it; until then, no tool is claimed installed, configured, or proven running
from this repo. Do not build a competing toolchain doc here. -->

## Header
- Episode / Part / Cut: EP__ / EP__-P__ / CUT ___
- Owner verdict on the cut: APPROVED / REJECTED (only the owner approves a cut; unapproved cuts never enter the edit)
- Checklist file: `episodes/ep01/composites/ep01_p1_cut___post_v1.md`

## Grade
- [ ] Color/light language for this cut: diary-bright pastel / Ito dark pole (per cut, per BIBLE.md)
- [ ] Skin-tone lock holds in the grade (checked against settei, every figure)
- [ ] No color drift across the cut

## Sound (laid in post — clips are built silent)
- [ ] Voiceover sheet complete (`voiceover-sheet-template.md`); every line rendered via voices/voiceover.py; owner heard each voice sample
- [ ] SFX spotted: [list — no SFX list, library, or audio post spec exists in the repo yet (audit §16); flag the gap, never invent a library or mix standard]
- [ ] Music spotted: [list — no music direction exists in the repo yet (audit §16); flag the gap, never invent a composer or temp track]
- [ ] Lip-sync: timed audio consumed via the mouth-library driver (docs/RIG-SYSTEM.md); timing-data gaps recorded, never invented

## Conform / edit
- [ ] Cut order from the e-konte board for this part (never from habit)
- [ ] Transitions timed (incl. the B&W-manga-into-color pull, where it applies)
- [ ] Titles/credits placement per BIBLE.md logo/mark rules

## Delivery (per cut)
- [ ] 24 fps, correct drawing holds (timesheet + DIFF-REPORT.md in the cut folder)
- [ ] MP4 delivered
- [ ] Contact sheet of all character drawings delivered
- [ ] Drawing-count card delivered (character + bg + FX, layer by layer)
- [ ] Character on-model; timing matches influence cadence where relevant

## OPEN — delivery spec gap (audit §18, do not fill by invention)
- [ ] Resolution / aspect-ratio / codec / bitrate standard: NONE EXISTS in the repo. Do not ship a delivery spec until the owner sets one.
- [ ] Platform/distribution plan: NONE NAMED. Do not invent one.
- [ ] Master/archive spec for finished cuts: NONE. Do not invent one.

## Tooling (pointer only)
- Compositing/timing backbone + post tools: per docs/production/STUDIO-TOOLCHAIN.md (PENDING — toolchain lane).
