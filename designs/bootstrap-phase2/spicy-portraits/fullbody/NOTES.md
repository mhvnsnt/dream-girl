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
