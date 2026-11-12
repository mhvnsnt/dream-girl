# Video Tutorial Methods — YouTube Blender Guides (owner 2026-11-11 20:09 CT)

Owner order: "Watch and use these." Five YouTube links sent 20:09 CT. This
document records what each video actually shows, whether its claims check out
against the creator's own docs/site, where it fits in the full-stack
production studio, and the exact wire-up for the most useful ones.

## 0. THE TUTORIAL METHOD (owner 20:16 + 20:26 CT — standing, binding)

The owner corrected the first watch: the videos are all Blender, that is what
he searched. He sent them so the work learns how to do the Blender work
better, especially creating the anime characters, by actually watching them
frame by frame and doing them step by step and letting him see it being done
in Blender step by step. Then he extended it: do all of that video stuff to
CREATE the models in Blender AND to help UPGRADE the models already started,
perfecting them, with the likenesses for OUR characters.

The method, in force:
- Pull the FULL transcripts (yt-dlp / youtube-transcript-api) of Shonzo
  (HHCGrbeTWww) + Kumo (Zypg4G1UKtQ). Never work from summaries.
- Follow them step by step IN ORDER in Blender.
- RENDER AFTER EVERY STEP, saved with step number + name, staged to the repo
  (designs/tutorial-steps/) so the owner can SEE each step.
- Gate each render by own-eyes before moving on. Fix a wrong step before
  continuing.
- The tutorial gives the METHOD. OUR refs give the LIKENESS (Tammy V4
  sheet/portraits, Janae aw0qP v6 + d45, etc.). Never the tutorial's
  characters (Koharu, Yuki Suou).
- Applies to CREATE new models AND UPGRADE models already started, for ALL
  characters (Tammy, Janae, Nightwolf, the guy puppets, every 3D character).

## 0.1 How the videos were watched
Each video's page text (title, description, chapters, keywords) was fetched
and the creators/tools were verified by web search. Video 3 was later
identified by a browser task (see below). Where a video could NOT be
identified from the page, that is said plainly instead of guessing.

## 0.2 Current pipeline state (for mapping)
- Rig/animation core: Blender / Grease Pencil (2D cutout puppet rigs).
  Blender 4.0.2/4.5.3/5.2.3 on the VM.
- Image gen: Gemini API (key VALID, but HARD-BLOCKED on free-tier quota 429
  limit 0 until ~08:00 CT Nov 12), OpenArt (doc landed PR #47; cloud browser
  DEFINITIVELY DEAD, phone only), Qwen-Image-Edit / FLUX Kontext on free GPU
  (Lightning lane), built-in gen (clothed/board work only).
