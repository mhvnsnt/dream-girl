#!/usr/bin/env python3
"""
DREAM GIRL — Tammy Phase 2 bootstrap (Kaggle GPU kernel)
=========================================================
Photo-driven anime portraits of Tammy Fudo: img2img ONLY from her real
photos (dataset: marsfmmg/tammy-phase2-refs). Stack per researched
pipeline (dream-girl docs/BIBLE.md "LIKELINESS METHOD"):
  Illustrious XL (SDXL anime) + img2img denoise 0.45/0.52/0.60
  + ControlNet Union (lineart ~0.6 + canny ~0.5) + PuLID-SDXL id ~0.7.
Fallback ladder per image: (pulid+cn) -> (cn only) -> (plain img2img);
the stack that produced each image is recorded in manifest.json.
Skin tone warm brown is LOCKED in prompt/negative. Hair/outfit tags are
per-source-photo (hair color varies across her photos — keep each
photo's own).
Outputs -> /kaggle/working/tammy-phase2-outputs/*.png + manifest.json
"""
import os, sys, json, time, subprocess, urllib.request, urllib.error, shutil, glob

WORK = "/kaggle/working"
OUT = os.path.join(WORK, "tammy-phase2-outputs")
os.makedirs(OUT, exist_ok=True)
INPUT_DIR = "/kaggle/input/tammy-phase2-refs"

PROMPTS = {
    "crop-face-source-closeup": "long black hair, spiked choker, black off-shoulder top",
    "crop-ref-blue-closeup":    "long royal blue hair, spiked choker, black off-shoulder knit top",
    "crop-blue-1":              "long royal blue hair, holding a plush toy",
    "crop-pink-bunny-2024":     "long pastel pink hair, white bunny hood, pink top, heart choker",
    "crop-pink-bunny-2023":     "long pastel pink hair, white bunny hood, tongue out, playful",
    "crop-pink-catears-2022":   "long pink hair, cat ears, pink heart choker",
    "crop-blonde-2023":         "long platinum blonde hair, pink halter top",
    "crop-black-goth-2022":     "long black hair, black lipstick, fishnet gloves, gothic makeup",
    "crop-lead-1":              "long red hair, blunt bangs",
    "crop-ref-pink":            "long pastel pink hair, black Sukuna graphic t-shirt, bell choker",
    "body-black-2":             "long black hair, skull-print bikini, full body",
    "body-ref-blue-birthday":   "long royal blue hair, black dress with white filigree pattern, full body",
}
BASE_PROMPT = ("masterpiece, best quality, anime illustration, detailed shonen anime portrait, "
    "1girl, solo, the same woman as in the photo, very large glossy eyes, heavy black winged eyeliner, "
    "long full lashes, igari blush across cheeks and nose bridge, full glossy lips, soft round face, "
    "warm brown skin, small cross tattoo under one eye, nose piercing, fine detailed linework, "
    "clean cel shading, keep her exact hairstyle, hair color, outfit and accessories, ")
NEG = ("photorealistic, realistic, photo, 3d, cgi, render, pale skin, white skin, light skin, "
       "deformed, bad anatomy, extra fingers, missing fingers, text, watermark, signature, blurry, lowres")
DENOISES = [0.45, 0.52, 0.60]
SEEDS = [111, 222]

def sh(cmd, **kw):
    print("+", " ".join(cmd)[:160], flush=True)
    return subprocess.run(cmd, check=True, **kw)

def try_clone(url, dest):
    """Clone a custom node; return False (warn, continue) instead of dying.
    The per-image fallback ladder in main() already tolerates a missing node,
    so a dead repo degrades the stack instead of killing the whole run.
    (2026-11-14: cubiq/ComfyUI_PuLID 404'd — real repo is cubiq/PuLID_ComfyUI.)"""
    if os.path.isdir(dest):
        return True
    try:
        sh(["git", "clone", "--depth", "1", url, dest])
        return True
    except subprocess.CalledProcessError as e:
        print(f"WARNING: clone failed for {url} ({e}); continuing without it", flush=True)
        return False

PULID_OK = False
CN_OK = False

