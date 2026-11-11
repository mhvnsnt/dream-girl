# TAMMY SWEEP — CHECKPOINT (2026-11-11)

Owner order 10:25 CT: every skin-showing look in every Tammy photo gets a sheet + Horde portraits.
Scope note 10:27 CT: portraits consolidated — portrait-expansion lane owns Tammy's remaining
sources + all Janae; spicy lane owns the six spicy photos. This sweep = INVENTORY + SHEETS only.

## LANE MAP (nothing doubles up)
- Wardrobe redo lane: sheets S9 (L1 heart-top), S7 (L12 fishnet), S6 (L11 witch), S8 (L13 photo Velma) — IN FLIGHT
- Spicy portrait lane: Horde portraits, 6 photos (witch1/2, fishnet-cap/back, hearttop1/2) × d45/d52 — IN FLIGHT
- Portrait-expansion lane: Horde portraits, ALL remaining Tammy sources + all Janae photos — IN FLIGHT
- THIS SWEEP: inventory (DONE) + sheets for L7 + L10 (the only missing sheets). Portraits produced by this sweep: NONE (no uncovered look exists)

## DONE
- [x] Full scan: 96 files / 69 unique images, every unique Tammy photo viewed (montages A1–A3, C1–C2, D1–D2, E1, R1)
- [x] INVENTORY landed on main: episodes/ep01/cut001r-tammy-puppet/TAMMY-LOOKS-INVENTORY.md (8,256 B, merge 3b6db09)
  - 24 Tammy photos → 13 looks. Missing sheets = exactly 2: L7 goth fishnet sleeve, L10 Sukuna + fishnet sleeves.

## IN PROGRESS — SHEETS (composition-first: per-view generations, eye-gated, PIL assembly)
### Sheet 14 — L7 GOTH FISHNET SLEEVE → designs/tammy-sheet14-gothfishnet-rigsheet-v1.jpg
Source: cast-refs/tammy-fudo-black-goth-2022.png (bust close-up ONLY — lower body is a
generative completion in her goth wardrobe language, labeled here; nothing else invented)
Look: black hair + straight bangs, black lipstick, heavy winged liner, fishnet long
sleeve/glove on one arm, black fitted top; completion: black mini skirt, fishnet
stockings language from the photo's own sleeve, black boots.
- [ ] FRONT view gen + gate
- [ ] 3/4 view gen + gate
- [ ] SIDE view gen + gate
- [ ] BACK view gen + gate
- [ ] Panels (01 heads from accepted head system, 02 hair, 03 pieces) + PIL assembly
- [ ] Land + read back

### Sheet 15 — L10 SUKUNA + FISHNET SLEEVES → designs/tammy-sheet15-sukunafishnet-rigsheet-v1.jpg
Source: cast-refs/tammy-fudo-ref-pink.jpg (standing, full look visible)
Look: pastel pink long hair, black Sukuna graphic tee, fishnet long sleeves BOTH arms,
black shorts, spiked bell choker, black coffin crossbody bag.
- [ ] FRONT view gen + gate
- [ ] 3/4 view gen + gate
- [ ] SIDE view gen + gate
- [ ] BACK view gen + gate
- [ ] Panels + PIL assembly
- [ ] Land + read back

## GATE STANDARD (every view, my own eyes vs photo + settei)
Face = hers (settei translation proof), skin = settei warm brown NEVER lighter,
body = thick NEVER slimmed, outfit = exactly as photographed. A view that fails is
regenerated, never assembled. Route order: built-in image-conditioned → Horde img2img
→ Kontext single-image → Qwen. No black blocks, no cropped heads, no gibberish text.

## NEXT STEP
Generate Sheet 14 FRONT view (image-conditioned on black-goth-2022 + settei turnaround).
