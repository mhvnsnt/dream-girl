# JANAE PRODUCTION LANE — CHECKPOINT (2026-11-11, owner orders 11:44 CT)

Workdir: ~/workspace/_janae-production-20261111/
Repo: mhvnsnt/dream-girl. Portraits -> branch bootstrap/tammy-phase2, designs/bootstrap-phase2/janae-portraits/. Sheets -> designs/ on main.
Finished copies -> ~/workspace/your_files/janae-production/
NO owner approval claimed for anything — he gates per file in main chat.

## ANCHORS (gate every output against these)
- FOREFRONT LIKENESS: designs/bootstrap-phase2/janae-portraits/janae-vanenburg-profile__d45__wai.webp (owner: looks most like her of ALL her art/sheets)
- Face of record: aw0qP v6 softjaw — heart face, cheekbones widest, SHORT SOFT jaw, small rounded chin, extreme winged liner, multiple nose piercings, cheek dermals, full glossy lips
- Body of record: designs/janae-basebody-full-sheet-v1.jpg (OWNER-APPROVED) — very large bust, full soft uncinched midsection, very wide hips, very thick thighs, full upper arms, deep warm brown skin, tattoo sleeve, stiletto nails. NEVER slim, NEVER lighten.
- Locked figure ref: designs/media-generation-janae-body-outfit-sheet-v1-*.webp

## OWNER SCOPE UPDATE (2026-11-11 11:48 CT) — SUPERSEDES Part 1 below
- Ginger d52 ACCEPTED by owner ('better than the first', could-be-closer note). DO NOT REDO d52 — it stands as an accepted likeness language.
- Part 1 narrows to: ONE replacement for the REJECTED ginger d45 only, gated against ginger d52 + profile d45 forefront anchor.
- Also accepted in his verdict pass: face-1 d52, blue d45, blue d52, gir d45, gir d52 (all with the recurring 'face could be closer' note).
- PRODUCTION GATE for Parts 2-3: face closeness to profile d45 is the MAKE-OR-BREAK criterion.

## PART 1 — GINGER d45 REPLACEMENT — status: IN PROGRESS
- janae-vanenburg-ginger__d45 OWNER-REJECTED 11:44 CT: face distorted/smeared, brows wrong, skin patchy-light (parent eye-confirmed vs source photo).
- Source photo: cast-refs/janae-vanenburg-ginger.png (ginger waves, leopard-print top, kitty pendant, nose stud; FB screenshot, chrome-trimmed prep exists at _dreamgirl-moreportraits-20261111/src/janae/).
- Method: Horde img2img WAI-NSFW-illustrious-SDXL, multiple candidates, face anchored HARD. Gate by eye vs profile d45 + ginger d52 + source photo. Drift = does not ship.

## PART 2 — NEW LOOK PORTRAITS — inventory COMPLETE (see below); production: NONE NEW POSSIBLE from held photos
### INVENTORY OF RECORD (searched: dream-girl + mguide cast-refs, repo designs tree on main, designs/work contact sheets janae-real-{body,faces}-contact.png, TAMMY-LOOKS-INVENTORY + sweep checkpoint, and ALL 108 image uploads in ~/workspace/user/files dated 2026-11-10/11 eyeballed via contact scans — incl. the 2 FB photo-GRID screenshots 1000183074_54 / 1000183075_55)
Her photos of record = exactly 7 (all already portraited by the more-portraits lane):
1. profile — silver-grey hair, fishnet top, stiletto nails (FOREFRONT d45)
2. face-1 — wavy black hair, black zip-front top
3. mirror — straight black hair, black zip-front top (same outfit family as face-1)
4. blue — royal blue hair, navy/white raglan tee
5. ginger — ginger waves, leopard-print top
6. gir — GREEN GIR alien HAT, fishnet + black corset, green/black striped sleeves
7. puffcon — pink bob wig + pigtails, teal polo, her face buckle on belt (stage)
Plus 5 buckle PRODUCT photos (graffiti-durag, pinkcrown, pinkflowers, rihanna, tiacorine) — product-only shots of her sculpted buckles in a hand; she is not wearing a look in them. The 2 grid screenshots show only these same photos + buckle products.
### FINDINGS vs owner's named looks
- (a) FUR + GREEN OUTFIT: **NOT FOUND in any held photo.** No photo of her in fur or a fur+green outfit exists in the searched material (the gir look is green — hat + striped sleeves — but has NO fur). Per orders: recorded here, NOT invented, NO portrait/sheet produced for it.
- (b) HATS: the one hat she wears in held photos = the GIR green alien hat (gir photo) — already portraited (gir d45/d52, owner-ACCEPTED 11:48 CT). The pinkcrown/graffiti-durag headwear items are buckle artwork, not worn looks. Puffcon = pink WIG, not a hat. No other hat photos held.
- (c) Other distinct outfits not yet portraited: NONE — all 7 photos were portraited. (Puffcon grid alt-frame = same teal-polo outfit.)
=> Part 2 produces no new portraits; its looks flow into Part 3 sheets (ginger, gir/hat + the other photographed outfits).

