# FACE-LOCK REPORT — BOOCHIE SWORD v3 (48fps)

Clip: proof/boochie-sword-v3-48fps.mp4 — 346f / 7.208s / 48fps.
Rule: one expression per beat segment; the face changes ONLY at expression-beat
boundaries; every expression holds a minimum of 24f @48fps (0.5s); key
expressions hold 42f @48fps (0.88s) — the shortest measured hold in real anime
(Black Clover eye close-up, 21f @24fps).

## Expression runs — MEASURED from the actual frames
| Beat | Frames | Expression | Duration | Verified |
|---|---|---|---|---|
| A wind-up + grip + half-drawn + anticipation | f1–24 | FOCUSED | 24f (0.50s) | hold f21–24 identical |
| A SNAP + suspense + drop + arc + peak + peak-hold | f25–66 | FIERCE (key) | 42f (0.88s) | holds f27–38, f45–66 identical |
| A sweep + follow-through + settle + settle-hold | f67–90 | GRIN | 24f (0.50s) | hold f85–90 identical |
| A hero hold | f91–132 | SCHEMING GRIN (key) | 42f (0.88s) | hold f91–132 identical |
| B wind-up + lifts + settle-hold | f205–228 | FOCUSED | 24f (0.50s) | hold f223–228 identical |
| B spin + SNAP + mid-flare hold + slash + follow | f229–270 | FIERCE (key) | 42f (0.88s) | hold f239–258 identical |
| B billow + billow-hold + katana down + settle + stance + sheath | f271–304 | GRIN | 34f (0.71s) | hold f273–284 identical |
| B hero pose | f305–346 | SCHEMING GRIN (key) | 42f (0.88s) | hold f305–346 identical |

All 8 runs ≥24f. Both key runs 42f. No run under the floor.

## Face changes ONLY at the six beat boundaries — VERIFIED by frame hash
- f24→f25 focused→fierce: DIFFER (face changes)
- f66→f67 fierce→grin: DIFFER
- f90→f91 grin→scheming: DIFFER
- f228→f229 focused→fierce: DIFFER
- f270→f271 fierce→grin: DIFFER
- f304→f305 grin→scheming: DIFFER
Within-run spot checks (f5/f6, f26/f27, f68/f69, f205/f206, f230/f231, f272/f273)
all DIFFER — the BODY moves inside each run (different drawings, same
expression). The face does not change inside a run; the body does.

## Own-eyes gate (15 frames read, proof/v3-gate/)
- f25 SNAP: fierce face, blade out, flash. PASS.
- f44 arc peak: fierce face, robe billows, hair tight. PASS.
- f67 sweep: grin face (changed at the boundary, correct), impact burst. PASS.
- f91/f100/f132 hero hold A: scheming smirk, closed-lip, half-lidded, hand on
  hilt, katana sheathed. The fallback picture reads as the hero hold. PASS.
- f237 spin SNAP: fierce face, robe flares like wings, hair tight. PASS.
- f259 slash: fierce face, big circular slash arc. PASS.
- f271 billow: grin face (changed at the boundary, correct), katana high, swirl. PASS.
- f298 stance: grin face, blade sheathed at waist. PASS.
- f299 sheath start: grin face, blade entering the sheath — reads as the
  sheathing hand motion, no pop from f298. Watch item CLEARED. PASS.
- f305/f346 hero hold B: scheming smirk, arms crossed, katana sheathed, portrait
  framing reads as a portrait hero shot. PASS.

## Face-diff metric — NOT used as the gate
The pixel-diff face metric was proven non-discriminative in this lane (within-run
diffs 0.25–0.48 driven by hair/head micro-movement during big body motion;
boundary diffs inside the within-run range). Own-eyes is the gate. The numbers
above are frame-identity hashes (same drawing held = identical), not face diffs.

## Note on the frame map's face-run table
FRAME-MAP-BOOCHIE-SWORD-V3.md's face-run table lists Beat B runs as f157–180 /
f181–222 / f223–256 / f257–298 — those are the PRE-SHIFT numbers (before the
divider grew 24f→72f). The actual Beat B runs are f205–228 / f229–270 / f271–304
/ f305–346, as tabulated above and as assembled. The play-order table in the
frame map is correct; only the face-run summary table is stale. Parent to note
if the frame map is revised.
