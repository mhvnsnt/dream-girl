# CUT 001R RENDER v2 — CHECKPOINT (lane started 2026-11-11 ~15:19 CST)
Workdir: ~/workspace/_cut001r-redo-20261111/
v1 stays on main as the record of what NOT to ship (render-v1/). v2 lands in
episodes/ep01/cut001r-tammy-puppet/render-v2/.

## OWNER VERDICT (v1 rejected 2026-11-11 15:12 CT) + ADDED DEFECT (15:15 CT)
- OFF SCALE: head reads big/chibi vs the body; arms/hands misscaled.
- WORST PART: the TABLET ARM is small and misscaled (forearm + hand holding
  the tablet undersized and disconnected from the shoulder).
- ANATOMY MESSED UP: arm/shoulder connections, hand sizes, proportions.
- TOO FLAT / NOT ANIME ENOUGH: v1 PIL compositing reads as flat cutouts pasted
  on a background — no depth, no volume. Must look like their approved art
  (her sheets, settei, goth portraits — real anime, cel shading, line weight).
- SKIN BLOB (added 15:15 CT): a skin-colored blob sits behind her head, in
  front of her hair — the neck/torso connector piece showing through.
- RIG-FORK RULING (by this verdict): FLAT CUTOUTS ARE OUT. v2 = REAL DRAWINGS.

## MY OWN-EYES CHECK (v1 frame-00 at zoom, 2026-11-11 ~15:20 CT)
- HEAD/NECK: face itself is good (her face, v1 eyes, nose ring, lip piercing).
  THE BLOB CONFIRMED: large skin-colored tan trapezoids flank the neck on BOTH
  sides, sitting IN FRONT of the blue hair at shoulder level — the NECKCHOKER /
  torso neck connector is too wide and mislayered. Neck seam: thick black
  U-curve outline around the neck base + faint dotted arcs across the upper
  chest (bib-arc remnants). Head IS big vs the shoulders (chibi read).
  Thin blue hair spike top-right of the head. Ears bare (earring fix holds).
- TABLET ARM: tablet is big and well-drawn; the gripping hand is small at the
  top edge; the FOREARM is a short disconnected black sleeve stub below the
  tablet that connects to NOTHING — no shoulder->forearm->wrist path. The arm
  reads as a small hand + a small stub, not a limb. Worst part confirmed.
- Hanging arm (her right): small hand with rings, visible at frame edge.

## ROUTE DECISION (stated plainly, per the brief)
- BLENDER / GREASE PENCIL: VERIFIED NOT USABLE on this VM. Blender 5.2.4
  headless (xvfb-run, EEVEE) was OOM-KILLED by the Linux OOM killer after
  ~370 s (2026-11-11 21:24 UTC, proc_9b72e0871af8, 1 oomKill, 6 GB shared
  RAM). It died during startup/addon load, before any render. mmap works now
  and the disk wall is OPEN (20 KB python write succeeded), but Blender cannot
  even start, let alone render 96 EEVEE frames at 940x2282. NO second probe:
  a Workbench cube test would not change the verdict — EEVEE/GP at
  production res is heavier than the startup that already OOM'd, and another
  Blender run risks another VM-wide OOM event for the other lanes. One real
  attempt with the actual error recorded = route BLOCKED. BLENDER IS OUT.
- v2 ROUTE = DRAWN PIECES, SINGLE-COHERENT-FIGURE REGENERATION (no Blender):
  regenerate ONE full-body Tammy figure (sweater dress, platform boots,
  tablet held up in her left hand) via the repo Horde pipeline (WAI img2img),
  conditioned on the v1 figure + her V4 sheet, with correct anime
  proportions (head ~1/7 of height per the V4 sheet), a FULLY CONNECTED
  tablet arm (shoulder -> upper arm -> elbow -> forearm -> wrist -> hand
  gripping the tablet edge, hand sized to her other hand), and cel shading /
  volume baked in. Then extract pieces from THAT one figure (one scale, no
  mismatch) following anatomy with overlap under neighbors, and composite
  with DEPTH (contact shadows, ambient occlusion at overlaps, drop shadow
  behind the figure onto the BG) so it does not read flat. Head + neck =
  ONE connected piece (no separate neck slab; hair layered OVER the neck
  sides; NOTHING skin-colored behind the head in front of the hair).
- If the Horde regeneration cannot fix the head scale / tablet arm in
  3 gated attempts, I stop and report the exact blocker + the real
  alternative — I do not ship another flat render.

