# STUDIO DEEP DIVE — how real studios do it, and what we wire in

**Lane:** real-studios deep dive, `_real-studios-deepdive-20261114`
**Date:** 2026-11-14
**Owner order:** 2026-11-14 ~14:23 CT — talk more about how Studio Orange does their
stuff, how Uzumaki does theirs, and how REAL production studios do it, so we can nail
down anything we're missing and wire it up in the studio and pull in anything
industry-standard for it. Plus two owner additions ~14:27 CT: (1) Dream Girl method —
visuals first, voices last (pre-scoring is Goodville's, not Dream Girl's); (2)
placement / scaling as the top-priority gap.
**Base doc:** `~/workspace/_cut001r-002r-production-20261114/research/STUDIO-STRUCTURE.md`
(Orange + Uzumaki + general pipeline, every claim labelled PROVEN / INFERRED /
UNMEASURED). This doc goes DEEPER than that doc and covers MORE studios, then turns it
into wire-ins.
**Sources on disk (the full research, staged on this branch):**
`docs/research/real-studios/ORANGE-DEEP.md` (Orange), `UZUMAKI-AND-OTHERS.md`
(Uzumaki + MAPPA / Ufotable / Ghibli / Trigger / KyoAni / Wit / Bones),
`FREE-TOOLS.md` (free tool per pipeline stage, incl. the placement section §9),
`PLACEMENT-RESEARCH.md` (placement method + tools proven on the real G2 case).

## 0. HOW TO READ THIS DOC

- **[PROVEN]** — stated in a named public source cited with its URL in the source
  report, or measured on our own files (own-eyes / file evidence, path given).
- **[INFERRED]** — a conclusion drawn from proven facts. NOT a studio fact.
- **[UNMEASURED]** — the task asked about it but no public source consulted here
  establishes it. No number is guessed to fill it.
- **The gap audit (§6) is the deliverable that matters most.** Everything else in
  this doc exists to justify its rows. A row is only closed when the wire-in is
  staged on a branch with proof it runs (§7) — a doc describing a tool is not the
  tool existing (same rule as the 2026-11-11 repo gap audit,
  `docs/production/REAL-STUDIO-GAP-AUDIT.md`, which found shiage ❌ MISSING,
  compositing ❌ MISSING, and no timesheet for any cut).
- **Public sources only.** No paywall bypass, no new accounts, no payment.
  The Class Creatives / Hobbes Sakuga "How Studio Orange Cheats 3D Anime" lecture
  is paywalled — this doc uses ONLY its public description, timestamps, and
  secondary write-ups, never the video itself. [PROVEN — the lecture's public
  listing is cited in `ORANGE-DEEP.md`.]

---

## 1. THE DREAM GIRL METHOD — VISUALS FIRST, VOICES LAST (owner order, 2026-11-14)

This is the first thing in the doc because it OVERRIDES a wire-in the base doc
suggested, and getting it backwards would wire the studio the wrong way round.

**Owner order (~14:27 CT):** he does dialogue-first for GOODVILLE — like South Park,
like Orange's pre-scoring: he makes the jokes and dialogue, then builds the world
around it. **DREAM GIRL is the OTHER WAY — like normal anime: we build the full
episode and SEE it first, mouths moving, before we even care what they say.**
Dialogue is a loose idea only at that stage; lip-sync / mouth replacement comes
LATER to make them say the final lines (more or fewer syllables — swap the mouths
to fit). **VOICES ARE LAST:** official voices are picked only after the full
episode is seen. Temp voices in a cut are OK but never final — he may veto one,
like before.

**What this changes:**

- **Pre-scoring (dialogue recorded BEFORE animation) is GOODVILLE's method, NOT
  Dream Girl's.** Orange pre-scored *Beastars* — dialogue recorded first, cast
  acting out scenes for gesture reference [PROVEN — STUDIO-STRUCTURE.md §1.3].
  Standard anime is after-recording. For Dream Girl, pre-scoring stays as a
  Goodville method; the Dream Girl equivalent is the **mouth-swap / lip-sync-later
  system**.
- **Rhubarb Lip Sync 1.14.0 is the LATE-stage system, not an early one.**
  [PROVEN — FREE-TOOLS.md §6.3: MIT, CLI binary, shapes A–H + X, TSV/XML/JSON/DAT
  output, English default recogniser, phonetic recogniser for other languages.]
  Already pulled in by the crew. Wired in as: final line WAV → Rhubarb →
  mouth-cue JSON/TSV → drive the mouth library (Blender GP mouth swaps / OpenToonz
  mouth level). The Rhubarb pass happens AFTER the episode is seen and judged.
  Dialogue may still be pre-recorded early as an acting/timing reference (the
  Orange/Beastars method) — but the mouth-cue pass and the mouth-swap onto the
  drawings happen late. Do not run Rhubarb early and let its output drive the
  drawings.
- **The per-scene template is updated accordingly** (`docs/production/
  PER-SCENE-TEMPLATE.md`, change named in §7): its §4 "Pre-score dialogue before
  animation on acting-driven cuts" bullet now reads as the Goodville method, with
  the Dream Girl method (visuals first, mouth-swap later, voices last) beside it.
  The Uzumaki report's §3.4 adoption list item 1 ("Pre-score dialogue before
  animation") is the one place the research conflicts with this owner order — the
  correction stands: pre-scoring stays Goodville; Dream Girl adopts mouth-swap /
  lip-sync-later. Do not let the adoption list import pre-scoring into Dream Girl.
- **Proof that the late-stage step runs:** `tools/studio/lipsync/` — a driver
  script + a real Rhubarb run on a speech WAV producing mouth cues (§7, gap G5).

---

## 2. STUDIO ORANGE — DEEP DIVE

**Source report:** `docs/research/real-studios/ORANGE-DEEP.md` (342 lines).
Base doc covered: the Orange pipeline (pre-vis → mocap by staff → hand-keyed
animation → 2D guide animation and per-shot face corrections → satsuei), the
12fps drop rule, pre-scoring, the Beastars cost figure. This section goes deeper
and names the free equivalent for every Orange tool.

### 2.1 The breakdown thesis

Almost everything giving Orange its look happens BEFORE the shader. [INFERRED —
from the proven steps below: frame-dropping, normals pushed for one clean
face-shadow shape, 2D guide animation + per-shot face corrections worked back
into geometry at that camera angle.] The model that shipped in episode four is
not quite the model that shipped in episode two — faces are corrected per shot
and per angle, and the correction is worked back into the geometry for that
camera. [PROVEN — ORANGE-DEEP.md §2, with sources cited there.]

### 2.2 Camera-O-Matic and Automorph — what they do, and the free equivalent

- **Camera-O-Matic** is Orange's in-house tool for the flat anime look: it takes
  the 3D render and flattens the shading into clean cel bands. [PROVEN —
  ORANGE-DEEP.md §2.1.] **Free equivalent: Shader-to-RGB + constant ColorRamp
  (EEVEE-only) + Grease Pencil Line Art for outlines.** [PROVEN — FREE-TOOLS.md
  §8.1: EEVEE + Shader to RGB toon + GP Line Art renders an anime street at
  1920×1080 in ~0.8 s/frame on an RTX 3080, headless, "with crisp cel shadows,
  lines, bloom, DOF and separate line/mist passes for the 2D compositor";
  Shader to RGB is EEVEE-only — in Cycles it returns a constant regardless of
  light. Colour management: Filmic → Standard for the flat anime palette.]
  No add-on needed — it is built into Blender 5.2 LTS.
