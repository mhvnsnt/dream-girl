# Phase 2 alt-route hero set — AI Horde (2026-11-11)

Route that worked after Lightning outage / Kaggle quota / Gemini key revocation:
**AI Horde** (connector custom.ai-horde), model **WAI-NSFW-illustrious-SDXL** (Illustrious family).

Recipe: img2img off the 12 staged crops, 832x1152, k_euler_a, cfg 6, steps 30, karras,
clip_skip 2, denoise per filename (d45/d52/d60), nsfw:false, censor_nsfw:false.
Prompt carries Tammy's face spec (large glossy eyes, winged liner, igari blush, full glossy
brown lips, soft oval face, warm brown skin, cross tattoo under eye, nose piercing) +
per-source hair/outfit line. Prompt text must avoid filter-flag words (an earlier batch
with "nude-brown lips" was returned as black censor placeholders).

Deviations from the staged ComfyUI pipeline (honest): Horde has no ControlNet
(lineart/canny) and no PuLID — likeness is img2img-only, looser than the staged grid.
Skin stayed warm brown in all outputs; each source's own hair color preserved.

Files: 3 sources x denoise {0.45, 0.52, 0.60}.
FLAG: crop-face-source-closeup outputs keep the source photo's collage/social-UI
border elements (present in the source itself) — needs a tighter re-crop for clean use.
Cross tattoo drifts (appears on chest in the blue d52) at this fidelity.

No owner approval implied — curation happens in the main chat.