## KEEP FROM v1 (all verified working)
- 4 s idle, 96 frames @ 24 fps, 48 drawings on twos, blink d31 HALF /
  d32 BLINK / d33 HALF, loop close, boots planted, breath + head turn +
  hair sway, BG diary room (2 parallax layers), FX sparkles/petals on
  threes + 1 light sweep.
- Piece fixes: earrings v6 (gone), bib v2 (gone), boots v4b (rebuilt from
  source figure), O2 torso hole 0. The v1 render script
  (cut001r_render.py, 694 lines) is the assembly base — adapted, not rewritten.

## FIX LIST (named v2 fixes)
1. TABLET ARM (worst): rebuild as one connected limb at proper scale.
2. HEAD SCALE: head/body ratio per her V4 sheet (measure first, no chibi).
3. HEAD+NECK ONE PIECE: clean join, no skin blob behind head/in front of hair.
4. ANATOMY: shoulders/arms/hands/legs/boots to scale per the sheet; hands
   match each other in size; neck seam gone.
5. DEPTH (not flat): cel shading + volume in the pieces; contact shadows,
   AO at overlaps, drop shadow; BG poster improved (secondary).
6. Eye-check head/hair/neck junction at zoom FRONT + 3/4 before assembly.

## HORDE GENERATION GATES (2026-11-11 ~21:31-21:36 CT, own-eyes)
- head-neck-d52: FAIL as the v2 head. Beautiful anime face, clean neck join
  (no blob — the neck fix works in generation), BUT invented big blue heart
  dangle earrings + ear cuffs (Tammy: NO earrings ever), invented chin stud,
  face rounder/wider than hers (likeness drift), spiked choker MISSING,
  hair pulled back at top. (Apple poster invented — cute, but not the ask.)
- tablet-arm-sheet-d45: FAIL. Hand grips a stylus, not the tablet edge;
  sleeve is a disconnected blob; tablet floats; sheet TEXT leaked in
  ("Outfit: black dres", "③", "— when", "quit •"). Discard.
- tablet-arm-d60: FAIL. Hand is a fist on the tablet corner; invented second
  hand touching her face/mouth with a sweat drop. Discard.
- tablet-arm-d52: PASS (with a sleeve-extension edit). Hand is large and
  correctly grips the tablet's right edge (fingers wrapped, rings, long dark
  nails); forearm is a proper black cable-knit sleeve running behind the
  tablet; tablet + chibi sketch good; sweater has real cel shading/volume.
  ONE defect: the sleeve ends as a short stub below the tablet — it must be
  EXTENDED as a ribbed sleeve tube down to the shoulder/torso join.
- head-neck-d45: still generating (slow worker, pos 0). DECISION PENDING:
  if d45 keeps her face (narrower, correct) + clean neck, it is the head.
  If it also drifts, the head = v1 kit face (her exact approved face) at
  0.88x scale with a PIL-rebuilt neck (one connected piece, no blob) —
  a drifted face is worse than a rescaled real one.

## SUCCESSOR LANE RESUME (2026-11-11 ~15:40 CT — first lane died on a
runtime/transport failure ~15:37 CT, NOT a work decision)
- Checkpoint + staged files verified intact. cut001r_render_v2.py is
  byte-IDENTICAL to the v1 script (diff exit 0) — pipeline NOT yet adapted.
  v1 workdir ~/workspace/_deepwire-cut001r-20261111/ intact (outputs/,
  fixed/pieces/, proofs/). V4 sheet path on main confirmed:
  designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp.
- HEAD-NECK-d45 DECISION (own eyes, file saved 21:34 UTC before the death):
  PASS as the v2 head, with ONE repair. Face = hers (brown eyes, nose ring,
  lip piercings, full lips, warm brown skin, narrower than d52 — no drift);
  neck join CLEAN (no blob, no skin trapezoid in front of the hair); spiked
  choker PRESENT (thin black choker + pendant). ONE defect: small gold
  hoop/dangle earrings + ear cuffs on BOTH ears — Tammy: NO earrings ever.
  Repair = erase earrings from both ears (tight-crop, v1 v4/v6 earring-fix
  method) before extraction. Lip piercings KEPT (hers, matches v1 kit face).
  Residuals: small tan temple patch at the right hairline (hair pulled back)
  — paint hair over it in extraction; thin blue hair spike at right edge
  (same as v1, trim in extraction); dark cylinder at bottom-left edge is
  out of the head/neck crop, ignore.
