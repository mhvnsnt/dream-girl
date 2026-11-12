# CUT 001R v3 — Provenance

- Method: Blender 5.2.4 (EEVEE, ortho camera), 19-bone cutout rig, image planes
  with Emission + alpha (no shading), Grease Pencil overlay (viewport-only),
  background far/near plates (PIL-painted, assembly only).
- Pieces: 16 cropped images from the v2-support set + deepwire fixed pieces
  (head_d45 / head_half / head_blink, hairback_v2, choker, torso, legs, boots,
  tablet, hand_R, sleeve_R, arms). Cropped to content bbox +4px pad.
- Likeness: Tammy V4 sheet (v1 eyes, v2 nose+lips, v3 body = official body).
  Skin tone held. Thick body, never slimmed.
- No Horde, no interpolation/RIFE, no video-gen, no hand-tooling/PIL grafts,
  no flat cutouts. Tweening (bone keyframes), not interpolation.
- Render: 96 frames @24fps, 940x2282, EEVEE, ~14s/frame CPU.
- Assembly: ffmpeg libx264, crf 18, yuv420p, faststart.
- Previous lane (6b2873df) died ~19:33 CT Nov 11 without a CHECKPOINT.md;
  successor lane reconstructed from workdir files and finished the cut.