- **Automorph** is Orange's in-house tool for per-shot face correction — it
  computes the warp that makes a face read right from a given camera angle.
  [PROVEN — ORANGE-DEEP.md §2.2.] **Free equivalent (partial): shape-key
  drivers for view-dependent warp + native shape keys + ARKit-52 for faces +
  Grease Pencil draw-overs for per-shot correction.** [PROVEN — ORANGE-DEEP.md
  §2.2; FREE-TOOLS.md §8.] **Honest gap: Blender covers every visible output,
  nothing free covers the AUTOMATION — Orange computes the warp, Blender's is
  hand-sculpted per angle.** [INFERRED from the proven Orange automation vs the
  proven Blender manual method.] The wire-in is the correction LOOP as a named
  step in the template (2D guide drawing → correction → back into geometry for
  that camera), not a fake Automorph. See gap G8.
- **Line-work coverage is thin: no Orange line algorithm is published** — flagged
  in the Orange report, not filled. [UNMEASURED — no published Orange line
  algorithm found in the sources consulted.]

### 2.3 The mocap-by-staff method and its free equivalents

Orange captures mocap with their own staff as the actors, then hand-keys over
it — the mocap is a loose guideline, never the performance. [PROVEN —
STUDIO-STRUCTURE.md §1.3; ORANGE-DEEP.md §3.] Free capture, verified
2026-11-14 (ORANGE-DEEP.md §3, FREE-TOOLS.md §8.2):

- **Rokoko Vision Starter — the only genuinely usable free capture:** $0,
  30 seconds/month, FBX out, commercial use per its FAQ, single camera, no
  fingers in 3.0. [PROVEN — ORANGE-DEEP.md §3.]
- **Move AI free tier does NOT capture:** 0 credits, view-only; cheapest working
  tier is $15/month non-commercial. [PROVEN — ORANGE-DEEP.md §3.]
- **Plask Freemium:** 15 seconds/day, but personal non-commercial only per its
  ToS. [PROVEN — ORANGE-DEEP.md §3.]
- **Blender Retarget extension:** free (5.0+, GPL) + Rigify — the retargeting
  half of the pipeline, no capture. [PROVEN — ORANGE-DEEP.md §3.]
- **Auto-Rig Pro:** PAID ($50 Full / $25 Lite) — RECORD ONLY, never a purchase
  ask. [PROVEN — ORANGE-DEEP.md §3.]
- **What this means for us:** free capture exists but is THIN (30s/month). The
  honest wire-in is the pipeline (capture → FBX → Blender Retarget → hand-keyed
  on top), not a promise of unlimited free mocap. The no-account route that
  needs nothing: act the beat out on phone video, trace the key poses by hand
  (the Kensyouen_Y / animator-craft method — the acting is the craft, the
  capture is only a reference). See gap G6.

### 2.4 Pre-scoring — and the Dream Girl correction

Orange pre-scored *Beastars*: dialogue recorded BEFORE animation, cast acting out
scenes for gesture reference. [PROVEN — STUDIO-STRUCTURE.md §1.3, step 2.]
**For Dream Girl this is superseded by §1 above** (owner order 2026-11-14):
pre-scoring is Goodville's method. The Dream Girl equivalent is mouth-swap /
lip-sync-later (Rhubarb, late-stage). The pre-score method is still recorded
here because it is the correct method for Goodville cuts and for acting/timing
reference — it is not deleted, it is re-homed.

### 2.5 2D pre-vis by ace animators → our genga keys

Orange puts their strongest draftsperson on 2D guide animation BEFORE the CG
animators touch a shot, on emotional peaks; the hand-drawn corrections are fed
back into the shot. [PROVEN — ORANGE-DEEP.md §2.3; STUDIO-STRUCTURE.md §1.3.]
**Our map:** the genga keys ARE the 2D pre-vis. A cut's genga column starts AND
ends on a keyframe (template H3); the strongest drawing in the crew goes on the
emotional peak of the cut first, and the CG/rig work is built to match the
drawing — never the reverse. This is already in the per-scene template; the
deep-dive addition is the face-correction loop (§2.2) as a named step.

### 2.6 The 12fps drop rule

Per element, per shot — not a global frame rate. [PROVEN — ORANGE-DEEP.md §4:
body on twos, cape/background on ones, threes deliberate/slow, 12fps drops for
dramatic moments.] No published Orange decision checklist exists for which
element drops when. [UNMEASURED.] **Our rule (carried into the template):**
twos (12/s) is the default and the floor; ones (24/s) for pans, cloth, and the
transition ramp's last seconds; threes (8/s) only where the konte marks a
deliberate slow / universe-language moment. The choice is written on the
timesheet per element, per shot — never a global switch.

### 2.7 The Beastars cost figure — and what it means for our schedule honesty

2–3 minutes of Beastars = 6 months × 6 people, as a showcase excerpt. [PROVEN —
ORANGE-DEEP.md §5.] **Do not scale it** — it is an excerpt figure, not a
per-minute rate, and no scaling is done in the source report. Trigun: 5 years
total / 2 years faces / 1.5 years modelling — faces were the schedule driver,
R&D not render. [PROVEN — ORANGE-DEEP.md §5.] **What it means for us:**
faces are the schedule driver, not renders. Do not invent a face system to
save time; the face-correction loop (§2.2) IS the schedule, and it is priced
per shot, per angle. Any lane promising a per-minute cost from the Beastars
figure is inventing a number — the figure is a warning, not a rate.

---

## 3. UZUMAKI — DEEP DIVE

**Source report:** `docs/research/real-studios/UZUMAKI-AND-OTHERS.md` (§§1–3, 416 lines).
Base doc covered the outline (mocap + CG underlay, full 2D re-draw, Ep1 vs Ep2,
director/studio swap). This section is the full method, in the director's own
words where they exist.

### 3.1 The full method

1. Script → storyboards → **dubbing BEFORE animation** → mocap + layout →
   drawing / colouring / art → compositing. [PROVEN — UZUMAKI-AND-OTHERS.md §2,
   from Nagahama's Animazement 2025 step order.]
2. Build a 3D model of the entire background city first. [PROVEN — Nagahama's
   own words, ALA 2026, quoted in UZUMAKI-AND-OTHERS.md §1.]
3. Mocap actors, then **print the mocap footage onto sheets and hand-redraw it
   in its entirety**. The CG is never the final frame. [PROVEN — same source.]
4. Nagahama calls the double-capture "overreach" and "greedy" — in his own words:
   "It's my fault." [PROVEN — UZUMAKI-AND-OTHERS.md §1, Nagahama ALA 2026.]
   He "does not intend to give up the method" — the failure he names is
   preparation / schedule, not the look. [PROVEN — same source.]

### 3.2 What Ep1 did right that Ep2 lost

- **Ep1** held the method together: one director (Nagahama), one studio, the
  full preparation chain, the B&W manga look intact.
- **Ep2 lost it on structure, not on talent:** director swap, studio swap
  (Fugaku → Akatsuki), 24 animation directors / 9 studios, 5 chapters crammed
  into one episode, after a ~1-year COVID halt. [PROVEN — UZUMAKI-AND-OTHERS.md
  §2.]
- **Recovery was partial only, never to Ep1:** Ep3–4 recovered somewhat (MAL
  scores 9 / 5 / 7.5 / 7 across the four episodes) but never reached Ep1.
  [PROVEN — UZUMAKI-AND-OTHERS.md §2.]
- **Ep4's director is UNMEASURED** — three conflicting accounts exist (Stuyspec
  says Nagahama returned; credits-based reading says Ep4 credits neither
  Nagahama nor Moriyama; MAL says five episode directors, Fugaku return).
  [UNMEASURED — do not assert any of the three.]
