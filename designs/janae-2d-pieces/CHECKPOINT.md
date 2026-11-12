# JANAE 2D BARE-BODY PIECES + CLOTHING-PIECES — CHECKPOINT
Lane: JANAE 2D BARE-BODY (Dream Girl) | Started 2026-11-12 ~15:25 CT
Workdir: ~/workspace/_cast-basebodies-20261112/janae-2d/
Staging branch: basebody/janae-2d (NO merge — owner judges first)
Owner order: 2026-11-12 15:13 CT — characters change clothes (relaxed wear at home, less clothes, swimwear at beach); build BARE-BODY base + clothing as SEPARATE pieces + outfit sheets as before.

## STATUS
- [x] Workdir + CHECKPOINT.md created
- [x] Step 0 — verified existing sheets on disk (sizes/dims below)
- [x] Step 1 — read Harmony method + Tammy/Janae basebody checkpoints
- [x] Step 2 — cut base-body sheets into Harmony puppet pieces (74 pieces, 69 READY)
- [x] Step 3 — clothing as separate pieces (blackzip everyday complete; relaxed/home, less clothes, swimwear OWED — no source art, generation attempt pending)
- [x] Step 4 — hair as modular wig layers (8 wigs + GIR hat headwear); buckles as separate prop pieces (5 cards)
- [x] Step 5 — assembly check: bare FRONT v8 PASS, clothed blackzip FRONT v8 PASS (residuals listed below)
- [x] Step 6 — manifest written (PIECE-MANIFEST.json)
- [x] Step 7 — stage to branch basebody/janae-2d (worktree, commit 08f3a01, pushed; NO merge)
- [x] Step 8 — swimwear generation: TWO attempts, BOTH FAILED — route NOT PROVEN. A1: job f6cb2487-e904-4078-94fa-fb62c7c3c526, worker echo-dream, seed 2159139672, denoise 0.50, source = NUDE front-figure crop; returned a 384x832 solid-BLACK WebP (628 B). A2: job e8d3bb0c-e18d-4a99-84e3-383462c42357, seed 987654321, same model/denoise, source = CLOTHED blackzip front figure; job reported done but the result download failed `http.client.IncompleteRead: 0 bytes read, 628 more expected` — the expected 628 bytes is EXACTLY A1's black-frame size, i.e. the worker produced the same null output and the file never landed (no a2 file on disk). VERDICT: Horde WAI img2img does not produce a Janae swimwear front view on this prompt — two null results. No further retries in this lane (brief: record and move on). Relaxed/home wear, less clothes, swimwear sheets remain OWED. Next routes: owner's own Argon/Gemini route (his to run) or a fresh run's likeness-chain/Horde attempt with a different model/prompt. A1 black frame kept as evidence: sheets/janae-swimwear-front-horde-a1.png (do NOT present as art).
- [ ] TRUE BARE TURNAROUND — ALREADY EXISTS: designs/janae-basebody-full-sheet-v1.jpg (FRONT/3/4/SIDE/BACK, completed by the prior lane via AI Horde img2img from the owner's sanitized sheet; see BASEBODY-JANAE-FULL-CHECKPOINT.md). The brief's "do not present as a true bare turnaround" applied to the v1 FALLBACK sheet only — superseded by the full sheet. No new bare generation was attempted in this lane (built-in refusal bar respected).

## CORRECTION TO THE BRIEF (found on disk)
- Harmony tools are at ~/workspace/_harmony-cutout-method-20261112/scripts/ (harmony_cutout_setup.py, harmony_cutout_audit.py), NOT tools/harmony-cutout/ as briefed.
- No T-pose exists for Janae. Base = FRONT view, arms-down neutral. Recorded as a deviation in the manifest, not faked.
- Tattoo-sleeve side is INCONSISTENT across sheets (front blackzip = her LEFT arm; back blackzip = her RIGHT arm; 3/4 basebody = her RIGHT arm). Lane adopts HER LEFT ARM per the locked front view; flagged for the owner.
- No Blender was run in this lane (memory: ~2.5G available at start; one-Blender-at-a-time rule + no memory window). Pieces + assembly are 2D PIL work; the .blend scaffold + harmony_cutout_audit.py run are OWED to a memory window.

## VERIFIED SOURCES (from disk)
- designs/janae-basebody-full-sheet-v1.jpg 538,155 B, 2048x1560 — bare turnaround of record (FRONT/3/4/SIDE/BACK + Panel 01 bare-eared heads + Panel 02 hair layers + Panel 03 bare pieces)
- designs/janae-basebody-sheet-v1.jpg 641,923 B, 2048x1500 — v1 FALLBACK (clothed proportions of record; star-belt source)
- designs/janae-sheet-blackzip-v1.jpg 492,332 B, 2000x1450 — everyday outfit of record (+ per-view webps)
- designs/janae-sheet-blue/ginger/gir/profile/puffcon-v1.jpg — wig sources; cast-refs/janae-buckle-* (5) — prop sources
- Face of record: Panel 01 bald heads (bare ears) + approved v6 (aw0qP). Likeness: profile d45 = #1.

## CUT LOG (v1 → v8, all in tools/)
- v1: first cut, 41 pieces. ERRORS FOUND BY OWN-EYES CHECK: cheek skin sample landed on pink bg (paint-out was pink); hand/forearm/thigh/shin boxes ~100px too low (hand-L opaque 1%).
- v2: grid-measured boxes (front figure landmarks read off a labelled grid); hands 66–74% opaque; head_base repainted with real cheek skin (141,86,64).
- v1 gate: wig front curtain covered the face+chest (Panel 02 layer is a full curtain, not side strands); wig boxes caught label text ("Don't have", "ont t a nd"); ear pieces stuck out as flaps. FIX: wigs are alternates for the bald Panel-01 heads, NOT overlays on the turnaround figure; boxes tightened (y1085–1330); ears marked UNUSED.
- v3: feathered paint-out (forehead-tone fill), features re-cut threshold 55 + tight boxes (eyes 44%, brows 18–22%, nose 15.6%, mouth 18.6% — true feature-only alpha); clothing Panel-03 boxes tightened.
- v4: clothed head aligned by FACE CENTRE; sleeves + tattoo forearm cut from the bz front figure.
- v5: Panel-03 pants too narrow for thick thighs (bare strips) → figure-cut pants; boots re-cut from the figure.
- v6: pants widened uniformly → waist flaps; hoop paint-out in hair tone → black dots (worse).
- v7: heads restored to v5 skin-tone paint-out; pants TAPERED per-row (1.00 top → 1.25 bottom); boots split L/R.
- v8: boots box realigned (was misaligned, right boot cut) → symmetric 64.4%/64.1%. GATE: bare PASS, clothed PASS.

## ASSEMBLY CHECK (v8 — own-eyes vs model sheets)
- Bare FRONT: PASS. Torso/pelvis/arms/legs/feet align; face = Panel 01 features on the painted head base; no double mouth/eyes; hair back drape behind head/shoulders. Residuals: faint skin-tone paint-out marks at the ears; face is open-eyed (Panel 01) vs the turnaround's half-closed eyes — correct per the face of record.
- Clothed blackzip FRONT: PASS. Zip top, sleeves, tattoo forearm, tapered figure pants, split boots fit; no label text; no bare strips. Residuals: tiny toe tips peek at outer boot edges (~5px); faint neck seam; zip hem step at waist.
- Renders: assembly/janae-assembly-bare-front-v8.png, assembly/janae-assembly-clothed-blackzip-front-v8.png, assembly/janae-assembly-compare-front-v8.png

## ARTIFACTS (workdir)
- pieces/ — 41 bare-body pieces (head bases front/clothed/TQ, eyes/brows/nose/mouth/ears front+TQ, torso, pelvis, arms, forearms, hands, thighs, shins, feet, Panel-03 pieces, hoop) + cut-report-v1.json
- pieces/hair/ — 8 wigs (black straight front/back/tq/side, black wavy front/back, ginger front/back, blue front/back, puffcon front/back, profile front/back) + GIR hat front/back (headwear, not a wig)
- clothing/ — 17 pieces (ziptop front/back, pants front/back/figure/tapered, boots pair/figure/L/R, tattoo sleeve clothed, tattoo forearm R, sleeve upper arms L/R, star belt front)
- props/ — 5 buckle prop cards (graffiti-durag, pinkcrown, pinkflowers, rihanna, tiacorine) — photo-ref cards, opaque, NOT cutout pieces
- assembly/ — bare/clothed/compare renders v1–v8 (v8 is the gate)
- PIECE-MANIFEST.json — 74 pieces, 69 READY, 5 UNUSED (ear L/R front, nose-tq, brow-L-tq, head-base-tq with reasons)
- tools/ — cut_janae.py, cut_janae_v2.py, janae_common.py, fix_v3–v8, assemble.py, assemble_v2–v8, measure.py, cut_extras.py, cut_extras2.py, write_manifest.py
- NOTE: cut_janae.py re-runs its top-level code on import (no main guard) — it clobbered v2 fixes twice during this lane; janae_common.py is the import-safe helper module. Future lanes: import from janae_common, never from cut_janae.

## GAPS — honest, standing
1. RELAXED/HOME WEAR, LESS CLOTHES, SWIMWEAR: no Janae source art exists in designs/ (only Tammy has owner bikini sheets). No pieces cut; needs sheets first. Generation attempt = Step 8 (below).
2. TQ/SIDE/BACK limb sets: FRONT is the v1 base. TQ head + features cut (head_base NEEDS REWORK — paint-out misaligned; nose-tq + brow-L-tq effectively empty). SIDE/BACK limbs not cut.
3. .blend scaffold + harmony_cutout_audit.py run: BLOCKED — no Blender binary on this VM (~/workspace/tools/ was archived 2026-10-31 to GitHub release tools-archive-2026-10-31 and the local copy deleted; `which blender` finds nothing). Restore of Blender from that archive is needed before the scaffold/audit can run. Memory window HAS opened (4.5G available) but the binary is the blocker, not memory.
4. Star belt piece is a waistband rectangle (belt + zip hem + pants top), not belt-only.
5. Outfit-sheet front wigs include the outfit's top at the bottom — rigger crops to the head.
6. No true T-pose base exists (deviation recorded in manifest).

## NEXT STEP
Stage to branch basebody/janae-2d (git worktree — do NOT switch the shared repo's checked-out branch), then Step 8 generation attempt for the 3 missing outfit sheets, then report to the parent coordinator.
