# TRANSITION COUNT CARD — 001R → CUT 101 (Transition Style One: Inception Zoom)

**Date:** 2026-11-14. **Branch:** `cuts/001r-002r-production`, NO MERGE.
**Frames:** 5 s, 168 f (24 fps → 48 fps at f73). **Drawings:** 132 fresh, all staged.
**Location:** `episodes/ep01/cut001r-002r/prod/transition/` (per layer) + this card in `post/`.
**Gate:** every drawing own-eyes checked (11 genga full-size; douga via phase contact
sheets + full-size spot reads). DPS never below 12. No rejected/unapproved material.
No Blender render launched by this lane (quality-bar lane's render running).

## 1. COUNTS PER LAYER (frames TR-01–TR-132)

| Layer | Total | AI | DRAWN | AI+DRAWN | AI share % | What it is |
|---|---|---|---|---|---|---|
| T-BG | 8 | 1 | 0 | 7 | 12.5% | Diary desk plate (1 held) + mirror room (TR-093–TR-100) |
| T-HANDS | 12 | 0 | 0 | 12 | 0.0% | Diary closed → opening (TR-001–TR-012) |
| T-PHOTO | 18 | 1 | 0 | 17 | 5.6% | Photograph revealed + held, zoom into it (TR-013–TR-030) |
| T-CHAR | 83 | 14 | 0 | 69 | 16.9% | Tammy alive in the photo + Quezada at the mirror (TR-031–TR-082, TR-101–TR-132) |
| T-PAGE | 11 | 0 | 0 | 11 | 0.0% | Page lift + page turn (TR-052, TR-083–TR-092) |
| T-FX | 0 | 0 | 0 | 0 | — | Petals/sparkles in the ramp — NOT DRAWN YET (owed) |
| **TOTAL** | **132** | **16** | **0** | **116** | **12.1%** | |

**Held plates (not counted in the 132):** T-BG diary-desk plate (`T-BG_diary-desk-plate_ai-drawn.png`,
1), T-PHOTO still (`T-PHOTO_tammy-001R-end-pose_still_drawn.png`, 1 — crop of the
approved V4 sheet panel 1; the only fully DRAWN item in the cut).

**AI share definition (HYBRID-METHOD §5):** AI ÷ total drawings per layer.
Pure-AI = 12.1%. The other 87.9% are AI+DRAWN: a generated base finished by hand
(composite, tint, cross-tattoo draw-over, text paint-out, perspective warp,
zoom crop, cross-dissolve). **Honest baseline:** no frame in this cut is drawn
from scratch — every frame starts from a generated base. The hand work is finish
and assembly, not from-scratch drawing. That is the fade path's starting point;
a future cut's fully-drawn frames are the climb, not something claimed here.

## 2. DPS PER PHASE (verified — frames ÷ seconds)

| Phase | Time | Frames | Drawings | dps | Genga |
|---|---|---|---|---|---|
| T1 — Diary establish | 0–2 s | f1–48 (24 fps) | TR-01–TR-24 (24) | 12 | G1 TR-01, G2 TR-13, G3 TR-24 |
| T2 — Zoom begins | 2–3 s | f49–72 (24 fps) | TR-25–TR-48 (24) | 24 | G4 TR-31, G5 TR-36 |
| T3 — Coming alive | 3–4 s | f73–120 (48 fps) | TR-49–TR-84 (36) | 36 | G6 TR-52, G7 TR-67, G8 TR-79 |
| T4 — Page turn + land | 4–5 s | f121–168 (48 fps) | TR-85–TR-132 (48) | 48 | G9 TR-93, G10 TR-101, G11 TR-132 |
| **Transition** | **5 s** | **168 f** | **132** | **12 → 48** | **11 keys** |

## 3. GENGA KEYS (11 — all finished by hand after generation)

| Key | Drawing | Route | Finish applied (hand) |
|---|---|---|---|
| G1 | TR-01 | Horde txt2img (WAI Illustrious, Simebone) | Hand tinted warm brown (skin-mask blend, own-eyes vs original) |
| G2 | TR-13 | PIL composite: Horde diary plate + approved V4 photo | Perspective paste, white photo border, soft shadow |
| G3 | TR-24 | PIL reframe of G2 (tighter crop) | — (reframe; fingers-on-photo-edge NOT drawn — see §5) |
| G4 | TR-31 | Horde img2img from V4 photo, denoise 0.50 (PARACAS) | Cross tattoo drawn on cheek (measured grid coords) |
| G5 | TR-36 | Horde img2img from G4, denoise 0.50 (PARACAS) | Cross tattoo drawn on cheek |
| G6 | TR-52 | PIL warp of G2 + G5 photo swap | Right page lifted by perspective warp + shadow |
| G7 | TR-67 | Horde img2img from G4, denoise 0.40 (PARACAS) | Cross tattoo drawn on cheek |
| G8 | TR-79 | Horde img2img from G4, denoise 0.50 (PARACAS) | Cross tattoo; edge fragments painted out |
| G9 | TR-93 | Horde img2img from cut101 bg-room-v2, denoise 0.45 (Simebone) | — |
| G10 | TR-101 | Horde img2img from cut101 start-f001, denoise 0.35 (Simebone) | 2 garbled wall-text clusters painted out (feathered) |
| G11 | TR-132 | Horde img2img from cut101 point-mid-f072, denoise 0.35 (Simebone) | 1 garbled wall-text cluster painted out (feathered) |

**Routes used:** AI Horde only (free). Leonardo / Qwen / Kaggle / free-image-gen
not needed — Horde delivered every generation. No card, no purchase, no new account.
Horde key: Mhvnsnt#544274 (kudos 25.0; slow_workers + allow_downgrade; r2:false).
Tammy jobs ran with `nsfw:true` (routing flag only — routes away from SFW workers
that return the CENSORED placeholder; content fully clothed).

## 4. DOUGA METHOD (how the 121 inbetweens were made)

- **T1 (TR-02–TR-12, TR-14–TR-23):** cross-dissolves between keys (G1→G2, G2→A4→G3).
  A4 = Horde img2img anchor (open diary + photo, hands settle).
- **T2 (TR-25–TR-30, TR-37–TR-48):** deterministic PIL zoom crops (camera move, not
  new poses) — photo centre (150,280) then face centre (448,300), scale 1.0→1.96.
- **T2/T3/T4 blends (TR-32–TR-35, TR-49–TR-51, TR-56–TR-66, TR-68–TR-69, TR-71–TR-75,
  TR-77–TR-78, TR-80–TR-81, TR-94–TR-100, TR-102–TR-109, TR-111–TR-119, TR-121–TR-127,
  TR-129–TR-131):** cross-dissolves between Horde anchors (V1–V5 Tammy micro-variants,
  Q1–Q3 Quezada arm variants) and keys.
- **T4 wipe (TR-85–TR-92):** outgoing portrait scales up + dissolves into G9 (page turn).
- No inbetween invents a new pose — each is the position between the keys at its frame
  (zoom %, blend %, page angle interpolated between genga).

## 5. KNOWN LIMITS — OWED, NOT HIDDEN

1. **T1 dissolve open — RESOLVED 2026-11-14 (commit 3, G2 rebuild lane).** The cover
   lift is now DRAWN: TR-002–TR-004, the pink cover foreshortening open as a rigid
   rotation around the spine (own-eyes gated — it reads as the diary opening itself).
   The loose-photo flip/slide is also drawn now: TR-005–TR-012, the photo revealed
   face-down, lifting, flipping edge-on, floating down and settling sticking off
   the left page. The old T1 contact sheet is kept as `post/contact-T1-v1.jpg`;
   `post/contact-T1.jpg` is the rebuilt sheet. Rebuild tooling: `tools/rebuild_g2.py`.
2. **T2 scale jump TR-030 → TR-031.** The zoom into the photo jumps scale at the
   cut into the full-bleed portrait (a jump into the photo, not a smooth zoom).
3. **Dissolve ghosting.** Mid-blend frames (TR-053/54, TR-083/84, TR-094–100, T4 wipe)
   show double-exposure ghosting — the dissolve language of this cut, stated here.
4. **G3 has no drawn fingers on the photo edge** — it is a reframe of G2.
5. **T-FX = 0.** No petals/sparkles drawn for the tier ramp yet — owed.
6. **Photo = V4 sheet portrait, not the 001R f96 render.** The 001R end-pose composite
   does not exist yet (production-line lane 6B, blocked on the quality-bar render).
   When it lands, the photo still can be swapped for the true f96 frame.
7. **Face gems:** only the cross tattoo was hand-added; the keys already carry
   gem-like dots from generation — no separate gem pass was done.
8. **Q2 dread tips read blue-teal** in TR-115–TR-120 (canon allows blue tips).
9. **G2 placement defect — RESOLVED 2026-11-14 (commit 3, G2 rebuild lane).** The
   original G2's photo was tilted ~4–5° off the page's perspective and floated with
   no contact shadow (owner's own-eyes catch, 2026-11-14 ~14:19 CT). The photo is
   rebuilt: edges parallel to the page's edges (same vanishing point), contact
   shadow so it sits on the page, sticking off the left/bottom edge DELIBERATELY —
   it is a loose photo that flipped and floated down there (owner's story, ~14:20
   CT), not a paste error. New photo quad [(78,172),(305,143),(312,486),(83,470)].
   G3 (TR-024), TR-014–TR-023, TR-025–TR-030, G6 (TR-052), TR-053/54 were
   re-derived from the new G2 by the same method. Count unchanged: 132 drawings.
10. **Rejected alternates (kept in the lane workdir, NOT staged as TR frames):**
   G1 v1 (dark abstract), G5/G7/G8 v1 (blue/rainbow eye drift), plate_diary_open v1/v2,
   plate_page_lift v1/v2 (no diary / no lift), T1 anchors a1/a2/a3 (no opening
   progression), a5 (duplicate of a4), plate_page_lift v3 (Horde faulted),
   plate_page_lift v4-first-try (CENSORED placeholder, md5 dc9322da — driver now
   rejects that md5).

## 6. FILES

- Drawings: `episodes/ep01/cut001r-002r/prod/transition/{T-BG,T-HANDS,T-PHOTO,T-CHAR,T-PAGE,T-FX}/`
  — 132 × `TR-NNN_<layer>_<origin>.png` (896×512) + 2 held plates.
- Contact sheets (gate record): `post/contact-T1.jpg` (rebuilt 2026-11-14, commit 3;
  the old sheet is `post/contact-T1-v1.jpg`), `contact-T2.jpg`,
  `contact-T3.jpg`, `contact-T4.jpg` + `post/contact-batchA.jpg`,
  `contact-batchB.jpg`, `contact-batchD1.jpg`.
- Tooling (reproducibility): `episodes/ep01/cut001r-002r/tools/horde_transition.py`
  (Horde driver), `tools/build_douga.py` (compositor), `tools/jobs-batch*.json`,
  `tools/rebuild_g2.py` (G2 loose-photo rebuild, commit 3).
- Method + counts: `HYBRID-METHOD.md`, `DRAWING-COUNTS.md`,
  `TRANSITION-001R-002R-TIMESHEET.md` (same dir).