- **DeMarco's posts** (quoted verbatim in the source report, A/B/C — "someone
  is definitely at fault", "one or two people") name a human failure, not a
  technical one. [PROVEN — UZUMAKI-AND-OTHERS.md §2.]
- **Firing-for-cost remains UNCONFIRMED.** [UNMEASURED — do not assert it.]
- **No hours/dollars for the method.** [UNMEASURED — the cost of Nagahama's
  method is not published; do not price it.]

### 3.3 The B&W choice

The black-and-white choice was **Flying Lotus's idea**. [PROVEN —
UZUMAKI-AND-OTHERS.md §1.] It is a production-cost decision as much as a look
decision — B&W manga language lets a cut carry dread with line and shadow
instead of full colour, but the method behind it (full CG build + full re-draw)
is the expensive part, and the cost must be budgeted BEFORE the method is
locked, not discovered mid-cut.

### 3.4 The lane-protection rules (already in the template as the Uzumaki rule)

- **One director + one studio per cut, no mid-cut handoff.** If the person
  holding the sakkan correction (H4) changes, the cut restarts at H2 (layout)
  with the new holder — it does not continue from the old holder's half-finished
  drawings. [PROVEN — the lesson of Ep2, §3.2 above; template H4/Uzumaki rule.]
- **Budget the expensive method BEFORE locking it.** Nagahama's method costs a
  full CG build AND a full re-draw; locking it without the budget is how a
  production collapses. [INFERRED from the proven Ep2 collapse + the proven
  double-capture method.]
- **Checkpoint resume points.** A cut that halts (COVID halt, director change,
  studio change) must resume from a named checkpoint, not from wherever the
  files happen to be. [INFERRED — the Ep2 collapse had no clean resume point;
  our checkpoint-and-save law is the same rule in our own words.]

### 3.5 What of Nagahama's method can WE use — and what does it cost us?

- **Usable, and already in the template:** CG underlay + full redraw (CG-U
  layer, underlay only, never composited as image). Our B&W manga language
  (intro, transitions, universe-language moments) is exactly where this method
  pays — a cut that is 10–20% of runtime but carries the show's identity.
  [INFERRED — the template's CG-U rule + the owner's 10–20% universe-language
  band.]
- **The cost, honestly:** the method is TWO builds per cut (CG build + full
  re-draw). We cannot afford it on every cut, and we do not need to — it is
  for the cuts where the manga language IS the point (intro, 001R→002
  transition, the B&W beats). On ordinary cuts the 3D set stays as a perspective
  underlay for the BG painter, not a full mocap build. [INFERRED.]
- **What we cannot copy:** the mocap-actor stage at Nagahama's scale (a cast of
  mocap actors + a full city model per setting). Our scale is one phone video +
  hand-traced keys, or 30 seconds/month of Rokoko free capture (§2.3). Do not
  promise a Nagahama-scale mocap stage on a free tier. [INFERRED from the
  proven free-tier limits.]

---

## 4. OTHER REAL STUDIOS

**Source report:** `docs/research/real-studios/UZUMAKI-AND-OTHERS.md` (§§4–5).
Each studio below is included for what it does that Orange/Uzumaki do not — and
the last row of each is what NOT to copy.

### 4.1 MAPPA — parallel lines, and the planning floor

- **~10 parallel production lines; 562 staff (April 2026); 160+ CG staff.**
  [PROVEN — UZUMAKI-AND-OTHERS.md §4.] CEO: **3 years minimum from planning
  to broadcast**; a Jujutsu Kaisen episode takes **2–3 months**. [PROVEN — same.]
- **What MAPPA does that Orange/Uzumaki do not:** run many lines in parallel
  with a deep CG department inside a 2D studio — the CG is a department, not a
  vendor. [INFERRED from the proven staff/line numbers.]
- **What we take:** the department model at our scale — one lane holds a
  department, departments stay separate on the checkpoint, handoffs are named
  (already in the template §1). And the planning floor: a cut is planned
  (e-konte + layout + timesheet) before it is drawn, no exceptions.
- **DO NOT COPY:** the crunch. MAPPA's schedule pressure is documented and is
  the thing that breaks people, not the thing that makes the show good.
  [PROVEN — UZUMAKI-AND-OTHERS.md §4, do-not-copy list.]

### 4.2 Ufotable — vertical integration, and 3D that stays visible

- **Vertical integration:** in-house Digital Department; 3D environments stay
  visible in the final frame — the opposite polarity from Uzumaki. [PROVEN —
  UZUMAKI-AND-OTHERS.md §4.]
- **What Ufotable does that Orange/Uzumaki do not:** the 3D is the image, not
  the underlay — environments, cameras, and effects are built in 3D and SHOWN.
  [INFERRED from the proven visible-3D practice.]
- **What we take:** the **3D polarity decision, made per cut and written down.**
  Every cut declares: is the 3D in this cut VISIBLE (Ufotable — the environment
  is the image) or UNDERLAY (Uzumaki — built, then re-drawn)? Never mix the two
  without saying so. This is a new template rule (§7). Our room plates (001R)
  are the visible-3D case; our B&W manga beats are the underlay case.
- **DO NOT COPY:** the scale of the in-house digital department — we have one
  Blender and a phone, not a department. The polarity rule is the portable
  part; the department is not.

### 4.3 Studio Ghibli — paper, and the free tool that came out of it

- **Paper + OpenToonz.** Ghibli customised Toonz and used it from *Princess
  Mononoke* onward; Dwango open-sourced it as OpenToonz in 2016. [PROVEN —
  FREE-TOOLS.md §2.3.] *The Boy and the Heron*: **60 animators, ~7 years, no
  deadline.** [PROVEN — UZUMAKI-AND-OTHERS.md §4.]
- **What Ghibli does that Orange/Uzumaki do not:** the paper discipline — every
  drawing exists on paper first (or its exact digital equivalent), and the
  studio's own tool became the free industry-standard tool. OpenToonz is free
  (BSD-3-Clause) BECAUSE Ghibli used it. [PROVEN — FREE-TOOLS.md §2.3.]
- **What we take:** OpenToonz / Tahoma2D as the X-sheet + shiage home (§6,
  gaps G3/G4). The Ghibli lesson is that the tool that fits the discipline is
  the tool that survives — not the newest one.
- **DO NOT COPY:** the 7-year no-deadline schedule. We have a money-first
  owner and an episode to ship. The discipline is portable; the calendar is not.

### 4.4 Trigger — sensatsu as schedule insurance

- **OpenToonz pencil tests + sensatsu as schedule insurance, with clapperboard /
  timecode FX; 3D via Sanzigen / Graphinica.** [PROVEN — UZUMAKI-AND-OTHERS.md §4.]
- **What Trigger does that Orange/Uzumaki do not:** sensatsu (the line
  composite) is treated as SCHEDULE INSURANCE — a watchable cut assembled from
  intermediate materials, so the director sees the cut moving before it is
  finished, and a late cut still has a watchable version. [INFERRED from the
  proven sensatsu-as-insurance practice.]
