# GATE REPORT — Intro Poster Finale v2

**Clip:** `intro-poster-finale-v2.mp4`
**Size:** 7,708,318 bytes — sha256 `c56e40529a9bc138e19d5a6e5645cda0bae50f106afb6b9212aa92b6946fdf7d`
**Format:** 1240×1754 portrait, 24fps, 356 frames, 14.8333s, H.264 (libx264 crf 10).
**Tier:** V2 (intro, honest — see the V3 note below). **Safety:** PASS — WCAG 2.3.1 + Japan broadcast (`finale-v2-safety.json`).
**Assembly:** `assemble_v2.py` + `geometry_v2.json` (chroma-key flat pink #FFDCE9, figure-bbox scale/position, final-frame holds, 10-frame reveal crossfade, logo ending appended). No Blender. Generator + ffmpeg only.
**Changes vs v1:** Ozzie zombie beat redone (v2) + Tammy beat redone (v3) + 10-frame reveal crossfade replacing v1's hard logo cut. All other beats, slots, timing, masthead, and logo ending identical to v1.

## Gates (measured from the files, coordinator own-eyes)

1. **Safety FIRST** — `check_flash.py`, exit 0: WCAG PASS, Japan PASS. (Full numbers in `finale-v2-safety.json`.)
2. **Likeness** — own-eyes, 6 frames read (f120, f250, f273, f278, f283, f355):
   - **FIX 1 VERIFIED — the zombie reads as OZZIE.** In the assembled frames the lunging grey figure has a full thick black beard, normal dark eyes with visible irises, heavy brow, septum ring, Cuban chain, beaded bracelets, grey skin, black blood dripping. It reads as the same man as the Ozzie base figure standing front-left in the same frame. The v1 defect (white blank eyes, snarling teeth, no beard — read as Montray) is gone.
   - **FIX 2 VERIFIED — Tammy is NOT chibi.** In the assembled frames her head is small relative to her body (~1/7), oval face, eyes proportionate, long body, thick thighs. She reads as the poster Tammy from her entrance through the final hold. The v1 defect (head ~1/4, round face, huge eyes) is gone.
   - Every other character holds their approved likeness (Quezada, Terico B&W, Ozzie base, Boochie wild curls — CORRECT per the owner's 21:07 CT ruling, Janae thick with no slimming). No slimming anywhere.
3. **Movement** — every beat is a real positional entrance (same as v1). The reveal crossfade is a title-card transition, not an entrance — no entrance was replaced with a fade.
4. **DPS** — 12.0 measured per beat (verified by each lane from their source cells; the assembled clip holds 12 drawings/sec through every entrance).

## Per-beat source

| Beat | Clip | Size | SHA (first 16) | DPS | Safety |
|---|---|---|---|---|---|
| Quezada | quezada-entrance-v1.mp4 | 3,220,265 B | 2703ad2de34bcf8a | 12.0 | PASS 0/0 |
| Terico | terico-entrance.mp4 | 460,941 B | 11264c6414c04d98 | 12.0 | PASS 0/0 |
| Boochie | boochie-entrance.mp4 | 670,393 B | e6b457a86e4f58e2b | 12.0 | PASS 0/0 |
| Ozzie base | ozzie-base-entrance-v4.mp4 | 209,062 B | 419958946d4e5bdb | 12.0 | PASS 1/0 |
| Ozzie zombie **v2** | ozzie-zombie-entrance-v2.mp4 | 455,247 B | 3a53c0262a634a69 | 12.0 | PASS 0/0 |
| Janae | janae-finale-entrance.mp4 | 653,071 B | fbe818009bb82f34 | 12.0 | PASS 0/0 |
| Tammy **v3** | tammy-finale-entrance-v3.mp4 | 331,295 B | 0c822dd1fefa354e | 12.0 | PASS 1/0 |
| Logo ending | dream-girl-intro-logo-ending-v1.mp4 | 1,096,005 B | adc657b098727bca | — | PASS 0/0 |

## The two fixes — proof

- **Zombie v2** (lane `~/workspace/_intro-poster-finale-v2-zombie-20261112/`): 18 drawings, 36f, 1.5s, 448×448. Every drawing has Ozzie's full thick black beard, normal dark eyes with visible irises, heavy brow, eyebrow piercing studs, septum ring, Cuban chain, beaded bracelets, grey skin, black blood. Face-to-face zoom vs the base figure shows the same brow, eyes, nose, cheek piercing, chain, and black blood; d18 matches the poster v13 zombie crop's bearded face and lunge pose. Defects: blood not black at source (1,663 px remapped to near-black, 65 anti-aliased edge px remain, red fraction 0.0016); d01/d13 boot/leg cut by left frame edge; ≤8% size-cap shrink on 9 figures, ~2% size step at d12→d13; d18 left arm partly hidden; rainbow wig not used (brief locks poster black dreads). UNUSED: none.
- **Tammy v3** (lane `~/workspace/_intro-poster-finale-v2-tammy-20261112/`): 24 drawings, 48f, 2.0s, 480×852. Head/height ratios measured per drawing: worst 1/6.8 (drawing 7), best 1/8.2, every drawing inside the ≤1/6 gate; poster measures 1/6.7 by the same convention. Defects: tiny face gems + tiny earrings in drawings 1–12, two small chest crosses in drawings 6–12 (the generator re-adds them from the reference images in all 4 grids despite ABSOLUTE-NO language — the poster itself carries them); drawings 13–24 including the final hold are CLEAN. Push-in at drawings 6–7 (thigh-cut close framing, snap-zoom in/out — reads as a motivated push-in on the tablet flip). GD tablet shows the pink-haired chibi rather than the poster's line-art chibi. Bare feet throughout (assembly crops, same as v1). UNUSED: GA all 12 (landscape/square), GB all 12 (waist-up). ACCEPTED with defects disclosed (see the accept reasoning in the coordinator CHECKPOINT.md).

## Defects disclosed (all of them — nothing hidden)

### V2-level (new in v2)
1. **The reveal crossfade GHOSTS mid-way.** Frames 274–283 blend the assembled frame into the poster, so for 10 frames (0.42s) the characters show as double images — the assembled figure faintly behind the poster figure. Worst on Tammy, Terico, and Janae, whose assembled figures are smaller than the poster's (their poster versions are bigger and offset). The hard pop is gone, replaced by a deliberate-looking dissolve — but the doubling is visible if you freeze a mid-blend frame. The masthead does NOT ghost (same real files in both).
2. **Tammy's residual canon defects (drawings 1–12 only).** Tiny face gems + tiny earrings in the first half of her entrance; two small chest crosses in drawings 6–12. The final hold is clean. See the accept reasoning in the coordinator checkpoint.
3. **Tammy's tablet shows the pink-haired chibi** in the final hold (GD), not the poster's line-art chibi.

### Carried from v1 (unchanged — the owner said everyone else was good)
4. **Janae is narrower/smaller than the poster** (~280px vs ~480px wide — right height, thick held, stance/hair narrower).
5. **Terico is narrower AND shorter than the poster** (~197px vs ~310px wide, feet y~800 vs y~950).
6. **The assembled part has a FLAT pink bg and NO poster deco** (frames 0–273 — sunburst, side text, stickers, badge, star, vinyl only appear from the crossfade onward). By design; a faked sunburst bg was scoped out (it would be exposed at the cut to the real poster).
7. **Ozzie base is upscaled 1.70×** (448×448 square; slot 701px tall) — slightly softer than the others.
8. Per-beat nits carried from v1: Quezada D09 arm hitch, dreads snap D05→D06, grid pop D15→D16; Terico profile→front snap D11/D12; Boochie katana hidden D1–D9, hair blows D14–D18; Ozzie base 34f not 36f, face poster-grade; Janae deep-V zip, 2f teeth-smile pop f31–32, 2f blink f45–46; Tammy framing jump ~f23–25 (v3: push-in at drawings 6–7 instead).

## What is NOT in this finale

- **Valerie** — not on the v13 poster; no placement beat. Owner accepted this in v1 (21:07 CT).
- **FREAKYT** — not on the v13 poster; no placement beat.
- **Montray** — not on the v13 poster; his skate v1 is a separate intro beat. The zombie is OZZIE.

## TIER — honest verdict

**v2 lands at V2 (intro).** The two likeness fixes are V3-level work (the core V3 requirement — likeness locked, no flicker, composited), and the reveal is smoother than v1's pop. But V3 by the tier definition needs **full motion 42+ dps** plus all three phases at show level, and v2 runs at 12 dps through every entrance. Claiming V3 for a 12-dps cut would be a lie. **True V3 is a separate, bigger production round** — every entrance redrawn at 42+ dps — and should be scoped and ordered as its own job, not smuggled into a fix lane. The owner grades v1 as feeling V1/V2 and keeps the finale as the V3 EDITION; v2 is a real step toward that edition, not the edition itself.
