# WORK LOG

## 2026-11-10 — casting day (MGuide chat)
- Origin: owner's Mars Fmmg post Nov 2 "Who wanna be in a cartoon?"
  (612 views) + Nov 10 long-form casting call on both profiles.
- 5 volunteers verified by full comment census (browser, as Mars):
  Quezada Christopher, Dion Blackhart, Montray Brooks, Boochie Boo,
  Terico Vega. Census FINAL: no other commenters; the only replies are
  the owner's own "hmu" (Nov 8). Three women reacted but never
  commented: Anith Senpai, Quantera Lawson, Dessy Sxmmxrs.
- Photo references collected from their real profiles (browser pass):
  13 face refs + 8 full-body refs. Boochie has NO full-body photo
  anywhere on Facebook (confirmed) — he owes one; he also needs an
  alt-contact reply from the owner (locked out of Messenger).
- Owner locked every character design + the show vision in this
  session (see CAST.md / VISION.md). Show named: DREAM GIRL.
- This repo created 2026-11-10 on the owner's order; work continues
  logged in BOTH mhvnsnt/mguide and mhvnsnt/dream-girl.

## 2026-11-10 — intro chat laws (Dream Girl side chat, evening)
- Owner law logged: REAL DRAWINGS + LIKENESS LAW
  (docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md) — real drawings
  per second with the DIFF-REPORT gate, likeness wiring, technique-not-
  look (Ghibli tools, our styles), the 3D-that-looks-2D law, test-puppet
  retirement + sketchbook story language, the likeness gate (v1 Tammy
  head killed for whitewashing), and activity-is-not-outcome.
- 3D Tammy head v6 turntable proven (front/40/90/back + mouth + eye
  swaps), likeness-checked against sheet v6 before the owner saw it.
- Models: MiniMax H3 w4a8 diffusion (12 GB) + VAE (1.1 GB) downloaded;
  GitHub release pieces (1.9 GB chunks) + TerraBox landing in progress.
- Research: 14 videos logged (frames + notes done; transcripts in
  progress).

## 2026-11-11 — restore of designs deleted in 881151f (DreamBot, PR #5)
- muse-agent commit 881151f had deleted 398 designs/ paths without naming
  them. PR #5 restored 397 byte-for-byte from 881151f^ (1 already identical
  on main was skipped; 0 conflicts). Manifest:
  docs/production/RESTORE-881151F-MANIFEST.txt. Write-up:
  docs/production/RESTORE-881151F.md. Merged as 0512a59 (2:30 PM CST).
- Four Tammy forefront portraits cited by tammy.json were copied from
  branch bootstrap/tammy-phase2 so those paths resolve. Honest MISSING
  labels left where CAST-locked sheets never had a filename in history.

## 2026-11-11 — repo wiring (DreamBot)
- Root `setup_toolchain.sh` (discover-first, idempotent), `requirements.txt`,
  `.gitignore`, `models/REASSEMBLE.sh` + `models/MANIFEST`, GitHub Actions
  CI for the three validators/smoke tests.
- `production/agent-studio/pipeline/graph.py` script node now reads the
  real EP1 script files (`script-part1-v1.md` / `script-part2-v1.md`); the
  dangling `episodes/ep01/script/ep01-….md` path is gone. Composition and
  storyboard nodes record whether those files actually exist.
- Box inventory: Blender 5.2.0 LTS at /workspace/dcc/blender-5.2.0-linux-x64
  (docs that said 5.2.3/5.2.4 were not matching this box). ffmpeg 7.1.5
  (docs that said 8.1.2 were not matching this box). Toon Boom Harmony not
  found. Krita / Tahoma2D / Rhubarb not preinstalled; pinned for optional
  `--download-dcc`.

## 2026-11-11 — CUT 001R v1 (DreamBot)
- First production cut of EP1 CUT 001R, 4.00 s / 96 f / 24 fps / 1920×1080,
  character on twos (46 body/face exposures + H-01/H-02 = 48 cutout-puppet
  exposures). Built in Blender 5.2.0 EEVEE as a 2.5D image-plane puppet
  from the owner's approved `designs/tammy-figure-fullbody-v1.png` pieces
  (never the pieces-v2 kit head; never an AI face).