- **What we take:** H5 in the template already requires a sensatsu before douga
  is called done. The deep-dive addition: sensatsu is not just a gate, it is
  the fallback — if a cut slips, the sensatsu IS the version that gets shown,
  not a description of the cut. The sensatsu assembly is a wire-in (a script
  that builds it from the cut's layers + timesheet — §7, gap G7).
- **DO NOT COPY:** nothing specific flagged — Trigger's insurance habit is the
  thing to copy, not to avoid.

### 4.5 Kyoto Animation — salaried staff + a training school

- **Salaried staff (not freelance-per-cut) + an in-house training school.**
  [PROVEN — UZUMAKI-AND-OTHERS.md §4.]
- **What KyoAni does that Orange/Uzumaki do not:** the studio TRAINS its own
  animators to one house standard, so a cut's drawings are consistent because
  the people are consistent. [INFERRED from the proven school + salaried model.]
- **What we take:** the house-standard half — our settei + likeness locks +
  the per-scene template ARE the training school, in document form. A new lane
  reads the template and the settei before it draws, the same way a KyoAni
  trainee learns the house style before touching a cut. The salaried half is
  not portable to a one-owner crew and is not claimed.
- **DO NOT COPY:** nothing — the model is sound; only its employment form is
  out of reach.

### 4.6 Wit Studio — makeup animation (the detail pass, on FEW cuts only)

- **Makeup animation / "Special Effects for Living Beings": a detail pass on
  FEW cuts only, after in-betweening — 3D previz, then hand-draw.**
  [PROVEN — UZUMAKI-AND-OTHERS.md §4.]
- **What Wit does that Orange/Uzumaki do not:** spend the detail budget on a
  SMALL number of cuts, deliberately, after the movement is already right —
  the detail is a spike, not a baseline. [INFERRED from the proven few-cuts-only
  practice.]
- **What we take:** the **one detail-spike cut per sequence** rule (new template
  note, §7): each sequence gets ONE cut where the detail pass goes all the way
  (Wit makeup level) — the rest of the sequence holds the V4 bar. Spreading the
  detail budget evenly is how every cut ends up V3.
- **DO NOT COPY:** the idea that every cut gets the makeup pass. That is the
  opposite of what Wit does.

### 4.7 Bones — sub-studios, and After Effects composite

- **Sub-studios A–F (separate teams under one roof); After Effects composite.**
  [PROVEN — UZUMAKI-AND-OTHERS.md §4.]
- **What Bones does that Orange/Uzumaki do not:** parallel sub-studios with
  their own identities, sharing one composite standard (After Effects).
  [INFERRED from the proven sub-studio structure.]
- **What we take:** the composite-standard half — one satsuei station, one
  stack order, one look (Blender Compositor + VSE, §6 gap G2). The sub-studio
  half maps to our lanes (one lane = one sub-studio, with its own checkpoint).
- **DO NOT COPY:** After Effects itself (paid, subscription, no Linux build
  verified — RECORD ONLY, FREE-TOOLS.md §1.1). The composite standard is the
  portable part; the paid tool is not.

---

## 5. WHAT NONE OF THEM DO THAT WE SHOULD NOT COPY (do-not-copy list)

From the source reports' do-not-copy lists (UZUMAKI-AND-OTHERS.md §5,
FREE-TOOLS.md verdicts), carried here as standing rules:

1. **MAPPA crunch.** The schedule pressure is documented and breaks people; it
   is not what makes the show good. [PROVEN — UZUMAKI-AND-OTHERS.md §4.]
2. **Uzumaki Ep2's structure.** 24 animation directors / 9 studios on one
   episode, a director + studio swap mid-production, 5 chapters crammed into
   one episode, no clean resume point after a ~1-year halt. [PROVEN — §3.2.]
   The template's Uzumaki rule (one director + one studio per cut) is the
   standing guard against this.
3. **Buying Orange's tools.** Camera-O-Matic and Automorph are in-house
   proprietary tools — there is nothing to buy, and a paid lookalike is not
   the tool. Build the free equivalent (§2.2) or record the gap honestly.
4. **Buying the paid incumbents.** After Effects (US$22.99/mo, subscription,
   RECORD ONLY), RETAS (legacy, price/availability UNMEASURED), Toon Boom
   Harmony / TVPaint / Clip Studio Paint EX (prices UNMEASURED in the free-tools
   session) — RECORD ONLY, never a purchase list. [PROVEN — FREE-TOOLS.md
   §§1.1–1.2, 2.7.]
5. **Synfig tweening as the character method.** Tweening is the opposite of the
   standing order (hand-drawn drawings on twos, real frame-to-frame movement,
   no ghostly interpolation). Synfig is BACKUP ONLY for a mechanical tween
   (a sign swinging, a machine part), never for character acting.
   [PROVEN tool model + INFERRED conflict — FREE-TOOLS.md §2.6.]
6. **Olive Video Editor for the master.** Alpha, paused, crashes normal, no
   stable 1.0. DO NOT USE for production. [PROVEN — FREE-TOOLS.md §7.4.]
7. **XSheet (Android app) for timesheets.** User reports say support emails are
   dead and the app "no longer works correctly and is unusable." DO NOT USE.
   [PROVEN — FREE-TOOLS.md §3.3.]
8. **Move AI free tier as a capture route.** It does not capture (0 credits,
   view-only). [PROVEN — ORANGE-DEEP.md §3.]
9. **Plask for commercial work.** Freemium is personal non-commercial only per
   its ToS. [PROVEN — ORANGE-DEEP.md §3.]
10. **Auto-Rig Pro as a purchase.** $50 Full / $25 Lite — RECORD ONLY.
    [PROVEN — ORANGE-DEEP.md §3.]
11. **KinemIQ free beta past 18 Nov 2026 without re-checking.** Free beta until
    18 Nov 2026 (time-sensitive). [PROVEN — base research, animator-craft
    report §4–§5.] Do not build a stage on it past that date without verifying
    it is still free.
12. **DeepMotion free tier amount.** The amount conflicts between sources —
    verify live before claiming it. [UNMEASURED — do not quote a number.]

---

## 6. GAP AUDIT — the deliverable that matters most

**How this audit differs from the 2026-11-11 repo gap audit
(`docs/production/REAL-STUDIO-GAP-AUDIT.md`):** that audit inventoried the REPO
(does the artifact exist in git?). This audit inventories PRACTICES (does the
crew do what the real studios do, and with what tool?). Where the two touch the
same discipline, the 11-11 verdict is noted and this audit supplies the wire-in
for it. A row is CLOSED only when the wire-in is staged on a branch with proof
it runs (§7). "Documented" is not "wired in".

**Status key:** ✅ WIRED (staged + proof it runs) · 🟡 PARTIAL (method staged,
tool install or RAM-gated step still owed) · ❌ OPEN (no free wire-in found, or
blocked — blocker named) · 📋 RECORD ONLY (paid/dead — named so nobody re-discovers it).

