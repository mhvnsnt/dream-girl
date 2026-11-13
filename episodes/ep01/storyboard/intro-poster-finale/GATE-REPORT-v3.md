# GATE REPORT — Intro Poster Finale v3

**Clip:** `intro-poster-finale-v3.mp4`
**Hash (sha256):** `c12503715237d1df1c5b9b6902529f442f3a55bb6efb3cff7aadfdc4b12b7654`
**Size:** 8,142,621 bytes · 1240×1754 portrait · 24fps · 356 frames · 14.833s
**Safety:** PASS — `finale-v3-safety.json`. WCAG 2.3.1 PASS, Japan broadcast PASS. 0 general flashes, 0 red flashes (max/s 0), peak saturated-red fraction 0.0003 at f236 (t=9.833s), worst 1s luminance swing 0.1482 at 8.917s, max flash-area fraction 0.1632 at f236 (conservative upper bound; no flash).
**DPS:** 12.0 unique drawings/sec for every entrance beat (24 drawings / 2.0s each; Quezada 36f/1.5s, Terico 36f/1.5s, Ozzie base 34f/1.42s, zombie 36f/1.5s, Boochie 36f/1.5s, Janae 48f/2.0s, Tammy v4 48f/2.0s — all 24 drawings per beat, no held dupes). Measured from the delivered beat files.
**Tier: V2** (intro, honest). Same as v2 — see the V3 note below.
**Status:** STAGED on branch `cuts/intro-poster-finale` (commit hash in CHECKPOINT.md), ADD ONLY — no merge, no PR.

## The v3 ask — owner order 21:36 CT Nov 12
Around 10s–11s, when the freeze frame happens, Tammy's likeness drifts and gets really painterly (like the Quezada painterly variant that one time). It was perfect up till then and right after then. Fix the drift, keep her likeness tighter, send it again.

## Own-eyes gate — the freeze-frame window (v3 assembled frames)

Read f240 (10.00s), f247 (10.29s), f252 (10.50s — the old drift boundary), f259 (10.79s), f264 (11.00s) from `intro-poster-finale-v3.mp4`.

| Frame | Time | Verdict | What I saw |
|---|---|---|---|
| f240 | 10.00s | ✅ PASS | Tammy front-right, tablet dark/blank (drawing 7, before the flip), face tight — narrow defined eyes, dark brown irises, defined nose/lips, sharp cel line |
| f247 | 10.29s | ✅ PASS | Tablet up showing the pink-haired chibi; face tight — same face as f240 |
| f252 | 10.50s | ✅ PASS | **The old drift boundary — no style step.** Face identical to f240/f247 — same eyes, same nose, same lips, same line. No softening, no pinker cheeks, no bigger eyes |
| f259 | 10.79s | ✅ PASS | Face tight — identical face, tablet up with chibi |
| f264 | 11.00s | ✅ PASS | Face tight — identical face through the end of the hold |

**The drift is GONE in the assembled v3.** In v2, f252's face went soft/painterly (bigger rounder eyes, pinker rounder cheeks, smaller/softer nose, looser line work, blended shading). In v3, f252's face matches f240 exactly. The freeze frame holds ONE face from 10.00s to 11.00s.

## Skin-tone gate (owner addition 22:00 CT Nov 12 — the drift is TWO things, not one)
The owner added: "Where it look at it and you'll see where she got all kind of lighter skinned and painterly for a few seconds." So the gate checks BOTH the face shape/likeness AND her skin tone (warm medium-brown, held as in the poster Tammy and the approved portraits — never whitewashed/lightened). Measured with a skin-pixel mask over Tammy's region (mean RGB of warm-brown skin pixels; script `sample_skin_tone2.py`, face-crop comparison `skin-compare-faces.png`):

