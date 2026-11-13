# THREAD 3 — CAMERA MAPPING + REAL CAMERA ANGLES

**Study date:** 2026-11-13. **Owner order:** 2026-11-13 01:42 CT (Dream Girl living-worlds deep study, thread 3 of 5).
**Owner's line that started this thread:** Crazy Rari feels "like that camera fucking mapping plus rotoscoping is how it feels."

**This report is NOT "copy Crazy Rari."** It is the camera grammar, measured from the real footage, and what Dream Girl is missing — in our universe language (diary/pink Sailor Moon × Hello Kitty, B&W manga intro over pink → color).

---

## 0. MEASURED NUMBERS (from the files, never guessed)

| Metric | Measured | Method |
|---|---|---|
| Crazy Rari video | `fb-crazy-rari.mp4`, 24,451,281 B, 1280×720, 24fps, 97.387s, 2,337 frames, AV1+AAC | ffprobe (verified this lane) |
| Scene cuts | **48 detected** at threshold 0.4 → **49 shots**, avg shot ≈ 2.0s | ffmpeg `select='gt(scene,0.4)'` + showinfo, this lane |
| Prior study's count | ~46 cuts (same threshold) | `_crazy-rari-study-20261113/REPORT.md` — the 48-vs-46 gap is the near-end cut at 96.21 + the double cut around the KILL card (24.33/24.75); same video, same method |
| Room camera-path clip | `tammy-room-camerapath-v4.mp4`, 1,747,812 B, 640×276, 24fps, 4.0s, h264 | ffprobe (verified this lane) |
| Room sequence frames | **96/96 on disk** (`proof/frames/f0001–f0096`) | counted this lane |
| Room blend | `tammy_room_cameramap.blend`, 99,513 B, sha256 `d7fae6ae…` — matches GATE-REPORT exactly | sha256sum this lane |
| Room clip hash | sha256 `972cd14c…` — matches GATE-REPORT exactly | sha256sum this lane |

**How the catalog was built (own-eyes):** 97 one-per-second frames (all viewed), 4 contact sheets (all viewed), plus 4 high-frame-rate verification strips viewed frame by frame: fisheye s2–6, fisheye-verify s3.5–7.5 @8fps, scream s61.5–66.5, impact s48.4–50.6, POV s75.5–78.5. Where a timestamp comes from scene detection it is exact (e.g. 2.54); where it comes from 1fps sampling it is marked ~.

---

## 1. CAMERA MAPPING — THE RESEARCH

### 1.1 What it is

**Camera mapping** (also called **camera projection**, **projection mapping**, **2.5D projection**) is projecting a 2D image — a photo, a matte painting, a drawn background plate — onto simple 3D geometry from the exact position the image was taken/painted from, so a virtual camera can then move through what was a flat image and see **real dimensional parallax** without modeling and texturing a full environment.

The Creator Vocabulary's definition, verbatim in substance: *"Projecting a 2D image onto simple 3D geometry so a still can support a moving camera. Camera projection maps a photo or matte painting onto rough 3D shapes from the exact position the photo was taken, letting you fly a virtual camera through what was a flat image. It matters because you get real dimensional parallax without modeling and texturing a full environment."*

