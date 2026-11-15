# SATSUEI STUDY — how real studios composite, and the presets we build from it

Workdir: `~/workspace/_satsuei-presets-20261114/` · Branch: `tools/real-studios-deepdive`
(mhvnsnt/dream-girl). NO MERGE. PREP ONLY — satsuei is post-production;
production has not reached it yet. Do NOT composite any episode cut.
Do NOT touch the 3D room as a background. One-camera rule throughout.

Owner order 2026-11-14 ~15:27 CT: study how different anime production
studios do satsuei, get different presets and alignments set up. His words:
satsuei is the stacking of the effects, like the Godzilla effects. The v1
proof was wrong because the background, the angle, and the feeling/setting
did not match the book+hand — it was not the right angle of the table.

## 0. What satsuei is (the shared base every studio agrees on)

Satsuei (撮影, "photography") is the marriage of everything the other
departments made — animation, backgrounds, CG, effects — into the finished
picture, involving filtering to make it more harmonious. The name is inherited
from the cel era, when each frame was literally photographed with a rostrum
camera: cel layers stacked over a painted background, shot from above, one
frame at a time. [PROVEN — Sakugabooru glossary / ANN ending-credits guide.]

The classic stack, cel era to now, barely moved: BG at the bottom, character
cels above it in alphabetical layer order, foreground cel, then effects, then
the camera move (FIX / PAN / truck-in T.U. / truck-back T.B. / follow), then
the look. Digital satsuei keeps the same order and adds what film could not:
glow, grain, depth of field, chromatic aberration, light rays, weather.
[PROVEN — kanzenshuu.com Toei production guide; somon.neocities.org classic
process; ANN "Your Ultimate Guide to Anime Ending Credits: Part II".]

The one rule every good composite obeys, in every studio below: **the key
goal is striking the perfect balance in blending the characters with the
background.** Animation is slightly filtered to blur the lines between two
different pieces of art. An insufficient job leaves a picture where nothing
feels like it belongs to the same world — live-action green-screen gone wrong
— while overdoing it destroys the lineart. [PROVEN — ANN ending-credits
guide.] Compositors also do not always decide alone: they often receive
instructions from the animators — if motion was drawn with the idea that
blur gets applied for a few frames, photography finishes what the animator
intended. [PROVEN — same.]

The ComixWave summary from SAC 2025 says it shortest: "Today's satsuei is
basically Photoshop for animation" — sea reflections, lens flares, falling
snow, small touches that make the world feel alive without distracting from
the story. Lighting, texture, and perspective unify character and environment
into one cohesive frame. [PROVEN — dailyguardian.ae, SAC 2025, ComixWave:
Ryosuke Tsuda, Tomomi Kimpara, Tsuyoshi Nishimura.]

## 1. The base this study builds on (already in the deep-dive)

`docs/production/STUDIO-DEEP-DIVE.md` §§2–4 already proves the studio-level
facts this study takes as given and does not re-derive: Orange's 2D-guide +
face-correction + 12fps drop rule; MAPPA's ~10 parallel lines and 160+ CG
staff; Ufotable's in-house Digital Department and visible 3D; Ghibli's
paper + OpenToonz; Trigger's sensatsu-as-insurance; KyoAni's salaried staff
+ training school; Wit's makeup animation on FEW cuts only; Bones'
sub-studios A–F and After Effects composite. Sources for those: the
deep-dive §9 + `docs/research/real-studios/UZUMAKI-AND-OTHERS.md`.

What this study adds is the **satsuei/compositing specifics per studio**:
grade, glow/bloom, grain, light direction and shadows, depth/multiplane,
camera moves, effect layering (the "Godzilla effects" stacking), and how
each studio matches a key to its background (angle, perspective, light,
mood/setting). Each claim is tagged PROVEN (seen in their work or docs) or
INFERRED (our read of the visible look — a starting point, not a fact).

## 2. Per-studio satsuei

### 2.1 Orange — the 2D-read CG composite

- **Grade:** naturalistic, slightly warm; colours held close to the 2D
  reference so the CG reads as drawn, not rendered. [INFERRED from Beastars /
  Land of the Lustrous frames; the grade serves the 2D-read, it does not
  announce itself.]
- **Glow/bloom:** restrained; glow is used on gem light (Lustrous) and eye
  shine, never as a wash over the frame. [INFERRED.]
- **Grain:** light, even; the "boiling line" feel comes from hand-corrected
  outlines, not from grain. [INFERRED.]