- Voice: voice-weights (Chatterbox/CosyVoice) + Rhubarb lip-sync.
- DCC: Harmony 27.1, Tahoma2D, Natron, Krita, Storyboarder.
- Open pain points these videos touch: Tammy rig hair/face redo (PR #9),
  Janae v1 redo, Nightwolf braid arcs stiff, Tammy hair back = flat slab,
  EP01 backgrounds (PR #25 v002 plates), CUT 001R v3 scene composition,
  walk/idle motion, retargeting between characters.
- Rules: NO AI Horde. NO hand-tooling/PIL painting. NO card on any service
  without the owner's explicit say. Licence never gates a pull-in (log licence
  + source honestly).

## 0.3 2D + 3D IN TANDEM (owner 21:51 CT)
The 2D work (storyboard fill-in — CUT 000A first, then in order) and the 3D
work (character models from these video methods) run IN PARALLEL, not one
after the other. The 2D lane fills in the storyboard scenes; the 3D lanes
build/upgrade the character models from these videos at the same time. Both
feed the same show.

---

## Video 1 — "New Anime Style 3D Modeling - BLENDER Guide" (Shonzo)
- Link: https://youtu.be/HHCGrbeTWww
- ID: HHCGrbeTWww. ~40 min. VERIFIED from the video page (title, description, chapters).
- Creator: Shonzo — makes 3D models for VRChat and Vtuber projects; streams on Twitch; finished model on Booth (shonzoofficial.booth.pm, paid — base + gym outfit).
- Chapters: 00:00 Choosing a character to model; 07:16 Choosing Koharu; 09:12 Modeling; 13:19 Modeling actually starts here; 23:31 How to stop your model looking bumpy?; 31:01 How to stop hair from deforming; 35:20 Texturing; 37:28 End of modeling/texturing; 39:25 Explaining the main difference in styles.
- His series (from his channel): "How I Model 3D Anime Base Body From SCRATCH", "How I Model 3D Anime Heads In BLENDER!", "How I 3D Model Hair In Blender".
- What it claims: a complete anime character modeled in Blender from character choice through modeling, smoothing/topology fixes, hair deformation fixes, and texturing.
- Verification: REAL. The page confirms title/description/chapters. Blender is free and open-source (already in the toolchain). The techniques are standard Blender practice (smooth shading / subdivision / clean topology for "bumpy"; correct parenting + weight painting for hair that deforms). The Booth finished model is a paid asset — NOT needed; we build our own. Exact in-video steps are in the full transcript (see §0), not just the chapter topics.
- Studio mapping — stage: 3D modeling / rigging. This is the single most directly useful video. It maps to:
  - Tammy rig hair/face redo (PR #9) — the head + base-body + hair method, done from reference.
  - Janae v1 redo — same head/base-body method.
  - Nightwolf braid — the "stop hair from deforming" section is the exact fix class for the braid arcing stiff in the stance proof.
  - Guy puppets (Quezada/Boochie/Ozzie) — base-body method.
- Overlap: NONE with OpenArt / Gemini / Qwen (those are 2D generative). It ADDS a concrete reference-based anime-modeling method to the Blender rig core, replacing ad-hoc modeling. It does not duplicate anything already wired in.
- Wire-up: see "Wire-up #1" below. Free, no sign-in, no API key.

## Video 2 — "How I make Anime Scenes in 3D #anime #suzume #blender3d" (Short)
- Link: https://youtube.com/shorts/yt6ByiVoOJo
- ID: yt6ByiVoOJo. VERIFIED from the video page (description + keywords).
- Description (verbatim gist): "Some of my best Anime-Style works in Blender 3D! I did everything on them including modelling, texturing, lighting and compositing. I used Blender, Substance Painter and Photoshop for all of them."
- Keywords: Makoto Shinkai, Suzume, Your Name, anime backgrounds, NPR, stylized, anime city.
- What it shows: a SHOWCASE of finished anime-style 3D scenes (Shinkai / Suzume / Your Name look), not a step-by-step tutorial. The workflow it demonstrates: model in Blender → texture in Substance Painter → light + composite in Blender + Photoshop.
- Verification: REAL as a workflow, but it is a highlight reel, not a how-to. Substance Painter verified as Adobe commercial: Texturing plan US$24.99/mo (or $249.88/yr prepaid); Substance 3D Collection US$59.99/mo; perpetual Painter 2026 on Steam US$199.99 (feature updates until March 2027, no Assets library or generative AI features). The 30-day free trial is for the Collection and NEEDS an Adobe account AND payment details — billing starts day 31 unless cancelled. Students/teachers free for non-commercial learning only. Photoshop is Adobe commercial too — the studio already has Krita + Natron as the free equivalents; do NOT treat Photoshop as a new pull-in.
- Studio mapping — stage: backgrounds / 3D scenes / texturing. Directly relevant to:
  - EP01 backgrounds (PR #25 v002 plates, Quezada room) — the Shinkai-style background look is the visual target.
  - CUT 001R v3 scene composition (Blender/Grease Pencil) — model → light → composite is the same pipeline.
- Overlap: Blender is already the core. Substance Painter is a NEW pull-in candidate (industry-standard 3D texturing); it does NOT duplicate Krita (2D painting) but is the upgrade for texturing 3D scenes/props. Photoshop overlaps Krita/Natron — skip it.
- Wire-up: see "Wire-up #3" below. BLOCKED on spend/card for Substance Painter — do NOT start the trial without the owner's explicit say (it needs payment details). The no-cost first test (Blender + Krita) is ready now.

## Video 3 — "How to make Anime girl in Blender - [Blender 4.2]" (Kumo Blender)
- Link: https://youtu.be/Zypg4G1UKtQ
- ID: Zypg4G1UKtQ. IDENTIFIED by browser task 2026-11-11 20:15 CT.
- Creator: Kumo Blender (@KumoBlender), 85.9K subs. 9:59, Aug 29 2024, 649K views.
- What it is: a condensed, mostly music-backed Blender 4.2 tutorial — model, color and cel-shade an anime-style 3D character (Yuki Suou from "Alya Sometimes Hides Her Feelings in Russian", file "Yuki Suou.blend"). Narrated over sped-up modeling; real-time version on Patreon. Aim: a character that looks 2D, using painted shadows/highlights + Solidify outline modifier.
- Steps: 0:00 face modeling (extrude vertices following face shape; 12-vertex circle for eyes, sphere eyeball, face snapping to sphere, extrude/connect eye, nose, 15-vertex mouth, jaw, eye loop, Slide Relax brush smoothing, eye socket); 3:02 hair base (reuses a base body; circle curve forms hair volume); 3:24 hair strands (convert curve to mesh, split/extrude into small strands, subdivision modifier); 4:09 clothing (white shirt from two circles — 12 verts waist, 8 shoulder/neck — collar, extruded sleeves; skirt duplicated from shirt loop; folds from duplicated shirt; shoes from extruded base); 6:03 base coloring/shading (fill base colors, Solidify outline, paint eyes/eyelashes); 7:59 final details (paint shadows ear/neck, gradient-color + highlight hair, paint shadows on clothes, color shoes, texture in shader + sketchier outline material for a more 2D look).
- FIT: 3D modeling/rigging + cel-shading stage. The face-construction method and the cel-shading (Solidify outline + painted shadows/highlights) map directly to the Tammy rig face redo (PR #9) and the show's cel-shading finish standard. The hair-strand method (curve → mesh) is a second hair route alongside Shonzo. Project file on Gumroad (kumoblender.gumroad.com/l/yuki) — do not claim free; real-time version is Patreon.
- Status: handed to the Tammy hair/face lane 20:15 CT. The lane is following it step by step (K01–K16+, step renders in designs/tutorial-steps/).

## Video 4 — Blender hair short (non-curve method)
- Link: https://youtube.com/shorts/ywGAA1PRYcs
- ID: ywGAA1PRYcs. PARTIALLY identified from the video page (description fetched; title was empty in the page text).
- Description (verbatim gist): "DISCLAIMER: You're free to make hair however you want! This method is for people who are a bit intimidated by using curves. Both methods have their pros and cons, but I still use both methods."
- What it shows: a hair-making method in Blender that is NOT the Bezier-curve method, aimed at people intimidated by curves. The creator uses both methods.
- Verification — what is PROVEN: the short teaches a non-curve hair method. What is NOT proven: the exact technique. The standard non-curve anime-hair method is mesh hair cards — shaped mesh planes/strands (often with a Solidify modifier), built up in layers — and that is the most likely candidate, but the page text does not name it, so the exact technique is UNCONFIRMED. Do not treat "hair cards" as a verified fact about this short.
- For reference, the curve method it contrasts with IS well documented (verified from multiple sources): Path curve controls the strand + Circle curve sets the profile/bevel, Alt+S tapers the tip, Ctrl+T twists/tilts, build in layers from the bottom. Sources: CG Park "Pro Stylized Hair in Blender (Easy Curve Method)", RoyalSkies "Anime Hair - CURVE Strands", shedoesdatathings "Easiest Way To Create Hair in Blender".
- Studio mapping — stage: hair / rigging (technique, not a tool). Directly relevant to the studio's biggest hair pain points: Tammy hair/face redo (PR #9), Valerie's huge 3B/3C afro (ringlets), Nightwolf braid, Janae hair, and the flat-slab hair-back defect. A non-curve mesh method is a concrete alternative to curves for solid cartoon hair forms built in layers.
- Overlap: NONE — it is a technique, not a tool. It complements the curve method (the creator uses both); it does not duplicate anything.
- Wire-up: free (Blender only). See "Wire-up #2b (technique)" below. First test: build one hair piece by the mesh-card method and compare against the curve method on the same head; gate by own eyes (shape, volume, no deformation when posed).

## Video 5 — Pierrick Picaut (P2design) Blender animation/rigging short
- Link: https://youtube.com/shorts/20RRFzNkQKs
- ID: 20RRFzNkQKs. PARTIALLY identified from the video page (description fetched; title was empty in the page text).
- Description: his standard P2design course block — Blender animation course ("Alive!"), rigging course ("The Art of Effective Rigging 2"), VFX in Unreal Engine 5 course, CGBoost cinematic storytelling, social links, affiliate disclosure.
- Creator: Pierrick Picaut (P2design Academy) — CG veteran, heads the character department at French indie game studio Atypique; won Best Animation at Blender Conference 2024 for "Art of Effective Rigging 2"; author of the short film WindBlade.
- What it shows: a Blender animation/rigging short. The EXACT topic of THIS short is NOT identifiable from the page (title empty). Do not claim it is the walk cycle or the transfer video — those are his other verified teachings (below), not confirmed for this short.
- Verified teachings (from his site + search, not from this short's page): walk cycles — 4 key poses (Contact frame 1, Down frame 4, Passing frame 7, Up/Push frame 10, mirrored on 13/16/21), arms/legs opposite, hips/torso counter-rotate, center of gravity up/down + side to side — with FREE character rigs to follow along; transferring animation between characters in Blender WITHOUT Rokoko/Mixamo (Graph Editor cleanup of transferred mocap); impact frames (compositor nodes + drawn impact lines); free fully-rigged characters (from his short film); paid courses Alive! (animation) and The Art of Effective Rigging 2 (rigging).
- Studio mapping — stage: rigging + animation. Directly relevant to:
  - The 2D cutout puppet rig (Blender/Grease Pencil) — rigging method.
  - Walk cycles / idle motion — the Cape Jones arms-down idle, the Concrete Dragon idle-arm flag, and every character's walk.
  - Animation transfer / retargeting — the studio already fights retargeting (Tekken banks, puppet rigs); his transfer + Graph Editor cleanup method is the professional version of it.
  - Free rigged characters — a concrete resource for testing rigs/animation without building from scratch.
- Overlap: NONE with the rig core (Blender); it ADDS professional rigging/animation method + free rigs. It does not duplicate OpenArt / Gemini / Qwen.
- Wire-up: see "Wire-up #2" below. Free tier is ready now (YouTube tutorials + free rigs). Paid courses are an owner purchase decision — no card without his say.

---

## Wire-up #1 — Shonzo anime 3D modeling method (Video 1) — FREE, DO NOW
- Access: YouTube, free, no sign-in. Video: https://youtu.be/HHCGrbeTWww . His companion guides: "How I Model 3D Anime Base Body From SCRATCH", "How I Model 3D Anime Heads In BLENDER!", "How I 3D Model Hair In Blender" (search Shonzo on YouTube).
- Cost: $0. Blender is free/open-source and already installed (4.0.2/4.5.3/5.2.3). The Booth finished model is paid — DO NOT buy it; we build our own.
- No API key. No card. No sign-in.
- Exact steps for the lane that applies it:
  1. Watch the guide + the head/base-body/hair companion guides. Note the "stop bumpy" (smooth shading / subdivision / clean topology) and "stop hair from deforming" (parenting + weight painting) sections.
  2. Apply to the live rig work in this order: (a) Tammy rig hair/face redo (PR #9) — rebuild the hair with the guide's method so it does not deform and is not a flat slab; (b) Janae v1 redo — head + base body from reference; (c) Nightwolf braid — apply the hair-deformation fix to the braid so it stops arcing stiff.
  3. Gate by own eyes: render the model, read it full frame + zoomed (face, hair, silhouette). The hair must hold its shape when posed; the surface must read smooth, not bumpy.
- Concrete first test: apply the "stop hair from deforming" fix to the Tammy rig hair (PR #9) and render a before/after. If the rig lane is not the one doing this, hand it the video link + this section and let it run the test.
- Licence: Blender is GPL (free/open-source). Shonzo's guide is free to watch; his finished Booth model is a paid asset we are NOT using.

## Wire-up #2 — Pierrick Picaut rigging/animation method + free rigs (Video 5) — FREE TIER, DO NOW
- Access: YouTube (free tutorials) + p2design-academy.com (free rigged characters). No sign-in for the free YouTube tutorials. The free rigs are a download from his site (verify the current link on p2design-academy.com before downloading).
- Cost: $0 for the free tier (YouTube tutorials + free rigs). Paid: Alive! animation course + The Art of Effective Rigging 2 — OWNER PURCHASE DECISION ONLY. No card without his explicit say.
- No API key.
- Exact steps for the lane that applies it:
  1. Free walk-cycle method (verified from his teaching): 1-second walk, 4 key poses — Contact (frame 1), Down (frame 4), Passing (frame 7), Up/Push (frame 10), mirrored on frames 13/16/21. Arms and legs move in opposite directions; hips and torso counter-rotate; center of gravity moves up/down and side to side.
  2. Animation transfer method (verified from his teaching): transfer animation between two characters in Blender without Rokoko/Mixamo, then clean the transferred motion in the Graph Editor.
  3. Download one of his free fully-rigged characters and use it as the test bed for (1) and (2) before touching our puppets.
- Concrete first test: build a walk cycle on one of our rigs (or his free rig) using the 4-pose method and render it; gate by own eyes (feet planted, weight reads, no sliding). Second test: transfer one animation between two of our puppets and clean it in the Graph Editor; gate by own eyes (motion holds, no breakage).
- Licence: Blender is GPL. Picaut's free rigs/tutorials are free to use (check the licence on the download page and log it). His paid courses are commercial — owner decision.

## Wire-up #2b — Non-curve hair technique (Video 4) — FREE, DO NOW (technique)
- Access: Blender only, no sign-in, no cost. Video: https://youtube.com/shorts/ywGAA1PRYcs
- Exact steps: build anime hair as mesh cards — shaped mesh planes/strands (Solidify modifier for thickness), built up in layers from the bottom, smaller shapes for detail + bangs, an extra layer for thickness. This is the standard non-curve alternative to the Path+Circle curve method (Path controls the strand, Circle sets the profile, Alt+S tapers, Ctrl+T twists).
- Concrete first test: build one Tammy hair piece (or one Valerie afro lock) by the mesh-card method and the same piece by the curve method on the same head; compare by own eyes (shape, volume, layering, no deformation when posed). Keep the method that wins for that hair type; the creator uses both, and so should we.
- Licence: Blender is GPL. No asset purchase.

## Wire-up #3 — Substance Painter 3D texturing (Video 2) — PAID, BLOCKED ON OWNER DECISION
- Access: Adobe Substance 3D Painter (adobe.com/products/substance3d-painter.html) or Steam (Painter 2026). Installed via Creative Cloud desktop app (subscription) or Steam (perpetual).
- Cost (verified 2026-11-12): Texturing plan US$24.99/mo (or $249.88/yr prepaid); Substance 3D Collection US$59.99/mo; Steam perpetual Painter 2026 US$199.99 (feature updates until March 2027, no Assets library or generative AI features). 30-day free trial of the Collection NEEDS an Adobe account AND payment details — billing starts day 31 unless cancelled.
- BLOCKED: do NOT start the trial without the owner's explicit say — the trial needs a card on file (hard stop on card). Do NOT buy the Steam perpetual without his decision. This is an owner call: $24.99/mo vs $199.99 one-time vs skip.
- No API key. (Adobe account sign-in would be via the browser task if he approves.)
- Exact steps IF he approves: (1) pick the route (Texturing plan monthly, or Steam perpetual); (2) install Painter; (3) texture one EP01 background prop / Quezada room element in Painter (smart materials + masks), export the maps, bring them into Blender, render, gate by own eyes vs. the PR #25 plates.
- Free alternative (do this now, no approval needed): Krita (already in the toolchain) for 2D texturing + Material Maker (free on itch.io, US$14.99 on Steam) for procedural tileables/trim sheets. Concrete first test (no-cost): build one EP01 background prop in Blender in the Shinkai style (model → light → composite) using Krita textures, render, gate by own eyes vs. the PR #25 v002 plates.
- Licence: Adobe commercial (subscription/perpetual). Log licence + source honestly if pulled in. The owner's rule allows licensed tools in the private repo — the blocker here is COST/card, not licence.

---

## Hype / fake / not-usable — plain callouts
- Video 3 (Kumo): IDENTIFIED 20:15 CT (see Video 3 above). It is real and it is the face/cel-shading method now in use on the Tammy rig.
- Video 2 (Shinkai scenes): REAL workflow, but it is a SHOWCASE, not a tutorial. Do not treat it as a step-by-step guide. The tools are real; the "how" is not in the short.
- Video 5 (Picaut): REAL creator, REAL teachings — but the exact topic of THIS short is unconfirmed (title empty). Do not attribute the walk-cycle or transfer content to this specific short; attribute it to Picaut's verified teachings.
- Video 4 (hair): REAL short, but the exact technique is unconfirmed from the page text. "Mesh hair cards" is the most likely candidate, not a verified fact about the short.
- Substance Painter: REAL and industry-standard, but it is NOT free and the trial needs a card. Do not present it as a free pull-in.
- None of these 5 videos is about OpenArt, Gemini, or AI image generation. They are all Blender 3D (modeling, scenes, hair, rigging/animation). They strengthen the 3D side of the studio; they do not replace or duplicate the generative image routes.

## Studio mapping summary
| Video | Stage | Gap it closes | Overlaps existing? |
|---|---|---|---|
| 1 Shonzo modeling | 3D modeling / rigging | Anime head + base body + hair method from reference; hair-deformation + bumpy-surface fixes | No — adds method to the Blender core |
| 2 Shinkai scenes | Backgrounds / 3D scenes / texturing | Shinkai-style scene pipeline (model → texture → light → composite); Substance Painter as 3D texturing upgrade | Blender core: no. Substance Painter: new. Photoshop: skip (Krita/Natron cover it) |
| 3 Kumo anime girl | 3D modeling / rigging + cel-shading | Face construction (12-vertex eye circle, sphere eyeball, Slide Relax) + hair strands (curve → mesh) + Solidify outline + painted shadows/highlights | No — adds the cel-shading finish standard |
| 4 hair method | Hair / rigging (technique) | Non-curve mesh hair alternative for anime hair | No — complements the curve method |
| 5 Picaut | Rigging / animation | Walk-cycle method, animation transfer + Graph Editor cleanup, free rigs | No — adds method + rigs to the Blender core |

## Status — what is actually being applied (2026-11-11 21:51 CT)
- Tammy rig hair/face redo (PR #9, lane 3d0b826f, RUNNING): following the Kumo method step by step (K01–K16+), with a render after every step in designs/tutorial-steps/ (step-01 through step-k14+), each gated by own-eyes PASS. Shonzo steps 01–08 done first. This is the owner's tutorial method in action, and it is working — the face is slimmer (V4-like), the jaw tapers, the eyes sit right, the hair cap holds volume, the back strands are staggered, the base colors match V4, the outline is continuous, the eyes/lashes match V4.
- Janae redo + Nightwolf braid lanes: spawned to apply the same methods (Shonzo head/base-body + hair-deformation fix). Record their results here when they land.
- CUT 000A douga lane (2D storyboard fill-in): RUNNING in parallel — the 2D + 3D tandem. The 2D lane fills in the storyboard scenes; these 3D lanes build/upgrade the character models at the same time.
- Substance Painter: still BLOCKED on the owner's decision ($24.99/mo vs $199.99 one-time vs skip). No trial, no card, until he says so.
- The Kumo project file (Gumroad) and the Shonzo Booth model are PAID assets — do NOT buy them; we build our own.
