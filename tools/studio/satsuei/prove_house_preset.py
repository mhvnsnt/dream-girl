#!/usr/bin/env python3
"""Step 4 proof: prove the dreamgirl-house preset on a test still.

  G1 key (closed pink diary + hand, 001R->002R) over a FRESHLY DRAWN BG
  (new seed + deeper walnut tone — not the v2 BG pixels) at the key's own
  downward 3/4 angle, same light direction (top-left). Then the preset's
  look chain runs via presets/apply_preset.py (glow -> grade -> grain).

  Proves the PRESET, not an episode cut. No 3D room anywhere. One camera.
  Outputs (in this script's dir):
    house_proof_bg.png      - the freshly drawn BG
    house_proof_nolook.png  - BG + contact shadows + key, before the look
    house_proof.png         - the preset proof (after glow/grade/grain)
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/dev/shm")
sys.path.insert(0, HERE)

import importlib.util
spec = importlib.util.spec_from_file_location("v2", "/dev/shm/satsuei_v2.py")
v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v2)

# apply_preset lives in presets/; import its look-chain functions.
sys.path.insert(0, os.path.join(HERE, "presets"))
import apply_preset as ap

G1 = "/home/hatch/workspace/_cut001r-002r-production-20261114/work/final/tr01_g1_tinted.png"

g1 = Image.open(G1).convert("RGB")
a = np.asarray(g1)
diary_hull, hand, key, alpha = v2.cut_key(a)
W, H = g1.size
print(f"G1 {W}x{H}; key pixels: {int((key > 0).sum())}")

# Fresh BG: same angle + light direction as the key, new seed, deeper walnut.
# draw_bg takes only (w, h, seed); tone is fixed inside it — so instead draw
# with a new seed and then deepen the tone slightly (a fresh draw, not v2's).
bg = v2.draw_bg(W, H, seed=21)
barr = np.asarray(bg).astype(np.float32)
barr = np.clip(barr * np.array([0.96, 0.93, 0.90]), 0, 255)
bg = Image.fromarray(barr.astype(np.uint8))
bg.save(os.path.join(HERE, "house_proof_bg.png"))

# Composite: BG -> contact shadows -> key 1:1 (the key defines the shot).
shadow = v2.contact_shadow(diary_hull, hand, W, H)
comp = Image.alpha_composite(bg.convert("RGBA"), shadow)
key_rgba = Image.fromarray(np.dstack([a, alpha]).astype(np.uint8), "RGBA")
comp = Image.alpha_composite(comp, key_rgba).convert("RGB")
comp.save(os.path.join(HERE, "house_proof_nolook.png"))

# The preset's look chain, run through the preset's own applier.
preset = ap.load_preset(os.path.join(HERE, "presets", "dreamgirl-house.json"))
chain = preset["pil_chain"]
proof = ap.glow(comp, chain["glow_radius"], chain["glow_amount"],
                chain["glow_threshold"])
proof = ap.grade(proof, chain)
proof = ap.grain(proof, chain["grain_amount"])
proof.save(os.path.join(HERE, "house_proof.png"))
print("Wrote house_proof_bg.png, house_proof_nolook.png, house_proof.png")
print("Preset:", preset["id"], "-", preset["studio"], "| chain:", chain)