def dl(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 1_000_000:
        print("cached", dest); return
    print("downloading", url, "->", dest, flush=True)
    sh(["wget", "-q", "-O", dest, url])

def setup():
    global PULID_OK, CN_OK
    os.chdir(WORK)
    if not os.path.isdir("ComfyUI"):
        sh(["git", "clone", "--depth", "1", "https://github.com/comfyanonymous/ComfyUI.git"])
    sh([sys.executable, "-m", "pip", "install", "-q", "-r", "ComfyUI/requirements.txt"])
    cn = "ComfyUI/custom_nodes"
    PULID_OK = try_clone("https://github.com/cubiq/PuLID_ComfyUI.git", cn + "/ComfyUI_PuLID")
    CN_OK = try_clone("https://github.com/Fannovel16/comfyui_controlnet_aux.git", cn + "/comfyui_controlnet_aux")
    print(f"nodes available: pulid={PULID_OK} controlnet_aux={CN_OK}", flush=True)
    sh([sys.executable, "-m", "pip", "install", "-q", "insightface", "onnxruntime-gpu", "ftfy", "regex"])
    for sub in ["checkpoints", "controlnet", "pulid"]:
        os.makedirs(f"ComfyUI/models/{sub}", exist_ok=True)
    dl("https://huggingface.co/OnomaAIResearch/Illustrious-XL-v2.0/resolve/main/Illustrious-XL-v2.0.safetensors",
       "ComfyUI/models/checkpoints/Illustrious-XL-v2.0.safetensors")
    dl("https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/resolve/main/diffusion_pytorch_model.safetensors",
       "ComfyUI/models/controlnet/controlnet-union-sdxl.safetensors")
    dl("https://huggingface.co/huchenlei/ipadapter_pulid/resolve/main/ip-adapter_pulid_sdxl_fp16.safetensors",
       "ComfyUI/models/pulid/pulid_sdxl_fp16.safetensors")

def start_server():
    proc = subprocess.Popen([sys.executable, "main.py", "--listen", "127.0.0.1", "--port", "8188",
                             "--disable-auto-launch"], cwd="ComfyUI",
                            stdout=open("comfy.log", "w"), stderr=subprocess.STDOUT)
    for _ in range(120):
        time.sleep(5)
        try:
            urllib.request.urlopen("http://127.0.0.1:8188/system_stats", timeout=5)
            print("ComfyUI up"); return proc
        except Exception:
            pass
    raise RuntimeError("ComfyUI did not start; see comfy.log")

def queue_prompt(wf):
    data = json.dumps({"prompt": wf}).encode()
    r = urllib.request.Request("http://127.0.0.1:8188/prompt", data=data,
                               headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=60) as resp:
        return json.loads(resp.read())["prompt_id"]

def wait_done(pid, timeout=1200):
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(8)
        with urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}", timeout=30) as resp:
            h = json.loads(resp.read())
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") == "error":
                raise RuntimeError("workflow error: " + json.dumps(h[pid])[:600])
            return h[pid]
    raise TimeoutError(pid)

