# Bootstrap Phase 2 — Tammy likeness portraits (photo-driven)
Method (researched, BIBLE.md): img2img from her REAL photos only,
denoise 0.45-0.6, Illustrious-family SDXL, Lineart/Canny ControlNet,
PuLID ~0.7 where available. NO prompt-from-scratch images belong here.
Skin warm brown LOCKED. Naming: <source>__d<denoise x100>__s<seed>__<stack>.<ext>

Routes:
- KAGGLE (primary, staged): quota exhausted 2026-11-10; kernel ready
  in kaggle-kernel/tammy-phase2-comfyui/ + dataset
  marsfmmg/tammy-phase2-refs. See README-RUN.md there.
- AI HORDE (fallback, RUNNING 2026-11-10): KaynegIllustriousXL
  img2img, denoise 0.45-0.6, no ControlNet/PuLID on Horde — outputs
  are bootstrap candidates, labeled stack=horde-img2img.
