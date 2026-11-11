# Janae Completions — Checkpoint (2026-11-11)

Owner order: 2026-11-11 13:00 CT ("Both") — complete the two missing views and land completed sheets.

## Deliverables
1. Ginger sheet FRONT view -> designs/janae-sheet-ginger-v2.jpg (full 4-view sheet) + view file designs/janae-ginger-view-front-v1.webp
2. GIR sheet BACK view -> designs/janae-sheet-gir-v2.jpg (full 4-view sheet) + view file designs/janae-gir-view-back-v1.webp
- v1 sheets untouched. Copies to ~/workspace/your_files/janae-production/. CAST.md entry appended. Read back from main.

## Method / routes
- Ginger FRONT: built-in image route (media.generate_image), image-conditioned on look photo + base body (~/workspace/your_files/janae-basebody-full-sheet-v1.jpg — CORRECT PATH, not the lagging clone) + forefront portrait (profile d45). Match the SHEET's hair (longer/more voluminous than photo).
- GIR BACK: route order (1) AI Horde img2img WAI-NSFW-illustrious-SDXL conditioned on existing GIR views; (2) Kontext tight framing; (3) local SDXL floor. One real attempt each, exact errors recorded. Do NOT lead with built-in (integrity_check_failed in production lane — do not repeat that call as first route).
- Gate per view: face hers, deep warm brown skin, physique never slimmed (very large bust, full soft uncinched midsection, very wide hips, very thick thighs, full upper arms), outfit exact, long styled nails present. GIR back: green alien hat from behind, heeled-sneaker footwear (no bare feet).

## Progress
- [x] Checkpoint created
- [x] Read production checkpoint + inspect v1 sheets/views + source photos (ginger: leopard top, kitty pendant, white stiletto nails w/ silver bands, black heeled shoes in 3/4; GIR: green alien hat, fishnet + black corset, green/black striped arm warmers, long black hair, junk nails, black platform shoes front / heeled sneakers 3/4)
- [x] Ginger front generated + eye-gated — PASS (built-in route, 1 attempt): face hers (winged liner, septum, cheek dermals, glossy lips), deep warm brown, physique full, leopard top + kitty pendant, long voluminous ginger hair matching sheet, white stiletto nails w/ silver bands. Residual: front footwear reads flat black shoes vs heeled sneaker-shoes in 3/4 (minor, front-on). File: janae-ginger-view-front-v1.webp (271,894 B gen)
- [x] GIR back generated + eye-gated — PASS (composite). Horde round 1: d0.55 s92001 (hat visible, no antennae, solid right sleeve) + d0.62 s92002 (antennae, red hand artifacts, paneled pants) — both FAIL. Round 2 tightened prompt: d0.58 s92003 (antennae + braid + corset lacing, no visible hat, invented teal bow) + d0.65 s92004 (best: hat + antennae, corset green lacing, fishnet left arm, clean hands, platform boots; only defect = right arm solid dark sleeve). Tight-crop repair on d65's right forearm via built-in route (1 attempt, OK): fishnet + green/black striped arm warmer painted in; SIFT-aligned composite (scale 1.873, 93 inliers), feathered paste; seam zoom-checked — no visible seam. FINAL: janae-gir-view-back-v1.webp (704x1408, 438,430 B). Residual: dark-green shoulder patch under hair reads as sleeve top; green braid tip at left waist.
- [ ] Sheets assembled (2000x1450 established format)
- [ ] Landed on main via side branch + API merge; read back sizes
- [ ] CAST.md entry appended
- [ ] Final report

## Route log
- Ginger FRONT: built-in media.generate_image, attempt 1 PASS. (Production lane failure was a local file error, not a refusal; correct base-body path used.)
- GIR BACK route 1 (AI Horde img2img, WAI-NSFW-illustrious-SDXL): source = her blackzip back view resized 832x1664; candidates d0.55 s92001 (job 51fbc244-b54d-4009-9d82-c9ec0923bd19) + d0.62 s92002 (job 20507db2-db11-48c5-9595-a455a9c90bc0) submitted OK, driver gen_gir_back.py polling. DRIVER DIED on the known truncated-download failure (IncompleteRead 86,681/160,740 B on the d0.55 R2 image) after both jobs submitted; recover_gir.py re-fetches BOTH known job IDs with a Range-resume downloader (no resubmission).

## Next step
Assemble v2 sheets (build_v2.py + assemble.py), land on main, CAST entry.