- Rebuild: `python3 tools/cuts/build_cut.py cut001r`. Output:
  `episodes/ep01/cut001r-tammy-puppet/cut001r-v1/`.
- Honesty labels in PROVENANCE.md: CUTOUT_PUPPET, SINGLE_ANGLE,
  TABLET_POSE, MISSING_CLIP (VOX-TAMMY), SYNTHESIZED_STAND-IN SFX,
  DERIVED_LIDS, BGs painted in-repo (not AI_PLATE).
- The superseded draft in `episodes/ep01/cut001-tammy-weight-shift/`
  was not overwritten or reused.
- CUT 002 was not boarded as a production cut in this pass.


## 2026-12-14 — CUT 001R v3 landed on main (Claude, Dream Girl channel)
Marq's words (2026-12-14 12:53 PM CT, verbatim, replying to the suggestion to build the diary hub in M Spawn and finish the first cut):

> "You can do both, build the hub and do the first cut, and then see, can you make more than one game on spawn? You can make more than one game on spawn, right? So we need to make a game for this on spawn, and then bring whatever spawn makes and all its code over into this as the spawn created like part of this, like and just add it into this repo, because that might help us with the 2D and the 3D parts. It'll definitely help with the 3D parts, but pretty much spawn becomes part of our show production for the 2D and 3D stuff in this and in Cape Jones and in my other shows like God Molecule and stuff like that."

What was done for "do the first cut":
- The newest CUT 001R was the v3 build on branch `tools/production-line-v4` (7bd5ac7, 2026-11-23): all 96 frames already composited and encoded there, gates passed except the drawings-per-second floor. HANDOFF's "composite/encode pending" was out of date.
- Brought `episodes/ep01/cut001r-proof/` (frames, layers, evidence, TEMP proof mp4) plus `tools/comp/v4_comp_template.py`, `tools/comp/comp_cut.py`, `docs/production/tooling/timing_check.py` and `delivery_gate.py` onto main.
- Encoded a no-audio picture master `dreamgirl_ep01_cut001r_v3_picture.mp4` from the comp frames; re-checked frames (f49/f61/f80/f96), ffprobe and a luma flash check. Details and open gaps in the folder's README.md.
- The diary hub and the Spawn game are separate work and are not in this entry.

## 2026-12-14 — CUT 001R v4: blink redrawn (Claude, Dream Girl channel)
Marq's words (2026-12-14, verbatim):

> "Okay, I'm about to go look at it. I'm about to go watch it. It looks like when she blinks, the eyes are a little bit off-center, like they don't come down from the top, from above the eyelashes. They're a little bit off. What can get you to measure that more accurately so you're not doing that so bad? It's really close though. It's really close, but what can get you more accurate? Because you're like 80%. What can get you more accurate without me having to police you on being wrong?" (1:10 PM CT)

> "Yeah, that was actually really good. It was just, it didn't fully cover the eyes when she blinked. It didn't come from above her eyelashes where the eyelashes are at the top. So you could still see her eyes open from the top of where the eyelids are supposed to be closing. And I don't want to have to give you the exact measurement. I want you to just do it better." (1:11 PM CT)

What was done:
- Root cause: v3's closed and half-closed heads only drew a new lid line at the bottom of the eye; the top lash line never moved, so about a quarter of the left eye still showed while "closed", and the half frames had a broken dashed line through the eye. My first check only asked "are the eyes closed at f80", not "did the lid come down from the top lashes and cover the eye".
- Fix: redrew f73–f88 (`episodes/ep01/cut001r-proof/blink_v4/`) with Tammy's own pixels: the top lash band travels down onto the closed-lid line and the space above becomes her own lid skin. On twos: 0.35 / 0.70 / closed (8f) / 0.70 / 0.35.
- Permanent fix: `tools/cuts/cut001r_blink/check_blink.py` measures, per frame and per eye, how much of the open eye still shows and how far the top lash line has come down, and fails a blink that doesn't come down from above or leaves eye showing. v3 FAIL, v4 PASS (records in `evidence/`). It runs before any blink is shown.
- New cut: `dreamgirl_ep01_cut001r_v4_picture.mp4`.

## 2026-12-14 — Blink tool for every cut: find the eyes, redraw, check, standing gate

