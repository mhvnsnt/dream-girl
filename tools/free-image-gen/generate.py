#!/usr/bin/env python3
"""Free unlimited img2img generation — Stable Diffusion (SD 1.5, Anything V4.5 anime).

No tokens, no credits, no API, no payment. Runs on your own hardware.
CPU is slow; a free GPU (Kaggle / Colab) is much faster. See README.md.

Usage:
    python generate.py --ref <reference.jpg> --prompt "..." --out <out.png>
    python generate.py --ref ref.jpg --prompt "anime character design sheet, ..." \
        --out out.png --strength 0.6 --steps 25 --seed 42 --width 512 --height 768

Options:
    --ref        Reference image to condition on (img2img source).
    --prompt     Text prompt.
    --negative   Negative prompt (default: a standard anime negative).
    --out        Output image path.
    --strength   Denoise strength 0..1 (how far from the reference; 0.5-0.75 typical).
    --steps      Inference steps (20-30 typical; fewer = faster).
    --seed       Random seed (default 42).
    --width/--height  Output size (default 512x768). Keep small on CPU.
    --model      Model dir (default: models/anything-v4.5 next to this script).
"""
import argparse
import os
import sys
import time

import torch
from diffusers import EulerDiscreteScheduler, StableDiffusionImg2ImgPipeline
from PIL import Image


def main():
    ap = argparse.ArgumentParser(description="Free unlimited img2img (SD 1.5 / Anything V4.5)")
    ap.add_argument("--ref", required=True, help="Reference image path")
    ap.add_argument("--prompt", required=True, help="Text prompt")
    ap.add_argument("--negative", default=(
        "lowres, bad anatomy, bad hands, missing fingers, extra digit, "
        "fewer digits, cropped, worst quality, low quality, blurry, "
        "watermark, text, signature, jpeg artifacts"
    ))
    ap.add_argument("--out", required=True, help="Output image path")
    ap.add_argument("--strength", type=float, default=0.65)
    ap.add_argument("--steps", type=int, default=25)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--width", type=int, default=512)
    ap.add_argument("--height", type=int, default=768)
    ap.add_argument("--model", default=None, help="Model dir (default: models/anything-v4.5)")
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    model_dir = args.model or os.path.join(here, "models", "anything-v4.5")
    if not os.path.isdir(model_dir):
        print(f"ERROR: model dir not found: {model_dir}", file=sys.stderr)
        print("Run: python -m huggingface_hub snapshot download, or see README.md", file=sys.stderr)
        sys.exit(1)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"device={device} dtype={dtype} model={model_dir}")
    print(f"ref={args.ref} strength={args.strength} steps={args.steps} seed={args.seed}")

    t0 = time.time()
    pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
        model_dir, torch_dtype=dtype, safety_checker=None, low_cpu_mem_usage=True
    )
    # Euler converges in far fewer steps than the default PNDM — important
    # on slow CPU, where every step is expensive.
    pipe.scheduler = EulerDiscreteScheduler.from_config(pipe.scheduler.config)
    if device == "cpu":
        # Tight-RAM CPU path: attention slicing. Sequential CPU offload is
        # attempted when available (it is broken in some
        # diffusers/accelerate version pairs — it raises even with
        # accelerate installed); fall back to plain CPU if so.
        pipe.enable_attention_slicing()
        try:
            pipe.enable_sequential_cpu_offload()
            print("sequential CPU offload enabled")
        except Exception as e:
            print(f"sequential CPU offload unavailable ({e}); running plain CPU")
    else:
        pipe = pipe.to(device)
        pipe.enable_attention_slicing()
    print(f"model loaded in {time.time() - t0:.1f}s")

    ref = Image.open(args.ref).convert("RGB")
    # img2img resizes the reference to the output size.
    ref = ref.resize((args.width, args.height), Image.LANCZOS)

    gen = torch.Generator(device=device).manual_seed(args.seed)
    t1 = time.time()
    out = pipe(
        prompt=args.prompt,
        negative_prompt=args.negative,
        image=ref,
        strength=args.strength,
        num_inference_steps=args.steps,
        guidance_scale=7.5,
        generator=gen,
    ).images[0]
    print(f"generated in {time.time() - t1:.1f}s (total {time.time() - t0:.1f}s)")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    out.save(args.out)
    print(f"saved {args.out} ({out.size[0]}x{out.size[1]})")


if __name__ == "__main__":
    main()