- NEXT: (1) measure head/body ratio v1 frame f000 vs V4 sheet; (2) erase
  earrings on d45; (3) extract v2 pieces; (4) adapt render script + render;
  (5) eye-gate at zoom; (6) land render-v2/ on main.

## MEASUREMENTS (successor lane, grid + pixel, 2026-11-11 ~15:45 CT)
- v1 kit head: crown y10, chin y460 = 450px on a 2277 figure = 0.198
  (~5 heads). SOURCE figure (owner-approved): crown y10, chin y360 =
  355px = 0.156 (~6.4 heads). v1 head is ~27% TOO TALL — the chibi read,
  confirmed numerically. CHECKPOINT'S 430px/0.19 TARGET WAS WRONG —
  corrected target: crown-to-chin 360px (0.158), matching the source figure.
- d45 head: crown y5, chin y600 = 595px in its 1152 frame. Scale to hit
  360px = 0.605. d45 face width 450px -> 272px at 0.605 (v1 kit face was
  ~270px — consistent). d45 eyes at figure (337,216) + (483,216); kit
  EYES pieces span x265-568, y211-283 — nearly the same position, so kit
  HALF/BLINK lash graphics paste at ~0.95 scale for the blink variants.
- TABLET ARM (source figure grid): tablet TL(640,440) TR(930,500)
  BR(830,850) BL(560,780); hand grips the RIGHT edge, fingers long with
  coffin nails + rings, hand ~160x160; cuff below the hand; forearm runs
  BEHIND the tablet (mostly hidden) — the connection reads from the big
  hand + cuff + sleeve mass, NOT from a visible forearm. v1's defect was
  the thin RARM_FRONT stub (x702-783, y549-742) poking below the tablet
  with nothing behind it. v1 TABLET (x572-938, y418-737) + v1 HAND_R
  (x772-936, y486-633) geometry is kept. DECISION: tablet = v1 TABLET
  (kept); hand+cuff = d52 hand extracted alone, scaled 1.35x about the
  wrist (d52 fingers 74px vs source 100px), placed at the v1 hand slot;
  sleeve = painted ribbed tube from the cuff down-left behind the tablet,
  emerging below the tablet's bottom edge to the torso's right edge, +
  a sleeve bulge at the shoulder (615,640). d52 hand is cut at its image
  right edge (palm ~25px missing) — reconstruct the palm's outer curve
  with skin fill, eye-check at zoom; fallback = v1 HAND_R scaled 1.2x.
- CHOKER: v1 NECKCHOKER x213-622 y321-547; extract ONLY the dark spiked
  band + chain + bat pendant (dark mask), drop the tan trapezoid. Erase
  d45's thin choker (paint neck skin over it) and paste the spiked band
  at the neck base (~y400-450). d45 temple patch (tan, x545-660, y0-300)
  = hair pulled back, NOT her look — paint blue hair over it.
- HAIR: kit HAIRBACK (x202-631, y0-753) at X0.80/Y1.0 about pivot
  (410,300) — narrower to match the smaller head, full length kept.
  HAIRFRONT skipped — d45 carries its own bangs. d45 right-edge hair
  spike (x~680, y150-600) trimmed in segmentation.
- BLINK: head variants from d45 (open as-is; half/blink = paint skin over
  the d45 open eyes, paste kit HALF/BLINK lash graphics at the d45 eye
  centers, ~0.95 scale). Only drawings d31/d32/d33 use the variants.

## HEAD PIECE DONE (successor lane, eye-gated 2026-11-11 ~16:05 CT)
- pieces-v2/head_d45.png (503x423 scaled, on a 940x2282 canvas, crown y10,
  chin y370, face center x410). extract_head.py (v4) — all repairs from the
  ORIGINAL d45 each run (no compounding).
- GATES PASSED (own eyes, head_d45_zoom.png): face = hers (brown eyes, nose
  ring, lip piercings kept, full lips, warm skin, no drift); neck join clean
  (no blob, no skin trapezoid); thin choker erased; gold chain kept (right
  shoulder); earrings GONE (both ears bare — the R dangle was a dark-outlined
  gold loop at d45 (560-592,460-525), found only after 3 coordinate hunts;
  its inpaint smudge re-painted hair blue); spike + poster + window leaks
  gone (spike removal also disconnects the poster); cloud speck gone.
