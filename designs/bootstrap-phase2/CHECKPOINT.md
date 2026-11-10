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
- [ ] Generation running (log settings per image)
- [ ] Outputs pushed incrementally to branch
- [ ] Top-10 likeness picks written
- [ ] Final report

## Next step
Verify inputs: ls cast-refs, read BIBLE.md face spec, skim research report settings.