The working recipe, as the matte-painting field teaches it (Dylan Cole's three kinds, via the History of Matte Painting):

1. **Straight 2D painting** — composited flat. No camera move possible.
2. **Camera projection / 2.5D** — project the 2D painting onto 3D geometry that approximates the features in the painting. Then you can do a camera move — a pan, a tilt, a small orbit, a push-in. *"If you reveal areas that are stretching, you then just apply a patch with an alpha channel. You can do quite large camera moves in this fashion and still retain the control and ease of working in 2D."* (Dylan Cole, 2D Artist Magazine 2012.)
3. **Full 3D** — modeled, textured, lit. No longer really matte painting.

The 2.5D-animation explainer (moonb.io) states the core mechanism plainly: *"You draw the scene, cut it into layers, set those layers at different distances from a virtual camera, and then move the camera. The near layers slide past faster than the far ones and your brain fills in the depth… Near things moving more than far things is the whole trick, and animators call it parallax."* And the limit: *"2.5D sits between the two: the objects stay flat, but they stand in real depth, so the camera can push through the scene and past things while never being able to swing around behind them."*

### 1.2 How it produces REAL camera angles (and how it differs from a flat background pan)

| | Flat background pan (what Dream Girl had) | Camera-mapped move (what the room lane built) |
|---|---|---|
| What moves | The whole image translates uniformly, every pixel at the same speed | Each layer/card sits at a real depth, so near layers slide past faster than far ones — true parallax |
| Perspective | Frozen. The vanishing points never change; the room never reveals a new angle | Perspective shifts as the camera moves: walls foreshorten, the floor angle changes, objects occlude each other differently |
| Camera moves possible | Pan / tilt / zoom only (a slide across a picture) | Pan, tilt, orbit (small), truck-in, lens zoom — the camera has a real 3D position and a real lens |
| What it feels like | A slideshow / a Ken Burns slide | A real place the camera is inside — this is exactly the owner's "camera fucking mapping" feeling |
| What breaks it | Nothing — it never pretends to be 3D | Glancing angles (see §2.3: the corner streak-smear), close move-ins (projection stretches), going behind a card |

The key insight for Dream Girl: **the look stays 2D because the SOURCE IMAGE is the painting — geometry only supplies depth/parallax, never the look.** That is why the room lane renders shadeless (Emission, no CG lighting): the mapped art reads as the 000D plate, not as a CG room. Arcane does the same thing at studio scale: hand-painted 2D backgrounds projection-mapped onto simple 3D geometry, *"introducing subtle depth during camera movements, creating a parallax effect where the foreground shifts slightly faster than the background, lending a dimensional feel without fully modeled cities"* — with proper occlusion and parallax from the camera view, and 2D effects animated at 12fps while the 3D runs at 24fps. That 12/24 split is Dream Girl's own twos standard, already.

### 1.3 Who uses it

- **Film, since 1907:** Norman Dawn's glass mattes (*Missions of California*, 1907) — painted missing architecture on glass in front of the camera. First digital matte shot: Chris Evans, *Young Sherlock Holmes* (1985) — painted the stained-glass window in acrylics, scanned into Lucasfilm's Pixar system. ILM's Stefen Fangmeier originated projecting a painting onto a 3D mesh on *Hook* (1991, Neverland aerial painting by Yusei Uesugi onto a mesh by Geoff Campbell). Craig Barron revealed the technique publicly in 1998 after *Great Expectations*. Softimage's camera-projection tool (Robin Tremblay's demo — projecting a landscape photo onto basic geometry and animating a camera move — *"Suddenly, that static photo had parallax and depth. It blew my mind!"*, Mathieu Raynault, VFX Voice 2025) made it a production staple. *Lord of the Rings* matte paintings over 3D renders; Dylan Cole (*Avatar*, *Maleficent*, *Tron Legacy*, *LOTR* trilogy); Garrett Fry (*Benjamin Button*, *Planet of the Apes*, *Hunger Games*, *Great Gatsby*).
- **Animation:** Studio Ghibli's *Princess Mononoke* moving-over-a-hill shot = 3D mapping of a hand-painted background in physical 3D space (the owner's named reference). *Arcane* (Fortiche/Riot) — projection-mapped painted backgrounds over a 3D foundation (see §1.2).
- **Games:** environment extensions, background plates, and 2.5D parallax in side-scrollers and title sequences — the same layering trick.
- **Dream Girl, now:** Tammy's room (see §2) — the first camera-mapped area in the show, built with free tools only.

### 1.4 The free tools (wired, no credits — verified against the docs)

- **Blender UV Project modifier** — *"acts like a slide projector. It emits a UV map from the negative Z axis of a controller object (such as a camera/empty), and applies it to the object as the light hits it."* Up to 10 projectors; a camera projector adheres to its perspective/orthographic setting. **Known limitation (Blender manual):** vertices behind the camera are not properly mapped — workaround is subdividing geometry (Simple subdivision, level ~6) so faces in front map correctly. The room lane hit exactly this and fixed it with subdivision.
- **fSpy** — free open-source camera matching: vanishing points → camera angle + focal length → Blender via the fSpy addon. Still photos only; needs 2 sets of parallel lines; no lens-distortion output.
- **Blender 3D layout + EEVEE** — the projection tool and the renderer. **Natron** is compositing only.
- **The NPR pipeline lesson** (Kay Hilman's *Noxious* breakdown): projection looks correct only from the camera's exact view — rotating around geometry reveals heavy stretching. The fix used in production: bake the projection onto real UVs (Clone Brush spray) and hand-paint only the areas the camera actually sees. Dream Girl's room lane proved the same limit on our own art (§2.3) and uses the same class of fix (separate projection setups per close-up).

### 1.5 Camera mapping vs rotoscoping (the owner's sentence, split apart)

The owner said the feeling is "camera fucking mapping **plus rotoscoping**." They are two different halves of the same feeling, and thread 4 owns rotoscoping — but the split matters here:

- **Camera mapping = the WORLD moves like a real place.** The room has depth; the camera orbits, pushes in, tilts; near things slide past far things. That is what makes Crazy Rari's kitchen feel like a place you could walk into.
- **Rotoscoping = the BODIES move like real bodies.** Traced/real motion, weight, follow-through. That is what makes the fight feel physical.
- Together: a real place + real bodies inside it. Dream Girl has the camera-mapping half **proven for one room** (§2) and the rotoscoping half is thread 4's job. Neither half alone gives the feeling.

---

## 2. THE DREAM GIRL ROOM CAMERA-MAP LANE — STATUS (verified this lane, not taken from the brief)

**Lane:** `~/workspace/_tammy-room-cameramap-20261112/` — owner order 11:58 CT Nov 12 ("the 001R v4 room is a FLAT UGLY room… use the GOOD room frames… the room has to have REAL DEPTH, not the flat ugly room").
**Blend:** `tammy_room_cameramap.blend` (99,513 B). **Branch:** `room/tammy-room-cameramap`.

### 2.1 CORRECTION TO THE BRIEF — the lane is COMPLETE, not stale

The task brief said the lane's status was "stale since ~18:38 CT Nov 12 — verify before relying." **Verified: that is wrong.** The checkpoint's own log (which the brief evidently predates) shows the lane **finished 23:05–23:06 CT Nov 12**: the 96-frame clip was assembled, the desk close-up was gated, and the work was **staged to branch `room/tammy-room-cameramap`, commit `0a299a0`**, with API read-back verified byte-identical (blend `d7fae6ae…`, clip `972cd14c…`). I re-verified both hashes from disk this lane — they match exactly. **DO NOT MERGE — owner judges first** (that instruction still stands).

### 2.2 What it PROVED (own-eyes verified this lane where noted)

- **Camera mapping works on Dream Girl's own art.** The 000D plates (P-008 room plate 2352×1008 + P-009 desk plate 1232×1712) projected via UV Project onto simple geometry, shadeless Emission, room coords X 0–6 / Y 0–5 / Z 0–3, HeroCam 32mm at (3.0, 5.0, 2.0). The hero still matches the plate compositionally.
- **Pans read as a real space.** Path stills f024 (pan left) / f048 (pan right): poster wall, wigs, desk+tablet, bean bag, K-pop wall all visible with real parallax.
- **The orbit-into-wigs shot WORKS.** I viewed `renders/path4_f072.png` own-eyes this lane: the three wigs (blue / black / pink) are LARGE and CENTRED on their stands, posters around, plushies below. This is the "orbit into the wigs" shot the owner ordered for 000D v2 — it exists as a gated still.
- **The truck-in-to-tablet shot WORKS.** Path still f096 (gated in the lane): tablet LARGE and READABLE centre-left on the desk, phone below-left, pens/sticky notes/books, desk drawers right, wigs top-left, posters behind, bean bag right.
- **The 96-frame camera-path test clip EXISTS and is clean.** `proof/tammy-room-camerapath-v4.mp4` — 640×276, 24fps, 4.0s, h264, 1,747,812 B. All 96 frames on disk, brightness-verified 96/96 good (no black, no flat-pink) after the fixes below. Path: f001 hero → f024 pan left → f048 pan right → f072 zoom wigs (70mm) → f096 truck tablet (50mm). Continuous moves, no cuts.
- **The desk close-up EXISTS as a separate projection setup.** `renders/desk_hero.png` (1,270,047 B, 720×1000, gated PASS): tablet LARGE showing Tammy's "SPIRIT draft" hooded-figure drawing, open diary, Hello Kitty flip phone, pen cup, sticky notes, spiked choker. Top-down ORTHO projector, DeskSetup scene in the same blend.
- **Five root causes found by measurement and fixed** (this is the lane's real value — each one is a trap the next mapping lane would otherwise walk into):
  1. **Wrong plane rotations (v1):** walls got the floor's rotation and vice versa (BackWall was a horizontal plane at Z=1.5; DeskTop was vertical). Rebuilt as `build_room_v2.py`; geometry verified by printed bounds.
  2. **Wrong aim targets (v3):** the plate is MIRRORED left-right vs room X, and UV Project maps by hero-camera rays. Measured (`map_plate.py`): wigs are on the BackWall at (3.55, 0, 1.0), NOT (2.5, 0, 1.5); the tablet is on the BackWall at (3.3, 0, 0.65), NOT on the DeskTop plane (which shows the plate's plush/plant region). v4 aims at the measured points.
  3. **Euler wrap (v3):** rotation keyframed as Euler; f024 Z=-172.9° to f048 Z=+172.9° interpolates through 0°, spinning the camera ~346° into the void (black frames, pink-wash frame f0012). Fixed with quaternion keyframes.
  4. **Quaternion sign (v4):** Blender F-curves LERP quaternion components raw; consecutive keys that are negations (q / -q) pass through ZERO at the exact segment midpoint → identity rotation → black frame (f0036, f0060, the exact midpoints). Fixed with sign continuity (negate when dot < 0).
  5. **OOM kills (×2) + disk-quota wall (×1) + runtime restart (×1):** worked around with one-render-per-process, chunked sequence (≤12–16 frames per Blender), resume-from-gap (never restart completed frames).

### 2.3 What it still OWES (honest limits, from the GATE-REPORT + checkpoint)

- **Native-res hero re-render owed.** Stills are 960×412; the plate is 2352×1008. A full native-res render OOM'd (two other lanes' Blenders held ~2.5 GB). The minification washout is measured, not guessed: dark pixels (<60) plate 13.6% → hero 2.9% at 960px; hero_v2_1600 improved ink to 9.2% but the mean abs diff stayed ~65. Owed when the VM is quieter.
- **Corner streak-smear on the pans (~25–35% of frame, bottom-right on f024, bottom-left on f048).** Near-floor at a glancing angle — the known camera-mapping limit. Smaller than v1's half-frame smear; not clean. This is the exact limit Dylan Cole's "patch with an alpha channel" fix exists for.
- **The desk/tablet in the ROOM projection is a flat painting on the back wall**, not on the desk geometry. The room path's f096 trucks into the painted tablet and reads cleanly — but the *real* tablet shot is the separate DeskSetup scene. Any future close-up that needs to read as a real object needs its own projection setup.
- **The room is 2.5D, not full 3D.** Extreme angles break the illusion (cards are flat). The tested path stays inside the working range. A true 360° orbit around the room is NOT possible from one plate — the owner-ordered "orbit" is pan + lens zoom from the hero distance, which is what v4 delivers.
- **The fisheye / Aeon Flux direction (owner's 000D v2 direction, 10:52 CT Nov 12) was NOT attempted.** The v4 path is rectilinear 32/50/70mm only. No fisheye lens, no wide-angle distortion move.
- **000D v2 itself is NOT built.** The lane delivered a 4-second TEST, not a show clip — correctly, under the 11:57 CT stop order (no show videos until the rig/puppet are proven). The room is the v2 *background*; the v2 *cut* (continuous pan → orbit into wigs → plushes → posters → art tablet, with douga characters + living background) does not exist yet.
- **Owner judgment pending.** Staged, not merged. The owner has not yet judged the clip.

### 2.4 What it would take to finish it and use it in a real cut (000D v2)

1. **Owner judges the 4s test clip** (branch `room/tammy-room-cameramap`, commit `0a299a0`). That is the gate; nothing below starts a show clip before it.
2. **Native-res hero + full-res path render** when the VM is quiet: one Blender at a time, chunked ≤12 frames, resume-from-gap. This closes the ink-washout owe.
3. **Fix or frame around the corner smear:** narrow the pans so the floor never goes past ~45° glancing, and/or patch the stretched corners with alpha patches (Cole's method). Gate the pans own-eyes again after.
4. **Fisheye test (new work, not a claim):** the UVs are baked from the projector, so the RENDER camera can in principle be a fisheye/panoramic lens while HeroCam stays rectilinear as the projector — but this is untested and must be proven on a still before any path uses it. Alternative if it breaks: fisheye warp in compositing after a rectilinear render. Either way, the fisheye/Aeon Flux direction needs its own gated test, not a guess.
5. **One projection setup per close-up** (desk is done; wigs/plushes/posters each get theirs if the room path can't reach them cleanly — the desk precedent proves the pattern).
6. **Composite the living background over the mapped room per the 000D konte:** FG garland fast / mid room / BG poster wall + stars slow; mobile turns on twos; stars drift on threes; tablet flickers on twos; phone lights f300–312 on ones; pink glow grows f313–432 on threes. Plus the douga characters. The mapped room is the *stage*; the konte's motion is the *life*.
7. **Respect the stop order:** no 000D v2 show clip until the rig/puppet are proven. The room is ready and waiting; it is not the blocker.

---

## 3. CRAZY RARI — THE FULL CAMERA CATALOG (own-eyes, with timestamps + story function)

**The video:** Showrunner TV ad for "Crazy Rari" (Abok / @abokalypsis), S1 E1 "Duck and Cover" — Rari (Black woman, big curly afro, teddy-bear pants) fights a duck-headed intruder (white duck head, red coat, two revolvers) in her kitchen at night. Facebook reel 1496142425753181, posted 2026-10-30. Source: `~/workspace/_crazy-rari-study-20261113/fb-crazy-rari.mp4`.

**Corrections to the prior study (from my own-eyes verification):** the prior report says "t=3.5s: hard cut to a tight profile close-up" — measured, the profile cut is at **t=2.54**, and the **muzzle flash is at t≈3.88**, followed by the fisheye shot the prior report did not name. The prior report's list (POV, high, low, Dutch, overhead, extreme close-up, close two-shot, wide, push-in — 9 types) is correct as far as it goes; this catalog adds **19 more techniques the prior report missed** (fisheye, first-person POV, inserts, cutaway, impact cutting, title card, black-frame beat, foreground framing, tracking, reverse angle, legs-only framing, long circling move, tilt-up in-shot, and more). Total: **28 distinct camera techniques in 97 seconds.**

### 3.1 Shot-by-shot catalog

| # | Time | Technique | What happens | What it does for the story |
|---|---|---|---|---|
| 1 | 0.0–2.5 | **POV — inside the fridge** | Camera sits inside the fridge looking out. Rari peers in; fridge fully dressed (eggs, "HAPDINE" box, bottles, cans). A gun barrel enters bottom-center ~s2 and grows toward the lens. Shallow depth of field: foreground eggs soft, Rari sharp. | We ARE the victim's hiding place / the target. The gun entering the frame is the threat arriving — no dialogue needed. The dressed fridge makes the place real before any fight. |
| 2 | 2.5–3.9 | **Tight profile close-up** (cut 2.54) | Gun pressed to Rari's cheek, sweat drop, eyes wide with fear. Fridge cans behind her. | The threat lands on her face. Fear, registered in one held shot. |
| 3 | 3.9–4.2 | **Muzzle flash as light source** (cut 3.88) | The gun FIRES — full-frame yellow-white flash — then the fridge interior, empty: Rari is gone. | The violence happens OFF her face and ON the light itself. The empty fridge after the flash is the dodge: she moved faster than the bullet. |
| 4 | 4.2–6.2 | **Circular FISHEYE, worm's-eye, tilt-up in-shot** (cut 4.17) | Camera is ON THE FLOOR looking up through a circular fisheye: Rari stands over it, teddy-bear pants legs spread, fridge door open, caution tape curving around the frame. As she drops toward the camera the fisheye tilts up; her afro fills the whole circle; she turns, eyes visible at the edge. Verified frame-by-frame @8fps. | **The camera itself got knocked down.** Disorientation + comedy + the first full view of her signature outfit (teddy pants) in one shot. The fisheye makes the room bend around her — she owns the space even flat on the floor. This is the single most distinctive angle in the video and the one Dream Girl has no equivalent of. |
| 5 | 6.2–7.2 | **Insert — aftermath detail** (cut 6.21) | Bullet hole in the wall, smoke curling out, cracks radiating. Static shot; the smoke is animated. | The environment records the violence. A beat of quiet after the flash and the fall — the room itself tells you the shot missed. |
| 6 | 7.2–9.2 | **Medium reaction shot** (cut 7.21) | Rari, head bowed, then looking up shocked. | The reaction beat. She processes: someone just shot at her in her own kitchen. |
| 7 | 9.2–22.25 | **Long continuous circling move — the duck's introduction (~13s, NO hard cut detected)** | High angle looking down on the duck crouched by the fridge (s10–12) → he rises with TWO revolvers (s13–14) → over-the-shoulder, duck's red coat foreground, Rari small behind (s15) → Rari in a fighting stance, a gun hand in the foreground (s16–17) → WIDE standoff: duck left aiming, Rari right, blue couch between them, TV glowing, NEON CITY SKYLINE through the window, warm amber interior vs cool blue/pink city (s18–21). No scene cut detected at threshold 0.4 across the whole stretch — the camera orbits the kitchen instead of cutting. (Caveat: AI-generated video can morph framings without a hard cut; either way the EFFECT is one continuous circling move.) | **The character introduction as a camera move, not a cut.** We learn the whole character (white duck head, orange beak, red overcoat, teal vest, pink webbed feet, two revolvers) and the whole geography (couch as barrier, neon city outside) in one unbroken move. The couch between the fighters is staging: the room is part of the fight. |
| 8 | 22.25–24.3 | **Close two-shot, face-off** (cut 22.25) | Rari back to camera, duck facing her, guns up. | The standoff tightens. No more room — just the two of them. |
| 9 | 24.3–24.75 | **Graphic title card** (cuts 24.33/24.75) | Red **KILL** on white, full frame. | Typography AS a shot. A chapter break that says the fight is now lethal — and it is funny because it is blunt. Dream Girl has no title-card-as-beat inside a cut. |
| 10 | 24.75–27.8 | **Medium + low-angle floor shots** (cut 24.75) | Rari backing away, startled; then the camera drops to floor level: her teddy-pants legs and bare foot, the duck's red coat at the frame edge, his hand reaching. | The fight goes low. Floor level = vulnerability and scrambling — she is not standing and posing, she is moving on the ground. |
| 11 | 27.8–28.4 | **Impact cutting — rapid-fire cluster** (cuts 27.79, 27.88, 28.38) | Three cuts in ~0.6s as the duck lunges and Rari dodges. | Speed by cutting, not by motion. The cluster lands like a hit. |
| 12 | 28.4–30.5 | **Close-up — duck screaming** (cut 28.38) | Duck's beak open, shouting; feathers/orange blast at the frame edge. | The villain gets a voice and a face. The scream is the comedy beat (a duck taking itself seriously). |
| 13 | 30.5–33.5 | **Wide — fight geography** (cut 30.54) | Kitchen wide: Rari hiding behind the island, the duck searching, pendant lights, cabinets, city window. | Re-establishes WHERE everyone is after the fast cutting. The audience needs the map before the next exchange. |
| 14 | 33.5–35.7 | **Foreground framing / depth staging** (cut 33.46) | Rari's hand throws a plate; the shot is framed THROUGH the pots and pans in the foreground (out of focus), steam rising, the fight sharp behind. | The kitchen is a layered place, not a backdrop — foreground, midground, background all working. This is the 2.5D depth the room camera-map lane is built to deliver. |
| 15 | 35.7–36.9 | **Extreme close-up — duck's face, plate incoming** (cut 35.71) | Duck's face fills the frame; a plate flies at his head. | The joke lands on his face. Cause (throw) → effect (his face) in two shots. |
| 16 | 36.9–38.7 | **Close two-shot — guns at each other's heads** (cut 36.92) | Rari and the duck face to face, each holding a gun on the other. | Intimacy. The fight is personal now — they are close enough to touch. |
| 17 | 38.7–39.5 | **Extreme close-up — duck's beak** (cut 38.67) | Beak open, shouting. | A breath before the grapple. |
| 18 | 39.5–42.8 | **Overhead / God's-eye + grapple** (cut 39.5) | The camera goes directly overhead: Rari and the duck tangled on the kitchen floor, both holding guns. A geography shot AND a comedy beat — two bodies knotted on the floor seen from above. | The overhead explains the tangle (who holds what) in one frame, and it is funny because from above they look small and ridiculous. No other angle does both jobs. |
| 19 | 42.8–44.1 | **Low angle through foreground (pots + steam)** (cut 42.79) | Shot from behind/below the pots: Rari grabs the duck's coat, steam curling between camera and action. | The environment keeps intruding — the kitchen is in the way of the fight, which is what makes it feel like a real kitchen. |
| 20 | 44.1–48.7 | **Close two-shot — the grapple** (cuts 44.08, 45.42) | Rari has grabbed the duck's gun arm; the gun is the center of the frame; both strain. | Physical, intimate fight choreography. The gun — not a face — is the center of the frame: the OBJECT of the fight is the shot. |
| 21 | 48.7–49.8 | **Impact detail insert — the foot** (cuts 48.67, 49.0, 49.08, 49.25, 49.33, 49.75) | HARD CUT to an extreme close-up insert: the duck's pink webbed foot stepping onto a pot lid, pressing it down, Rari's teddy pants at the edge. Verified frame-by-frame. Then CUT BACK to the grapple from the reverse side. | **Cut to a small violent detail to sell the force of the grapple.** The foot crushing the pot tells you how hard he is pressing, better than any wide shot could. This is impact cutting at its most precise — and the reverse-angle return (shot 22) is the payoff. |
| 22 | 49.8–50.8 | **Reverse-angle cut** (cut 49.75) | The same grapple, now from the other side: Rari pushing the gun up, the duck resisting. | Crossing to the reverse side re-energizes a held grapple without moving the characters. The fight feels longer and harder because we saw it from both sides. |
| 23 | 50.8–53.0 | **Wide — the island** (cut 50.83) | Rari and the duck at the kitchen island, breathing room between exchanges. | Reset. The wide lets the audience breathe and re-read the room. |
| 24 | 52.5–53.0 | **Cutaway insert — the "shh" girl** (cuts 52.54, 53.04) | HARD CUT to a third character: a white-haired girl with green glasses, finger to her lips — "shh" — then cut back to the wide. | A cutaway that says the world is bigger than this fight and someone is watching. It also breaks the tension for exactly one beat so the next beat hits harder. |
| 25 | 53.0–56.9 | **Wide — the island, continued** (cut 53.04) | Same wide, the standoff resumes. | The cutaway's return: nothing changed, the danger is still there. |
| 26 | 56.9–57.8 | **Insert — hands racking a shotgun** (cut 56.92) | Extreme close-up of hands pumping a shotgun. No faces. | Sound and hands, no face: the weapon's preparation is the threat. The audience hears the rack before they see the gun. |
| 27 | 57.8–58.7 | **Medium — duck with shotgun** (cut 57.79) | Duck medium, shotgun raised. | The payoff of the insert: now we see WHO holds it. |
| 28 | 58.7–60.3 | **Insert — the noodle pot** (cut 58.67) | Close-up of the pot of noodles on the stove, a hand on the handle, steam. | A detail insert that SETS UP the weapon: the noodles are about to become the projectile. The audience registers the pot before it flies, so the gag reads. |
| 29 | 60.3–61.75 | **Wide two-shot — the throw** (cuts 60.29, 60.75) | Rari leaping/throwing across the kitchen; the duck at the island. | The wind-up, wide, so the throw's arc reads. |
| 30 | 61.75–62.25 | **Extreme close-up — duck's face** (cut 61.75) | Hard cut from the wide to the duck's face filling the frame. | The target, isolated. The cut IS the punchline's setup. |
| 31 | 62.25–62.75 | **Splash INTO the lens** (cut 62.25) | The noodle soup hits the CAMERA — broth, noodles, green onions fill the whole frame. Verified frame-by-frame. | The camera takes the hit. Breaking the lens barrier is the biggest laugh in the video and it only works because the camera was treated as a physical object in the room. |
| 32 | 62.75–65.67 | **Extreme close-up — the scream, push-in in-shot** (cuts 62.75, 63.13) | The duck's beak opens ENORMOUS from below, white feathers EXPLODING outward, steam bursting. The beak grows across the frames inside the shot — a push-in/zoom within the ECU. Verified frame-by-frame. | The signature damage effect (feathers = blood, but feathers) at maximum scale. The push-in inside the ECU makes the scream get BIGGER instead of just louder. |
| 33 | 65.67–68.13 | **Low-angle DUTCH TILT** (cut 65.67) | The duck fires BOTH revolvers upward; kitchen ceiling + pendant light + cabinets at a hard tilt; a huge muzzle flash lights the room. | The world is literally tilted — the fight has gone wrong-side-up. The Dutch angle says "out of control" without a word, and the muzzle flash re-lights the whole room as a practical light source. |
| 34 | 68.13–69.79 | **Low angle — Rari firing/crawling** (cut 68.13) | Worm's-eye: Rari firing up, then crawling on the floor. | The camera stays low with her — we are on the floor with the person losing ground, not above judging it. |
| 35 | 69.79–75.75 | **Low tracking + over-the-couch** (cut 69.79) | Low tracking shot following Rari crawling (s70) → wide of her down on the floor (s71) → OVER-THE-COUCH shots, Rari peeking over the blue couch at the duck (s72–73) → the duck buried/rising in the feather pile (s74). | The couch becomes a trench. Peeking over it is a child's hiding game inside a gunfight — the comedy and the fear in one framing. |
| 36 | 75.75–77.75 | **Medium — slow push-in** (cut 75.75) | The duck standing in a sea of feathers, guns down. The framing tightens slowly across the shot (verified: the duck grows slightly frame to frame). | The push-in says "look closer" — he is not done. The feathers piled around him are the aftermath made visible. |
| 37 | 77.75–80.71 | **FIRST-PERSON POV — the shooter's hands** (cut 77.75) | The camera BECOMES the gunman: two hands holding twin revolvers (red sleeves — the duck's coat), looking down the room at the glowing TV across the couch. Verified frame-by-frame. | We hold the guns. The POV forces the audience into the shooter's body for three seconds — then the next cut rips us out of it. |
| 38 | 80.71–~81.5 | **Close two-shot — Rari aiming at his head** (cut 80.71) | Cut from the POV to the reverse: Rari pointing a revolver at the duck's head, close. | The reversal: the person we were just inhabiting is now the target. The POV + reverse pair is the whole twist in two shots. |
| 39 | ~81.5 | **BLACK-FRAME BEAT** | One black frame (s81, per the prior study's measurement — mean diff 0.02, a true frozen hold). | A blink. The story stops for one frame so the fall lands. |
| 40 | 82–87.3 | **Aftermath — legs-only low angle + high-angle kneel** | The duck LYING ON THE FLOOR defeated (s82); Rari's teddy-bear-pants LEGS standing over him, face withheld, floor COVERED in white feathers (s83–84 — low angle, legs only); then Rari kneeling over him, hand on his chest, checking if he is alive (s85–87, high angle looking down). | The environment tells the story (feathers = the fight happened here). Withholding her face and showing only her legs makes the victory feel cold and tall; the kneel and the hand on the chest make it human again. |
| 41 | 87.3–93.5 | **Insert — the phone + face lit by phone** (cut 87.33) | Extreme close-up of her hand pulling the phone from the duck's coat pocket (s90); then Rari's face lit BLUE by the phone screen, feathers drifting (s91–93). | The quietest shot in the video is the most important: she finds the reason for the fight in his pocket. The blue phone-light on her face is the whole twist, lit. |
| 42 | 93.5–96.2 | **Insert — the bounty holo-phone** (cut 93.54) | The holographic transparent phone showing Rari's OWN bounty poster ($1,500,000, 懸賞金 = bounty). | The twist, delivered as an insert: the duck was a bounty hunter, and Rari herself has a $1.5M bounty. The insert format (a screen inside the screen) makes it feel like evidence, not exposition. |
| 43 | 96.2–97.4 | **EXTREME CLOSE-UP — Rari's eyes, final** (cut 96.21) | Green/teal eyes, detailed, furrowed brows, sweat drop, a feather at the edge. The episode ends on her eyes. | The classic anime determination close-up. The whole episode ends on a face — not a fight, not a gag, a decision. This is the shot Dream Girl's 000E already aims at, and the standard every cut's ending is judged against. |

### 3.2 Technique index — how many times each appears

| Technique | Shots using it | Count |
|---|---|---|
| POV (fridge interior) | 1 | 1 |
| First-person POV (shooter's hands) | 37 | 1 |
| High angle | 7 (duck reveal), 40 (kneel) | 2 |
| Low angle / worm's-eye | 4 (fisheye), 10, 33 (Dutch), 34, 35, 40 (legs) | 6 |
| Dutch tilt / canted angle | 33 | 1 |
| Overhead / God's-eye | 18 | 1 |
| Extreme close-up | 3 (flash), 15, 17, 26, 30, 32, 41, 43 | 8 |
| Close-up | 2, 12 | 2 |
| Close two-shot | 8, 16, 20, 22, 38 | 5 |
| Medium shot | 6, 27, 36 | 3 |
| Wide / establishing | 7, 13, 23, 25, 29 | 5 |
| Push-in (slow, and in-shot) | 32, 36 | 2 |
| Fisheye (circular) | 4 | 1 |
| Over-the-shoulder | 7, 35 | 2 |
| Insert / detail insert | 5, 26, 28, 41, 42 (+21 foot insert) | 6 |
| Cutaway insert (third character) | 24 | 1 |
| Impact cutting (rapid-fire cluster) | 11, 21 | 2 |
| Graphic title card | 9 | 1 |
| Black-frame beat | 39 | 1 |
| Foreground framing / depth staging | 1, 14, 19 | 3 |
| Muzzle flash as practical light | 3, 33 | 2 |
| Tracking shot (low follow) | 35 | 1 |
| Long continuous circling move (~13s) | 7 | 1 |
| Reverse-angle cut | 22, 38 | 2 |
| Legs-only / body-part framing | 40 | 1 |
| Tilt-up inside a shot | 4 | 1 |
| Splash into the lens (camera takes the hit) | 31 | 1 |
| **TOTAL distinct techniques** | | **28** |

### 3.3 The grammar, in one paragraph

Crazy Rari's camera is a character with a body: it hides in the fridge, it gets knocked to the floor, it takes a face full of noodles, it becomes the gunman, it looks up from the floor with the loser and down from above at the tangle. The angles are never decoration — each one is a story job (threat, fear, dodge, disorientation, aftermath, introduction, intimacy, force, reversal, twist, decision). The cutting alternates long continuous moves (the 13-second circling reveal, the aftermath) with violent clusters (the foot insert, the lunge cluster) and deliberate full stops (the KILL card, the black frame, the frozen holds). That is why it feels like "camera mapping plus rotoscoping": the WORLD is a real place the camera moves through, and the BODIES inside it move like real bodies.

---

## 4. WHAT DREAM GIRL IS MISSING — PER CUT

Grounding: cut statuses checked this lane from the lane checkpoints (`_cut000b-v2-20261112`, `_montray-skate-20261112`, `_ozzie-transformation-2d-20261112`, `_cut000a-douga-20261111`, `_cut000d-douga-20261111`, `_cut101-douga-20261111`) + the prior Crazy Rari report §3 + MEMORY.md (000A v6 approved, 000C v3 merged, 000D v1 merged, 000E v1 approved, 000F v1 approved, Ozzie v3 version of record, Montray v3 rendering, 000B v2 rendering). **Rule honored throughout: one ordered change = one change — nothing below re-cuts an approved cut; each item is the NEXT ordered change for that cut, not a rebuild.**

### 000A v6 (approved, safe — diary open)
**Missing:** POV, eyes ECU, slow push-in.
- The diary open has no **POV shot** (camera as Tammy, looking down at the diary page — the Crazy Rari fridge-POV equivalent: the camera IS the character's viewpoint).
- No **extreme close-up of Tammy's eyes** at the beat's end (Crazy Rari ends on Rari's eyes; 000E is the show's eyes bar and 000A should borrow it for its closing beat).
- No **slow push-in on the diary** (Crazy Rari shot 36: a slow push-in says "look closer"). One ordered change: add the push-in + the eyes ECU. Do NOT re-cut the whole thing.

### 000B v2 (rendering — kitchen/room scenes)
**Missing:** overhead, low angle, OTS, foreground framing, inserts, handheld drift. This is the cut where the camera-grammar gap matters most.
- No **overhead / God's-eye** (Crazy Rari shot 18: the overhead explains a tangle and is funny — 000B's kitchen beats need one overhead to establish the room's geography).
- No **low angle / worm's-eye** and no **over-the-shoulder** (the cut plays mostly medium/wide with a locked frame).
- No **foreground framing** (Crazy Rari shots 14/19: shoot through foreground objects — pots, shelves, doorframes — so the room reads as layered, not a backdrop).
- No **detail inserts** (Crazy Rari shots 5/26/28: a bullet hole, a hand racking a weapon, a pot — 000B needs 1–2 inserts of the room's objects doing story work: the diary, the phone lighting, a hand on a cup).
- No **handheld drift / micro-movement** — the background must breathe (camera drift + living elements), never jitter. The prior report already ordered this; it is restated here because it is a camera technique, not just a background note.

### 000C v3 (merged — already strong)
**Missing:** one bold angle + one living-background element on the NEXT pass only (if any). The shrug beat stays. The gap is small: a **Dutch tilt** for the comedy beat, or an **insert** of the object being shrugged at. No re-cut ordered.

### 000D v1 (merged) + 000D v2 (the room cut — the camera-map cut)
**Missing:** fisheye, Dutch, overhead, inserts — and the v2 cut itself.
- The v4 room path PROVES pan + zoom-to-wigs + truck-to-tablet (§2.2). What it does NOT have: the **fisheye / Aeon Flux direction** the owner ordered 10:52 CT Nov 12 (Crazy Rari shot 4 is the reference: a circular fisheye from the floor, tilting up — for 000D v2 that is the camera dropping to the rug and looking up at the wig wall / the mobiles).
- No **overhead of the room** (a God's-eye of the rug + bean bag + desk from the ceiling — the room lane's geometry supports a high camera; it was never rendered).
- No **Dutch tilt** anywhere in the room (the room is always level; one canted shot would sell the diary-world dream-logic).
- No **detail inserts** cut into the path (Crazy Rari shots 5/28: the phone lighting f300–312, the tablet flicker, the spiked choker — the konte already times these; they need to be SHOTS, not just timed events inside a pan).
- **000D v2 itself is the missing piece:** the continuous pan → orbit into wigs → plushes → posters → art tablet move, with douga characters + living background composited over the mapped room. Blocked only by the stop order (no show videos until rig/puppet proven) + the owner's judgment of the 4s test (§2.4).

### 000E v1 (approved — the eye scenes)
**Missing:** nothing urgent. This IS the eyes-close-up bar (Crazy Rari shot 43's equivalent). Keep it. If a next pass ever happens: one **first-person POV** (camera as the character whose eyes we are in) would be the only addition, and it is not ordered.

### 000F v1 (approved — title card)
**Missing:** nothing. Keep it. (Note: Crazy Rari shot 9 proves a title card can also live INSIDE a cut as a beat — if a future cut needs a chapter break, the KILL card is the model.)

### Poster finale v3 (intro finale)
**Missing:** a camera move across the poster + per-character ECU inserts.
- The finale is a wide group poster with no **slow push-in across it** (a Ken Burns move at minimum; a camera-mapped parallax pass over the poster layers at best — the poster is a flat image, and §1's technique applies to it directly: separate the characters into depth layers and push through them).
- No **per-character ECU inserts** cutting into the wide (Crazy Rari's grammar: wide establishes, ECU decides — the finale should cut to Tammy's eyes / Janae's buckle / Valerie's fangs / Quezada's septum for one beat each, then return to the wide).

### Ozzie v3 (2D rebuild in progress — transformation Z1/Z2/Z3)
**Missing:** impact cutting, ECU, Dutch, low angle, black-frame beat.
- No **impact detail inserts** (Crazy Rari shot 21: cut to a small violent detail to sell force — for Ozzie: the do-rag slipping, the wig settling, the hat tipping, a single black-ooze drip hitting the floor).
- No **extreme close-up** of the transformation's deciding feature (his eyes going dead / the #DEADBEAU face — Crazy Rari shot 32: the ECU that gets BIGGER).
- No **Dutch tilt** for the horror (the transformation should tilt the world as he changes).
- No **low angle for the zombie rise** (Crazy Rari shot 34: worm's-eye with the person rising over the camera — the zombie should rise OVER the camera).
- No **black-frame beat** between forms (Crazy Rari shot 39: one black frame so the change lands — Z1 → black → Z2 → black → Z3).
- The v2 rebuild brief already orders staying accurate to his likeness through every transformation/part/orbit/camera move — the angles above are HOW that order is executed, not additional scope.

### Montray v3 (rendering — skate scene; satsuei RUNNING — do not touch)
**Missing:** tracking shot, fisheye, POV, low angle, impact inserts. (Listed here for the record / next pass — NOT to be acted on while the satsuei runs.)
- No **tracking shot** (camera following the board — Crazy Rari shot 35's low follow; for skate, the camera must travel WITH him or the street never moves past him).
- No **fisheye** — and skate video LIVES on fisheye (Crazy Rari shot 4 is the proof of concept: floor-level circular fisheye looking up). A fisheye follow-cam is the single most skate-native angle in existence and Montray has none.
- No **POV** (from the rider's view, or from the board — Crazy Rari shots 1/37: the camera as a body in the scene).
- No **worm's-eye** for the tricks (the trick should rise OVER the camera).
- No **impact inserts** (wheels, grip tape, a hand on concrete — Crazy Rari shot 21's foot insert is the model: a small violent detail sells the landing).

### CUT 101 (mirror point — after Opening + 001R)
**Missing:** the full grammar — this is the cut where everything above converges, and it currently has the least camera language of any cut.
- No **POV** (mirror POV: the camera as Tammy looking into the mirror — Crazy Rari shot 1).
- No **overhead** (the mirror point seen from above — Crazy Rari shot 18).
- No **ECU eyes** (the decision moment — Crazy Rari shot 43).
- No **Dutch tilt** (the world going wrong at the mirror point — Crazy Rari shot 33).
- No **first-person POV of the Stand** (Crazy Rari shot 37: the camera becomes the entity).
- No **light-source-as-event** (Crazy Rari shots 3/33: the muzzle flash re-lights the room — for CUT 101, the shugorei manifestation should FLOOD the room like a muzzle flash; the prior report already ordered this and it is a camera/lighting technique, not just an effect).
- No **black-frame beat** before the manifestation (Crazy Rari shot 39: one black frame so the arrival lands).

### Character beats (Tammy / Janae / Valerie / Quezada — approved pieces)
**Missing, per character (each beat needs ONE signature angle, not all of them):**
- **Tammy:** diary POV + eyes ECU (see 000A).
- **Janae:** **buckle sparkle insert ECU** — the buckle is her signature effect and it needs an extreme close-up insert where the sparkle IS the impact (Crazy Rari shot 28's setup-insert logic) + one **low angle** (she should tower in her beat).
- **Valerie:** **fang/mouth ECU** — the fangs ARE her mouth focus (binding, MEMORY.md) and they need the Crazy Rari shot-32 treatment (ECU that pushes in) + one **Dutch tilt** (she is the rival/foil; her world tilts).
- **Quezada:** **shugorei flood as light source** (Crazy Rari shots 3/33) + one **overhead** (the blue Nigi + red Ara light-bodies seen from above, circling him — the God's-eye makes the guardians read as a diagram and a threat at once).

### The missing list, counted
| Missing technique | Cuts that need it |
|---|---|
| Fisheye | 000D v2, Montray v3 |
| First-person POV | 000A, 000E (maybe), CUT 101, Montray v3 |
| POV (character viewpoint) | 000A, CUT 101 |
| Overhead / God's-eye | 000B v2, 000D v2, CUT 101, Quezada beat |
| Low angle / worm's-eye | 000B v2, Ozzie v3, Montray v3, Janae beat |
| Dutch tilt | 000C (next pass), 000D v2, Ozzie v3, CUT 101, Valerie beat |
| Extreme close-up (eyes/fangs/buckle) | 000A, Ozzie v3, CUT 101, poster finale, Janae + Valerie beats |
| Detail inserts | 000B v2, 000D v2, Montray v3, Ozzie v3 |
| Impact cutting / impact detail insert | Ozzie v3, Montray v3 |
| Cutaway insert | 000B v2 (a third character watching) |
| Black-frame beat | Ozzie v3, CUT 101 |
| Tracking shot | Montray v3 |
| Over-the-shoulder | 000B v2 |
| Foreground framing | 000B v2 |
| Slow push-in | 000A, poster finale |
| Reverse-angle cut | 000B v2 (grapple/standoff beats) |
| Long continuous circling move | 000D v2 (the orbit — partially proven by the room lane) |
| Light-source-as-event (shugorei flood) | CUT 101, Quezada beat |
| Title card inside a cut | (future cuts — model exists in Crazy Rari shot 9) |

---

## 5. SOURCES (title + URL for every source studied)

### Video / primary source
- **Crazy Rari — Facebook video (the exact video the owner sent)** — https://www.facebook.com/share/v/1AEKi6QE6Y/ (Showrunner TV, reel 1496142425753181, posted 2026-10-30). Downloaded as `fb-crazy-rari.mp4` (24,451,281 B).
- **Crazy Rari — prior Dream Girl study REPORT.md** — `~/workspace/_crazy-rari-study-20261113/REPORT.md` (read fully this lane; its §2/§3 corrected in §3 above on timestamps and extended from 9 to 28 techniques).

### Camera mapping / matte painting / 2.5D
- **What Is 2.5D Animation? How It Works, With Examples (moonb.io)** — https://www.moonb.io/blog/2-5d-animation
- **Camera Projection: what it means (The Creator Vocabulary)** — https://www.thecreatorvocabulary.com/term/camera-projection
- **History of Matte Painting (Peter Holmes PhD Journal)** — https://pholmesphd.home.blog/2021/12/19/matte-painting/ (Dylan Cole's three kinds of matte painting; 2.5D projection + alpha patching)
- **Matte Painting: Crafting Cinematic Worlds Beyond Reality (ithy.com)** — https://ithy.com/article/matte-painting-visual-effects-guide-5q34m54x
- **What is Matte Painting? (Fox Renderfarm)** — https://www.foxrenderfarm.com/share/what-is-matte-painting/
- **Matte Painting in Film | History and Iconic Examples (FilmDaft)** — https://filmdaft.com/what-is-matte-painting/
- **New Tools Keep Expanding the Canvas for Today's Matte Painters (VFX Voice, Oct 2025)** — https://vfxvoice.com/new-tools-keep-expanding-the-canvas-for-todays-matte-painters/ (Softimage camera projection, Robin Tremblay's demo, Mathieu Raynault)
- **Matte painting (Wikipedia)** — https://en.wikipedia.org/wiki/Matte_painting (Norman Dawn 1907; Chris Evans, Young Sherlock Holmes 1985; Hook 1991 projection onto a 3D mesh; Craig Barron 1998)
- **Arcane's Animation Debate: Is It 2D Or 3D? | Full Breakdown (yelzkizi.org)** — https://yelzkizi.org/is-arcane-2d-or-3d/ (Arcane's projection-mapped painted backgrounds; 2D effects at 12fps over 3D at 24fps)
- **Bringing a Photo to Life with 2.5D Parallax (Joe Fellows, Skillshare)** — https://www.skillshare.com/en/classes/bringing-a-photo-to-life-with-2-5d-parallax/1716320652?via=project-details?via=project-details (Disney multiplane camera as the origin of 2.5D parallax)

### Blender / tools (camera projection in practice)
- **UV Project Modifier — Blender 4.2 LTS Manual** — https://docs.blender.org/manual/pt/4.2/modeling/modifiers/modify/uv_project.html (slide-projector definition; up to 10 projectors; vertices-behind-camera limitation + subdivision workaround)
- **Reflections, Shadows, and Materials for fSpy Compositing in Blender (whatmakeart.com)** — https://whatmakeart.com/courses/modeling-and-expanded-making/2026-fall/02-3d-visualization-rendering-and-compositing/02-03-reflections-shadows-and-materials-for-fspy-compositing-blender/ (fSpy + UV Project + Simple subdivision level ~6 + aspect fix)
- **My Stylized Blender NPR Pipeline — NOXIOUS Shot Breakdown (Kay Hilman, via GitHub blender-motion-skill)** — https://github.com/barrozo3d/blender-motion-skill/blob/HEAD/tutorials/my-stylized-blender-npr-pipeline---noxious-shot-breakdown.md (projection breaks when the camera moves around geometry; bake projection to real UVs, paint only what the camera sees)

### Dream Girl internal sources (read this lane)
- **Tammy's Room camera-map lane CHECKPOINT.md** — `~/workspace/_tammy-room-cameramap-20261112/CHECKPOINT.md` (31,894 B, read fully)
- **Tammy's Room GATE-REPORT.md** — `~/workspace/_tammy-room-cameramap-20261112/GATE-REPORT.md` (5,960 B, read fully)
- **Room renders viewed own-eyes this lane** — `~/workspace/_tammy-room-cameramap-20261112/renders/path4_f072.png` (wigs PASS confirmed)
- **Cut lane checkpoints (status lines only)** — `~/workspace/_cut000b-v2-20261112/CHECKPOINT.md`, `~/workspace/_montray-skate-20261112/CHECKPOINT.md`, `~/workspace/_ozzie-transformation-2d-20261112/CHECKPOINT.md`, `~/workspace/_cut000a-douga-20261111/CHECKPOINT.md`, `~/workspace/_cut000d-douga-20261111/CHECKPOINT.md`, `~/workspace/_cut101-douga-20261111/CHECKPOINT.md`

---

## 6. FILES (this lane)

- This report: `~/workspace/_living-worlds-study-20261113/thread3-camera-mapping/REPORT.md`
- Checkpoint: `~/workspace/_living-worlds-study-20261113/thread3-camera-mapping/CHECKPOINT.md`
- Scene cuts (48, threshold 0.4): `frames/scene-cuts.txt`
- Per-second frames (97): `frames/per-sec/s001–s097.png`
- Contact sheets (4 × 25): `frames/contact-5x5-1.png` … `frames/contact-5x5-4.png`
- Verification strips (viewed frame by frame): `frames/strip-fisheye-2-6.png`, `frames/strip-fisheye-verify.png` (s3.5–7.5 @8fps), `frames/strip-scream-61-66.png`, `frames/strip-impact-48-50.png`, `frames/strip-pov-75-78.png`
- NOT staged to git (coordinator synthesizes all 5 threads and stages once, per the brief).
- Did not touch the running Montray satsuei, 000B satsuei, or guardian Blender renders. No purchase, no card.
