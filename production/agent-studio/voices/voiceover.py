#!/usr/bin/env python3
"""Dream Girl voiceover runner — text + character -> WAV.

    python3 voiceover.py --character tammy --text "Dear diary..." --out out/tammy-take1.wav
    python3 voiceover.py --character janae --text "..." --out out/janae-take1.wav --form red_intense   # Quezada only
    python3 voiceover.py --list
    python3 voiceover.py --character tammy --text "..." --dry-run     # resolve params, no render

Backends (in order of preference):
  1. chatterbox — ResembleAI Chatterbox (original / turbo / nano). Zero-shot clone
     from the character's reference clip. Needs `chatterbox-tts` + torch installed.
     This is the production backend. Variant comes from the character profile
     (original default; turbo for paralinguistic tags; nano for the CPU floor).
  2. piper — local Piper ONNX voice. SMOKE TEST ONLY: fixed voice, no cloning,
     no prosody. Used to prove the pipeline (script -> audio file) when Chatterbox
     cannot run. Output is labeled smoke, never a fitted voice.

A voice is only "fitted" when the owner hears a sample and says so. This script
never claims approval. Reference clips live in refs/ (see refs/README.md).
Weights: upstream ResembleAI/chatterbox (+ nano/turbo) on Hugging Face, mirrored
per production/agent-studio/voices/weights_registry.json.
"""

import argparse
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILES = HERE / "voice_profiles.json"
REGISTRY = HERE / "weights_registry.json"

PIPER_VOICE = Path.home() / "workspace" / ".piper-voices" / "en_US-lessac-medium.onnx"


def load_profiles():
    try:
        data = json.loads(PROFILES.read_text())
    except Exception as e:  # noqa: BLE001
        sys.exit(f"FATAL: cannot read {PROFILES}: {e}")
    return {c["id"]: c for c in data["characters"]}


def resolve(character, form=None):
    profiles = load_profiles()
    if character not in profiles:
        sys.exit(f"FATAL: unknown character {character!r}. Known: {sorted(profiles)}")
    c = profiles[character]
    prosody = dict(c["prosody"])
    if form:
        presets = c.get("form_presets") or {}
        if form not in presets:
            sys.exit(f"FATAL: {character} has no form preset {form!r}. Known: {sorted(presets)}")
        prosody.update({k: v for k, v in presets[form].items() if k in ("exaggeration", "cfg_weight")})
    return c, prosody


def chunk_text(text, max_chars=300):
    """Chatterbox is an autoregressive model: long chunks artifact. Split on sentences."""
    sentences = re.split(r"(?<=[.!?…])\s+", text.strip())
    chunks, current = [], ""
    for s in sentences:
        if len(current) + len(s) + 1 <= max_chars:
            current = f"{current} {s}".strip()
        else:
            if current:
                chunks.append(current)
            current = s
    if current:
        chunks.append(current)
    return chunks or [text]


def render_chatterbox(character, text, out_path, prosody):
    try:
        import torch
        import torchaudio as ta
    except ImportError as e:
        sys.exit(f"FATAL: chatterbox backend needs torch + torchaudio: {e}")
    ref = character["reference"].get("file")
    if not ref:
        sys.exit(f"FATAL: {character['id']} has no reference clip (status={character['reference']['status']}). "
                 "A zero-shot render needs a reference — see refs/README.md. No render was made.")
    ref_path = (HERE / "refs" / ref) if not Path(ref).is_absolute() else Path(ref)
    if not ref_path.exists():
        sys.exit(f"FATAL: reference clip missing on disk: {ref_path}")
    variant = prosody.get("variant", "original")
    # The chatterbox package exposes ChatterboxTTS (original), ChatterboxTurboTTS, ChatterboxNano.
    from chatterbox.tts import ChatterboxTTS
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[chatterbox:{variant}] device={device} ex={prosody['exaggeration']} cfg={prosody['cfg_weight']}", flush=True)
    if variant == "turbo":
        from chatterbox.tts import ChatterboxTurboTTS
        model = ChatterboxTurboTTS.from_pretrained(device=device)
    elif variant == "nano":
        from chatterbox.tts import ChatterboxNano
        model = ChatterboxNano.from_pretrained(device=device)
    else:
        model = ChatterboxTTS.from_pretrained(device=device)
    wavs = []
    for i, chunk in enumerate(chunk_text(text)):
        print(f"  chunk {i + 1}: {chunk!r}", flush=True)
        wav = model.generate(chunk, audio_prompt_path=str(ref_path),
                             exaggeration=prosody["exaggeration"], cfg_weight=prosody["cfg_weight"])
        wavs.append(wav)
    import torch as _t
    full = _t.cat(wavs, dim=-1) if len(wavs) > 1 else wavs[0]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ta.save(str(out_path), full, model.sr, encoding="PCM_S", bits_per_sample=16)
    dur = full.shape[-1] / model.sr
    print(f"Wrote {out_path} ({dur:.2f}s, {model.sr} Hz) — backend=chatterbox:{variant}")
    return out_path