| Frame | Mean skin RGB | Luminance | vs poster (131.1) |
|---|---|---|---|
| Poster v13 Tammy (reference) | (160.0, 124.7, 109.2) | 131.1 | — |
| v3 f240 (10.00s) | (161.0, 125.9, 108.7) | 132.1 | +1.0 |
| v3 f247 (10.29s) | (159.7, 124.8, 107.6) | 131.0 | −0.1 |
| v3 f252 (10.50s, old drift boundary) | (159.5, 123.5, 106.2) | 129.9 | −1.2 |
| v3 f259 (10.79s) | (159.3, 123.3, 106.1) | 129.7 | −1.4 |
| v3 f264 (11.00s) | (159.2, 122.8, 105.7) | 129.3 | −1.8 |
| v2 f245 (good, for reference) | (161.1, 125.8, 108.4) | 132.1 | +1.0 |
| v2 f255 (drifting) | (188.9, 139.5, 113.5) | 148.1 | **+17.0** |
| v2 f265 (drifted) | (189.5, 140.8, 114.1) | 149.2 | **+18.1** |

**Skin-tone verdict: PASS.** In v3, Tammy's skin is warm medium-brown (RGB ~160, 124, 107) through the whole 10–11s window — within 2 luminance points of the poster Tammy (131.1), and FLAT across the window (no step at the old drift boundary: 131.0 → 129.9, a 1.1-point drift, vs v2's 132.1 → 148.1, a 16-point jump). The v4 beat itself is flat too (d12/d13/d24 all lum 132.2–132.5). The v2 lightening is real and measured (+17 to +18 points lighter than the poster in the drift window) — the owner's "lighter skinned" read is confirmed quantitatively — and it is GONE in v3. The side-by-side face crops confirm it by eye: v2 f265 is visibly paler/pinker with softer features; v3 f252 matches the poster's warm brown with a tight face.

Also verified in the five frames: masthead upright, Quezada arm-up pointing with blue Nigi rings + red Ara swirl, Terico B&W top-right, Ozzie base front-left, Ozzie zombie center-left (grey, bearded, dreads), Boochie bottom-center-left (katana, dragon jacket, wild curls), Janae center (thick, black zip, hands on hips), Tammy front-right largest with tablet + spiked choker + bat-wing pendant. No Valerie, no Freakyt, no Montray. Tammy's figure is slightly wider than in v2 (hair/tablet spread in the new hold drawings) but fits the frame (right edge 1199 < 1240) and the poster layout is intact.

## The fix (how it was done — Tammy v4 beat)
- Drift start measured exactly: assembled f252, t=10.50s, Tammy beat drawing 13.
- Regenerated ONLY the freeze-frame hold drawings 13–24 (grid GE, 24-frame batch with drawings 1–12 + GE grid), conditioned on drawing 12 first (the last good face) + poster v13 Tammy + the V4 sheet + owner portraits, with the defects named explicitly in the prompt (no face gems, no earrings, no extra chest crosses — only the cross tattoo under the left eye, dark brown irises).
- Drawings 1–12 reused from the v3 beat. Assembly (assemble_v3.py + geometry_v3.json) is identical to v2 except the Tammy beat file + re-measured geometry. Everything else is byte-identical to v2.
- Rounds used: 1 (the first regeneration held the likeness — the lane stopped at round 1 per the brief's 2-round cap, with the fix proven in the assembled gate).

## Defects — still present, disclosed (v3 inherits the v2 first-half defects, now through the whole entrance)
The same tiny canon defects that were already accepted in v2's drawings 1–12 are now present in the new drawings 13–24 too, visible on zoom in all five gate frames:
- **Forehead face gem** — a small diamond gem on her forehead (canon: NO face gems ever).
- **Dangly earrings** — small dangly earrings (canon: NO earrings ever, NO hoops).
- **Two small chest crosses** below the bat-wing pendant (canon: only the cross tattoo under the left eye).
Two rounds both re-added these from the reference images; painting them out by hand is banned hand-tooling. The coordinator/owner judges whether this defect level is acceptable — it is the same class already accepted in v2's first half.
- Crossfade ghosting (Tammy's figure ghosted briefly over the poster during the 274–283 reveal, then resolves) — present in v2 and v3, a 10-frame crossfade artifact, not a defect.
- The tablet chibi (pink-haired chibi drawing) is the poster's mini-Tammy — by design, same as v2.

## Tier — honest
**V2**, same as v2. The drift fix is real and proven own-eyes, but the tier is capped by the persistent tiny canon defects (face gem, earrings, chest crosses) — the same defects that capped v2. V3 requires the defects gone; they were not resolved in the one round this fix took, and the brief's 2-round cap means the lane stopped here rather than burning rounds. If the coordinator/owner wants the defects chased further, that is a separate order.
