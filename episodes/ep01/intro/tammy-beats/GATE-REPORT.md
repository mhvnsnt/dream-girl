# TAMMY INTRO BEATS — GATE REPORT (v1)
Lane: Tammy intro beats, owner order 2026-11-12 ~19:26 CT. 2D douga only.
Gates run in order: (1) safety, (2) likeness own-eyes, (3) movement, (4) dps measured.

## SAFETY — PASS ALL THREE
Tool: ~/workspace/_photosensitivity-safety-20261112/check_flash.py (WCAG 2.3.1 + Japan broadcast).
- Beat A: 0 general flashes, 0 red flashes, peak saturated red 0.31% @1.42s — WCAG PASS, Japan PASS.
- Beat B: 0 general flashes, 0 red flashes, peak saturated red 0.78% @3.50s — WCAG PASS, Japan PASS.
- Beat C: 0 general flashes, 0 red flashes, peak saturated red 0.92% @0.00s — WCAG PASS, Japan PASS.
No flash risk in any beat. Safe to show.

## DPS — MEASURED FROM FILES, 12.0 EXACTLY
- Beat A: 36 unique drawings / 3.000s = 12.0 dps (72f).
- Beat B: 48 unique drawings / 4.000s = 12.0 dps (96f).
- Beat C: 48 unique drawings / 4.000s = 12.0 dps (96f).
Twos structure verified by frame-diff: within-hold mean diff ~0.02 (identical hold),
between-drawings mean diff 42–51 (min 17–30) — every drawing is a different drawing.
No held slides beyond the intended 2f. Never below 12 dps. At the floor, not above it.

## LIKENESS — OWN-EYES (14 sample frames read: gate/beata-f01..04, beatb-f01..05, beatc-f01..05)
Reference: V4 sheet + 9 owner portraits. Zoomed reads, not full-frame glances.
- **Beat A — PASS-WITH-NOTE.** Back of head: blue hair, warm brown skin, cross tattoo
  under left ear (f01), hoop earring, black off-shoulder cable-knit sweater, pink room
  with plushies/posters/night window. The tattoo is visible only in f01 (angle/hair
  hides it in f02–f04 — expected for back-of-head views, disclosed).
- **Beat B — PASS (strongest likeness).** The turn lands on a front face that reads as
  her per the V4 settei: round face, full cheeks, large eyes with heavy lashes, thin
  arched brows, full glossy brown lips, broad nose with stud, cross tattoo under left
  eye, spiked choker + bat-wing heart pendant, blue hair, warm brown skin.
- **Beat C — PASS.** Same face as Beat B, consistent across all four grids. The laugh
  peak (eyes closed, mouth wide) reads genuine and joyful; the ease into a soft smile
  and the pendant glint land.

## MOVEMENT — PASS ALL THREE
- Beat A: pen draws; tablet goes blank → sketch forms → finished chibi. Real motion.
- Beat B: profile → turn to front → hair settles → blink → smile builds → softens.
  Real turn + expression change (noted: B-g3 smile builds slowly over ~1s, as designed).
- Beat C: soft smile → big laugh peak → laugh eases → soft smile → hold. Real arc.

## TIER: V2 INTRO (all three)
Honest tier. Weakest phase = production (grid-boundary artifacts, listed below).
Same class as Montray skate v1 (owner-approved). NOT show work — intro only.

## DISCLOSED DEFECTS (do not hide these from the owner)
**Beat A:**
1. Room decor RE-ROLLS at grid boundaries — posters/plushies change arrangement
   between the three 1s sections (each grid generated independently). Reads as three
   1s shots cut together; the room is always "her pink room" but the decor shifts.
2. Framing jumps at grid boundaries (medium → closer → wider → medium).
3. The tablet sketch changes identity between sections (different chibi in f02 vs f04)
   — the "drawing progresses" beat is weakened; it reads as her drawing different things.
**Beat B:**
4. Face gems — small white dots on cheeks + forehead in ALL front frames. NOT in V4
   canon. Consistent, so they read as a design element, but they are an unmotivated addition.
5. Two extra cross tattoos appear on her CHEST in f03/f04 (g3 grid) — not in canon,
   not in f01/f02. Continuity drift.
6. Iris reads grey-brown, not dark brown.
7. Stray thin vertical line down the forehead in f02 (hair-line artifact).
8. Pendant cut off at the bottom of frame in f05 (framing tight).
**Beat C:**
9. Face gems (same as #4) persist through all front frames.
10. Iris grey-brown, not dark brown (same as #6).
11. Stray forehead line in f02 (same as #7).
12. Pendant cut off at the bottom in f01/f05 (framing tight).
13. Background shifts pink plain → confetti → polka dots across grids — reads as
    intentional selective-color variation, not a defect, but noted.

## CLIPS (local paths — staging to branch cuts/tammy-intro next)
- proof/tammy-intro-beata-v1.mp4 — 72f/3.000s/1280x1280/24fps, 3,269,612 B, sha256 81a5162e37795afc048b7e75fc294cf011e5d3d2c45e2092d3658a9903817974
- proof/tammy-intro-beatb-v1.mp4 — 96f/4.000s/1280x1280/24fps, 3,822,651 B, sha256 cd15c65b33bab019fdf796603d3eb5bbc11fa9e95b7c0762729e49594750362b
- proof/tammy-intro-beatc-v1.mp4 — 96f/4.000s/1280x1280/24fps, 3,891,723 B, sha256 b47657ea625a7ea5ed9fda040c25dfd0c775d0f725143526973abb9cd6829f0a

## STAGING
Branch cuts/tammy-intro. NO merge, no PR. API read-back verify after push.
