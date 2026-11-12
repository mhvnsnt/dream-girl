# PRE-PRODUCTION PIPELINE — Dream Girl (Arc System Works standard)

**Status:** staged 2026-11-12 by the industry-standard pull-in lane.
**Why this doc exists (owner 08:55 CT Nov 12):** Arc System Works has a rigorous
2D pre-production pipeline. Pre-production is as important as production and
post-production — weak pre-production breaks both, and that is where we keep
failing. This doc sets the Arc standard, audits Dream Girl against it, and gives
the plan to close every gap. **No cut starts production until its pre-production
pack is complete AND gated (see §4).**

---

## 1. The Arc System Works standard

### 1.1 BlazBlue 5-stage character pipeline (Siliconera)

1. **2D concepts first** — every character starts as 2D concepts; EACH animation
   frame's pose is drawn by hand before any 3D. ~1,000 frames per character;
   ~19,000 sprites tweaked.
2. **3D model posed per concept** — model made + posed according to the
   concepts/frames.
3. **3D → consistent 2D line image** — the 3D model is used to create a
   consistent 2D line image as a guide for the final sprite.
4. **Light / shadow + detail per frame** — applied frame by frame.
5. **Final sprite (dot image)** — turned into the finished sprite.

### 1.2 Konte (the storyboard that carries the whole cut)

Konte = storyboard with **frame-by-frame details + annotations** — not just panels.
The BlazBlue konte for Rachel's falling animation carries dress-motion notes and
Nago's reaction notes on the same page. Every frame is accounted for in meticulous
animation notes. Dream Girl's e-konte (57 panels) is the same instrument — panels
WITH per-frame motion notes, not panels alone.

### 1.3 Style frame locked in pre-production (UDIT cel-shading process)

Before touching 3D, the style frame answers: how many shadow steps (2–3), outline
thickness, rim light, shiny-material behavior. The style frame is the visual
reference that holds aesthetic coherence for months. **Cel shading is an
art-direction decision from concept art, NOT a filter at the end.** (Dream Girl:
the V4 sheet of record + palette + Arc method = the style frame; see gap #9.)

### 1.4 Real-time engine preview as the coordination point (Xrd / Strive)

Xrd: real-time shading during modeling (UE3 shader editor) — artists see changes
without export. Strive: 2D art + modelling + animation + effects + programming
coordinated around a real-time engine preview, not isolated clips. Dream Girl
equivalent: the Blender EEVEE viewport + the Arc demo clip is the preview; no
stage works in isolation from it.

### 1.5 The Japan 2D pipeline order (Mariana Lira / ufotable — the stage sequence)

Layout (key animation + background sketches) → Background Painting → Genga (key
drawings / tie-down) → Douga (clean-up + in-betweens) → Coloring → Compositing
(colored animation + backgrounds + 3D + effects + color correction merged).
ufotable's 6-step fight-scene pipeline: Storyboard → Key Animation → In-Betweening
(in-house) → Effects Animation (separate team, synced precisely) → Compositing →
Review & Revision (multiple screenings). Voice recording in Japan happens AFTER
animation (animators work without audio) — the West records first. Dream Girl
records VOX against the animatic (see gap #5).

---

## 2. Dream Girl pre-production audit (against the Arc standard)

| # | Arc standard | What DG has | What is MISSING | Plan to close |
|---|---|---|---|---|
| 1 | Storyboard complete (all panels) | 31 of 57 panels on main | 26 missing (Act 1 P-017–P-033 = 17; Act 2 P-034–P-038, P-040, P-045–P-047 = 9) | Draw the 26 panels (built-in gen, sheet-conditioned) as part of the Opening build. GATE: no cut starts douga until its panels exist. |
| 2 | Animatic (timed story reel) | NONE — we skip it | Whole animatic missing (31 panels + 20 manga pages + konte timing + VOX lines, untimed) | Build the animatic FIRST before the next douga. GATE: animatic approved before douga starts. |
| 3 | Frame maps on main (play-order truth) | FRAME-MAP-000A/000B only on cut branches + local workdirs (404 on main) | Not staged to main | Stage both frame maps to main. GATE: no assembly without a frame map on main. |
| 4 | Cut specs filled | 3 of 41 filled (000A/000B/001R) | 38 TBD shells | Fill cut specs as part of pre-production per cut. GATE: cut spec filled before douga. |
| 5 | Voice references held | 0 of 8 held (donor-clip approval owed) | All 8 voice refs missing; VOX-DIARY + VOX-QUEZADA unrecorded | Owner donor-clip approval per character. GATE: voice ref held before VOX recording. |
| 6 | BGM/SE cues per cut | Intro 13 cues filled; Acts 1–3 TBD; music lane running | BGM/SE cue sheet incomplete | Music lane fills cues per cut. GATE: cue sheet filled before satsuei. |
| 7 | Layout-pass artifact | NONE | No layout pass (staging, camera, background composition per shot) | Layout pass per cut from the e-konte (positions, camera moves, background comp). GATE: layout approved before genga. |
| 8 | Picture lock | NONE | No picture-lock step (locked edit before final render/comp) | Add picture-lock gate: animatic + layout + timing locked before final comp; no changes after lock without owner say. |
| 9 | Style frame locked | PARTIAL (palette in bible/, V4 sheet of record, logo) | No single signed-off STYLE FRAME doc (shadow steps, outline thickness, rim, material behavior per character) | Write the DG style frame (from V4 sheet + palette + Arc method) and lock it. GATE: style frame signed before new-character production. |
| 10 | Per-frame notes (konte annotations) | e-konte exists (57 panels, timing law) | Konte annotations per frame (motion notes, dress/hair notes, reactions) not yet written per cut | Add per-frame notes to each cut spec as cuts are boarded. |

---

## 3. Closure plan (priority order)

1. **Style frame (#9)** — write it now from existing locked material (V4 sheet,
   palette, logo, Arc method). Cheapest close, unblocks all character work.
2. **Frame maps to main (#3)** — stage 000A/000B. Pure staging, no new art.
3. **Animatic (#2)** — build from the 31 panels + timing law + VOX lines.
   This is the single highest-leverage close: it is the rehearsal the whole
   pipeline is missing.
4. **26 panels (#1)** — draw in Opening-build order.
5. **Cut specs (#4) + per-frame notes (#10)** — fill per cut as boarded.
6. **Layout pass (#7)** — add the artifact per cut (positions, camera, BG comp).
7. **Voice refs (#5)** — owner donor-clip approvals, per character.
8. **BGM/SE cues (#6)** — music lane, per cut.
9. **Picture lock (#8)** — process gate, no asset needed.

## 4. The pre-production gate rule (BINDING)

**No cut starts production (douga / rig / render) until its pre-production pack is
complete AND gated:** panels drawn + animatic timed + frame map on main + cut spec
filled + layout passed + style frame locked. **Picture lock before final comp.**
This is the foundation — weak pre-production breaks production + post. A cut that
starts production without its pack is stopped, not patched.