Owner (Marq, 1:52 PM CT, verbatim):
> Alright, bring the card back, connect the Chrome, do the Google sign in, stop making me fill out cards that I've already filled out in other side conversations, just use their sign in cards or their browsers. Also, that cut was better, that was better blink. It looks really good quality. Put the fixed weight and the way you did that, the way you actually found the correct place to place that without me having to tell you all specifically and do all the measurement myself. Get all that into the repo and into the shit, so all the things that we're doing and into the spawn build and into the GitHub repo, so all the things we're doing still have all of that and can do that again instead of me having to repeat, oh, that's broken, fix that, don't make me have to measure it, blah blah. Pretty much actually keep things smooth oiled and autonomous and optimized and most efficient as possible, so I don't have to keep repeating myself and doing small hand tool tweaks and fucking homework.

(The Chrome / Google sign-in part is the diary-hub Spawn work, handled in that thread.)

Done:
- `tools/blink/` — the CUT 001R v4 method for any character and cut: `measure.py` (finds both eyes by itself and the top-lash, eye-top and lower-lash lines, plate method and marks to keep; draws a zoomed sheet for the agent's own eyes), `render.py` (redraws the blink from the cut's own pixels), `check.py` (visible-eye % and lid-drop % per frame; fails the v3 mistake), `gate.py` (every `episodes/**/blink.json`: current must PASS, known-bad `must_fail` versions must still FAIL).
- `episodes/ep01/cut001r-proof/blink.json` — CUT 001R spec with the approved v4 lines. Gate: current PASS, v3 FAIL, both as they should. `render.py` reproduces the v4 frames.
- `measure.py` alone finds Tammy's left eye within about 2–6 px of the approved lines; her right eye (hair on top, turned) gets flagged LOOK AT THE SHEET for the agent to check.
- Wired in: `.mspawn/still_works.txt`, `.mspawn/mspawn.json` gates, `.mspawn/MSPAWN.md` rule 11, CI step, `AGENTS.md` BLINK LAW, `requirements.txt`.

## 2026-12-14 — Drawing-rate law: scenes on ones, measured per cut

Owner (Marq, 2:02 PM CT, verbatim):
> Aren't we supposed to be reaching 24 to 48 drawings per second, not just 12 on most scenes? Some scenes are okay at 12 FPS based on study, but for what we're aiming towards animation wise, Metalocalypse, anime, stuff like Uzumaki and other animes, Yu Yu Hakusho and stuff like that, JoJo's Bizarre Adventure, like they're way more than 12 drawings per second, and only a certain percentage or certain scenes of the show would be hitting 12 drawings per second. Most of them would be hitting higher than that. And document that in a repo in the making of the show, the agents, MD, and everything, because you keep getting lazy.

Done:
- DRAWING-RATE LAW written into AGENTS.md, docs/ANIME-PRODUCTION-STANDARDS.md, docs/production/TIMING-STANDARD.md, docs/production/README.md, PRODUCTION-LINE-V4.md, HANDOFF.md, .mspawn/MSPAWN.md rule 12. timing_rules.json scene register 24; timing_check.py scene floor 24 (hold register 12).
- `tools/drawings/` — counts real drawing changes per second per cut (camera moves and rigid slides lined up and removed). `gate.py` in the M Spawn still-works list and CI.
- CUT 001R measured: 43 real drawings in 96 frames = 10.75 a second (on twos; the old 4.75 figure came from a whole-frame threshold that missed the eye changes). 53 drawings missing to reach on ones; listed frame by frame in `episodes/ep01/cut001r-proof/DOUGA-ORDER.md`. Status: in production.