- **Light direction and shadows:** flat cel shadow shapes — one clean shadow
  shape per face/body, normals pushed so a curved surface takes flat light
  instead of a soft gradient. [PROVEN — gianlucascattarella.it, Class
  Creatives / Hobbes Sakuga breakdown; slashfilm.com Trigun Stampede piece.]
- **Depth/multiplane:** real 3D camera — the camera moves the way a live
  camera would, including moves impossible in 2D. [PROVEN — slashfilm.com.]
- **Camera moves:** variable frame rate is the signature move: CG rendered
  on twos/threes (12/8 fps) so motion steps like drawings; pans and trucks
  keep the stepped feel. [PROVEN — same sources; deep-dive §2.6.]
- **Effect layering:** 2D supplements 3D — close-ups that need nuance are
  actually 2D drawings; expressions are aided or replaced by 2D; 200+ cuts
  of the Antarcticite scene were drawn by Norio Matsumoto. FX (gem shatter,
  hair light) are CG-native but corrected by 2D hands. [PROVEN —
  slashfilm.com.]
- **Key-to-BG match:** the 2D guide drawing IS the match — 2D animators draw
  guide animation for the CG animators to match, and correct faces after the
  first pass, per shot, per camera angle. The model that shipped in episode
  four is not quite the model that shipped in episode two. [PROVEN —
  gianlucascattarella.it.]
- **What we take:** the face-correction loop (already in the template) and
  the stepped-frame-rate rule; the preset keeps shadows FLAT and glow LOW.
- **Do NOT copy:** the per-shot rebuild cost — Orange spends the CG saving
  back shot by shot; we cannot afford that on every cut.

### 2.2 MAPPA — the cinematic hybrid composite

- **Grade:** high-contrast post-processing; graded ambient shadows,
  expressive bloom highlights, cinematic colour correction. Jujutsu Kaisen
  leans desaturated-gritty with hot cursed-energy colour; Chainsaw Man leans
  grounded live-action cinematic pacing. No single monolithic MAPPA look —
  the director's fingerprint leads. [PROVEN — fiheroe.com "Inside MAPPA";
  INFERRED for the per-show grade reads.]
- **Glow/bloom:** expressive bloom on highlights (domain expansions, cursed
  energy); bloom is a storytelling device, not a default. [PROVEN —
  fiheroe.com.]
- **Grain:** present but subordinate to contrast; the frame reads clean and
  hard rather than film-soft. [INFERRED.]
- **Light direction and shadows:** complex composite lighting — domain
  expansions get their own lighting passes; light and shadow are baked in 3D
  to inform cel and texture painting. [PROVEN — fiheroe.com; vanas.ca
  "Inside MAPPA & Madhouse".]
- **Depth/multiplane:** 3D geometry embedded in layouts; cameras and lighting
  animated in 3D, then hand-refined frame by frame to preserve 2D
  expressiveness. [PROVEN — vanas.ca.]
- **Camera moves:** the virtual camera as a physical handheld lens — dynamic
  rotational layouts, wide-angle distortion, continuous physical weight in
  hand-to-hand timing rather than speed lines. [PROVEN — fiheroe.com.]
- **Effect layering:** 3D assets for intricate layout passes, mechanical
  units, crowd manoeuvres; hand-painted overlays and texture maps remove the
  clinical feel of raw CG; effects are choreographed with the key animation,
  not laid over it. [PROVEN — fiheroe.com; vanas.ca.]
- **Key-to-BG match:** backgrounds blend digital photogrammetry with
  hand-painted texture overlays and lived-in environmental wear — the BG is
  built to the same grit level as the key. [PROVEN — fiheroe.com.]
- **What we take:** the handheld-camera language for action cuts, and the
  "bake light in 3D, paint over it in 2D" discipline for any cut that uses
  a 3D underlay.
- **Do NOT copy:** the crunch and the volume model (10 parallel lines, 160+
  CG staff) — the composite is portable, the schedule pressure is not.

### 2.3 Ufotable — satsuei as cinematography

- **Grade:** deep, saturated, cinematic; the signature "Type-Moon Blue" sky
  is a colour-design motif pulled out in compositing, not in the paint.
  [PROVEN — omonomono.com, Fate/Zero digital composition, Terao interview
  via Mynavi.]
- **Glow/bloom:** heavy and deliberate — bloom, after-effects, and glowing
  breathing techniques are the visible style, not a subtle finish. "It's hard
  to watch Demon Slayer and not notice compositing for some of the action
  shots with insane 3D, bloom, and after-effects. But that's a style choice
  they get away with." [PROVEN — gizmodo.com, Powerhouse Animation interview
  (Deats brothers + David Howe).]
