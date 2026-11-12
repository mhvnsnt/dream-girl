# Generated Art — 2026-11-10 session

All pieces below are primary Diary language (B&W manga over pink) unless noted secondary.

## Approved
- Tammy Fudo intro key visual (first one)
- Dion Blackhart BASE form key visual
- Secondary language glossy buckle-style logo/item
- Quezada Christopher Stand user key visual
- Montray Brooks skateboarder key visual

## Janae Vanenburg II pieces — INCORRECT LIKENESS (Muse upgrade targets)
All Janae generations so far (including the five Invader Zim / Puff Con / green-and-black vibe ones):
- **INCORRECT LIKENESS** — face and especially body shape do not match her real references in cast-refs/.
- She is being slimmed down way too much. Body must be thick/curvaceous (large bust, defined waist, wide hips, thick thighs) per Bible body fidelity law.
- Face must lock closer to her actual photo structure (from face-1, blue, ginger, mirror, profile, gir, puffcon refs).

**Muse instructions for upgrade:**
- Keep the exact clothing, outfits, art style, pose energy, green-black stripes / GIR hat vibe, pink diary background, and overall look.
- Use industry standard tools (see docs/PIPELINE-TOOLS.md) to regenerate/fix only the face and body to match real likeness from the photo refs.
- Recommended path: IP-Adapter / PuLID / InstantID + ControlNet (OpenPose or Lineart) + personal LoRA once trained, or img2img with low denoise from real refs, on anime base (Illustrious/NoobAI or similar).
- Do not whitewash skin. Do not slim the body. Verify against full-body and face refs before finalizing.
- Output new versions labeled as v2-likeness-fixed.

Files in this folder are the raw generations. Janae ones are outfit/vibe + style references only until likeness is corrected.

## Janae Vanenburg II — v2-likeness-fixed redos (2026-11-10)
Redone against the owner-locked likeness + figure reference (media-generation-janae-body-outfit-sheet-v1 + locked face close-up sheet): thick curvaceous figure held (large bust, defined waist, wide hips, thick thighs), face matched to the lock (winged liner, full glossy lips, hoops, nose piercing), deep warm brown skin not lightened, each piece's original outfit/pose/background preserved. These supersede the rejected originals (originals kept in place for reference):
- janae-5crk0-v2-likeness-fixed.webp — supersedes 5crk0.jpg (GIR hat, green-black striped set, black bg, pink ribbons)
- janae-FXUqe-v2-likeness-fixed.webp — supersedes FXUqe.jpg (striped top + nightcap, pink diary bg)
- janae-IyGmh-v2-likeness-fixed.webp — supersedes IyGmh.jpg (black off-shoulder top + jeans, pink diary bg)
- janae-aw0qP-v2-likeness-fixed.webp — supersedes aw0qP.jpg (GIR hat close-up portrait)
- janae-hWwik-v2-likeness-fixed.webp — supersedes hWwik.jpg (full body stripes + GIR hat, black bg, heart ribbons)
- janae-oortX-v2-likeness-fixed.webp — supersedes oortX.jpg (back view, striped set, cat-ear hat, pink diary bg)
- PusoE.jpg (black lace romper) — redo still outstanding: the generation call errored out before producing output; needs a re-run.

## PusoE addendum (parent, 2026-11-10 21:15 CT)
PusoE (black lace romper) redo attempted 3x via the built-in generator: all three misfired - the tool redrew the cast-showcase poster (or a Tammy-prop portrait) with Janae swapped in, instead of editing the solo portrait. All three are kept as REJECT-janae-pusoe-*.webp for the record; NONE is the fix. PusoE remains OUTSTANDING - routed to the Phase-2 photo-driven pipeline with Quezada's close-up. The other six redos above are verified complete.

## V3 REDOS — anime style + locked likeness (2026-11-10 21:55 CT)
Owner rejected the v2 round: kept the Grok pieces' painted style + a generic face; not anime enough, not her locked likeness. V3 method: redraw each piece in the LOCKED SHEET's anime manga style with her locked face + locked thick figure as references of record; originals supply outfit/pose/background ONLY. Parent eye-checked each against the lock:
- janae-aw0qP-v3-anime-locked.webp (GIR hat close-up) — PASS, face dead on the lock.
- janae-IyGmh-v3-anime-locked.webp (off-shoulder + jeans) — PASS, thick held, face on-lock.
- janae-hWwik-v3-anime-locked.webp (full body, heart ribbons) — PASS; nit: left hand's nails read claw-long.
- janae-FXUqe-v3-anime-locked.webp (striped nightcap) — PASS; note: waist a notch slimmer than the lock, still thick; face on-lock.
BLOCKED on the built-in generator (refuses/misfires; do NOT keep retrying it): 5crk0 (GIR hat full body), oortX (back view), PusoE (black lace romper) — all three routed to the Phase-2 photo-driven img2img pipeline, same queue as Quezada's face close-up.