## 2026-12-14 — Diary hub on Spawn, round 1
Done:
- Signed in to Spawn as @mhvnsnt in the dream-girl channel's browser; made game `@mhvnsnt/game-4` (dev build, unpublished).
- Uploaded one zip of approved clothed cutouts (7 cast + 2 logos); nothing from `cast-refs/`, no bare-body sheets. See `spawn/diary-hub/ART_MANIFEST.md`.
- Savi built the hub: pink diary on a bedroom desk, page-curl flips (arrows, swipe, tabs), ink-to-color bloom, idle sway, hand-lettered names, one diary line each, Valerie locked.
- Pictures of all 10 pages in `spawn/diary-hub/proof/round1/`. All figures match their sources (not slimmed, skin not lightened, Terico no drag).
- Spawn's world files (world.yml, you.yml, keys.js, view.js, diary.js, book.js, design.md, handoff1.md) copied into `spawn/diary-hub/spawn-world/` from Savi's paste.
Open:
- Diary lines are Savi's draft copy, not canon.
- Valerie's locked page has a lavender block poking past the circle.
- Page art and the bedroom picture live on Spawn's servers (listed in handoff1.md); a token-based git pull would bring them byte for byte.
- No live play video yet: this cloud browser has no graphics chip, so pictures are Savi's in-engine captures.

## 2026-12-14 — Correction: CUT 001R's real drawing count, and the voice-later order

Owner (Marq, 2:10 PM CT, verbatim):
> Alright, get it all done, get everything done, all of it, and the voice stuff will come up with that after we do AI voice acting, and pick the voices for the characters and the voice weights and stuff. But right now we're gonna worry about getting the actual animation made and the voices and stuff done after, and then the matching the mouths and stuff movement to the voices after.

Order recorded: animation first; then AI voice acting, voice casting and voice weights; then lip sync (mouths to the voices).

Correction: opening `cut001r_v2_blinkfix.blend` (Blender 5.2.4 via the bpy package) shows the puppet is six fixed drawings (BODY, HAIR_BACK, HAIR_FRONT, HEAD_OPEN/HALF/CLOSED) keyed only by location/rotation on twos, with no mesh deform and no shape keys. So the only drawing changes in the cut are the blink: 7 changes in 96 frames = 1.75 real drawings a second, not the 10.75 the pixel counter gave (it counted the head piece turning on the body piece). Root cause + fix: the pixel counter can't tell a piece turning from a new drawing, so `tools/drawings/` now counts from the cut's frame map ("exposures" in drawings.json) and shows the pixel number only as an upper bound. A Blender puppet pass on ones would only move the same six drawings, which the REAL DRAWINGS law says don't count, so it was not run. 89 new drawings are needed for on ones, listed in `episodes/ep01/cut001r-proof/DOUGA-ORDER.md`.

## 2026-12-18 — Process into the repo, a gate for every standard, and no repeated posters

Owner (Marq, relayed Dec 18, verbatim):
> Alright, what I need you to do is get all of how you've been making stuff so far into the repo in your process. Pretty much each time we up the standard, create a gate, create a standard, something that we cannot regress past, like underneath. Also, one of the things, those posters in the background, you know, there's too many repeated ones. We made a whole bunch of posters in the repo and rules and stuff for the posters we have made and which ones get used and which don't. Make more various posters so there's no repeat posters on the wall. That's one of the biggest issues with that, and then you can keep working going forward.

Done:
- Root cause of the repeats: `tools/bg/sets.py` filled Tammy's 37 wall slots with `poster_{k%12}.png`, and `poster_0`–`poster_11` are only 6 designs saved twice. The pack doc said "unique per slot", which the code never did.
- Pack Four: 24 new original designs on 8 layouts (`tools/posters/make_posters_v4.py`, `PACK-V4.md`).
- Wall registry `production/backgrounds/textures/POSTER-WALLS.json` (pool of 65, which wall gets which, retired list) and `tools/bg/poster_walls.py`; `sets.py` places posters only through it. Tammy's wall now has 37 different posters; Quezada's room, the town street and the record shop each have their own.
- Gate `tools/posters/wall_gate.py`: fails on a repeated file, subject, motif (after the first re-render I saw two moon posters side by side in Quezada's room and two bunny faces on Tammy's wall, so every poster now carries its motifs and no wall may show one twice) or look-alike, a retired poster, a poster in two places, or a poster placed by formula; it also proves the old wall would fail.
- Re-rendered the 12 plates that have posters (000D, 000E, 001R, 101, 103, 104, 105, 109, 110, 111, 112, SC05A-DOOR). CUT 001R re-composited, blink redrawn (gate PASS), `dreamgirl_ep01_cut001r_v5_picture.mp4`.
- Process: `docs/production/HOW-WE-MADE-IT.md` (every piece, with the commands actually run). Standards: `docs/production/STANDARDS-LEDGER.json` (10 standards, his words, their gates). `tools/standards/ratchet.py` fails if a locked standard is removed, a gate is missing from still-works or CI, or a number drops below its floor; `tools/standards/law_scan.py` fails on any AI frame interpolation call. Both in still-works and CI.
- Fixed a slip: `tools/blink/render.py` nested its output folder inside the cut folder when given a repo path; it now takes either form.
Open:
- CUT 001R is still 1.75 real drawings a second; the 89 drawings need someone to draw them (question on the task).
- Likeness, 2D-is-2D and finish-first are review gates, not machine checks.

