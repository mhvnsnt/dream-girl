# tools/fla — Adobe Animate / FLA authoring route (Dream Girl)

Wired in 2026-11-12. Owner order: if something is needed and it is not wired in,
wiring it in is the very next thing to do. This is the FLA authoring route for the
Dream Girl puppet rigs.

## What is wired in

**JPEXS Free Flash Decompiler (ffdec) 26.4.0** (2026-10-19, GPL-3.0, Java, runs on Linux)
+ **Eclipse Temurin OpenJDK 21.0.13+9** (LTS). This is the working route on this VM.

- `ffdec_26.4.0.zip` — the ffdec release (21,917,740 B, sha256 recorded in CHECKPOINT.md).
  Unzip it anywhere; run with the JDK below.
- `setup_ffdec.sh` — unzips ffdec + verifies `java -version` (needs a JDK 21; see below).
- `build_fla.py` — builds `DG_QUEZADA_PUPPET_V001.fla` from the front/ pieces (real XFL authoring).
- `validate_fla.py` — validates the .fla (XML well-formed, every Include/media/bin/instance
  resolves) + renders frame 1 from the XFL itself (PIL composite of the rig's own matrices).

### The JDK (not staged in the repo — 347 MB)
Fetch Temurin 21 (x64 Linux, Hotspot, normal) from Adoptium:
`https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jdk/hotspot/normal/eclipse`
Extract and put `bin/java` on PATH. The workdir keeps an installed copy at
`~/workspace/_adobe-animate-wirein-20261112/tools/jdk-21.0.13+9/`.

## PROOF the route works

1. **ffdec opens SWF and exports a real .fla.** Ran on the Gumball puppet SWF:
   `java -jar ffdec/ffdec-cli.jar -export fla proof/gumball008-fla GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008.swf`
   → `GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008.fla`, 416,404 B, valid XFL ZIP
   (208 entries, DOMDocument.xml, 205 LIBRARY entries, stage 2730x1625 @25fps, XFL 2.2).
   **Honest limit:** ffdec's SWF→FLA export renames symbols generically (Symbol 10.xml, …) —
   original library names do NOT survive, and the export is a reconstruction (416 KB) not the
   original .fla (1,740,533 B). The original .fla on disk remains the true reference.
2. **ffdec does NOT open/edit a .fla as a live project.** It opens/edits SWF and EXPORTS
   SWF→FLA/XFL. Only Adobe Animate fully opens/edits .fla (see Blocker below).
   The working authoring path on this VM is **XFL directly**: a modern .fla (CS5+) IS a ZIP
   of XFL XML + media (proven by the Oct 30 lane). `build_fla.py` authors XFL following the
   Gumball puppet structure; `validate_fla.py` proves it structurally.

## BLOCKED — Adobe Animate itself

Adobe Animate **cannot run on this VM**. Exact blockers:
- No Linux build (Windows/macOS only, Creative Cloud, $20.99/mo, no free version/trial).
- Neutron (patched Wine build for Adobe on Linux) explicitly does NOT support Animate.
- The owner's Creative Cloud access is not established. Do NOT ask for credentials, do NOT buy anything.

Consequence: **Animate-open verification of the .fla is the one unproven step.** The rig is
proven structurally (validation: 0 errors) and visually (rendered frame from the XFL itself),
but nobody has opened it in Animate yet. When Animate access exists (owner's machine or a
Windows/macOS box), open `rigs/DG_QUEZADA_PUPPET_V001.fla` and confirm the symbol tree +
frame 1 render. Until then, do not claim Animate-open verification.

## The first rig: Quezada FRONT view

`rigs/DG_QUEZADA_PUPPET_V001.fla` (9,792,813 B) + `rigs/DG_QUEZADA_PUPPET_V001/` (the XFL source).
Stage 1920x1280 @24fps, white void background. Pose: FRONT_POINT (right arm raised, index up).

- **47 symbols, 42 bitmaps.** Master `DG_QUEZADA_PUPPET_V001` → HEADCOMP + 24 part symbols
  (one per piece) + swap libraries EYES_L / EYES_R (OPEN/HALF/CLOSED/HAPPY each) + MOUTH
  (REST + 9 phoneme/hold variants, two label tracks: category + phoneme, Gumball-style).
- **Draw order (top→bottom):** dreads (HAIR_FRONT) > headcomp > arms > torso > legs > boots >
  guardians NIGI/ARA (behind). **Pivots (transformationPoint) at joints**, measured from the
  front-manifest overlap points. **Both eyes, one mouth, dreads in front of the face** — the
  v10 defects (eye-on-dread, only-left-eye, double mouth, third arm) are fixed by construction.
- **Validation: 0 errors** (all XML well-formed; every Include, media href, bin href, and
  bitmap/symbol instance resolves). Symbol tree in `SYMBOL-TREE.md`.
- **Render proof:** `proof/fla_frame1.png` — frame 1 rendered FROM THE FLA's own XFL matrices
  (PIL composite; the local XFL renderer cannot do bitmaps/instances, so this is the honest
  render available on this VM). Figure assembly IoU 0.9609 vs the front reassembly (no-FX;
  with-FX IoU 0.60 because the reassembly excludes the guardian effect layers, which is correct).

## Source pieces + a solved placement problem

Pieces: `~/workspace/_guys-rigs-recut-20261111/rebuild/pieces/front/` (44 in manifest).
The manifest's HEAD_BASE entry was STALE (old 87x207 solid strip — the v1 bad piece). The current
file is the regenerated v2 clean cut (1103x1500, opaque 0.70, pink keyed out). Solved by
**eye-anchored placement**: panel eyes → manifest eye centers, scale 0.248 at (543,1).
Verified by the IoU above. `build_fla.py` carries the placement.

## How to open / edit the rig

- **In Animate (when available):** open `rigs/DG_QUEZADA_PUPPET_V001.fla`. Library = the 47
  symbols; Scene 1 = one keyframe placing the master. Swap eyes/mouth by changing the
  `firstFrame` on the EYES_L / EYES_R / MOUTH instances inside HEADCOMP (single frame + firstFrame).
- **On this VM (no Animate):** edit `build_fla.py` (placements, pivots, swap sets) and re-run it;
  re-run `validate_fla.py` to re-prove it. Or unzip the .fla, edit the XFL XML/PNGs directly,
  and re-zip (keep the same file layout: DOMDocument.xml + .xfl marker + LIBRARY/ + media/ +
  bin/ + META-INF/ + PublishSettings.xml + MobileSettings.xml + mimetype).
- **ffdec on a SWF:** `java -jar ffdec/ffdec-cli.jar -export fla <outdir> <file.swf>`
  (also `-export xfl` for the uncompressed form). `ffdec -help -export` lists all item types.

## OWED (not done, recorded honestly)

- Animate-open verification (blocked above).
- Brow swap set (5 expression brows: angry/neutral/raised/sad/surprised) — the expression brows
  are normalized-frame pieces, not sheet-placed; needs placement work. v1 uses single brow pieces.
- TQ + BACK view rigs (TQ is the v11 lane's work; BACK pieces exist in rebuild/pieces/back/).
- POUCH piece (no source anywhere — manifest _meta).
- HIDE_NECK occluder shape (neck is covered by the tattoo piece in v1).
- Eye variants sad/angry/surprised/wink from the 21-piece expression library (needs sheet placement).
- The 21-piece expression library staging PR is still owed separately.

## Reference

- Gumball puppet standard: `~/workspace/agent-ops/fla-puppets-program-2026-10-30/gumball-dissection.md`
  + `~/workspace/agent-ops/wizard-gang-industry-2026-10-29/src/xfl_render_local.py`
  (local XFL renderer — draws ONE leaf library symbol at a time with DOMShape vector shapes;
  does NOT render bitmaps, instances, matrices, masks, or scenes).
- Minimal valid XFL template: `~/workspace/agent-ops/fla-puppets-program-2026-10-30/xfl-skeleton/`
- Gumball source files: `~/workspace/agent-ops/wizard-gang-v2-put-to-use-2026-10-29/gumball/`
  (GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008.fla, 1,740,533 B) and
  `~/workspace/agent-ops/wizard-gang-real-hands-2026-10-29/gumball_swf/` (5 puppet SWFs).
- Workdir: `~/workspace/_adobe-animate-wirein-20261112/` (CHECKPOINT.md, tools/, rig/, proof/).