## OWNER VERDICTS ON V3 (2026-11-10 21:49-21:50 CT)
- aw0qP v3 (GIR close-up): ACCEPTABLE, KEEP. Order: study her real FACE on Facebook, get closer, stay anime.
- FXUqe v3 (nightcap): NOT ACCEPTABLE. Order: study her real BODY, get closer, stay anime.
- hWwik v3 (heart ribbons): CLOSE BUT NOT ACCEPTABLE; image kept. Order: same body study.
- IyGmh v3 (off-shoulder/jeans): NOT ACCEPTABLE. Order: same body study.
STUDY NOTES (from her FB photos in cast-refs): real build is FULLER than the v3s — very large bust AND a full soft midsection (thick waist, never cinched), very wide hips, very thick soft thighs, FULL thick upper arms ( tattoo sleeve on one arm), fuller rounder face/heavy cheeks, EXTREME liner wings, multiple nose piercings, and VERY long stiletto nails are her signature (Big Fat Nailz) — the hWwik v3 "claw nails" were actually accurate.
## V4 ROUND (2026-11-10 22:00 CT) — redrawn off her real photos + studied spec
- janae-hWwik-v4-realbody.webp — body much closer: soft full belly, thick waist, huge thighs, full arms, long nails, fuller face. PASS by parent check.
- janae-IyGmh-v4-realbody.webp — body much closer (full midsection, thick everything); NOTE outfit drift: top became a bandeau crop, fuller midriff than the original off-shoulder look.
- janae-aw0qP-v4-realface.webp — face closer: fuller rounder face, extreme wings, multi nose piercings. v3 remains kept per owner.
- FXUqe v4: first attempt (2 photo refs) refused by the generator; single-photo recipe worked for the others — retry queued with that recipe.
- janae-FXUqe-v4-realbody.webp (2026-11-10 22:05 CT) — nightcap redone with the single-photo recipe: full soft belly, thick waist, huge thighs, long stiletto nails, fuller face. V4 SET COMPLETE (FXUqe, hWwik, IyGmh bodies + aw0qP face), all parent-checked against her real photos; owner verdicts pending.

## JANAE FACE-SPEC CORRECTION (owner, 2026-11-10 22:00 CT)
Owner on aw0qP v4: the FEATURES are PERFECT (extreme liner wings, multi nose piercings, full glossy lips, lashes) — but the face SHAPE must be NARROWER and HEART-SHAPED at the cheeks (cheekbones widest, tapering to a smaller softer chin), per her actual face + the locked likenesses. The earlier "fuller/rounder face" reading is CORRECTED by this.
- janae-aw0qP-v5-heartface.webp — v4 features kept, face reshaped narrower/heart-shaped. Parent-verified.
- 5crk0 redo (owner order 22:00 CT: everything the same, more anime, closer likeness, approved face): generator REFUSED again even with the single-photo recipe that worked for the other four. Stays in the Phase-2 photo-driven queue with PusoE + oortX. Do not keep retrying the built-in generator for this piece.
- IyGmh v4 (off-shoulder/jeans, real-body): OWNER ❤️ 2026-11-10 22:10 CT — approved/loved. (The top's drift into a bandeau crop was noted by parent; owner approved the piece as-is.)
- FXUqe v4 (nightcap, real-body): OWNER ❤️ 2026-11-10 22:11 CT — approved/loved.
- hWwik v4 (heart ribbons, real-body): OWNER ❤️ 2026-11-10 22:11 CT — approved/loved. V4 SET STATUS: FXUqe ❤️, IyGmh ❤️, hWwik ❤️; aw0qP face carried to v5 (heart-shape correction) pending owner verdict.

## JANAE JAW CORRECTION (owner, 2026-11-10 22:14 CT)
Owner on v5: "close" — but word descriptions are not enough; LOOK at her pictures. v5's jawline was TOO SHARP and TOO LONG. From her actual photos (face-1 mirror selfie + silver-hair close-up): her lower face is SHORT and compact — chin sits close under her lips, chin SMALL and ROUNDED, jawline a soft smooth curve from full cheeks. 
- janae-aw0qP-v6-softjaw.webp — jaw/chin rebuilt to the photos: short lower face, small rounded chin, soft curved jaw; v5 features + heart-shaped width kept. Parent-verified against both photos.
- FACE SPEC of record now: narrower heart-shaped width + SHORT soft jaw + small rounded chin + perfect features (extreme wings, multi nose piercings, glossy lips).
- aw0qP v6 (soft jaw): OWNER-APPROVED 2026-11-10 22:27 CT — "Way better, exactly." This face spec is her approved face of record.
