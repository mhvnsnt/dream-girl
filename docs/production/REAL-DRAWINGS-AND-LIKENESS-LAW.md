# REAL DRAWINGS + LIKENESS LAW — Dream Girl (owner law, 2026-11-10 19:23 CST)

This file logs the owner's directive from the Dream Girl intro chat, 2026-11-10
19:23 CST, and wires it into the existing repo law. It does not replace the
BIBLE's LIKENESS LOCKDOWN / LIKENESS TIERS / ANCHORS sections — it enforces
them, and adds the drawings-per-second test those sections did not spell out.

## 1. What the owner said (verbatim, voice-typed)

> "actually do actual different drawings per second don't do crops and
> movements on a shit or do like bullshit amateur edits and say oh hey yeah
> this is 24 this is 36 drawings per second and then it's literally just
> little really small edits and movements happening and it's not even real
> drawings like bro you don't bullshit me like that bro and log that in the
> repo bro because this needs to be like a real show"

And on likeness, same turn (paraphrase — NOT a quote): wire up the likeness
tools so the character likeness levels / differentiation the owner already
laid down keep specific identity parts consistent through every drawing.

## 2. The REAL DRAWINGS test (binding on every animated cut)

A "drawing" counts ONLY when the character's line art itself is a different
drawing: a new key pose, a new head angle, a new eye state, a new mouth
shape, a redrawn limb, redrawn hair. Moving the same pixels does not make
a new drawing.

**BANNED — the crop-slide pattern (named failure, the "Grok pattern"):**
- Cropping one picture and sliding / zooming / panning / rotating it and
  calling the frame rate "drawings per second".
- Tiny edits — nudges, scale pulses, filter flicker, brightness wobble —
  presented as new drawings.
- Claiming "24 drawings per second" or "36 drawings per second" when the
  frames are near-identical transforms of one image. Frame rate is not
  drawings per second. 24 fps playback with 2 real drawings is 2 drawings
  per second, and it is logged as 2.
- A still image held with only camera movement (already banned by the
  BIBLE's Anime Production Standard — this law closes the loophole where
  the same trick is dressed up as puppet animation).

**What COUNTS as a new drawing (any one of these, visible in the frame):**
- A re-posed body (bones moved AND the piece art re-drawn or swapped for
  that pose — a rigid piece sliding on a bone alone does not count unless
  the eye / mouth / hair / line state also changes in that frame).
- An eye-state swap (open / half / blink / happy-arc) or a gaze change.
- A mouth-library swap (Preston Blair order, frames 1–10).
- A redrawn in-between: hair, limb, or torso lines actually re-drawn for
  the in-between frame (Grease Pencil redraw pass).
- A head-angle / view change to a separately drawn view set (FR / TQ / BK
  — views are built, never flipped).

**Gate (every cut ships with it, or the cut is rejected):**
- `DIFF-REPORT.md` in the cut folder: for every pair of consecutive unique
  drawings, the pixel-difference % in the character region AND the named
  change (pose / eyes / mouth / hair / head angle). A consecutive pair that
  differs only by a transform of the same pixels, or by background/camera
  alone, FAILS and gets a redrawn in-between.
- A contact sheet of the unique drawings, eye-checked: the differences
  must be visible, not 72 near-identical frames.
- The timesheet states the REAL count: unique drawings per second (on
  twos = 12, on threes = 8, on ones = 24), never the playback frame rate
  dressed up as the drawing count.

This binds puppet animation exactly as hard as it binds frame-by-frame:
the cutout puppet is the repo's allowed method (CHARACTER-RIG-STANDARD.md,
RIG-SYSTEM.md), but the puppet earns its drawing count the same way — with
swaps and redraws, not slides.

## 3. LIKENESS — wired up, not wished for (points at existing law)

The likeness system the owner already laid down lives in `docs/BIBLE.md`
and is NOT re-decided here — this section wires the tools to it:

