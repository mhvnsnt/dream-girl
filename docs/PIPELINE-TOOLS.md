# DREAM GIRL — Industry Standard Pipeline Tools (wired for Muse)

Owner order 2026-11-10: 10–15 top industry-standard tools and methods to help build the show (manga-style storyboards/art → real anime with actual FPS/drawings-per-second). These are the production locks. Muse can use them to upgrade rejected art (especially Janae likeness fixes) and to produce settei, storyboards, and animation.

## Core Likeness & Consistency Stack (for fixing Janae and locking all cast)
1. **ComfyUI** + **LoRA** (kohya_ss training) + **ControlNet** (OpenPose, Lineart, Canny, Depth) + **IP-Adapter / PuLID / InstantID**
   - Industry standard for character consistency across shots.
   - Workflow: real photo refs → curated anime portraits → personal LoRA v2 on anime base (Illustrious / NoobAI) → per-shot generation with ControlNet pose + IP-Adapter style.
   - Use for Janae upgrades: keep clothing/style, force face/body from refs.
   - Links: comfyui.org, github.com/kohya-ss/sd-scripts, github.com/ltdrdata/ComfyUI-Manager

2. **Settei package standard** (Japanese industry)
   - Turnaround (front/3q/side/back), expression chart, mouth chart, hair clumps, costume breakdown, color codes, proportion chart.
   - Produce in Clip Studio Paint or Photoshop. Lock before any animation.
   - See Bible for Tammy face/body specs as the model.

## Drawing / Manga / Storyboard Tools
3. **Clip Studio Paint EX** — primary for settei, manga pages, storyboards (used by Toei, OLM, etc.). Timeline + brush engine perfect for diary-manga style.
4. **Adobe Photoshop** — concept, color scripts, settei finishing, background painting.
5. **Toon Boom Storyboard Pro** — professional storyboarding with timing (frames/seconds).
6. **Krita** — free open-source alternative for painting and animation concepts.

## Animation & Production Tools (real FPS, not slideshows)
7. **Blender** (Grease Pencil + 2D cutout puppets)
   - Bible-locked path: 2D cutout puppets on bones (Gumball XFL structure reference). Flat art pieces + armature, eye/mouth swaps, 3D spin of 2D.
   - Also for 3D elements, VFX (cape-jones afterglow integration), rendering.
8. **OpenToonz** — free open-source (Studio Ghibli used it). Full 2D animation pipeline.
9. **Toon Boom Harmony** — industry standard for Western/hybrid 2D animation, timing, compositing.
10. **TVPaint** — high-end bitmap animation, used in many anime-adjacent productions.
11. **Live2D Cubism** — for cutout/puppet-style 2D animation with real-time rigging (good bridge to full anime).
12. **Adobe After Effects** — compositing, effects, final assembly (CoreRETAS alternative).

## Supporting / Advanced
13. **RETAS Pro / Stylos HD** (legacy Japanese standard) — study for genga/douga timing practices.
14. **Spine** — 2D skeletal animation for cutout style.
15. **Character Creator + iClone** (Reallusion) — for 3D reference or hybrid if needed.
16. **Anima Aesthetic / anime-specific checkpoints** (ComfyUI) — high-quality anime bases for generation.

## Timing / FPS Standard (Bible)
- Real anime: research and match inspiration shows (Yu Yu Hakusho, Naruto, JoJo, Sailor Moon, DBZ) for drawings-per-second and frames-per-second.
- No Ken Burns / still pans. Actual drawn frames.
- Storyboards first as manga pages, then animate.

## Muse Workflow for Janae Likeness Fixes
1. Load real refs from cast-refs/ (face + full-body).
2. Use IP-Adapter/PuLID on the rejected images as style/outfit base.
3. ControlNet Lineart or OpenPose to preserve pose/clothing structure.
4. Low-denoise img2img or LoRA to force face/body proportions from photos.
5. Verify against Bible body fidelity + face spec. No slimming, no whitewashing.
6. Output to designs/generated-art/janae-v2-likeness/.

All tools above can be installed/wired on the production machine. Existing stacks (cape-jones, Mochiichao pipeline, Grok-Animation-Project) should be reused where possible.

## Real Animation Standards (added 2026-11-10)
See docs/ANIME-PRODUCTION-STANDARDS.md for full research on timing (on ones/twos/threes), multiplane cameras, moving backgrounds, proper camera angles, and anti-slideshow rules. This is required for all animation output.
