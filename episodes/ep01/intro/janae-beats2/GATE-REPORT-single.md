# GATE REPORT — Janae Intro Beats Round 2, SINGLE-CLIP VERSION (v1)

**Clip:** `janae-intro-beats2-single-v1.mp4` — 1280×1280, 24fps, 288f, 12.000s, 144 drawings.
**Size:** 13,459,551 B. **sha256:** `dda0fa6a051029cbea241220b03864469e66e62aa279552fb963ece0ac16ae81`
**Tier:** V2 (intro), honest. **Branch:** cuts/janae-intro (ADD alongside the 3-clip version, commit 682b7d22). No merge, no PR.

## Gates (in order — all PASS)
1. **Safety FIRST — PASS.** check_flash.py: WCAG 2.3.1 PASS, Japan broadcast PASS. 4 general flashes total, max 2/s (worst window 4.71–5.71s), 0 red flashes, peak saturated red 0.9%. JSON: `safety-janae-beats2-single.json`.
2. **DPS — PASS.** 144 drawings / 12.0s = 12.00 dps nominal. Frame-diff measured: 143/143 between-drawing changes real (min diff 0.0445, mean 0.1852), 0 dead pairs; within-hold pairs mean 0.00007 (exact 2-frame holds). Measured 11.92 = 143 transitions / 12.0s (transition-count artifact, not a shortfall).
3. **Likeness — PASS (finisher own-eyes, 10 frames from the assembled clip).** vs d45 (face) + v6 anime-locked full-body + owner base-body sheet. Body THICK in every frame checked — no slimming anywhere. v6 outfit held in all 3 beats (green/black striped long-sleeve crop top with fishnet panels, black leather shorts, belt, platform boots; long straight black hair; gold hoops; nose piercing; face gems; silver stiletto nails; warm brown skin). **HOOD GONE** — D-g1-retry verified own-eyes in cells AND in the assembled clip (f110): bare head, long straight black hair, no hood/beanie anywhere in Beat D.
4. **Buckle standard — MET.** Beat D buckle (f150) is almost-real but still 2D, sparkly, glossy — hot pink crown, brown skin, huge white eyes + lashes, pink cheeks, orange lips + piercings, smiley charm, rhinestones — like her real hand-sculpted buckles. Matches the round-1 Beat A standard (owner 20:27 CT).
5. **Movement — PASS.** Frame-diff: every drawing differs (min 0.0445); 0 dead pairs. Walk steps alternate, hair swings, laugh builds genuinely, wink lands (f283 RIGHT-eye wink verified own-eyes).
6. **Audio — silent.** ffprobe: exactly one video stream, no audio.

## Defects disclosed (nothing hidden)
1. **E-g3 crop geometry — FOUND + FIXED by the finisher (not shipped defective).** The E-g3 grid's rows are uneven (row 3 full-body, taller); the preserved uniform 4×3 crop put a ~17% strip of the next row's panel at the bottom of row-2 cells (panels 5–8) and cut the top ~50px off row-3 cells (panels 9–12). Visible in the first assembly at f250. Fixed by re-cropping E-g3 with measured true geometry (rows [15,414], [454,816], [852,1327]) + fit+pad assembly (no content cut). Re-gate frames f245/f250/f262 verified clean: no strip, tops + boots intact. The first (defective) assembly was overwritten, never staged.
2. **E-g3 fit+pad bands.** The fixed E-g3 frames carry plain pink pads (rows 1–2: top/bottom ~72–126px; row 3: sides ~37px). Same pink as the bg, blends — reads as extra pink space around the panel, not a defect. Rows 1–2 render at the same scale as neighboring square-cell frames; row 3 ~6% smaller.
3. **E-g1 col-4 thin black edge bar.** A ~10px black vertical bar at the right frame edge on E-g1 column-4 panels (grid outer border caught by the crop). Reads as panel edging. Disclosed, not fixed (re-cropping would risk cutting content for a border-thin artifact).
4. **Beat D — hood flicker: FIXED in this version.** D-g1-retry has no hood in any panel (verified cells + assembled f110). The 618a1934 three-clip version keeps D-g1 original WITH the hood (disclosed there) — this single-clip version is the hood-fixed one.
5. **Beat E — kneel jump.** E-g2 panels 8→9, standing → kneeling; reads as a comic beat (laughing so hard she sank to her knees). Carried from the grid gate.
6. **C-g5 stillness beat.** Panels 6–8 are a deliberate 0.25s stillness (she STOPPED — standing still is the point); panels 9–12 a 0.33s closing smile hold with growing sparkles. Disclosed, carried.
7. **D-g2 panel 1 slightly awkward hand** (fingers spread very wide presenting the buckle). **D-g3 panels 9–12 hand mostly cropped** (buckle floats bottom-left). **E-g1-retry panel 1 minor B&W bg clutter** — note: this version uses E-g1 original (not the retry), so this does not apply here; E-g1 panel 1 is clean. **C-g1-retry → C-g2 B&W style step** (subtle). **C-g3 pillarbox** (4×2 portrait source, pale pink bars blend, full body kept).
8. **Nails read short/white-tipped in a few wide frames** (C-g2 f50) vs the long silver stilettos that read clearly in close frames (E-g2/E-g3). Minor, at distance.

## What this version is vs the staged 3-clip version
- **This (single-clip, 144 drawings, 12.0s):** one continuous clip, C-g5 walk finale included, D-g1-retry (hood FIXED), E-g3 crop FIXED.
- **618a1934 (three clips, 133 drawings, 11.083s, commit 682b7d22):** separate per-beat clips, no C-g5, D-g1 original WITH hood disclosed. Both live on branch cuts/janae-intro; the parent/owner decides which stands.