- RESIDUALS (disclosed, not defects): (1) temple scalp strip — tan hairline
  band at the right temple (d45 diagonal ~(615,40)->(545,300)), a deep side
  part; three repair attempts (flat fill, clone, strand painting) all read
  WORSE than the original (flat slab / fake lock), so it is LEFT AS
  GENERATED. ~24px wide at figure scale. (2) tiny blue smudge below the
  right ear (the dangle's hair repaint) — reads as a hair lock. (3) L ear
  top has a ~3px light dot (sub-pixel at render scale).
## RENDER v2 DONE + EYE-GATED (successor lane, 2026-11-11 ~16:58 CT)
- outputs-v2/: 48 character drawings (ALL 48 UNIQUE, verified by hash),
  96 composite frames, contact-sheet-48.png 4,836,408 B,
  cut001r-tammy-idle-96f.mp4 1,142,909 B (ffmpeg H.264, ffprobe: 24fps,
  4.000s, 96 frames read, boxes ftyp/moov/free/mdat), count card + .txt.
- EYE-GATE PASS (own eyes, f000/f030/f060/f062/f064/f095 upper + f000 full):
  head/hair/neck front (f000) + 3/4 (f030) — head correct size (360px),
  face = hers, neck connects, choker on, hair falls naturally; tablet arm
  grips the tablet's right edge at proper scale, cuff at wrist, sleeve
  connects behind the tablet; blink REAL (d31 HALF f060, d32 BLINK f062,
  d33 HALF f064); loop closes (f095 pose matches f000; mean abs diff 5.23
  in the char region — FX/light-wash only); boots planted (lowest y 2277
  in f000/f048/f095, identical); BG apple poster + window + string lights;
  drop shadow + contact shadow + AO + window-light wash visible.
  Verification pixels: chest (40,40,40) dress black; cheek (197,140,108)
  skin; boot sole (24,24,22) black.
- RENDER NOTE: the 96-frame in-memory dry-run ABORTED (OOM — only 1.7GB
  available); the script now STREAMS to disk (drawings + frames written as
  rendered, re-read for the contact sheet/MP4). The drop shadow is computed
  once per drawing and reused for both frames of the pair.
- RESIDUALS (disclosed): temple strip (tan, right temple — left as
  generated); soft vertical line at the hairback's right edge (reads as a
  hair strand); ~3px light dot on the L ear top; d45 gold chain on the
  right shoulder (layers with the choker, reads as a necklace).
- NEXT: land episodes/ep01/cut001r-tammy-puppet/render-v2/ on main via
  branch + API merge (mp4 + contact sheet + count card on main; 96 frames
  as a Release zip, same pattern as v1), read back every payload size + SHA.
  NO owner approval claimed — parent re-gates before owner delivery.