## 2026-12-18 — CUT 001R drawings by the repo's own tools, and her real room items

Owner (Marq, Dec 18 17:13 UTC, verbatim):
> Okay, that's perfect. And the thing, you said Tammy's 89 missing drawings. We have stuff in the repo how we're doing the drawings and how we're generating the drawings and how we're creating them. We have everything in the repo how the stuff is being made, so we're not gonna hire an animator. We're not gonna hire an animator, and I'm not gonna hand draw them. We're gonna do it in the repo how, like, study the Git history in the repo and all the work and how we've been doing everything, and you'll see all the tools and stuff that we're using to draw this stuff and to make it and to generate it. And you actually can use Blender, you can use Grease Pencil, you can use AI generation, you can use a mix and match of all the industry standard stuff and experimental stuff and AI stuff and everything there is out there agentic wise and all that, and log all this in the repo and document it as the standard in the gate, all of this stuff, and then actually audit and look through the repo to see what I'm talking about, so you don't guess and shoot in the dark, and get it all wired up, push in the main. And then there's like those little snowman shaped plushies on the desk up there. Look through the little images, all the images, anything that shows Tammy or Tammy's room, and all the little plushies that might be around in the images that are not this 3D room here, so we can start making little 3D versions or little Blender versions of the things that appear in the room, in the images and stuff, the little plushies and things that would be on the shelf up there, so it's not so procedural. So, you know, it has some continuity and some identity to being her room, and not just having random stuff in it that you never see in none of the other images. You see what I mean? Like those little snowman plushies. There's too many of them. It's repetitive. It's just like how the posters used to be repetitive. It takes away from the identity.

Audit (what the repo and its history already use to make drawings), full table in `docs/production/DOUGA-METHOD.md`:
- CUT 101 v4 keys and in-betweens came from a built-in image-generation tool in an earlier environment; not available here.
- `tools/free-image-gen` is CPU SD1.5, 40–60+ min an image; and AI on Tammy's face is banned (LIKENESS LAW).
- `cut001-tammy-weight-shift` was the rejected warp; the pieces-v2 kit is another art style.
- The blink v4 redraw (code-drawn lids on the locked art) is the route the owner approved, so the method follows it.
- One-line conflict, flagged: he allows AI generation, but the likeness law bans AI on her face and the tweening law bans AI inbetweeners.

Done:
- `tools/douga/douga_redraw.py`: her hair traced on every puppet frame (silhouette, 8 fixed colours, line art) and drawn fresh on a follow-through and breath curve; face and body untouched. All 96 frames in `layers/character_douga/`.
- `tools/douga/douga_gate.py`: every claimed drawing must still differ after an affine line-up (0.4% floor); the old puppet frames must fail its built-in self-test. PASS, 95 claimed, smallest change about 0.5%. Count: 96 drawings in 96 frames = 24/s.
- `production/backgrounds/textures/ROOM-ITEMS.json`: 16 items found in her photos, each naming the photo; built one by one in `tools/bg/tammy_items.py`, placed through `tools/bg/room_items.py`; the 12 copies of one procedural plush are gone. Gate `tools/bg/room_items_gate.py`. Branded characters built plain.
- Plates 000D, 000E, 001R re-rendered; book layer rebuilt; CUT 001R re-composited with the drawn hair, blink redrawn into `blink_v5/` (gate PASS): `dreamgirl_ep01_cut001r_v6_picture.mp4`.
- Ledger: standards `douga-redraw` and `room-items`; floors cut001r-drawings 7 → 96, tammy-room-items 16; both gates in still-works and CI; AGENTS.md DOUGA REDRAW LAW and ROOM ITEMS LAW.
Open:
- Gaze travel f49–61 (iris about 30 px; a redraw risks likeness), body and shoulder breath redraw, mouth.
- Whether the hair redraw reads as drawn animation at full speed is the owner's eye; if it reads as a bend, it comes back.

