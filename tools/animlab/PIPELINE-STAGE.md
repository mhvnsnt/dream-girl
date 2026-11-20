# AnimLab pipeline stage — dream-girl

Staged 2026-11-20 on branch `tools/animlab-wireup-20261120` (AnimLab wire-up, binaries UNFETCHED — see
`tools/animlab/README.md`).

## Where AnimLab slots in

docs/production/CONSOLIDATED-PIPELINE.md and docs/production/PIPELINE-V2-DRAWN.md (plus docs/PIPELINE-TOOLS.md) exist in this repo. Grease Pencil stays the CORE of the Dream Girl pipeline — AnimLab is EXPERIMENTS ONLY, never a replacement for the Grease Pencil core. AnimLab slots in as an experimental side-stage: Draw (vector) -> Rig/Tween (Bone/Game Bone/Curve/Envelope) -> Composite (node graph, multi-camera) -> Finish (MP4/PNG export). Experimental rigs/composites made in AnimLab are compared against the Grease Pencil core output and only promoted if the owner approves them.

## Stages AnimLab covers (for this show)

1. **Draw** — vector drawing, pegs.
2. **Rig/Tween** — Bone / Game Bone / Curve / Envelope rigging, tweening.
3. **Composite** — node-graph compositing, multi-camera timeline, audio mixer.
4. **Finish** — MP4 / PNG export.

## What AnimLab does NOT do here

- It does not replace this show's existing core pipeline or its locked rules.
- It does not ship unproofed: AnimLab output goes through the same own-eyes / proof
  gate as every other stage before it reaches the owner.
- Binaries are UNFETCHED as of 2026-11-20 (itch 429). Until `fetch-animlab.sh` lands
  them on Release `animlab-v0.2.26`, this stage is docs + fetch route only.
