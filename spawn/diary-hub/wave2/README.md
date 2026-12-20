# Dream Girl quality wave 2 — page physics (2026-12-20)

Mars: "Good start, keep working." Ranked wave 2: curl/flip with paper
stiffness, tab interaction, crackle audio synced to bend.

## Finish line (provable) and what landed
- `spawn-world/diary.js`: flip is now a paper-stiffness spring
  (K=38, C=11, sub-stepped) instead of a fixed smoothstep — fast lift,
  bend-heavy middle, soft settle (~0.98 s simulated). Crackle fires at
  bend thresholds f=.18/.5/.82 with gain from bend rate, using the
  existing Spawn paper sfx (no new/procedural audio). Pressing a
  coloured edge tab starts the turn on press with a velocity boost;
  swipes pass their speed into the spring. Navigation targets, pages
  and supplied figures unchanged. `node --check` passes.
- `spawn-world/book.js`: two named wiring lines — curl radius scaled
  `mix(1.35,.78,h)` (stiffer/flatter at lift and settle, tighter curl
  mid-bend) and a light sheen at peak bend. Bedroom plate wiring from
  wave 1b untouched.
- Proof (eye-checked): `proof/wave2_page_physics_v3.mp4` (3 s, 24 fps)
  + stills at f=.30/.55/.80. `page_physics_proof.py` simulates the exact
  diary.js constants and book.js curl, warping the shipped contents
  page over the Tammy spread (wave 1b captures, art unchanged).
  Simulated crackle: f=.18 at 0.129 s (gain .44), f=.5 at 0.225 s
  (.40), f=.82 at 0.350 s (.32); peak velocity 2.52, settle 0.98 s.
  Proof video is silent timing/geometry proof with a proof-only
  overlay; shipped crackle is the existing Spawn sfx in diary.js.

## Defects named
- Proof warp is a column approximation of the shader curl: hard
  vertical edge at the fold, back-of-sheet is a mirrored dimmed page,
  no page thickness/shadow cast onto the spread beneath.
- Spring/crackle are proven by simulation, not yet in live Spawn:
  diary.js/book.js must sync in the same Savi round as the wave 1b
  bedroom plate upload, then in-game pictures/video prove it live.
- Tab press starts the flip immediately, so a press meant as a swipe
  starting on a tab will turn instead of swipe.

## Score (moves only on in-game proof)
Shipped hub stays **18/100**. Wave 1b bedroom (22/100 supported) plus
wave 2 physics (Physics 0→2, Animation 2→3, Audio 2→3 supported)
support **26/100** once the Savi sync + in-game proof land — not
claimed until then.

## Still owed
- Savi round: upload wave 1b bedroom plate exactly as-is, sync
  book.js + diary.js, in-game cover/contents/Tammy pictures + a flip
  video, paste files back. (No Spawn browser/sign-in route this run.)
- Wave 3: cast presence from supplied art unchanged.
- Dressing: books on shelf, clock face, mirror, lamp base, desk contact.

## Rebuild
`python3 page_physics_proof.py` (numpy + Pillow + ffmpeg; reads wave 1b
proof captures from `spawn/diary-hub/wave1b/proof/` in-repo layout —
local run used the sibling wave1b scratch folder).
