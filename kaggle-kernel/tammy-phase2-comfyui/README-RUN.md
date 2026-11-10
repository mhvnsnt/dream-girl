# RUN WHEN KAGGLE GPU QUOTA LANDS
Status 2026-11-10: weekly GPU quota EXHAUSTED ("Maximum weekly GPU
quota of 30.00 hours reached" on probe push). This kernel is fully
staged; firing it needs ONE command once quota resets (weekly cycle):

    cd kaggle-kernel/tammy-phase2-comfyui
    ~/.local/bin/kaggle kernels push -p .

Then watch:  ~/.local/bin/kaggle kernels status marsfmmg/dreamgirl-tammy-phase2
Pull results: ~/.local/bin/kaggle kernels output marsfmmg/dreamgirl-tammy-phase2 -p ./outputs

## What it does
- Dataset marsfmmg/tammy-phase2-refs (private, READY): 12 crops cut
  from Tammy's real photos, 832x1152, one per look/hair color.
- Installs ComfyUI + PuLID nodes + controlnet_aux; downloads
  Illustrious-XL-v2.0 (~7GB), ControlNet Union SDXL, PuLID-SDXL fp16.
- Batch: 12 sources x denoise {0.45, 0.52, 0.60} x seeds {111, 222}
  = 72 portraits at 832x1152, 28 steps, CFG 6. Fallback ladder per
  image: PuLID(0.7)+ControlNet(lineart .6/canny .5) -> CN only ->
  plain img2img; manifest.json records settings + stack per image.
- Est. runtime on T4: ~1.5-3h including downloads. Outputs land in
  the kernel output as tammy-phase2-outputs/.

## After the run
Parent curates 15-25 -> hand-fix drift (wing, lips, marks) ->
Phase 3: LoRA v2 training (kohya-ss, Illustrious base, rank 24-32,
LR 1e-4, 1,200-1,600 steps, hair captioned per image).