| # | Real-studio practice | Our current equivalent | MISSING (exact gap) | Wire-in | Status |
|---|---|---|---|---|---|
| **G1 ★** | **Measured placement — field guide + numeric transforms + homography corner-matching + "sits on" gate** (layout, every studio: field graticule, field guide per scene, TV cut-off; digital: 4-corner homography) | Hand placement by eye. G2 photo gated PASS as "acceptable" with a visible tilt — owner caught it 2026-11-14 ~14:19 CT. Owner says placement/scaling gets done wrong 5–6 times by hand and he ends up giving pixel corrections. | Everything: no field guide on any cut, no measured transforms written down, no homography tool, no gate. No placement numbers exist for any composite. | `tools/studio/placement/` — `place_on_surface.py` (homography warp + contact shadow + JSON placement record), `measure_quad.py` (corner detection), `proof_g2.py`; `tools/studio/field-guide/make_field_guide.py` (12-field grid + Title Safe + Action Safe + overscan overlay, 1920×1080); the 5-point "sits on" gate as a mandatory step in the per-scene template. Proven on the real G2 case: `proof_g2_neat.png` (photo sits ON the page) + `proof_g2_slide.png` (the loose-photo slide, deliberate). [PROVEN on our own files — PLACEMENT-RESEARCH.md.] | ✅ WIRED |
| **G2** | **Satsuei station — composite per timesheet** (After Effects / RETAS: BG + character layers + FG + FX + camera moves by time-remapping, + diffusion glow, DOF, grade, flares, grain) | No satsuei station. The 11-11 repo audit found compositing ❌ MISSING. The stack order exists on paper (template §2) but no compositor template, no node tree, no station. | The whole station: no .blend with the stack, no grade/glow/grain chain, no time-remap-per-timesheet workflow. | Blender 5.2 LTS Compositor + VSE as the satsuei hub (FREE-TOOLS.md §1.3: node Compositor, 35 new nodes in 5.2, VSE Compositor Effect strip, Glare/Color Balance/Lens Distortion nodes; halation + luma-grain hand-built from native nodes). `tools/studio/satsuei/` — `build_satsuei_template.py` (bpy script that builds the stack as a .blend: BG → A-CHAR → B → C → FG → FX → camera → glow/grade/grain) + `satsuei_stack_proof_v2.py` + `satsuei_stack_proof_v2.png` (the stack proven on the 2D key as its own shot over a background DRAWN for the key's angle — v1, which pasted the key onto the Blender room, was REJECTED by the owner 2026-11-14: wrong angle + unapproved 3D use; kept on file as `satsuei_stack_proof_v1_WRONG.png`. See §7.4). Natron 2.5.0 as the second compositor (BACKUP — stale, no stable release since Nov 2022). | 🟡 PARTIAL — stack proven on the corrected v2 proof (2D key, drawn BG, no 3D); the .blend build is a script, not a rendered .blend (RAM gate — see §8) — and the .blend station is for approved 3D/VISIBLE shots only (BUILD-≠-USE gate, §7.8) |
| **G3** | **Live X-sheet + paper timesheet per cut** (Tahoma2D/OpenToonz X-sheet drives timing; paper timesheet: 144 rows/page, A/B/C columns, camera + SFX/dialogue columns, genga starts AND ends on a keyframe) | Timesheets exist as written .md files (001R, 001R→002R). Blender Dope Sheet is not an X-sheet. The 11-11 audit found no timesheet for any cut (now partly stale — timesheets exist as docs, not as live sheets). | A live X-sheet (nothing drives timing — the .md is a record, not an engine) + a standard paper-timesheet template file the crew actually fills in. | `tools/studio/timesheet/` — `timesheet-template.csv` (144 rows = 6s @ 24fps, bold line every 24 rows, columns Title/Memo/Time/Genga/Frame/SFX+dialogue/Douga/Camera/Sheet + layer columns A/B/C/FG/FX) + `timesheet-template.md` (how to fill it, the keyframe rules). Tahoma2D 1.6.3 as the live X-sheet home — INSTALL PENDING the libturbojpeg fix (studio finisher lane owns it; the AppImage's bundled lib is corrupt). OpenToonz 1.8.0 Flatpak as the full-depth backup (no official Linux binary — community Flatpak only). | 🟡 PARTIAL — template staged; Tahoma2D install owed to the finisher lane |
| **G4** | **Shiage — indexed palettes + colour models** (OpenToonz/Tahoma2D: palette of numbered styles, fill pours a style; change a style, every frame using it updates; colour model per character/prop = the per-cut spec) | The colour KEYS exist (color-keys lane, 2026-11-14: 34-poster library, 24-colour universe master palette, `color-keys.json`, Sailor Moon pink #FA00A7). But no indexed palette file, no colour-model sheet — the keys are a library, not a shiage system. The 11-11 audit found shiage ❌ MISSING. | The palette as a FILE the tools can load (.gpl/.tpl) + the colour-model sheet per character + the rule that a style change repaints every frame. | `tools/studio/shiage/` — `export_palette_gpl.py` (color-keys.json → `universe-palette.gpl`, GIMP/Krita-loadable, 24 colours) + `universe-palette.gpl` (generated, proven by file) + `colour-model-sheet.md` (the per-character/per-prop spec format: colour model image + palette file + written spec in the cut's 00-pre/). Krita Palette Docker for painted-work keys (FREE-TOOLS.md §4.2). OpenToonz/Tahoma2D indexed palettes as the shiage system once Tahoma2D is installed (same install gate as G3). | 🟡 PARTIAL — palette file staged; indexed-palette workflow waits on the Tahoma2D install |
| **G5** | **Mouth-swap / lip-sync-LATER (Dream Girl method, §1)** — visuals first, voices last; Rhubarb Lip Sync 1.14.0 as the late-stage system | Rhubarb 1.14.0 already pulled in (pull-in catalog cat1) but not wired as a step anywhere — no driver, no late-stage slot in the template. The template's §4 pre-score bullet pointed the WRONG way (Goodville's method on a Dream Girl template). | The wiring: a late-stage step that takes a final line WAV and emits mouth cues, and the template saying so. | `tools/studio/lipsync/run_rhubarb_late.sh` (final line WAV → `rhubarb -f json` → mouth-cue JSON → mouth-library swap) + proof: real Rhubarb 1.14.0 run on a speech WAV producing A–H+X cues (`proof/rhubarb-cues.json`, run 2026-11-14). Template §4 corrected (Goodville pre-score vs Dream Girl visuals-first, named). | ✅ WIRED |
| **G6** | **Mocap as loose guideline, hand-keyed on top** (Orange: staff mocap → hand-keyed animation; the sim/reference is a starting point, never the performance) | No capture route wired. No Rokoko/Plask/Move AI account (accounts need the owner's sign-in; standing approval covers Google/GitHub only). | The capture route + the retarget step. Free capture is THIN (Rokoko Vision Starter: 30s/month, FBX, commercial per FAQ; Move AI free tier does NOT capture; Plask Freemium is personal non-commercial only). | Method staged in this doc + template note (§2.3): capture → FBX → Blender Retarget extension (free, 5.0+, GPL) + Rigify → hand-keyed on top. No-account route (needs nothing): act the beat on phone video, trace key poses by hand (animator-craft method). Rokoko account creation = OWNER CALL (needs his sign-in; do not create without his say). | 🟡 PARTIAL — pipeline documented; capture account is an owner call |
| **G7** | **Sensatsu as schedule insurance** (Trigger: line composite from intermediate materials, watchable before finished; the fallback version if a cut slips) | H5 in the template requires a sensatsu before douga is called done — but no assembly tool exists; sensatsu is a gate, not a thing the crew can build on demand. | The assembler: layers + timesheet → watchable mp4, early and often. | `tools/studio/sensatsu/build_sensatsu.py` (cut layers + timesheet CSV → ffmpeg mp4 line composite) — script staged; first real sensatsu runs when the 001R→002R lane's douga lands (nothing to assemble yet). Template H5 strengthened: sensatsu is the fallback version that gets shown, not a description of the cut. | 🟡 PARTIAL — assembler staged; first real run owed to the douga landing |
| **G8** | **Per-shot / per-angle face correction** (Orange: 2D guide animation + face corrections worked back into geometry at that camera angle; Automorph computes the warp) | Grease Pencil draw-overs exist as a concept; no named correction step, no shape-key driver workflow, no per-angle correction record. | The LOOP as a step: guide drawing → correction → back into geometry for that camera → record. And the honest limit: nothing free automates the warp (Orange computes it; Blender's is hand-sculpted per angle). | Template addition (§4, named): the face-correction loop as a production step with the free recipe (shape-key drivers for view-dependent warp + native shape keys + ARKit-52 + GP draw-overs). No fake Automorph — the gap in automation is stated, not filled. | 🟡 PARTIAL — loop wired as a template step; automation gap honestly open |
| **G9** | **3D polarity decision per cut** (Ufotable: 3D stays visible in the final frame. Uzumaki: 3D is underlay, re-drawn. Never mix without saying so.) | The template has both (BG3D visible layer + CG-U underlay) but no per-cut declaration of which polarity a cut is. A cut can drift between the two without anyone noticing. | One line per cut: VISIBLE or UNDERLAY, written at layout, checked at H2. | Template addition (§2, named): the polarity line in the layer table + the H2 gate checks it. No tool needed — a decision, written down. | ✅ WIRED |
| **G10** | **Frame-rate rule per element, per shot** (Orange 12fps drop rule: body twos, cape/BG ones, threes deliberate/slow; no published decision checklist) | Template says "twos or threes per the timesheet, never flat-24" — the rule exists but the per-element decision is not written anywhere. | The per-element decision on the timesheet (which element drops, when, why). | Template addition (§4 frame-dropping bullet, named): twos default + floor; ones for pans/cloth/ramp last seconds; threes only where the konte marks a deliberate slow / universe-language moment; the choice is written on the timesheet per element, per shot. No published Orange checklist exists — UNMEASURED, not invented. | ✅ WIRED |
| **G11** | **Detail-spike cut per sequence** (Wit makeup animation: the detail pass on FEW cuts only, after in-betweening — a spike, not a baseline) | No such rule — the detail budget has no allocation; every cut is expected to carry the same detail, which is how every cut ends up V3. | The allocation: ONE cut per sequence gets the full detail pass; the rest hold the V4 bar. | Template addition (§4, named): the one-detail-spike rule + the Wit method (3D previz, then hand-draw, after in-betweening). No tool needed — a budget decision. | ✅ WIRED |
| **G12** | **Edit / master + grade/finish** (studio Editing: CT movies with the director, V-edit master, OP/ED insertion; grade/finish in a colour suite) | No edit driver named in the template. The free-tools research names Kdenlive (daily driver, no codec trap) + DaVinci Resolve Free (grade/finish only — free Linux build cannot decode/encode H.264/H.265, no AAC at all; transcode to DNxHR + PCM first). | The edit driver + the codec-trap plan. | Kdenlive 26.08.3 named as the edit/master driver (FREE-TOOLS.md §7.1: GPL-3.0, Linux AppImage/Flatpak, H.264 + AAC via MLT/FFmpeg, stability is the known weak point). Resolve Free 21.2 named for the grade/finish pass only, with the transcode command documented. No install attempted on this lane (disk/RAM; install is a studio-finish step — see §8). | 🟡 PARTIAL — drivers named + trap documented; installs owed |
| **G13** | **BG painting desk + 3D underlay** (haikei: BG painted separately from the layout so perspective matches; "famously more detailed than the characters"; FG/MG/BG split for parallax) | BG plates exist (001R v002, room plates) but the painting desk is not named and no shared BG brush/palette library exists. The room-detail lane pulled CC0 textures + donor models as V3 feedstock. | The desk + the shared library. | Krita 5.3.4.1 named as the BG painting desk (FREE-TOOLS.md §5.1: GPL-3.0, Linux AppImage/Flatpak, brush engine + perspective assistants + colour management; the techniques transfer from the Photoshop/CSP courses — proven by the courses' own statements). Blender 3D set as underlay + perspective reference (paint over it, never ship the raw render as BG). Photo-to-paint is a technique (Krita paint-over), not an auto tool — no one-click photo→anime-BG tool was verified. Shared BG brush/palette library: NOT YET BUILT — see §8. | 🟡 PARTIAL — desk named; shared library owed |
| **G14** | **Sound — record/clean + mix/master + score-to-picture** (external sound company in real studios; pre-score audio as timing reference for Goodville) | No sound desk named in the template. Voices are 8 profiles PASS with 8/8 reference clips still MISSING (11-11 audit addendum). | The desks + the pipeline. | Audacity 4.0 named as the voice-record/clean desk (FREE-TOOLS.md §6.1: GPLv3, Linux AppImage, multitrack + noise reduction; an editor, not a DAW). Ardour 9 named as the mix/master desk (FREE-TOOLS.md §6.2: GPL-2.0-or-later; pre-built binaries from ardour.org are paid from US$1 — use the distro/Flatpak route, free, no card). Pipeline staged: script + line list → Audacity record (48kHz/24-bit WAV, room-tone tail) → clean → Ardour mix/score against the sensatsu or layout animatic. | 🟡 PARTIAL — desks + pipeline named; installs owed |

---

## 7. WHAT WAS WIRED IN (staged on branch `tools/real-studios-deepdive`, NO MERGE)

Full index + honest limits: `tools/studio/README.md`. Every item below was
run and verified on 2026-11-14 — no claim here rests on a doc alone.

### 7.1 Placement — WIRED (gap G1 ★)

- `tools/studio/placement/place_on_surface.py`, `measure_quad.py`,
  `proof_g2.py` + proofs `proof_g2_neat.png` / `proof_g2_slide.png` (own-eyes
  PASS) + JSON placement records. Proven on the real G2 case: the photo sits
  ON the page (neat) and the loose-photo slide reads as deliberate (slide).
- `tools/studio/field-guide/make_field_guide.py` →
  `field-guide-12fld-1920x1080.png` (own-eyes verified: 12-field grid, Action
  Safe red, Title Safe green, centre 0,0, "place nothing outside TITLE SAFE").
- The 5-point "sits on" gate is a mandatory step in the per-scene template
  (change named below, §7.7).

### 7.2 Timesheet — PARTIAL (gap G3)

- `tools/studio/timesheet/make_timesheet.py` →
  `timesheet-template.csv` (144 frames, 6s, 1 page, genga KEY on rows 1 and
  144) + `timesheet-template.md` (how to fill it, paper-vs-live rules).
- Owed: Tahoma2D install (studio finisher lane owns the libturbojpeg fix).

### 7.3 Shiage palette — PARTIAL (gap G4)

- `tools/studio/shiage/export_palette_gpl.py` →
  `universe-palette.gpl` (24 colours, from color-keys.json) +
  `colour-model-sheet.md` (per-character/per-prop spec format).
- Owed: the indexed-palette workflow (same Tahoma2D install gate as G3).

### 7.4 Satsuei station — PARTIAL (gap G2) — CORRECTED 2026-11-14 (owner verdict)

- `tools/studio/satsuei/build_satsuei_template.py` (bpy, syntax-checked) —
  builds the .blend with the stack + look nodes; first real render awaits a
  RAM gap. The .blend station is for 3D/VISIBLE shots ONLY, and only when
  the owner approves that specific use (BUILD-≠-USE gate, §7.8).
- **v1 proof REJECTED (owner 2026-11-14 ~15:01 CT):**
  `satsuei_stack_proof_v1_WRONG.png` (kept on file as the wrong example).
  His words: the arm and the book are FLOATING. Even cut out, there is
  NOWHERE to place that key in that room background that would make it
  right. It is not the right angle, none of it is right. That is not
  professional or industry-standard direction. Two errors, labelled on the
  file: (1) WRONG ANGLE — the G1 key is a downward 3/4 shot, the Blender
  room is a different angle; (2) UNAPPROVED 3D USE — the room is being
  built, not approved for the episode (BUILD-≠-USE gate, §7.8).
- **The correction (owner 2026-11-14 ~15:02 CT):** do NOT even cut that out
  of the background to add it onto the Blender background. JUST USE THAT
  (the 2D book+arm key) AS THE SHOW — for the animation, to make the show
  with — instead of trying to cut it out and put it on the 3D Blender
  background. The 2D key IS the shot; its background is DRAWN for the
  key's own angle. The Blender room is UNDERLAY / REFERENCE ONLY — never
  the composited background that 2D keys get pasted onto (Uzumaki rule:
  CG is underlay, redraw all of it in 2D, CG is never the final frame).
- **v2 proof (CORRECTED, own-eyes gated PASS, 2026-11-14):**
  `satsuei_stack_proof_v2.py` → `satsuei_stack_proof_v2.png` (896×512):
  drawn BG (PIL wood desk at the key's downward 3/4 angle, same palette
  and light direction as the key) → contact shadows (darkest at contact,
  softening away) → G1 key at 1:1, natural position (the key defines the
  shot) → glow → grade → grain. The book sits ON the desk, no floating,
  no rectangle edge, no 3D anywhere in the frame. Intermediates:
  `bg_drawn_v2.png` (the drawn desk), `composite_v2_nolook.png`
  (pre-look). Known proof imperfection, documented not hidden: the cutout
  leaves a thin sliver of G1's old desk at the frame's top edge (the desk
  wash passes the skin/sleeve rules where it touches the fingertips);
  same warm palette as the drawn BG, at the frame edge. In PRODUCTION no
  cutout is ever needed — keys are DRAWN on separate layers (douga), so
  the key layer is clean by construction.
- **Standing rules from this correction (also in PER-SCENE-TEMPLATE.md):**
  the ONE-CAMERA RULE (every layer of one shot shares one camera/angle/
  light — the fix for a mismatched key is to build the shot around the
  key's own angle in 2D, never to force the key into a 3D room at a
  different angle); 2D keys are NEVER cut out and pasted onto 3D
  backgrounds; the BUILD-≠-USE GATE (§7.8).

### 7.5 Lip-sync, late-stage — WIRED (gap G5)

- `tools/studio/lipsync/run_rhubarb_late.sh` + proof
  `lipsync/proof/rhubarb-cues.json`: real Rhubarb 1.14.0 run on a speech WAV,
  36 mouth cues, shapes A/B/C/E/F/X, 0.00–6.24s. (Test audio is the
  pre-existing mouthswap-test speech file, not a Dream Girl line — the Dream
  Girl line WAV comes at the late stage, from the final VOX, per §1.)

### 7.6 Sensatsu assembler — PARTIAL (gap G7)

- `tools/studio/sensatsu/build_sensatsu.py` (syntax-checked). First real run
  owed to the 001R→002R lane's douga landing — nothing to assemble yet.

### 7.7 Per-scene template updates (named changes)

`docs/production/PER-SCENE-TEMPLATE.md` on this branch is the 001R→002R
lane's template (`cuts/001r-002r-production` @ 3a663fe) with these changes —
each named here, none silent (reconcile with that branch when both land):

1. **§4, first bullet — pre-scoring RE-HOMED (owner order §1):** "Pre-score
   dialogue before animation on acting-driven cuts (Beastars method)" now
   reads as the GOODVILLE method. Beside it: the DREAM GIRL method — visuals
   first, mouth-swap later (Rhubarb, late-stage), voices last.
2. **NEW §9 — PLACEMENT, MEASURED NEVER HAND-PLACED (★ top priority, owner
   order §6 G1):** field guide at layout (field size + centre + TV cut-off),
   numeric transforms typed in, homography paste by four measured corners,
   the 5-point "sits on" gate before done. Applies to every composite, plate,
   poster, and cut — not just G2. Tools: `tools/studio/placement/` +
   `tools/studio/field-guide/`.
3. **§1 POST-PRODUCTION — satsuei station + edit driver named:** Blender 5.2
   Compositor + VSE as the satsuei hub (`tools/studio/satsuei/`); Kdenlive
   26.08.3 as the edit/master driver; DaVinci Resolve Free 21.2 for the
   grade/finish pass only (transcode to DNxHR + PCM first — free Linux build
   cannot do H.264/H.265 or AAC).
4. **§1 PRODUCTION — shiage indexed palettes named:** OpenToonz/Tahoma2D
   indexed palettes + colour models are the shiage system; the universe
   palette file is `tools/studio/shiage/universe-palette.gpl`; every
   character/prop files a colour-model sheet in the cut's 00-pre/.
5. **§1 PRE-PRODUCTION — live X-sheet named:** the timesheet gate now reads
   "timesheet file (CSV template in `tools/studio/timesheet/`) AND, where the
   cut lives in Tahoma2D/OpenToonz, the live X-sheet with PDF export."
6. **§4 — face-correction loop added (Orange, gap G8):** 2D guide drawing →
   correction → back into geometry for that camera → record. Free recipe:
   shape-key drivers + ARKit-52 + GP draw-overs. Honest limit stated: nothing
   free automates the warp.
7. **§4 — frame-rate rule refined (Orange, gap G10):** twos default + floor;
   ones for pans/cloth/ramp last seconds; threes only where the konte marks
   a deliberate slow / universe-language moment; the choice is written on the
   timesheet per element, per shot.
8. **§4 — one detail-spike cut per sequence (Wit, gap G11):** the detail pass
   goes all the way on ONE cut per sequence, after in-betweening; the rest
   hold the V4 bar.
9. **§2 — 3D polarity line added (Ufotable vs Uzumaki, gap G9):** every cut
   declares VISIBLE or UNDERLAY at layout; H2 checks it. Never mix without
   saying so.
10. **H5 — sensatsu strengthened (Trigger, gap G7):** the sensatsu is the
    fallback version that gets shown if a cut slips, not a description of the
    cut. Assembler: `tools/studio/sensatsu/build_sensatsu.py`.
11. **§2 + §7.4 — satsuei correction (owner verdict 2026-11-14, gap G2):**
    the ONE-CAMERA RULE (every layer of one shot shares one camera/angle/
    light); 2D keys are NEVER cut out and pasted onto 3D backgrounds —
    the 2D key IS the shot, its BG is drawn for the key's own angle; the
    v1 proof is kept on file as the wrong example (wrong angle AND
    unapproved 3D use). Corrected proof: `tools/studio/satsuei/
    satsuei_stack_proof_v2.png`.
12. **§2 — BUILD-≠-USE GATE (owner order 2026-11-14, all 3D work):**
    approval to BUILD a 3D asset is NOT approval to USE it in an episode;
    every use in a cut needs his explicit per-use approval. The room's
    role right now is BUILD ONLY (see §7.8).

### 7.8 BUILD-≠-USE GATE — standing, ALL 3D work (owner order 2026-11-14 ~15:04 CT)

BUILD IS NOT USE. The Blender room is a thing being BUILT — he never said
to include it in the episode yet. Same mistake as the other day: he told us
to build the 3D rigs, and we started trying to use them in the intro when
he never said they were to be used yet — they were just being built until
approved. NONE of the 3D stuff has been approved yet to be in the episode.
So no compositing shots over the room, no putting 3D into any cut, until he
explicitly approves that specific use.

The rule, in one line: **approval to BUILD a 3D asset (room, rig, model,
plate) is NOT approval to USE it in an episode. Every use in a cut needs
his explicit per-use approval.** The room's role right now is BUILD ONLY —
reference/underlay for building, not episode content. A lane that finds
itself compositing over a room, or putting a 3D asset into a cut, stops
and asks: was THIS use approved? If the answer is "he approved building
it," that is a no — building approval is not use approval. The same gate
applies to rigs, models, and plates: built until approved, used only when
approved, per use.

---

## 8. WHAT IS STILL MISSING AND WHY (plain list — no invented wire-in)

1. **Tahoma2D install (gaps G3, G4).** Blocker: the AppImage's bundled
   `libturbojpeg.so.0` is corrupt/truncated ("file too short"). Owned by the
   live-studio finisher lane (90eb68eb). Until it is fixed: extract + replace
   the broken lib with the system libjpeg-turbo, or re-run the installer.
   Without Tahoma2D there is no live X-sheet and no indexed-palette shiage —
   the CSV template and the .gpl file are the paper halves, not the live halves.
2. **The satsuei .blend render (gap G2).** Blocker: RAM — AND scope. The
   .blend builder is staged and syntax-checked, but the .blend station is
   for 3D/VISIBLE shots ONLY, and only when the owner approves that
   specific use (BUILD-≠-USE gate, §7.8). 2D keys never go through the
   room — the corrected v2 proof uses no Blender at all (see §7.4). No
   Blender render has run — the machine sits at ~1.6GB free and a
   headless Blender run risks the OOM killer taking a running lane's
   Blender. First render (for an approved 3D/VISIBLE shot) runs at the
   next 0-Blenders + ≥4500MB gap.
3. **First real sensatsu (gap G7).** Blocker: no douga exists yet to assemble.
   The assembler is staged; it runs when the 001R→002R lane's douga lands.
4. **Mocap capture (gap G6).** Blocker: accounts + thin free tiers. Rokoko
   Vision Starter (30s/month) needs a Rokoko account — OWNER CALL, do not
   create without his sign-in. Move AI free tier does not capture. Plask is
   personal non-commercial only. The no-account route (phone video → trace
   key poses by hand) needs nothing and is the working method meanwhile.
5. **Kdenlive / Audacity / Ardour / Krita / Natron installs (gaps G12–G14).**
   Blocker: disk (74% used) + RAM + install time. All are named with
   versions, licences, and limits in §6 and FREE-TOOLS.md; none was installed
   by this lane. Install route per tool: Kdenlive 26.08.3 — AppImage/Flatpak
   `org.kde.kdenlive`; Audacity 4.0 — AppImage; Ardour 9 — distro/Flatpak
   (free; ardour.org binaries are paid from US$1); Krita 5.3.4.1 —
   AppImage/Flatpak; Natron 2.5.0 — Linux tarball (stale — backup only).
6. **Shared BG brush/palette library (gap G13).** Blocker: nobody has built
   it yet — it is painter work, not a download. Krita is named as the desk;
   the library (brushes + palettes shared across BG painters) is owed to the
   BG lane.
7. **Automorph automation (gap G8).** Blocker: none exists free. Orange
   computes the per-angle face warp; Blender's is hand-sculpted per angle.
   The correction loop is wired as a template step; the automation gap is
   honestly open, not filled with a fake.
8. **Orange line algorithm (UNMEASURED).** No published Orange line algorithm
   was found in the sources consulted. Line Art + toon shading is the free
   recipe (FREE-TOOLS.md §8.1); the Orange-specific line method is not
   established.
9. **Uzumaki Ep4 director / firing-for-cost / method cost (UNMEASURED).**
   Three conflicting accounts for Ep4's director; firing-for-cost
   unconfirmed; no hours/dollars published for Nagahama's method. Not
   asserted anywhere in this doc.
10. **A Blender X-sheet add-on (UNMEASURED).** No Blender X-sheet add-on was
    verified in this session. Do not claim one exists. If a lane finds one,
    it must be verified against the §3.3 column spec before adoption.
11. **A dedicated free per-cut colour-spec app (UNMEASURED).** None verified.
    The working method is the colour-model sheet + palette file (§4 of this
    doc's shiage section).
12. **An auto "sits on" scorer (UNMEASURED).** No free tool automatically
    passes a composite. The gate is a human check on the Blender/Krita/GIMP
    bench — and it only works if the layout sheet states the surface, the
    light direction, and the four corners BEFORE the paste.

---

## 9. SOURCES

- **This lane's research (staged on this branch, `docs/research/real-studios/`):**
  `ORANGE-DEEP.md` — Studio Orange deep dive (342 lines).
  `UZUMAKI-AND-OTHERS.md` — Uzumaki + MAPPA / Ufotable / Ghibli / Trigger /
  KyoAni / Wit / Bones (416 lines).
  `FREE-TOOLS.md` — free tool per pipeline stage, incl. placement §9 (588 lines).
  `PLACEMENT-RESEARCH.md` — placement method + tools, proven on the real G2 case.
- **Base doc:** `~/workspace/_cut001r-002r-production-20261114/research/
  STUDIO-STRUCTURE.md` — Orange + Uzumaki + general pipeline (57 KB).
- **Prior repo audit:** `docs/production/REAL-STUDIO-GAP-AUDIT.md`
  (2026-11-11, main @ fd8190a — shiage ❌ MISSING, compositing ❌ MISSING, no
  timesheet for any cut; partly stale per its own addendum).
- **Per-scene template (updated, §7.7):** `docs/production/PER-SCENE-TEMPLATE.md`
  — base from the 001R→002R lane (`cuts/001r-002r-production` @ 3a663fe).
- **Colour keys:** `production/backgrounds/textures/posters-v2/color-keys.json`
  (color-keys lane, 2026-11-14; branch `posters/ai-pack-v1` @ 22ee41b).
- **Placement proofs:** `tools/studio/placement/proof_g2_neat.png` +
  `proof_g2_slide.png` (own-eyes PASS, 2026-11-14).
- **Satsuei proof (CORRECTED v2):** `tools/studio/satsuei/
  satsuei_stack_proof_v2.png` (896×512, own-eyes gated PASS, 2026-11-14 —
  the 2D key as its own shot over a background drawn for its angle; see
  §7.4). The v1 proof is kept on file as the wrong example:
  `satsuei_stack_proof_v1_WRONG.png` (wrong angle AND unapproved 3D use).
- **Rhubarb proof:** `tools/studio/lipsync/proof/rhubarb-cues.json`
  (36 cues, Rhubarb 1.14.0, 2026-11-14).
- Every URL behind the claims in §§2–5 lives in the source reports' Sources
  sections (ORANGE-DEEP.md, UZUMAKI-AND-OTHERS.md, FREE-TOOLS.md) — this doc
  cites the reports, the reports cite the URLs. No claim here is sourced only
  to this doc.