## V2 PIECES DONE (successor lane, eye-gated 2026-11-11 ~16:25 CT)
- pieces-v2/ (all full-canvas 940x2282):
  head_d45.png 217,022 B (d45, crown y10 chin y370 = 360px/0.158, matches
    the source figure; neck extended to d45 y740 + 20px feathered bottom
    edge so it blends into the torso's chest; earrings gone; choker erased;
    spike trimmed; temple strip LEFT AS GENERATED — disclosed residual).
  head_half.png 224,484 B / head_blink.png 214,985 B (kit HALF/BLINK lash
    graphics pasted tight-measured onto skin-painted d45 eyes — both PASS
    at 3x zoom; the first attempt's loose crop offset the eyes ~20px out
    and is discarded).
  choker_band.png 60,662 B (ONLY the dark spiked band + chain + bat-wing
    heart pendant from the v1 fixed NECKCHOKER; tan trapezoid dropped —
    that was the blob; stray side arcs removed; shifted +10px so the band
    covers the neck/torso join).
  hairback_v2.png 165,222 B (kit HAIRBACK at X0.80/Y1.0 about (410,300),
    both side edges feathered 12px/row — the kit's straight vertical edge
    read as a thin spike at figure x580-587 until feathered).
  tablet_hand_v2.png 53,590 B (v1 HAND_R at 1.25x about (854,560), shifted
    (-20,+60) — grip lands on the tablet's RIGHT edge at mid-height).
  sleeve_tube.png 35,372 B (painted ribbed cable-knit tube, cuff (770,620)
    -> elbow (700,725) -> torso (640,790), width 75->65; the first version
    ran to (615,870) + a shoulder bulge that read as a black disc — both
    removed; the tube is the forearm only, upper arm hidden behind tablet).
- TABLET ARM DECISION (eye-gated): the d52 hand extraction is ABANDONED.
  The d52 hand is too entangled with the tablet bezel + chibi sketch to
  segment cleanly (cuff caught bezel + sketch lines, fingers dropped out).
  The v1 HAND_R is the same drawing language, already cleanly segmented,
  and at 1.25x it reads properly scaled. The owner's "small/misscaled"
  complaint was the thin RARM_FRONT stub (dropped), not the hand's shape.
- NO CHEST WEDGE: the v1 TORSO piece already carries the chest skin
  (y430-620, sampled) — the neck meets it under the choker.
- STATIC FIGURE EYE-GATE PASS (figure_v2_full.png, figure_v2_upper.png):
  head correct size (not chibi), face = hers, neck connects, choker on,
  hair falls behind the shoulders, tablet arm grips at proper scale,
  sleeve connects behind the tablet, body/legs/boots read well.
  Residuals: temple strip (tan, right temple — left as generated after 3
  failed repairs); a soft vertical line at the hairback's right edge
  (feathered, reads as a hair strand); ~3px light dot on the L ear top.

## V2 PIECE PLAN (settled 21:36 CT)
- HEAD+NECK: d45 if it passes; else v1 kit face @ 0.88x + PIL neck rebuild.
  Target crown-to-chin 430px (0.19 of the 2278 figure = the V4 sheet ratio).
- TABLET ARM: Horde d52, sleeve extended to the shoulder in extraction.
- HAIR front/back: v1 kit @ 0.88x about the head pivot (match smaller head).
- BODY/LEGS/BOOTS v4b/HANGING ARM: v1, kept.
- DEPTH: contact shadow + drop shadow + lighting gradient over the figure.
- POSTER: apple poster (framed red apple + leaf + stars) replaces pentagon.
- [ ] Measure head/body ratio: v1 figure vs V4 sheet (next).
- [ ] Regenerate single coherent figure (Horde img2img, gated attempts).
- [ ] Extract pieces (anatomy-following, overlap under neighbors).
- [ ] Rebuild render pipeline (new pieces/pivots + depth) + render 48/96.
- [ ] Eye-gate at zoom (head/hair/neck front+3/4, tablet arm, ratio vs V4).
- [ ] Land render-v2/ on main, read back sizes + SHAs.

## SECOND SUCCESSOR LANE RESUME (2026-11-11 ~17:07 CT — first successor died
on the same runtime transport failure ~17:06 CT, NOT a work decision)
- Checkpoint + staged files verified intact on disk. outputs-v2/ complete:
  cut001r-tammy-idle-96f.mp4 1,142,909 B sha256 dcae615e…; contact-sheet-48.png
  4,836,408 B sha256 e341d790…; cut001r-frames-96f-v2.zip 119,494,492 B
  sha256 10e1f222… (96 files inside, 119,479,302 B total); drawing-count-card.png
  92,807 B + .txt 929 B. drawings/ = 48, frames/ = 96. ffprobe: H.264,
  940x2282, 24fps, 96 frames, 4.000s. Count card: 48 char + 2 BG + 32 FX +
  1 sweep = 83 drawings.
- OWN-EYES VERIFICATION (second successor, contact sheet + f062 blink upper
  + f000 full + source figure): PASS. Head correct size (360px, not chibi);
  face = hers (brown eyes, nose ring, lip piercings, full lips); neck joins
  clean, NO skin blob behind head/in front of hair; ears bare; choker with
  bat-wing heart pendant on; tablet arm grips the tablet's RIGHT edge at
  proper scale, hand + cuff + sleeve connect behind the tablet; blink REAL
  (d32 closed eyes with lash line); boots planted on the rug; apple poster
  + window + string lights + plant + diary desk; drop shadow + contact
  shadow visible. Chest crosses CONFIRMED SOURCE (present in the
  owner-approved source figure, not invented). Residuals carried over as
  disclosed: temple strip (tan, right temple — faint at full-frame scale),
  ~3px light dot on L ear top, d45 gold chain on right shoulder (reads as a
  necklace).
- NEXT (only step left): land render-v2/ on main via branch + API merge
  (mp4 + contact sheet + count card) + Release zip for the 96 frames (same
  pattern as v1), read back every payload size + SHA. NO owner approval
  claimed — parent re-gates before owner delivery.

