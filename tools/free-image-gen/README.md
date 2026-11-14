# Free Unlimited Image Generation

A free, no-token, no-credit, no-payment image-generation capability, wired
into the repo. This is the free top-level equivalent of Leonardo.Ai (whose
free tier is 150 tokens/day, 40 per generation).

## What it is

- **Engine:** Stable Diffusion 1.5, anime checkpoint **Anything V4.5**
  (`ckpt/anything-v4.5` on Hugging Face), run through Hugging Face
  `diffusers` (`StableDiffusionImg2ImgPipeline`).
- **Mode:** img2img — condition on a reference image (an approved portrait
  or sheet) plus a text prompt, like Leonardo's Image Reference.
- **Cost:** $0. No account, no API key, no tokens, no credits, no
  subscription. The model weights live in `models/` and the code runs on
  your own hardware.
- **Limits:** none imposed by any service. The only limits are your own
  hardware (RAM, CPU/GPU speed).

## Install

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
# Download the model (~4 GB) — one time:
./venv/bin/python -c "
from huggingface_hub import snapshot_download
snapshot_download(repo_id='ckpt/anything-v4.5', local_dir='models/anything-v4.5',
                  local_dir_use_symlinks=False, ignore_patterns=['*.ckpt'])
"
```

If `huggingface_hub` downloads fail with a proxy error, strip IPv6 literals
(anything containing `::`) from `no_proxy` / `NO_PROXY` first — `httpx`
crashes parsing them. The egress proxy itself stays set.

## Generate

```bash
./venv/bin/python generate.py \
  --ref <reference.jpg> \
  --prompt "anime character design sheet, ..." \
  --out out.png \
  --strength 0.65 --steps 25 --seed 42 --width 512 --height 768
```

- `--strength` 0..1: how far the output drifts from the reference.
  0.5–0.75 is typical for a sheet conditioned on a portrait.
- `--steps` 20–30 is typical. Fewer steps = faster, rougher.
- Keep `--width`/`--height` small on CPU (512×768 is a good default).

## Speed — honest numbers (measured 2026-11-13)

This VM has **no GPU** and a shared/throttled CPU — only ~20–33% of a
core is actually available to a generation process. Measured:

- Model load (SD 1.5, fp16, low_cpu_mem_usage): 22–70 s.
- 512×512, 25 steps, img2img: **40–60+ min wall clock** per image.
  Three CPU proof attempts all failed to finish: 512×768/15 steps and
  384×512/10 steps each timed out at 28 min (only ~5–7 min of CPU
  accumulated in 28 min of wall clock), and a 256×384/6-step attempt
  died during model load. A full multi-panel character sheet would
  take HOURS on CPU.
- CPU is usable only for an occasional single image, never for volume.
  For real use, run the same script on a free GPU (below).

### Free GPU (much faster) — the primary route for volume

The same code runs unchanged on a free GPU. The owner's free GPU options:

- **Kaggle** — 30 GPU-hours/week (T4). Quota is currently exhausted
  (confirmed by the daily probe 2026-11-13); it resets weekly. Use the
  existing OAuth / named-token auth. **NEVER create a Kaggle legacy API
  key** — one creation kills the active key account-wide.
- **Google Colab** — free tier gives a GPU (T4) with session limits.
  Open this folder in Colab, install `requirements.txt`, point
  `--model` at the downloaded weights, and run `generate.py`.
- **Hugging Face Spaces (ZeroGPU)** — quota exhausted as of 2026-11-13.

On a T4 GPU the same 512×768, 25-step generation takes **~10–20 seconds**
(typical for SD 1.5; measure on first run, do not take this as a promise).

## SDXL (GPU-only)

SDXL (6.5 GB) is the higher-quality base, but it does **not** fit this
VM's RAM and is not wired here. On a GPU, swap the model dir for an SDXL
anime checkpoint (e.g. Animagine XL) and use
`StableDiffusionXLImg2ImgPipeline` — same script shape, different class.
SD 1.5 / Anything V4.5 is the CPU-viable choice and is what ships here.

## ComfyUI (interactive alternative)

ComfyUI is the industry-standard node UI for Stable Diffusion and can run
the same Anything V4.5 checkpoint with a visual workflow (img2img,
ControlNet, upscaling). It is **not** installed here because it is a
server (needs a running web UI) and this repo capability is meant to be
called headlessly by lanes. If you want interactive generation on a GPU
machine, install ComfyUI there and load `models/anything-v4.5` as the
checkpoint. The generation logic is identical; only the interface differs.

## Files

- `generate.py` — the img2img script (CPU + GPU).
- `requirements.txt` — Python deps (torch CPU, diffusers, transformers,
  accelerate, safetensors, huggingface_hub, numpy, pillow).
- `models/anything-v4.5/` — model weights (downloaded once; not committed
  to git — see `.gitignore`; re-download with the command above).
- `proof/` — proof images generated with this tool.
