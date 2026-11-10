# CHECKPOINT — Dream Girl Phase 2 Bootstrap (Tammy likeness)

- Lane started: 2026-11-10 (subagent, depth 1)
- Workdir: ~/workspace/_dreamgirl-bootstrap-20261110/
- Repo/branch: mhvnsnt/dream-girl @ bootstrap/tammy-phase2
- Output dir in repo: designs/bootstrap-phase2/
- Method: img2img ONLY from her real photos (no prompt-from-scratch). SDXL anime base (Illustrious/NoobAI), denoise 0.45-0.6, Lineart/Canny ControlNet, PuLID ~0.7 if nodes feasible. Target 40-80 portraits; parent curates 15-25.
- Skin tone LOCKED warm brown — never lighten. Keep each photo's own hair color. Keep real outfits/accessories.

## Status
- [x] Inputs verified: 18 Tammy refs in cast-refs; BIBLE face spec read (soft oval, very big glossy eyes, heavy winged liner, full glossy lips, warm-brown skin LOCKED, cross tattoo under eye, nose piercing; thick build); research report Phase 2 settings: img2img denoise 0.45-0.6 (start 0.5), Lineart CN ~0.6 + Canny ~0.5, PuLID-SDXL id_weight ~0.7, Illustrious/NoobAI base, Danbooru-tag prompts, 40-80 candidates.
- [x] Kaggle auth CHECKED: works via ACCESS_TOKEN (auth_method: ACCESS_TOKEN, user marsfmmg; kernels list OK). QUOTA: **OUT** — probe kernel push (2026-11-10) returned exact error: "Maximum weekly GPU quota of 30.00 hours reached." No legacy key created.
- [x] Route decided: (A) stage full ComfyUI kernel + refs dataset on dream-girl branch bootstrap/tammy-phase2 so it fires the moment quota resets; (B) RUN fallback now: AI Horde img2img (denoising_strength 0.45-0.6) from face crops.
- [x] Route live: Kaggle dataset marsfmmg/tammy-phase2-refs READY (12 crops, 832x1152, YuNet-cut from her photos).
- [x] Kaggle kernel STAGED + PUSHED to branch (commit 3de2220): kaggle-kernel/tammy-phase2-comfyui/ (ComfyUI + PuLID + ControlNet Union, 72-image grid, fallback ladder, manifest). Fire with: kaggle kernels push -p . in that dir when quota resets.
- [ ] Generation running: HORDE fallback — test job (hero crop, KaynegIllustriousXL, denoise 0.50) submitted ~16:58 CT, still queued at 7 min (account kudos 25 = low priority). Batch of 24 more jobs launched in parallel (4 concurrent): all 10 face crops x denoise .45/.55 (+.60 for hero/blue-closeup/lead-1/ref-pink), 2 body crops x .50. Outputs -> work/out/, log work/batch-log.jsonl.
- [x] Outputs pushed incrementally to branch: commits 3de2220 (kernel staged) + 47a95cc (close-out). Read-back verified from origin/bootstrap/tammy-phase2: kernel script+metadata+runbook, 12 input crops, lane tools, README, this checkpoint.
- [x] Top-10 picks: N/A — zero usable portraits exist to pick from. Instead: SOURCE PRIORITY for the Kaggle grid curation (below).
- [x] Final report (delivered to parent 2026-11-10)

## Next step
EXACT NEXT STEP (whoever resumes): when Kaggle weekly GPU quota resets,
run: cd ~/workspace/dream-girl/kaggle-kernel/tammy-phase2-comfyui && ~/.local/bin/kaggle kernels push -p .
Then: kaggle kernels status marsfmmg/dreamgirl-tammy-phase2 -> when complete,
kaggle kernels output marsfmmg/dreamgirl-tammy-phase2 -p ./outputs ; eye-check
every image (skin tone warm brown, wing geometry, lips), copy survivors to
designs/bootstrap-phase2/ on this branch, commit+push, hand parent the
curation set. Do NOT re-probe quota more than once per day (push attempts
are the probe).

## SOURCE PRIORITY for curation (parent curates the grid output)
1. crop-face-source-closeup — hero; sharpest, full makeup system visible
2. crop-ref-blue-closeup — clean front close-up, signature blue hair
3. crop-lead-1 — only clean red-hair face (rare color coverage)
4. crop-ref-pink — Sukuna tee; pink hair + real signature outfit
5. crop-pink-bunny-2024 — bunny hood (signature item), front face
6. crop-blonde-2023 — only blonde (hair-variant coverage)
7. crop-blue-1 — blue hair + plush, casual diary vibe
8. crop-pink-catears-2022 — cat ears + heart choker
9. crop-black-goth-2022 — black-lipstick alt makeup (tilted pose)
10. crop-pink-bunny-2023 — tongue-out playful expression coverage
Body: body-ref-blue-birthday (Outfit A) before body-black-2.

## Horde route findings (2026-11-10 ~17:15 CT)
- Test job (hero, KaynegIllustriousXL, d0.50, 832x1152, 30 steps) DID
  complete and save out/test01-hero-d050.webp — but the output is
  GARBAGE: scrambled mosaic noise, no image (fake/broken worker;
  512x512 despite 832x1152 request). REJECTED on sight.
- New submits now blocked: HTTP 403 rc=KudosUpfront — account holds
  25 kudos; an 832x1024/20-step job requires 35.03 upfront under
  current demand. Batch route cannot scale on this account.
- Batch (24 jobs, submitted before the wall) still polling; each
  output will be eye-checked before it counts.
- PIVOT: HF Space img2img attempt next (time-boxed); Kaggle kernel
  remains the production route when quota resets.

## Horde batch verdict (2026-11-10 ~17:30 CT)
- Batch jobs failed: Horde check returned is_possible=false
  ("JOB IMPOSSIBLE on this model/params") after ~510s each — no
  KaynegIllustriousXL worker would take 832x1152 img2img. Batch
  stopped after 4 identical failures (rest would fail the same).
- HORDE ROUTE = NOT VIABLE for this production: (1) kudos wall
  (25 balance vs ~35/job upfront at size), (2) worker pool too thin
  for the Illustrious checkpoint at 832x1152, (3) the one completed
  job returned fake-worker garbage at the wrong size (512x512).
- HF Spaces: Illustrious/Noob Spaces probed (IbarakiDouji WAI,
  dhead NTR-MIX, lehehroi) are txt2img-only — unusable for
  photo-driven work. Qwen-Image-Edit Space HAS a real image-input
  endpoint; first attempt hit the ZeroGPU duration cap (240s
  requested > max allowed, same wall as 2026-10). Retry at 20 steps
  running.
- Kaggle kernel + dataset remain the production deliverable; quota
  probe said weekly 30h cap reached (exhausted 2026-11-08, not yet
  reset as of 2026-11-10 ~16:55 CT).