## 2026-12-18 — CUT 001R v7: her head kept, her eyes drawn travelling, bigger shelf figures

Relayed from Marq's chat (17:46 UTC), the coordinator's words: "Carry on through what's left (eyes frames 49 to 61, body and shoulder breathing, mouth, the two small figures), merging each round to main with proof and % per area."

Owned mistake: v6 re-filled all of her hair, crown and bangs included, with 8 flat colours, which lost the painted strands and left a pale edge where her face meets her hair. Cause: I checked the moving tips zoomed in and never her whole head at full size. Fix: the redraw keeps her locked painted head above the shoulder line (`keep_above_y` 330, 24 px seam), 12 colour levels, no mask growth; and the douga gate's new HEAD GUARD fails any frame whose visible head pixels differ from her locked art (it reads about 60,000 such pixels on v6's frames, 0 on v7's).

Done:
- `tools/douga/gaze_redraw.py`: her eyes found per frame by matching f1's eye patch at several sizes; her own iris re-placed row by row inside her whites, toward the tablet until f48, travelling to camera f49–f61 on an ease, her approved drawing from f61. Measured off f1's pixels (`douga.json` "gaze"). Gate: frames before f48 drawn, frames from f61 exact, nothing changed outside her face box.
- The three small figures on her shelf scaled up (`TI.SCALE` in `tools/bg/tammy_items.py`); plates 000D, 000E, 001R re-rendered.
- Composite on `layers/character_gaze`, blink redrawn, every gate in still-works passes. `dreamgirl_ep01_cut001r_v7_picture.mp4`.
Open:
- Body and shoulder breath redraw; mouth.
- The gaze shift is small (5 px of a 30 px iris) so her likeness holds; whether it reads at full speed is the owner's eye.
- The redrawn hair below her shoulders is flatter (cel colours) than her painted head.

## 2026-12-18 — CUT 001R v8: she breathes

Same relayed order (17:46 UTC): "body and shoulder breathing" next.

Done:
- `tools/douga/breath_redraw.py`: per frame, her shoulder line and the top fold of her sweater are found on that frame's pixels and re-placed column by column up to 2.5 px (shoulders) and 2.2 px (fold) higher on the hair's 48-frame breath curve; the painting inside her body is held; nothing above her shoulders is touched. Strays (tattoo, pendant, cleavage line) are dropped by a neighbour-median check.
- Douga gate BREATH check: every frame with breath over 0.3 px must be redrawn, and nothing may change outside her body box. PASS, 90 frames drawn.
- Composite on `layers/character_breath`, blink redrawn, every gate passes: `dreamgirl_ep01_cut001r_v8_picture.mp4`.
Open:
- The mouth.
- Honest label: the breath is her contour re-placed a couple of pixels per frame, not a fully redrawn body.

## 2026-12-18 — CUT 001R v9: her soft smile; every douga beat drawn

Same relayed order (17:46 UTC): "mouth" last. Script of record: CUT 001R silent, "the mouth stays in the neutral -> soft-smile set" (script-part1-v1.md D-03); Scene 1: "A tiny smile."

Done:
- `tools/douga/mouth_redraw.py`: her mouth found per frame by the gaze tracker; her own lips re-placed column by column so the corners turn up 3 px into a soft smile, easing in f61 to f72 and held; her approved mouth exactly before f61. An early try pulled her jaw line in at the right corner; fixed by never sampling past the bottom of the mouth box, and checked at 4x.
- Douga gate MOUTH check: approved mouth through f61, smile drawn from f72, nothing outside her face. PASS.
- Composite on `layers/character_mouth`, blink redrawn, every gate passes: `dreamgirl_ep01_cut001r_v9_picture.mp4`.
Open:
- The owner's eye on the whole cut. Honest labels: the gaze shift is small (5 px), the breath is her contour re-placed a couple of pixels, the smile is her own lips turned up a few pixels, and the hair below her shoulders is flatter cel colour than her painted head.