def build_wf(img_name, denoise, seed, extra_tags, use_pulid, use_cn):
    wf = {}
    wf["1"] = {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "Illustrious-XL-v2.0.safetensors"}}
    wf["2"] = {"class_type": "LoadImage", "inputs": {"image": img_name}}
    wf["3"] = {"class_type": "CLIPTextEncode", "inputs": {"text": BASE_PROMPT + extra_tags, "clip": ["1", 1]}}
    wf["4"] = {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": ["1", 1]}}
    model_ref, pos_ref = ["1", 0], ["3", 0]
    if use_pulid:
        wf["10"] = {"class_type": "PulidModelLoader", "inputs": {"pulid_file": "pulid_sdxl_fp16.safetensors"}}
        wf["11"] = {"class_type": "PulidInsightFaceLoader", "inputs": {"provider": "CUDA"}}
        wf["12"] = {"class_type": "PulidEvaClipLoader", "inputs": {}}
        wf["13"] = {"class_type": "ApplyPulid", "inputs": {
            "model": ["1", 0], "pulid": ["10", 0], "eva_clip": ["12", 0], "face_analysis": ["11", 0],
            "image": ["2", 0], "weight": 0.7, "start_at": 0.0, "end_at": 1.0}}
        model_ref = ["13", 0]
    if use_cn:
        wf["20"] = {"class_type": "ControlNetLoader", "inputs": {"control_net_name": "controlnet-union-sdxl.safetensors"}}
        wf["21"] = {"class_type": "CannyEdgePreprocessor", "inputs": {"image": ["2", 0], "low_threshold": 100, "high_threshold": 200, "resolution": 1024}}
        wf["22"] = {"class_type": "SetUnionControlNetType", "inputs": {"control_net": ["20", 0], "type": "canny"}}
        wf["23"] = {"class_type": "ControlNetApplyAdvanced", "inputs": {
            "positive": pos_ref, "negative": ["4", 0], "control_net": ["22", 0], "image": ["21", 0],
            "strength": 0.5, "start_percent": 0.0, "end_percent": 0.8}}
        wf["24"] = {"class_type": "LineArtPreprocessor", "inputs": {"image": ["2", 0], "resolution": 1024}}
        wf["25"] = {"class_type": "SetUnionControlNetType", "inputs": {"control_net": ["20", 0], "type": "lineart"}}
        wf["26"] = {"class_type": "ControlNetApplyAdvanced", "inputs": {
            "positive": ["23", 0], "negative": ["23", 1], "control_net": ["25", 0], "image": ["24", 0],
            "strength": 0.6, "start_percent": 0.0, "end_percent": 0.8}}
        pos_ref = ["26", 0]
        neg_ref = ["26", 1]
    else:
        neg_ref = ["4", 0]
    wf["5"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["2", 0], "vae": ["1", 2]}}
    wf["6"] = {"class_type": "KSampler", "inputs": {
        "model": model_ref, "positive": pos_ref, "negative": neg_ref, "latent_image": ["5", 0],
        "seed": seed, "steps": 28, "cfg": 6.0, "sampler_name": "euler_ancestral",
        "scheduler": "normal", "denoise": denoise}}
    wf["7"] = {"class_type": "VAEDecode", "inputs": {"samples": ["6", 0], "vae": ["1", 2]}}
    wf["8"] = {"class_type": "SaveImage", "inputs": {"images": ["7", 0], "filename_prefix": "tammy"}}
    return wf

def main():
    setup()
    start_server()
    comfy_in = "ComfyUI/input"
    manifest = []
    stacks = []
    if PULID_OK and CN_OK:
        stacks.append((True, True, "pulid+cn"))
    if CN_OK:
        stacks.append((False, True, "cn-only"))
    stacks.append((False, False, "img2img-only"))
    print("stack ladder:", [s[2] for s in stacks], flush=True)
    for src in sorted(glob.glob(INPUT_DIR + "/*.png")):
        key = os.path.splitext(os.path.basename(src))[0]
        if key not in PROMPTS:
            continue
        dst = os.path.join(comfy_in, os.path.basename(src))
        shutil.copy(src, dst)
        for denoise in DENOISES:
            for seed in SEEDS:
                rec = {"source": key, "denoise": denoise, "seed": seed}
                for use_pulid, use_cn, label in stacks:
                    try:
                        wf = build_wf(os.path.basename(src), denoise, seed, PROMPTS[key], use_pulid, use_cn)
                        pid = queue_prompt(wf)
                        hist = wait_done(pid)
                        outs = hist["outputs"]["8"]["images"]
                        for im in outs:
                            got = os.path.join("ComfyUI/output", im["subfolder"], im["filename"])
                            name = f"{key}__d{int(denoise*100)}__s{seed}__{label}.png"
                            shutil.copy(got, os.path.join(OUT, name))
                            rec.update({"file": name, "stack": label, "ok": True})
                        break
                    except Exception as e:
                        rec.setdefault("errors", []).append(f"{label}: {str(e)[:200]}")
                        continue
                manifest.append(rec)
                with open(os.path.join(OUT, "manifest.json"), "w") as f:
                    json.dump(manifest, f, indent=1)
                print(rec, flush=True)
    print("DONE", len([m for m in manifest if m.get("ok")]), "images ->", OUT)

if __name__ == "__main__":
    main()