- **Grain:** fine; the frame stays clean so the glow and particle layers read.
  [INFERRED.]
- **Light direction and shadows:** volumetric illumination and haze — lantern
  glow scatters through dust and fog, light obeys inverse-square falloff;
  sword strikes cast dynamic colour bounce onto skin, hair, and clothing.
  [PROVEN — fiheroe.com "Ufotable Studio 2026"; brandefy.com.]
- **Depth/multiplane:** complete 3D environments mapped with hand-painted
  textures; sweeping, spiralling rotational camera manoeuvres through fully
  dimensional space; depth of field and atmospheric layers as standard.
  [PROVEN — fiheroe.com; brandefy.com.]
- **Camera moves:** dynamic 3D camera paths are the house move — the camera
  is a character. [PROVEN — brandefy.com; scholarblogs.emory.edu.]
- **Effect layering:** the "Godzilla effects" stack at its fullest — fluid
  turbulence, flame dissipation, volumetric sparks, particle physics, all
  calculated, then layered; effects are designed as integral components of
  the movement, synchronised with the key animation, not added
  post-animation. "Fire, water, wind, and blood are not added
  post-animation — they are designed as integral components of the movement
  itself." [PROVEN — alibaba.com product-insights piece (Ufotable workflow
  summary); fiheroe.com.]
- **Key-to-BG match:** the Digital Department (headed by visual director
  Yuichi Terao) treats every shot like a live-action film crew treats a
  shot — lighting effects, atmospheric layers, and depth of field adjusted
  until 2D and 3D read as one image. Fate/Zero is "not a sakuga anime, but
  a satsuei anime" — the photography director is the secret star.
  [PROVEN — brandefy.com; omonomono.com.]
- **What we take:** the stack discipline — effects as layers with their own
  light, each one earning its place; and the rule that the composite is
  where the shot becomes cinema, not where it gets "finished".
- **Do NOT copy:** the scale (a permanent in-house digital department
  training specialists in fluid simulation and ray-traced lighting) or the
  bloom level as a default — Ufotable's heavy bloom is a style choice for
  action spectacle; on a diary-pink quiet cut it would drown the lineart.

### 2.4 Ghibli — the invisible composite

