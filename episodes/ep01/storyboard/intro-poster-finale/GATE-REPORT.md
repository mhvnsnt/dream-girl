# GATE REPORT — Intro Poster Finale v1

**Clip:** `intro-poster-finale-v1.mp4`
**Size:** 7,084,072 bytes — sha256 `d874f5c5b28d7fb3a5f4065cede475cf201424ea1a83f7130aabcec93d48cc6d`
**Format:** 1240×1754 portrait, 24fps, 346 frames, 14.4167s, H.264 (libx264 crf 10).
**Tier:** V2 (intro, honest). **Safety:** PASS — 0 general flashes/s, 0 red, WCAG 2.3.1 + Japan broadcast (`finale-safety.json`).
**Assembly:** `assemble.py` + `geometry.json` (chroma-key flat pink #FFDCE9, figure-bbox scale/position, final-frame holds, logo ending appended). No Blender. Generator + ffmpeg only.

## Gates (measured from the files, coordinator own-eyes)

1. **Safety FIRST** — `check_flash.py`, exit 0: 0 general flashes/s, 0 red, WCAG PASS, Japan PASS. Peak saturated red 0.08% @ f230. No flash risk.
2. **Likeness** — own-eyes, 4 frames read (f0, f225, f273, f274): every character holds their approved likeness in the assembled frames. Quezada (dreads over face, septum ring, branch mark, neck tattoo, eye tee, Nigi rings, Ara swirl). Terico (heavy, beard, fade, plaid, arms crossed, B&W). Ozzie base (durag, Cuban chain, black tank, cargo pants, boots, black blood drip). Ozzie zombie (grey skin, wild black dreads, lunge, blood reads BLACK after the assembly desaturation). Boochie (glasses, dragon jacket, katana, white pants). Janae (thick build, black zip, hands on hips — NO slimming in any frame). Tammy (blue hair, cross under one eye only, spiked choker + bat-wing pendant, tablet with chibi sketch, thick build — NO hoops, NO chest crosses, NO face gems in the final frames).
3. **Movement** — every beat is a real positional entrance (Quezada slide-in from the left edge; Terico walk; Ozzie base drop + land; Ozzie zombie lunge; Boochie step; Janae walk; Tammy run-in + land + settle). No fades. Holds after each beat are real final-frame holds (the character stays in their poster pose).
4. **DPS** — 12.0 measured per beat (verified by each lane from their source cells; the assembled clip holds 12 drawings/sec through every entrance).

## Per-beat source (all coordinator-gated, all accepted)

| Beat | Clip | Size | SHA (first 16) | DPS | Safety |
|---|---|---|---|---|---|
| Quezada | quezada-entrance-v1.mp4 | 3,220,265 B | 2703ad2de34bcf8a | 12.0 | PASS 0/0 |
| Terico | terico-entrance.mp4 | 460,941 B | 11264c6414c04d98 | 12.0 | PASS 0/0 |
| Boochie | boochie-entrance.mp4 | 670,393 B | e6b457a86e4f58e2b | 12.0 | PASS 0/0 |
| Ozzie base | ozzie-base-entrance-v4.mp4 | 209,062 B | 419958946d4e5bdb | 12.0 | PASS 1/0 |
| Ozzie zombie | ozzie-zombie-entrance-v3.mp4 | 505,128 B | bb70b6daf692f409 | 12.0 | PASS 2/0 |
| Janae | janae-finale-entrance.mp4 | 653,071 B | fbe818009bb82f34 | 12.0 | PASS 0/0 |
| Tammy | tammy-finale-entrance-v2.mp4 | 414,696 B | 616097fa47a41099 | 12.0 | PASS 1/0 |
| Logo ending | dream-girl-intro-logo-ending-v1.mp4 | 1,096,005 B | adc657b098727bca | — | PASS 0/0 |

## Defects disclosed (all of them — nothing hidden)

### Assembly-level (the ones the owner will see)
1. **The logo cut POPS.** Frame 273 (assembled, flat pink, no deco) → frame 274 (full poster, sunburst bg, side text, stickers, badge, star, vinyl appear). The bg changes flat pink → sunburst and the characters jump to their poster positions/sizes. It reads as a hard cut / reveal of the poster, which is the intended beat change — but the pop is visible. The masthead does NOT jump (same real files in both).
2. **Janae is narrower/smaller than the poster.** Her assembled figure is ~280px wide vs ~480px on the poster. She is the right HEIGHT and her thick build is held (no slimming — her body shape is correct), but her stance/hair spread is narrower than the poster's Janae. She reads a little small in the center.
3. **Terico is narrower AND shorter than the poster.** His assembled figure is ~197px wide vs ~310px on the poster, and his feet sit at y~800 vs y~950 on the poster (my slot height, 526px, undersized his full figure). He is the right height for the slot I measured but the slot itself was short — he reads smaller than the poster's Terico. His heaviness/beard/plaid are all correct; this is a size miss, not a slimming miss.
4. **Tammy's head is larger/chibi-tier vs the poster.** Her face reads rounder with bigger eyes than the poster's Tammy (the lane disclosed this as within a 10–20% allowance). Her body/pose/tablet/choker are all correct and she is the largest figure, front-right, as on the poster.
5. **The assembled part has a FLAT pink bg and NO poster deco.** Frames 0–273 show only the masthead + characters on flat pink — no sunburst, no side text, no stickers, no EP.1 badge, no star, no vinyl, no Ara/Nigi figures. Those elements only appear in the logo ending (the full poster). This is by design (the deco is baked into the poster and cannot be cleanly extracted), but the assembled part looks plainer than the poster.
6. **Ozzie base is upscaled 1.70×** (his clip is 448×448 square; his poster slot is 701px tall). He reads slightly softer than the other characters (Lanczos upscale of a bold B&W drawing — acceptable, but visible next to the sharper characters).

### Per-beat defects (carried from the lanes, still present)
- Quezada: 1.5s not ~2s; D09 arm hitch (reads as wind-up); dreads snap D05→D06; grid-change pop D15→D16; red wisp breathes; D01–D04 near-repeat walk panels. The slide-in fixes his missing left-edge entry.
- Terico: profile→front snap D11/D12; D12/D13 near-identical (4f near-hold). Desaturated to B&W in assembly.
- Boochie: katana mostly hidden D1–D9; hair blows sideways D14–D18; dark specks under shoes D8–D9; shoes ride the bottom edge D7–D9. **Hair tension: tall wild curl mass from sheet v1 / the poster, NOT the tight compact dreads of the owner's hair lock ("NEVER loose afro") — matches the poster, so accepted, owner to rule.**
- Ozzie base: 34f not 36f (17 drawings); square 448×448 (assembly scales/crops); face is poster-grade not photo-grade (generic grin); d13 chain drapes long; d14 rebound hop mid-settle; d07 scale-corrected.
- Ozzie zombie: square 448×448; blood read dark red-maroon in the raw clip — **fixed in assembly by desaturation (reads BLACK in the assembled frames, verified own-eyes)**; face poster-grade not photo-grade; d13 chain drapes long.
- Janae: deep-V zip vs the poster's higher collar (drawings 13–24 incl. the final); 2f teeth-smile pop f31–32; 2f blink f45–46; first 3 drawings partially off-frame right (the entrance). Walk-in translation baked in.
- Tammy: framing jump full-body → close-up ~f23–25 (cut-in on landing; f24/f25 near-identical, 4f hold); face gems in the first 4 frames only (entrance, subtle); tiny earrings (not hoops); bare feet throughout — **assembly crops them out (poster crops above the feet)**; tablet back shown drawings 3–4 (flip); entrance is run-in + land + settle, not a literal bottom-right drop; faint 1–2px border remnants at edges.
- Logo ending: re-composited mark differs from the poster's baked mark by mean ~2.06/255 (edge antialiasing only, invisible); H.264 crf-10 quantization mean ~2.3/255; bottom-right bunny mark stays static (only the masthead mark spins).

## What is NOT in this finale
- **Valerie** — not on the v13 poster; no placement beat. Her body standard is now the round-2 clips (owner verdict 20:50 CT Nov 12, "Perfect shape and ass and likeness physique for her"). A position decision is needed before any Valerie placement.
- **FreakyT** — not on the v13 poster; no placement beat.
- **Montray** — not on the v13 poster; his skate v1 is a separate intro beat.

## Verdict
**ACCEPTED as V2 intro finale, with all defects above disclosed.** Every character's likeness holds, every entrance is real movement, safety passes clean, and the final hold IS the approved poster (via the logo ending). The size mismatches (Janae/Terico) and the logo-cut pop are the real gaps — the owner is the judge of whether they read as a cut/reveal or as a defect.