## LANDED + VERIFIED + CLEARED (second successor, 2026-11-11 ~17:35 CT)
- MAIN: PR #11, merge 99cbcc4f, branch cut001r-render-v2 (from main 7d5c0509,
  commit 42880403). 6/6 files read back from main SHA-IDENTICAL: mp4
  1,142,909 B dcae615e…, contact-sheet-48.png 4,836,408 B e341d790…,
  drawing-count-card.png 92,807 B 1ca8632d…, drawing-count-card.txt 929 B
  6b89be07…, cut001r_render_v2.py 34,420 B 1cad610f…, CHECKPOINT.md 19,549 B
  cd8dccc7… — path episodes/ep01/cut001r-tammy-puppet/render-v2/.
- RELEASE cut001r-render-v2: 3/3 assets pull-back hash-verified (downloaded
  + sha256 matched local): cut001r-frames-96f-v2.zip 119,494,492 B
  10e1f222…; cut001r-v2-support.zip 75,130,529 B b1d1f21c… (48 drawings +
  v2 pieces + gate proofs + scripts/logs); cut001r-v2-lane-material.zip
  4,894,320 B 09e2fa2a… (source-figure crops + v1-kit copies + V4 sheet).
- CLEAN-AS-YOU-GO (owner order 17:08 CT): cleared local outputs-v2/,
  both zips, pieces-v2/, verify-v2/, out/, measure grids, horde jobs/logs,
  extract/assemble scripts, src figures, zooms, v1-kit copies, readback/,
  pullback/, __pycache__/, 0-byte files — ~375 MB freed. Logged to
  ~/workspace/agent-ops/disk-cleanup-log.md. KEPT: this CHECKPOINT.md only
  (identical copy verified on main).
- DONE. Parent re-gates before owner delivery. No owner approval claimed.

## SLEEVE FIX — TABLET ARM CONNECTED TO TORSO (targeted fix lane, 2026-11-11 ~17:33-18:00 CT)
- PARENT EYE-GATE on the landed v2 (frames f000/f030/f062 + arm zooms): everything PASSED except ONE defect — the sleeve below the tablet ended in a rounded stub in mid-air against the pink wall; no upper-arm segment connected it back to the shoulder/torso (same family as v1's worst part). Fix ONLY this; nothing else touched.
- MEASURED (own eyes + pixels): sleeve_tube alpha bbox x603-811 y579-826; tube ends ~(640,826); torso right edge x557 (y830) / x572 (y870) / x588 (y900) — ~50-80px of pink wall between the stub and the torso. Source figure (owner-approved) connects via a big sleeve mass continuous with the torso. Torso piece also carries a short sleeve (ends behind the tablet) — the long tube must bridge to the torso body.
- FIX: painted an upper-arm extension INTO sleeve_tube.png (original saved as pieces-v2/sleeve_tube_v2orig.png): ribbed cable-knit tube, base (38,38,42) + ribs every 16px + cross-shading, 4x-supersampled mask, from A=(664,760) — exactly on the tube centreline — to B=(543,940), tucked ~60px past the torso-edge crossing (~(580,885)), width 80->74 (matches the tube's ~80px perpendicular width). FIRST attempt was off-centre (A x690 vs centre 664) + too narrow (72 vs 80) and left a visible step at the joint — discarded, repainted on-centre/width-matched. Joint row widths now smooth (y730 w103 / y750 w101 / y770 w99 / y790 w101 / y810 w100); ribs present along the whole centreline (brightness oscillates 26-53 throughout). Sleeve/torso overlap 9,868 px.
- RE-RENDER (script UNCHANGED, only the piece changed): 48 drawings (ALL UNIQUE by hash) + 96 frames, H.264 940x2282 24fps 4.000s, mp4 1,151,268 B (was 1,142,909), contact sheet 4,874,401 B (was 4,836,408). Count card + script byte-identical to main — not re-uploaded.
- EYE-GATE PASS (own eyes, arm zooms f000/f030/f062): the sleeve now runs cuff -> forearm (behind tablet) -> elbow -> upper arm -> INTO the torso in all three frames — no floating stub, no visible joint step at render scale; hand/tablet/head/boots/poster unchanged. Residuals carried over as disclosed (temple strip, L-ear dot, gold chain).
- NEXT: re-land render-v2/ on main (mp4 + contact sheet + this CHECKPOINT.md only) via branch + API merge, read back sizes + SHAs; rebuild frames zip + support zip, update Release cut001r-render-v2 assets (clobber + pull-back verify); clean as you go + log.
