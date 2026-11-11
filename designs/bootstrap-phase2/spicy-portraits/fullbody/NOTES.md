# SPICY PORTRAITS — FULL-BODY EXPANSIONS — NOTES (round 11, 2026-11-11)

Owner order 2026-11-11 10:42 CT: "expand these photos too so we see full body."
Method: sketch-refine (Horde WAI img2img, denoise 0.6, crop) + safety composite
(original portrait pasted back over the top, feathered seam at y1152 — the face
and approved upper are the source's own pixels, never redrawn). Egress gate
passed 21:56 UTC (curl 3/3 byte-whole); 12/12 Horde jobs harvested via curl.

## LANDED (this round — eye-gated PASS)
- witch1__d52__fullbody.webp — front, fishnet legs, black platform boots.
  Residual: fishnet scale steps slightly at the seam (finer above, coarser below).
- witch2__d45__fullbody.webp — seated/reclined, fishnet legs, black boots.
  Best of the round; hand at the seam reads naturally.
- witch2__d52__fullbody.webp — front, fishnet legs, black boots.
  Residual: slight skin-tone step at the seam; bodysuit hem line reads as a design line.
- fishnet-back__d45__fullbody.webp — back 3/4 over-shoulder, fishnet, thick legs, black boots.
  Seam invisible. Strongest composite of the round.
- fishnet-back__d52__fullbody.webp — back 3/4, same. Seam invisible.

## NOT YET LANDED (round 11 fails / in progress)
- witch1__d45 — sketch-refine went REAR VIEW twice (v1 + v2 sketches); retry with a new seed.
- redhair-hearttop1__d45 — assembled composite FAILED the gate (hard seam, legs too thin,
  dark dash artifacts on the thighs). Retry with widened leg sketch, crotch notch dropped.
- redhair-hearttop1__d52 — legs too thin + abstract hip mass. Retry, widened sketch.
- redhair-hearttop2__d45 — invented pink/red puffy outfit + scalloped thigh bands. Retry.
- redhair-hearttop2__d52 — censored 512x512 placeholder (worker Wanabeelee-N, despite nsfw:true).
  Retry with a new seed.
- fishnet-cap__d45 / __d52 — star-regen PASSED at crop scale (stars gone, fishnet over skin),
  but the feather-paste composites show the paste rectangle (d45 obvious, d52 faint) and
  the regen invented a sternum X on d52. Fix: masked paste (regen only through the
  dilated star masks), then full-body sketch-refine from the star-fixed portraits (round 11b).

## ROUTES THAT FAILED (do not re-run)
- Padded-canvas img2img 0.45/blur-8: smeared blur, never legs (batches 1-2, 0/7).
- Pad EXP-A: systematic lower failure (seam + blurry fragment / tan slab).
- Torso-skin-by-img2img: 0/3 (skin stays pale). Skin fix is deterministic Lab transfer
  (skinfix_lab.py); batch-1 skinfix sample is the target. Labfix residual: face still
  ~1-2 shades lighter than the body in all 4 redhair files.
- urllib downloads from this VM: truncate mid-stream. Curl ONLY (harvest_curl.py).
- Horde 429 = hard stop. No owner approval claimed for any file.

## Round 11c (2026-11-11 ~22:21 UTC, successor lane)
- 9/9 submitted (nsfw:true), 9/9 harvested via curl, all uncensored.
- STAR-REGEN3 (flat-fill starpaint3, denoise 0.65): stars gone at crop scale,
  BUT masked paste still shows star outlines at portrait scale — the 0.65
  regen draws BOLD black grid lines inside the flat patch (verified at zoom:
  fixed3 == regen3 exactly in the star boxes, MAE 0.0; the shape lives in the
  regen, not the mask). Next: STAR-REGEN4 at denoise 0.85 (masked paste only
  takes the star regions, so high denoise is safe).
- witch1__d45 SKETCH2-RETRY: FRONT this time (orientation fixed) but legs
  PINK, thin, hard top edge. 3rd strike — blocked for this route.
- redhair SKETCH2B (legs widened 175->215, notch dropped): legs thick, warm
  brown, front, black boots in 3/4. d52-hearttop1 FAIL (seated pose).
- LANDED: redhair-hearttop2__d45__fullbody.webp (89,020 B), 
  redhair-hearttop2__d52__fullbody.webp (98,498 B) — hard seam (feather 8),
  legs thick/warm/front/boots, background matches. Disclosed residuals:
  subtle thigh dash marks; labfix face ~1-2 shades lighter than body; the
  red zigzag at the seam center is the cardigan's OWN hem print (verified:
  944/1413 red px in the portraits' bottom bands), not a composite artifact.
- redhair-hearttop1__d45: NOT landed. v1 red background; v2 hard seam + red
  halo; v3 soft bg key SPECKLED the legs grey-orange (key caught warm-brown
  skin). Needs a source-level fix: sketch with forced grey wall background.
- fishnet-cap__d45 SKETCH2B legs usable (torso a different character, above
  seam); its full-body waits on a clean star-fixed portrait. cap__d52
  SKETCH2B FAIL (seated, hips far too wide for the seam).
- Delivered count: 7/12 full-bodies.

## Round 11d (2026-11-11 ~22:45 UTC, successor lane)
- 4/4 submitted (nsfw:true), 4/4 harvested via curl, all uncensored.
- STAR-REGEN4 (flat-fill starpaint3, denoise 0.85): d45 FAIL — the 0.85
  denoise destroyed the composition (abstract orange/black graphic, no
  chest at all). d52 usable at crop scale AND at zoom (clean regular
  fishnet, no star shape in either star box) BUT the star boxes are mostly
  LIGHTER hand skin — a masked paste would leave a light star-shaped
  patch. High-denoise regen is NOT the star fix. Next: deterministic
  phase-matched clone of the portrait's own adjacent bust fishnet over the
  stars (no Horde, same skin/tone/scale).
- fishnet-cap__d52 SKETCH2C FAIL — the model put GIANT black-and-white
  stars on both thighs (the source crop's chest stars propagated). The cap
  legs are blocked until the star fix lands (sketches must be built from a
  star-free portrait).
- redhair-hearttop1__d45 SKETCH2C: grey-bg sketch WORKED (lower background
  is grey, matches the wall). Legs thick/warm/front/boots.
- LANDED: redhair-hearttop1__d45__fullbody.webp (78,810 B, sha
  9801ef27...) — hard seam (feather 8), grey background. The dark V at the
  crotch was Telea-inpainted out (2,172 px, leg region only, boots and the
  inner-thigh gap line excluded); a faint soft shadow remains where it was.
  Disclosed residuals: small dark dash on the left thigh; labfix face ~1-2
  shades lighter than the body.
- Delivered count: 8/12 full-bodies.

## Round 11e (2026-11-11 ~23:35 UTC, successor lane)
- 1/1 submitted (nsfw:true), 1/1 harvested via curl, uncensored. Queue was
  deep (pos 288, ~8 min to the front).
- redhair-hearttop1__d52 SKETCH2B-RETRY (same 2b sketch, new seed 951123,
  prompt adds "standing"): STANDING this time (the 2b was seated). Legs
  thick, warm brown, black boots with buckles. The refine's upper is a
  REAR view (buttocks + rose-vine tattoo) — fully above the seam and
  covered by the composite; the legs below the seam read front.
- LANDED: redhair-hearttop1__d52__fullbody.webp (93,964 B, sha
  5e2a5a00...) — hard seam (feather 8), clean join, dark-brown background
  matches. Disclosed residuals: subtle thigh dash marks; labfix face ~1-2
  shades lighter than the body.
- Delivered count: 9/12 full-bodies.
- REMAINING (3): witch1__d45 (blocked — 3 strikes: rear, rear, front-but-
  pink/thin); fishnet-cap__d45 + fishnet-cap__d52 (blocked on the star fix
  — 5 attempts, see the 11d notes; cap-d45 legs usable from 2b, cap-d52
  legs still owed and its sketch must be built from a star-free portrait).