- **Grade:** naturalistic, muted saturation, warm paper tones; colour
  design is done in the paint and the palette, not pushed in the grade.
  Backgrounds are poster colour / opaque gouache (Nicker Poster Color) on
  heavy board — translucent wash first, then opaque layering — so the grade
  must not fight the paint. [PROVEN — fiheroe.com "Studio Ghibli Art
  Techniques"; animepapa.com Ghibli background art.]
- **Glow/bloom:** almost none; light is painted, not added. Where a glow
  exists (sun on water, a spirit's light) it is a painted effect, held
  inside the drawing. [INFERRED from the films' visible look.]
- **Grain:** paper texture and pencil grain are PRESERVED — every graphite
  stroke kept through scanning (GTS scanner) and digital ink-and-paint.
  The grain is the drawing's own, not an added filter. [PROVEN —
  hackernoon.com OpenToonz piece; fiheroe.com.]
- **Light direction and shadows:** painted light with atmospheric falloff —
  softening contrast and hue saturation over distant ridges to mimic
  humidity and light falloff; shadows are colour, not black. [PROVEN —
  fiheroe.com.]
- **Depth/multiplane:** the classic multiplane feel done digitally —
  sweeping camera moves across painted backgrounds, layers sliding at
  different rates to set the world in motion. OpenToonz's FX Schematic is
  a node compositor: Xsheet columns through blurs, glows, light rays,
  colour corrections, distortions, blending modes. [PROVEN — vectree.io
  Toonz schematic; hackernoon.com.]
- **Camera moves:** slow, held, observational — long pans across a painted
  world, holds that let the BG breathe. The camera rarely shows off.
  [INFERRED from the films.]
- **Effect layering:** minimal and practical — new FX nodes (GlareFx,
  FloorBumpFx, FlowFx) were developed for The Boy and the Heron and shipped
  back into OpenToonz v1.7; effects serve the painting, never the reverse.
  [PROVEN — hackernoon.com.]
- **Key-to-BG match:** the match is made BEFORE satsuei — the BG is painted
  as a standalone work of art to the layout, and the character is coloured
  to sit in that light (separate day/night/sunset palettes, swapped by
  style). If the key and the BG disagree, the fix is in the paint, not in
  the composite. [PROVEN — vectree.io; fiheroe.com.]
- **What we take:** the discipline that the grade must never fight the
  paint; the palette-swap method (one palette per lighting condition);
  the slow-camera language for quiet diary cuts.
- **Do NOT copy:** the 7-year no-deadline schedule (deep-dive §4.3 already
  says this).

### 2.5 Trigger — the graphic composite

- **Grade:** posterised, flat-tinted, midtones eliminated — characters forced
  into dramatic contrast with their backgrounds; colour as a weapon.
  Promare's identity is a searing triangle (cyan, magenta, brilliant
  yellow) with black as a cutting tool; Kill la Kill runs strong saturated
  reds against desaturated palettes. [PROVEN — animepapa.com Trigger
  techniques; canmom.art Animation Night 19.]
- **Glow/bloom:** hard-edged glow — Burnish flames are radioactive magenta
  that glows against deep blue; glow is a shape, not a haze. [PROVEN —
  animepapa.com.]
- **Grain:** none added; the texture is brush and ink — thick impasto-like
  brush strokes layered over cell-shaded CG mecha, ink splatter, calligraphic
  afterimages. [PROVEN — animepapa.com.]
- **Light direction and shadows:** blocky cel shading, simplified and
  exaggerated — Kanada-school shiny speculars, big held poses, flat shadow
  shapes pushed to graphic extremes. [PROVEN — canmom.art; animetudes.com
  Imaishi spotlight.]
- **Depth/multiplane:** geometric deconstruction — the BG or the character
  splits into angular shards, bold speedlines, hard-edge polygons; depth is
  declared graphically rather than simulated. [PROVEN — animepapa.com.]
- **Camera moves:** breakneck, long-take action — Promare holds action
  scenes a minute or longer without a cut, CG letting the camera run;
  cheap scenes are pushed into extreme dramatic compositions and lens
  flares, sakuga dropped where it counts. [PROVEN — anigamers.com Promare
  interview (Imaishi, Koyama, Wakabayashi); canmom.art.]
- **Effect layering:** FX animators draw sweeping flame smears, coloured
  glints, gouache-like splatters mapped onto 3D surfaces; 2D and 3D are
  unified by FLAT colour in both — "it fixes the common problem in anime
  where the 2D and 3D stylization doesn't match" — deliberate since Panty &
  Stocking. 3D by Sanzigen (with Khara and others on sections); long
  previz passes. [PROVEN — anigamers.com; animepapa.com.]
- **Key-to-BG match:** match by FLATTENING — both key and BG are reduced to
  the same flat-colour language, so nothing can float. The match is a
  style decision, not a lighting calculation. [PROVEN — anigamers.com.]
- **What we take:** the flat-colour unification trick for any cut mixing 2D
  keys with a built element; the "cheap scenes pushed extreme" economy.
- **Do NOT copy:** the saturation as a default — Trigger's palette is a
  weapon for spectacle; on a diary-pink intimate cut it would shout over
  the acting.

### 2.6 Kyoto Animation — the photographic composite

- **Grade:** detailed shadows and highlights, natural feel over 4K intensity;
  colour grading in DaVinci Resolve; HDR upconversion (2K SDR → 4K HDR)
  done to keep the SAME feel as the HD original — "we wanted to do what we
  could to avoid harming it in any way" and "avoided overemphasizing the
  outlines and overdoing the 4K look". Coloured outlines as a stylistic
  technique. [PROVEN — EIZO / Q-TEC case study, interview with director
  Taichi Ishidate and colourist Makoto Imazuka, Dec 2020.]
- **Glow/bloom:** soft, restrained — highlights tweaked slightly (dim city
  lights, sparkling sun on the sea); bloom serves the light source, never
  the frame. [PROVEN — same EIZO interview.]
- **Grain:** none added; the finish is clean and smooth-gradated, with crisp
  blacks and dark gradations checked on a reference master monitor.
  [PROVEN — same.]
- **Light direction and shadows:** shadows are a MAJOR element — Violet
  Evergarden: The Movie is lit by candlelight and natural light, many dark
  scenes; the grade is built around how the shadows look, not the
  highlights. [PROVEN — same EIZO interview.]
- **Depth/multiplane:** photographic depth of field and detailed background
  art painted in-house (all BGs painted at KyoAni and subsidiaries);
  backgrounds so detailed the viewer feels "only experiencing one of the
  many stories going on in this world". [PROVEN — blog.sakugabooru.com,
  Violet Evergarden Production Notes 3.]
- **Camera moves:** restrained, motivated — the camera serves the acting;
  the studio's salaried, trained staff hold one house standard, so a cut's
  drawings are consistent because the people are consistent. [PROVEN —
  deep-dive §4.5; INFERRED for camera restraint from the work.]