def render_piper(text, out_path):
    """Smoke-test backend only. Fixed voice. Never a fitted voice."""
    piper_bin = None
    for cand in ("piper", "/usr/local/bin/piper", str(Path.home() / ".local/bin/piper")):
        import shutil
        if shutil.which(cand):
            piper_bin = cand
            break
    if not piper_bin or not PIPER_VOICE.exists():
        sys.exit("FATAL: piper backend unavailable (no piper binary or voice model). "
                 "Install piper or use the chatterbox backend.")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run([piper_bin, "--model", str(PIPER_VOICE), "--output_file", str(out_path)],
                          input=text.encode(), capture_output=True)
    if proc.returncode != 0:
        sys.exit(f"FATAL: piper failed: {proc.stderr.decode()[:500]}")
    print(f"Wrote {out_path} — backend=piper SMOKE TEST ONLY (fixed voice, NOT fitted)")
    return out_path


def main():
    p = argparse.ArgumentParser(description="Dream Girl voiceover runner")
    p.add_argument("--character", help="Character id (tammy, janae, freakyt, quezada, ozzie, montray, boochie, terico)")
    p.add_argument("--text", help="Line to speak")
    p.add_argument("--out", help="Output WAV path")
    p.add_argument("--form", default=None, help="Form preset (quezada: blue_calm/red_intense; ozzie: base/beauway/deadbeau)")
    p.add_argument("--exaggeration", type=float, default=None, help="Override prosody exaggeration for this render")
    p.add_argument("--cfg-weight", type=float, default=None, help="Override prosody cfg_weight for this render")
    p.add_argument("--backend", choices=["chatterbox", "piper"], default="chatterbox")
    p.add_argument("--dry-run", action="store_true", help="Resolve params only, do not render")
    p.add_argument("--list", action="store_true", help="List characters + resolved prosody")
    args = p.parse_args()

    if args.list:
        for cid, c in load_profiles().items():
            pr = c["prosody"]
            print(f"{cid:8s} {c['name']:28s} ex={pr['exaggeration']} cfg={pr['cfg_weight']} variant={pr['variant']} ref={c['reference']['status']}")
        return 0
    if not args.character or not args.text:
        p.error("--character and --text are required (or --list)")
    c, prosody = resolve(args.character, args.form)
    if args.exaggeration is not None:
        prosody["exaggeration"] = args.exaggeration
    if args.cfg_weight is not None:
        prosody["cfg_weight"] = args.cfg_weight
    print(f"{c['name']} ({c['on_show_name']}) — variant={prosody['variant']} ex={prosody['exaggeration']} cfg={prosody['cfg_weight']} ref={c['reference']['status']}")
    if args.dry_run:
        print("dry-run: params resolved, no render")
        for chunk in chunk_text(args.text):
            print(f"  chunk: {chunk!r}")
        return 0
    if not args.out:
        p.error("--out is required to render")
    out_path = Path(args.out)
    if args.backend == "piper":
        print("WARNING: piper backend is a SMOKE TEST — fixed voice, not the character's fitted voice.")
        return 0 if render_piper(args.text, out_path) else 1
    return 0 if render_chatterbox(c, args.text, out_path, prosody) else 1


if __name__ == "__main__":
    raise SystemExit(main())