- **Lock:** LIKENESS LOCKDOWN (face spec researched from real refs before
  any scene) + SKIN-TONE LOCK (skin tone is identity, never lightened) +
  BODY FIDELITY (draw the person's real build, never a slim generic body).
- **Tiers:** LIKENESS TIERS — DEFAULT likeness (locked starter) vs
  UPGRADED likeness (same anchors, same identity, second-version read).
  Art may drift inside a tier; identity and anchors NEVER move.
- **Anchors vs drift:** ANIME DRIFT vs ANCHORS — every character has
  ANCHORS (identity features that never change, in any episode, style
  push, or form) and a DRIFT ZONE (rendering, detail density, minor
  proportion wobble — fine, needs no correction). A drawing that breaks
  an anchor does not ship. Anchor lists per character are in the BIBLE
  (Tammy: warm brown skin; makeup system; soft oval face; cross tattoo;
  nose piercing; thick build — see `tammy-identity-anchors.png` in the
  intro work notes for the visual checklist).
- **Wire-up stack (statuses are honest, see WIRE-UP log):**
  - Personal LoRA v2 pipeline, BIBLE Phase 0–5 (curate photos → face
    spec → bootstrap portraits via ComfyUI img2img ~0.5 denoise +
    ControlNet + PuLID ~0.7, curate 15–25 → LoRA v2 kohya-ss rank
    24–32, LR 1e-4, 1200–1600 steps → settei from frozen LoRA + hand
    finish → per-shot LoRA @0.8 + control). Status: STAGED — not
    trained yet; needs Kaggle T4 + 15–25 approved portraits.
  - Adapters as bootstrap only, never the lock: PuLID 0.733 face-sim >
    InstantID 0.725 > IP-Adapter 0.619 (BIBLE figures). Licence flag:
    InsightFace-based adapters carry non-commercial terms — re-verify
    before any monetized release.
  - MiniMax H3 Image (ComfyUI, open weights, 6 steps, reference-image
    editing, native 16:9) as the reference-edit tool for settei and
    background plates. Status: LANDING IN PIECES — diffusion (w4a8, 12 GB)
    + VAE (1.1 GB) downloaded 2026-11-10; text encoder (qwen3.5 9b w4a8,
    7 GB) pending; GitHub release assets (1.9 GB pieces) + TerraBox in
    progress per the owner's 19:36 order. Full set (127 GB) and bf16 set
    (65 GB) stay fetch-direct-from-Hugging-Face — they do not fit this
    disk or any git host.
  - The intro puppet itself is a likeness lock in Blender: the Tammy
    puppet is built from locked settei v6, and every proof frame is
    checked against her anchor list before it ships. The 3D Tammy head
    v6 turntable (front/40/90/back + mouth + eye swaps) is PROVEN and
    likeness-checked — see §6.

## 4. What this changes in the work already running

- Intro cut 1 (Tammy, in progress): every on-twos unique frame must be a
  genuinely different drawing state (pose / eyes / mouth / hair / head
  angle), proven by DIFF-REPORT.md. Grayscale/posterize treatment of the
  cutout is a look, not a drawing — it never counts toward the count.
- Video research (in progress): videos teaching the banned crop-slide
  pattern are logged as DO-NOT-COPY with timestamps; videos teaching real
  redrawn in-betweens, real Grease Pencil frame-by-frame, or real puppet
  re-poses with swapped parts are the positive pattern.
- No cut ships on a claimed drawing count without the diff report and
  the contact sheet. "24 fps" in a filename or a message is a playback
  fact, never a drawing claim.

## 5. TECHNIQUE, NOT LOOK — the Ghibli rule (owner, 2026-11-10 19:29 CST)

Paraphrase — NOT a quote: with the Ghibli-style Blender build, do not make
it look like Ghibli. Use the STUFF Ghibli uses — the free and open-source
tools and techniques — and do that same thing in OUR art styles: our show
inspirations, our universe, our show languages.

What it means in practice:
- **Borrow the technique stack, all free / open source:** Blender (Line
  Art modifier outlines, Grease Pencil, Diffuse → Color Ramp cel shader,
  EEVEE, vertex colors), OpenToonz (Ghibli's Toonz, open-sourced — the
  exposure-sheet / timing pipeline already in the repo's production
  standards). Ghibli's watercolor backgrounds are hand-painted by artists,
  not a tool — there is no "Ghibli background tool" to wire up.
- **Never borrow the look:** no Ghibli colors, no Ghibli-style street,
  no Ghibli pastiche. The look is Dream Girl's own: pink diary packaging,
  Sailor Moon / Hello Kitty, Junji Ito detail in the lines, shonen engine
  (DBZ x Naruto x Sailor Moon x Yu Yu Hakusho x JoJo x MHA) in the flow.
- **The split is logged per cut:** technique source on one line, look
  source on the next, in the cut's TIMESHEET.md / NOTES.md — so nobody
  can mistake a borrowed tool for a borrowed style.
- This rule serves every show in the universe the same way (Dream Girl,
  Cape Jones, Western Heart): one shared free technique stack, each show
  keeping its own visual language.

## 6. SESSION LAWS ADDED 2026-11-10 19:42–20:04 CST (same chat, same owner)

### 6a. 3D-THAT-LOOKS-2D LAW (19:42)
Owner's words (verbatim): the flat Grease Pencil cutout test puppet is
"a cute little trick for a five year old", not anime. Characters must be
3D in 3D space but look 2D from every angle, like anime. A flat card
turning into a thin line edge-on is the failure mode — never ship it.
Cone controls stay; the ART becomes 3D toon mesh + Line Art outlines +
cel shader + EEVEE. Reference bar: Kumo Blender anime girl builds (a 3D
anime girl modeled in Blender, reading 2D from every angle) + Studio
Gosso 2D+3D hybrid. First proof: a 3D Tammy head turntable (front / 40° /
90° / back) + one mouth + one eye swap on the 3D face.

### 6b. TEST PUPPET RETIRED (19:55) + REPURPOSED AS STORY IDEA (19:56)
The test puppet was too simple, elementary, amateur — not enough real
detail for actual expressions. It was a good first-time example only; it
is not used anymore, and it never appears in a proof visual again. What
survives from it is only the diagnostic knowledge (spin / poses / eyes
work in Blender 4.5.3; the mouth Time Offset does NOT shift at render in
4.5.3; prop sets need keyframing/flushing). The retired design MAY live
on as a story beat: a little character drawing that one of the show's
characters does — e.g. Tammy (fanart artist) draws it in a little book
and brings it to life. Story idea only, never a rig example.

### 6c. SKETCHBOOK SHOW LANGUAGE (19:57) — a tertiary / third show language
The sketchbook characters have their own lives, abilities, and
interactions with Tammy. Scene shape: Tammy alone in her room, the
sketchbook characters come to life speaking to her out of the sketchbook,
then cut back to the other characters living their lives, doing their
thing — Shonen Yu Yu Hakusho-level comedic fighting or something
dramatic. Logged as show language, not a rig task.

### 6d. LIKENESS GATE + v1 HEAD KILL (20:02)
The v1 3D Tammy head renders were whitewashed and wrong — pale white
skin (Tammy's skin is LOCKED warm brown, never lightened), bright blue
eyes (hers are DARK brown/grey, large, heavy winged liner + lashes), no
nose piercing, no spiked/bat-wing heart choker, a pink bow tie (NOT her
outfit — black off-shoulder cable-knit dress), a tiny line mouth (hers =
full glossy nude-brown lips), no face gems, a face too narrow (hers =
soft oval, full cheeks, blush draped over the nose bridge). All three v1
renders were deleted. HARD GATE (permanent): every Tammy render is
checked against sheet v6 + the identity anchors BEFORE the owner sees
it; lightened skin / wrong eyes / missing piercing + choker / invented
outfit = kill on sight, never shown. The parent had shown the front
render and called it Tammy without checking it against sheet v6 — that
was the miss, and the gate exists so it cannot happen again.

### 6e. ACTIVITY IS NOT OUTCOME (20:04)
Owner's words (verbatim): "If it's not done right, it's not usable."
Showing work that feels like progress but is not finished, correct,
usable work is why nothing is done and no money is made. Only finished,
correct, usable work counts. No more status-as-progress.

### 6f. 3D TAMMY HEAD v6 — PROVEN (2026-11-11 03:44 CST)
The rebuilt head passed the §6d gate, checked by the parent against
sheet v6 + anchors before the owner saw it. Turntable front / 40° / 90°
/ back + mouth-10 smile + eyes-2 closed. Anchors PASS in every frame:
warm brown skin, royal blue hair, dark brown/grey very large eyes with
winged liner + lashes, blush on cheeks + nose bridge, full nude-brown
lips, soft oval face, cross tattoo under her LEFT eye, septum ring, face
gems, spiked + bat-wing heart choker, black off-shoulder dress hint. No
pink bow, no blue eyes, no pale skin. Swaps work by pixels (mouth
23.66% region diff, eyes 39.30%) and by eye; the 90° profile has real
depth (rounded head, hair mass), not a line. Mouth/eyes are SWAPPED 3D
MESHES driven by the cone props — the Time Offset modifier is abandoned
(proven broken at render in 4.5.3: mouth 0.0% even at face close-up).
Rough edges that remain (not anchor breaks): fringe tips as separate
spikes, smile a bit horseshoe, subtle nose in profile, back hair as
separated spikes, hair-cap helmet rim, closed lids as dark ovals.
LIMIT, stated honestly: Blender's Line Art modifier generates 0 strokes
in 4.5.3 headless (tested twice, on GP and on mesh) — outlines are
inverted-hull, not the Ghibli Line Art path. Re-test only if the Blender
version or environment changes.