- **Effect layering:** special effects (Rina Miura on the Violet Evergarden
  CM) are a credited department, applied sparingly on top of an already
  complete image; the photography director (Kohei Funamoto on the CM) owns
  the final blend. [PROVEN — ANN news, 2016-05-27.]
- **Key-to-BG match:** the BG is painted to the layout at the same house
  standard as the key, by the same trained staff; the match is
  organisational — one standard, one pair of eyes — before it is technical.
  [INFERRED from the proven school + salaried model, deep-dive §4.5.]
- **What we take:** the "grade must not harm the art" rule; shadows-first
  thinking for dark/night cuts; the house-standard discipline (our settei +
  template ARE the training school).
- **Do NOT copy:** nothing — the model is sound; only its employment form
  is out of reach (deep-dive §4.5).

### 2.7 Wit Studio — the detail-spike composite

- **Grade:** naturalistic with hard contrast in action; Attack on Titan's
  grade lets the 3D manoeuvre-gear scenes read as physical space, not as
  drawings pasted on a BG. [INFERRED from the visible work.]
- **Glow/bloom:** restrained; the spectacle comes from the camera and the
  drawing, not from glow. [INFERRED.]
- **Grain:** light; the frame stays clean so the makeup detail reads.
  [INFERRED.]
- **Light direction and shadows:** dramatic, directional — long-take action
  with complicated camera work; light follows the 3D environment the
  characters move through. [PROVEN — ANN "Behind the Action Animation of
  Kabaneri and Attack on Titan"; en.namu.wiki WIT STUDIO.]
- **Depth/multiplane:** the signature — 3D camera and 3D backgrounds that the
  2D characters constantly interact with; action animators draw rough key
  animation to GUIDE the 3D animators (e.g. Ebara's ep 11 roughs, drawing
  the main objects in the shot as well as the characters). [PROVEN — ANN
  interest piece, 2018-03-06.]
- **Camera moves:** long takes, high-speed movement, complicated rotational
  camera work — "the animators at the company are good at drawing
  rotations, so we use a lot of long-take action scenes with complicated
  camera work." [PROVEN — en.namu.wiki WIT STUDIO.]
- **Effect layering:** MAKEUP ANIMATION — a select group of digital artists
  steps in AT the in-betweening stage (not after colour) to give the
  animation extra detail and illustration qualities that were not originally
  present; applied to a VERY SMALL number of cuts, so a handful of scenes
  are simply much better than the rest. In AoT S2 it returned as "Special
  Effects for Living Beings" (生類視覚効果), led by Chie Yamazaki, to make
  the titans feel more organic. [PROVEN — blog.sakugabooru.com, AoT S2
  Production Notes 1-2; ANN staff-changeover feature.]
- **Key-to-BG match:** the match is drawn twice — once in the 2D rough that
  guides the 3D, once in the makeup pass that re-illustrates the key inside
  the 3D space. The 2D key is never expected to match a 3D BG on its own.
  [INFERRED from the proven rough-guides-3D practice.]
- **What we take:** the one-detail-spike-cut-per-sequence rule (already in
  the template, §7.7.8) and the "rough guides the build" order.
- **Do NOT copy:** the idea that every cut gets the makeup pass — that is
  the opposite of what Wit does (deep-dive §4.6).

### 2.8 Bones — the After Effects house composite

- **Grade:** warm, punchy, consistent across sub-studios — one composite
  standard (After Effects) shared by studios A–F, each with its own visual
  identity per project. [PROVEN — deep-dive §4.7; screenrant.com Bones
  divisions piece.]
- **Glow/bloom:** digital glow on impact — Yutaka Nakamura's pencil-drawn
  debris and speed lines are enhanced with digital glow effects; sparks,
  energy auras, environmental destruction layered in After Effects.
  [PROVEN — animepapa.com Bones piece.]
- **Grain:** light; the finish is clean so the hand-drawn debris reads.
  [INFERRED.]
- **Light direction and shadows:** lighting and shadows added at the merge —
  backgrounds (painted digitally or built in 3D) are merged with characters,
  then light/shadow passes, then particle effects, then grade, depth of
  field, and final flourishes. [PROVEN — animepapa.com.]
- **Depth/multiplane:** simulated lens characteristics — the composited
  footage gets depth-of-field adjustments so the digital camera reads as a
  real lens; the All Might vs All For One fight runs a 3D background
  rotating around the combatants. [PROVEN — animepapa.com.]
- **Camera moves:** dynamic digital camera movements that swoop through
  scenes; smear frames and impact bursts carry the motion, the camera
  carries the space. [PROVEN — animepapa.com.]
- **Effect layering:** the stack is explicit and ordered — clean frames →
  digital colour → BG merge → lighting/shadows → particles (After Effects)
  → grade → depth of field → final flourishes. Effects are layered to
  ELEVATE the hand-drawn work, not replace it. [PROVEN — animepapa.com.]
- **Key-to-BG match:** the sub-studio model — one team owns the whole cut
  (drawing through composite) under one composite standard, so the key and
  the BG are never strangers. Our lanes map to this: one lane = one
  sub-studio, with its own checkpoint. [PROVEN structure — deep-dive §4.7;
  match method INFERRED.]
- **What we take:** the explicit ordered stack as our default stack order
  (it is the same order as the satsuei template, §7.4); the one-team-per-cut
  ownership.
- **Do NOT copy:** After Effects itself (paid, subscription, no Linux build
  verified — RECORD ONLY, FREE-TOOLS.md §1.1). Our composite standard is
  Blender Compositor + VSE, per the template.

### 2.9 Toei — the classic pipeline composite (the baseline)

- **Grade:** bright, saturated, broadcast-stable — the long-running TV
  pipeline grade: colours must survive broadcast, repeat across hundreds of
  episodes, and read on small screens. [INFERRED from the visible work and
  the pipeline's constraints.]
- **Glow/bloom:** minimal in TV; effects are drawn (speed lines, impact
  stars) rather than composited. [INFERRED.]
- **Grain:** none added; the cel-era grain was the film stock, the digital
  era is clean. [INFERRED.]
- **Light direction and shadows:** painted into the BG and the cel shadows;
  the photography step adds almost no light of its own — the shot's light
  is decided at layout and BG paint. [INFERRED from the classic process
  below.]
- **Depth/multiplane:** the ORIGINAL multiplane — the rostrum camera with a
  shooting stand, camera moving up/down (T.U./T.B.), multi-plane rigs built
  in front of the lens for deep perspective and foreground out-of-focus,
  gondola photography for truck moves where the cel-to-camera distance must
  not change. Lighting on the shooting table at ~45° so no shadows fall on
  the glass holding the cel. [PROVEN — antifantasy2.blog01.linkclub.jp,
  Katsuhisa Yamada memoir: Shooting 2 (Toei Douga practice).]
- **Camera moves:** FIX, PAN, Follow, T.U., T.B. — the whole vocabulary
  comes from the rostrum stand; the timesheet (6-second sheet in the Tiger
  Mask era) drives the cel serving, frame by frame. [PROVEN — same memoir;
  kanzenshuu.com Toei guide.]
- **Effect layering:** the classic order — layout → key → douga → shiage →
  BG paint (in parallel) → satsuei (assemble + effects) → edit. The comp
  artist assembles all the animation and the background together and applies
  additional effects; in the cel era this was a camera photographing the
  stack from above. [PROVEN — somon.neocities.org; kanzenshuu.com.]
- **Key-to-BG match:** the layout IS the match — the key animator's layout
  sketch frames the shot, the BG is painted from that layout, the
  photographer frames the shot according to the layout, and cels are layered
  in alphabetical order. If the layout is right, the composite cannot be
  wrong. [PROVEN — kanzenshuu.com.]
- **What we take:** the baseline itself — the stack order, the timesheet as
  the sync document, the layout as the match contract. Every other studio
  in this study is a variation on this pipeline.
- **Do NOT copy:** nothing — this is the floor, not a style.

### 2.10 Madhouse — the painterly composite

- **Grade:** painterly, composed, colour-theory-led — layered painting
  techniques, subtle texture variation, careful colour theory to guide the
  viewer's eye and to suggest time, memory, and emotion. Frieren's
  background art "reads like living concept paintings". [PROVEN — vanas.ca,
  "Inside MAPPA & Madhouse".]
- **Glow/bloom:** soft and motivated — light is part of the painting, not a
  filter on top of it. [INFERRED from Frieren's visible look.]
- **Grain:** painterly texture — subtle texture variation is the grain;
  nothing uniform or digital-feeling. [PROVEN for texture variation —
  vanas.ca; grain read INFERRED.]
- **Light direction and shadows:** meticulously composed mise-en-scène —
  light is placed the way a painter places it, to lead the eye; time of
  day and memory are carried by the grade. [PROVEN — vanas.ca.]
- **Depth/multiplane:** deep, layered backgrounds with atmospheric
  perspective; depth comes from the painting, not from a camera move.
  [INFERRED from Frieren's visible look.]
- **Camera moves:** restrained, composed — the frame is a painting first,
  the camera second. [INFERRED.]
- **Effect layering:** layered painting techniques — the "effects" are paint
  layers, built up like the Ghibli poster-colour method but with a
  contemporary digital finish. [PROVEN for layered painting — vanas.ca;
  layering mechanics INFERRED.]
- **Key-to-BG match:** the BG leads — the character is coloured and lit to
  sit inside a painting that already knows its time, weather, and mood.
  [INFERRED.]
- **What we take:** the colour-theory-first grade for memory/flashback and
  landscape cuts; the "BG leads" order for any cut where the place matters
  more than the action.
- **Do NOT copy:** nothing flagged — the risk is only that painterly
  backgrounds take painterly time.

## 3. What the ten studios agree on (the preset rules)

1. **The stack order is the same everywhere:** BG → character layers →
   foreground → FX → camera moves → the look (glow, grade, grain). Bones
   states it explicitly; Toei proves it is the original; Ufotable, MAPPA,
   and Wit all run it. Our template already uses this order (§7.4).
2. **The grade must not fight the paint.** Ghibli and KyoAni both say it in
   different words: the composite serves the drawing. If the grade is the
   first thing you notice, the composite failed.
3. **Glow is a light source, not a wash.** Every studio that uses heavy
   bloom (Ufotable, Trigger) ties it to a light or an effect in the shot.
   Glow with no source is fog.
4. **The key-to-BG match is made BEFORE satsuei** — at layout (Toei), in
   the 2D guide (Orange, Wit), in the paint (Ghibli, Madhouse), or by
   flattening both to one language (Trigger). Satsuei cannot fix a wrong
   angle. That is the v1 lesson, and it is why the alignment templates in
   `alignment/` exist: the match sheet must be filled in BEFORE any
   compositing starts.
5. **Effects are layered with their own light** ("Godzilla effects" —
   owner words). Ufotable choreographs each effect with the movement; Bones
   orders them explicitly; MAPPA bakes light into the layout. A flat overlay
   is not a stack.
6. **One camera per shot.** Every studio's composite assumes one camera,
   one angle, one light per shot — the multiplane rig, the rostrum stand,
   and the digital camera all enforce it. Our ONE-CAMERA RULE is the same
   rule, written down.

## 4. Sources

- STUDIO-DEEP-DIVE.md §§2–4, §7, §9 (base studio facts + sources).
- kanzenshuu.com — "Animation Production Guide | The Animation Process"
  (Toei, cel → digital). https://www.kanzenshuu.com/animation-production/process/
- somon.neocities.org — classic anime production steps.
  https://somon.neocities.org/anime_guide/general_process
- antifantasy2.blog01.linkclub.jp — Katsuhisa Yamada memoir: Shooting 2
  (Toei Douga rostrum/multiplane practice).
  http://antifantasy2.blog01.linkclub.jp/index.php?blogid=1214&archive=2025-05-31
- animenewsnetwork.com — "Your Ultimate Guide to Anime Ending Credits:
  Part II" (satsuei definition, blend rule).
  http://www.animenewsnetwork.com/feature/2016-03-31/.100499
- blog.sakugabooru.com — glossary: Photography (satsuei); "Attack on Titan
  Season 2 – Production Notes 1-2" (Wit makeup animation);
  "Violet Evergarden Production Notes 3" (KyoAni BGs).
  https://blog.sakugabooru.com/2017/04/13/attack-on-titan-season-2-production-notes-1-2/
  https://blog.sakugabooru.com/2018/01/28/violet-evergarden-production-notes-3/
- gizmodo.com — Powerhouse Animation interview (Castlevania; Ufotable
  compositing, After Effects standardisation).
  https://gizmodo.com/netflix-animation-anime-interview-power-house-sam-deats-adam-deats-david-how-2000517324
- brandefy.com — "Ufotable's Anime Video Production on Demon Slayer".
  https://brandefy.com/ufotable-anime-video-production-demon-slayer/
- fiheroe.com — "Ufotable Studio 2026"; "Inside MAPPA Studio".
  https://www.fiheroe.com/blogs/anime-drawing-all-things-animation/ufotable-in-2026-the-studio-that-turned-tv-anime-into-cinema
  https://www.fiheroe.com/blogs/anime-drawing-all-things-animation/inside-mappa-the-studio-rewriting-the-rules-of-anime-production
- omonomono.com — "Digital Composition, Fate/Zero" (Terao, Type-Moon Blue).
  https://omonomono.com/2012/05/30/digital-composition-fatezero/
- gianlucascattarella.it — "Studio Orange: 3D models bent to look
  hand-drawn" (Class Creatives / Hobbes Sakuga breakdown).
  https://www.gianlucascattarella.it/blog/studio-orange-3d-anime-2d-look/
- slashfilm.com — "How 3D Anime Specialists Studio Orange Created The
  World Of Trigun Stampede". https://www.slashfilm.com/1184803/how-3d-anime-specialists-studio-orange-created-the-world-of-trigun-stampede/
- scrmbl.com — "Interview with the creators behind the BEASTARS anime".
  https://scrmbl.com/post/studio-orange-beastars-interview
- hackernoon.com — "OpenToonz Does What Adobe Animate Can't".
  https://hackernoon.com/opentoonz-does-what-adobe-animate-cant-power-a-studio-ghibli-film
- vectree.io — "Toonz" schematic (FX Schematic compositor).
  https://vectree.io/pdf/c/toonz
- fiheroe.com — "Studio Ghibli Art Techniques".
  https://www.fiheroe.com/blogs/anime-drawing-all-things-animation/studio-ghiblis-art-techniques-the-craft-behind-the-magic
- animepapa.com — Ghibli background art; Trigger techniques; Bones hybrid.
  https://animepapa.com/article/exploring-the-use-of-traditional-japanese-art-techniques-in-studio-ghiblis-background-art/
  https://animepapa.com/article/the-unique-animation-techniques-of-trigger-studio-in-promare-and-kill-la-kill/
  https://animepapa.com/article/how-bones-blends-traditional-and-digital-animation-for-modern-hits/
- eizoglobal.com — Q-TEC / EIZO case study: Violet Evergarden: The Movie
  Dolby Cinema grade (Ishidate + Imazuka interview, Dec 2020).
  https://www.eizoglobal.com/solutions/casestudies/creative-work/qtec-kyoto-animation/index.html
- anigamers.com — "Creating the Kaleidoscopic Visual Style of PROMARE"
  (Imaishi / Koyama / Wakabayashi, Otakon 2019).
  https://anigamers.com/interviews/promare-creating-kaleidoscopic-visual-style-trigger-hiroyuki-imaishi-shigeto-koyama-hiromi-wakabayashi/
- canmom.art — "Animation Night 19 — Gotta Go Fast!" (Imaishi/Kanada).
  https://canmom.art/films/animation-night/19-gotta-go-fast
- animetudes.com — "Artist spotlight: Hiroyuki Imaishi".
  https://animetudes.com/2021/07/11/artist-spotlight-hiroyuki-imaishi/
- animenewsnetwork.com — "Behind the Action Animation of Kabaneri of the
  Iron Fortress and Attack on Titan"; "What Can We Expect From the Staff
  Changeover for Attack on Titan The Final Season?"; KyoAni Violet
  Evergarden announcement (2016-05-27, photography credits).
  https://www.animenewsnetwork.com/interest/2018-03-06/behind-the-action-animation-of-kabaneri-of-the-iron-fortress-and-attack-on-titan/.128546
  https://www.animenewsnetwork.com/feature/2020-11-25/what-can-we-expect-from-the-staff-changeover-for-attack-on-titan-the-final-season/.161044
- vanas.ca — "Inside MAPPA & Madhouse: Jujutsu Kaisen S3 and Frieren's
  New Standards in Animation". https://www.vanas.ca/en/blog/inside-mappa-madhouse-animation
- animesignal.com — "MAPPA Anime Business Profile".
  https://animesignal.com/insights/mappa-anime-business-profile
- dailyguardian.ae — "Top Japanese animation experts share secrets to
  seamless scene composition at SAC 2025" (ComixWave satsuei).
  https://dailyguardian.ae/top-japanese-animation-experts-share-secrets-to-seamless-scene-composition-at-sac-2025/
- catzye.com — "How Anime Fights to Hide (or Flaunt) Its Digital Divide".
  https://www.catzye.com/article/part-21-the-seam-between-worlds-how-anime-fights-to-hide-or-flaunt-its-digital-d
- alibaba.com — "Why Does Demon Slayer Animation Look So Fluid Compared
  To Other Series" (Ufotable workflow summary).
  https://www.alibaba.com/product-insights/why-does-demon-slayer-animation-look-so-fluid-compared-to-other-series.html
- screenrant.com — "Studio Bones' Secret Explained".
  https://screenrant.com/studio-bones-secret-explained-anime-my-hero-academia-look-so-different/
- en.namu.wiki — "WIT STUDIO". https://en.namu.wiki/w/WIT STUDIO
