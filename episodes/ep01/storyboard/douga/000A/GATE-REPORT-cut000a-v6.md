# GATE REPORT — CUT 000A v6 (flash fix)

Cut: 000A (diary hands), 12 seconds. v5 was the cut the owner loved (heart, 07:28 CT).
v6 changes ONLY the two safety spots. Everything else is byte-identical in content
(verified: untouched frames differ from v5 by at most 0.0049 luminance — codec noise only).

## THE FIX (two spots, 32 frames of 288)
1. Passage break — frames 24–27 (0-indexed, the hands page-flip peak): dimmed ×0.95 in
   linear light. Peak luminance 0.597 → 0.567. Kills flash 1 (rise 0.085, fall 0.082,
   both under the 0.10 flash threshold), which breaks the 3-flash chain.
2. 9.5s cut — frames 228–255: luminance compressed toward neutral grey 0.55 (k=0.4)
   in linear light. Dark room 0.324 → 0.463, white wash 0.961 → 0.711. Every drawing
   stays; only its brightness is compressed.

## RE-TEST (whole clip, check_flash.py — the standing gate script)
- v5: 8 flashes, max 2/sec, longest passage 2.25s, worst 1s swing 0.637 @ 9.5s,
  WCAG PASS, Japan FAIL.
- v6: 5 flashes, max 2/sec, longest passage 0.00s, 9.5s-region worst window 0.248
  (target < 0.30), WCAG PASS, Japan PASS. Verdict PASS.
- Full detail: results-v6.json in the lane workdir.

## OWN-EYES GATE (v6 frames read)
- f25 (dimmed hands): identical to v5 to the eye. Blue↔pink alternating nails intact.
  The 5% dim is invisible.
- f234 (lifted dark room): lighter/greyer than v5's near-black version, drawing fully
  intact (starry ceiling, plushies, window, Tammy at tablet). Reads as the same room
  in softer light. Confined to 6 frames inside the transition.
- f248 (dimmed white wash): soft light-grey line drawing instead of near-white.
  The figure and tablet are MORE readable than in v5.
- f256 (pink paper, untouched): unchanged.

## KNOWN NOTES (not fixed — out of scope by the brief)
- The clip-wide worst 1s swing after the fix is 0.524 @ ~6.08s: the slow diary
  brightness swell f88–f173 (ONE slow flash, passes both rules, not a strobe).
  It was 0.524 in v5 too. The brief says change ONLY the passage + the 9.5s cut,
  so it stays exactly as it is.
- The doc's hold option (hold one drawing ≥12 frames mid-passage) does NOT break
  this passage under the checker: a hold inside a rising leg moves no extremum and
  no flash midpoint, so the chain survives. The dim (contrast reduction, the OLM
  studio fix) is the fix that works. Recorded here so nobody re-tries the hold.

## STAGING
Branch cuts/cut000a-douga, file episodes/ep01/storyboard/douga/000A/cut000a-v6.mp4.
No merge, no PR. v5 stays on the branch untouched.