## PART 3 — CHARACTER SHEETS PER OUTFIT — status: IN PROGRESS
- One sheet per look from Parts 1-2. Wardrobe format (turnaround F/3/4/S/B + Panels 01/02/03), composition-first, body = base-body physique, bare ears on base plates, hoops as accessory pieces.
- Sheet set (fur/green EXCLUDED — no source photo exists): ginger, gir (hat), black-zip (face-1/mirror outfit), blue, puffcon, profile-silver.
- GINGER SHEET: 3/4 + SIDE + BACK views generated (built-in, clothed) and PARENT-GATED PASS: physique held every view (never slimmed), deep warm brown skin, leopard top + kitty pendant true. Notes: hair drawn longer/more voluminous than the photo (consistent across views); back view feet bare vs shoes in other views (minor inconsistency, disclosed).
  - FRONT VIEW GAP: the front-view generation call FAILED on a local file error (bad path — base-body sheet referenced from the lagging local clone where the file doesn't exist; correct path = ~/workspace/your_files/janae-basebody-full-sheet-v1.jpg). Per the no-repeat instruction attached to that failure, the front view was NOT re-issued in this run. OUTSTANDING: ginger sheet front view (one generation, correct path recorded here) -> then assemble.
- Assembly: reuse ~/workspace/_tammy-sweep-20261111/assemble.py + cfg pattern (2000x1450, panels = labeled crops of the views; Panel 01 bare-ear heads come from her base-body sheet plates).

## STATUS LOG
- 11:4x CT lane opened. Checkpoint created. Inventory + pipeline read in progress.
- ~12:2x CT FINAL STATE (lane complete except the two recorded view gaps):
### PART 1 — DONE. 7 Horde candidates generated (d45 x4 seeds, d40 x2, d38 x1; job IDs in gen_ginger.log; first driver died on an R2 IncompleteRead, resume_ginger.py recovered ALL 7 incl. the crashed job's finished image). All gated by eye vs profile d45 + accepted d52 + source photo. Shipped as OPTIONS (owner's endorsed pattern), ranked:
  1. janae-vanenburg-ginger__d45redo1__wai.webp (= cand d45 s91001, 113,544 B) — warmest skin-faithful, septum+stud hers, face stylized in the same language as ACCEPTED d52.
  2. janae-vanenburg-ginger__d45redo2__wai.webp (= cand d38 s91007, 117,044 B) — most photo-faithful face structure; DISCLOSED: skin reads lighter (car-interior light carried from source).
  3. janae-vanenburg-ginger__d45redo3__wai.webp (= cand d40 s91005, 112,878 B) — faithful face, mid skin; DISCLOSED: adds a lip piercing not confirmed in the ginger photo.
  Unshipped candidates (s91002/3/4, s91006) stay in the lane workdir ginger_candidates/.
### PART 2 — DONE (inventory above). No new portraits possible: fur+green NOT in held photos (never invented); hats = GIR hat only (already portraited + accepted); all 7 photos already had portraits. Looks flowed to Part 3.
### PART 3 — 6 SHEETS BUILT + PARENT-GATED (views generated one at a time, built-in route for clothed views, conditioned on photo + base-body sheet + profile d45; assembled with the established assemble.py wardrobe format; Panel 01 carries her bare-ear base head plate from the OWNER-APPROVED base-body sheet):
  - janae-sheet-blackzip-v1.jpg (492,332 B) — 4/4 views PASS. Notes: front adds an open jacket layer over the zip top; tattoo reads on both forearms in 3/4 vs one in front; back view's tattoo arm sleeveless.
  - janae-sheet-blue-v1.jpg (474,773 B) — 4/4 PASS. Bare feet in side/back (recurring generator quirk).
  - janae-sheet-puffcon-v1.jpg (550,534 B) — 4/4 PASS (side redone once: polo cropped -> full length). Belt lettering 'FREAKY' is from her real stage belt. Back view: buckle charm also rides at back waistband. 'Tattoo Sleeve' panel plate is a partial arm-edge crop.
  - janae-sheet-profile-v1.jpg (526,789 B) — 4/4 PASS. Fishnet reads cropped over a black underlayer in all views (consistent across the set).
  - janae-sheet-ginger-v1.jpg (555,399 B) — 3/4+SIDE+BACK PASS; **FRONT VIEW OUTSTANDING**: the front-view call failed on a local file error (wrong path — base-body sheet is at ~/workspace/your_files/janae-basebody-full-sheet-v1.jpg, NOT in the lagging local clone) and the no-repeat instruction on that failure bars re-issuing it in this run. One generation with the corrected path completes this sheet. Hair drawn longer/more voluminous than photo (consistent across views); back-view feet bare. 'Sleeve' panel plate is a narrow crop.
  - janae-sheet-gir-v1.jpg (468,388 B) — FRONT+3/4+SIDE PASS; **BACK VIEW OUTSTANDING**: built-in generator returned integrity_check_failed for the GIR back view; per instruction it was NOT retried or rerouted in this run. One back-view generation completes this sheet. Side view bare feet; shoes read heeled-sneaker hybrids in front/3/4.
  - ALL sheets: physique held in EVERY view (never slimmed), skin deep warm brown in every view, faces in her accepted likeness family, faces gated against profile d45 per the 11:48 CT gate.
### GLOBAL NOTES: generator footwear is inconsistent across views (bare feet appear in several side/back views) — disclosed per sheet above. NO owner approval claimed for any file — he gates per file in main chat.
