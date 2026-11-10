# Bootstrap Phase 2 — Tammy likeness portraits (photo-driven)
Method (researched, BIBLE.md): img2img from her REAL photos only,
denoise 0.45-0.6, Illustrious-family SDXL, Lineart/Canny ControlNet,
PuLID ~0.7 where available. NO prompt-from-scratch images belong here.
Skin warm brown LOCKED. Naming: <source>__d<denoise x100>__s<seed>__<stack>.<ext>

Routes — FINAL STATUS 2026-11-10 (lane closed, see CHECKPOINT.md):
- KAGGLE (primary, STAGED-READY): weekly GPU quota exhausted
  (probe error: "Maximum weekly GPU quota of 30.00 hours reached").
  Kernel in kaggle-kernel/tammy-phase2-comfyui/ + dataset
  marsfmmg/tammy-phase2-refs (READY). One push fires the 72-image
  grid when quota resets. Inputs also mirrored in inputs/ here.
- AI HORDE (fallback, FAILED): account kudos 25 vs ~35/job upfront
  at production size (403 KudosUpfront); KaynegIllustriousXL jobs
  at 832x1152 reported is_possible=false; the single completed job
  returned fake-worker garbage (512x512 mosaic, rejected on sight,
  kept only as evidence in the lane workdir, NOT in this repo).
- HF SPACES (fallback, FAILED): Illustrious/Noob Spaces are
  txt2img-only; Qwen-Image-Edit Space has an image endpoint but
  ZeroGPU refuses it (requested duration 240s > max allowed).
PORTRAITS GENERATED: 0 usable. The Phase 2 batch runs on Kaggle
the moment quota lands; curation priority for sources is in
CHECKPOINT.md.
