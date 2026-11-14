# DRAWING COUNTS — CUT 001R → TRANSITION → CUT 101 (owner's "002R")

**How these numbers were made:** counted from the storyboard timesheets
(`storyboard-e-konte-v1.md` §2.4 + §7 for 001R; §3 for CUT 101) and from the
owner's Transition Style One ramp (12 → 24 → 36 → 48 dps). Never guessed.
The transition's segment lengths are the lane's proposal — the owner gave the
ramp, not the lengths; he confirms or changes them.
**Counting rule (production-line design §0, dual-count):** both numbers are
reported — UNIQUE dps (fresh drawings per second on one layer) and LAYER-SUMMED
dps (all layers added). At a 24 fps master, unique dps caps at 24; 48 unique/s
needs a 48 fps master.

## 1. CUT 001R — 4 s | 96 f @ 24 fps (from the storyboard, verified)

| Layer | Drawings | Rate | Notes |
|---|---|---|---|
| Character body/face (C-01–C-46) | 46 | 12/s (twos) | Genga G1–G6; blink f73–92; end pose f93–96 |
| Hair layer (H-01, H-02) | 2 | inside the 48 | Hair-back swing f33–34; last strand settle f95–96 |
| Character total | **48** | **12 unique dps** | The plan's 48 = 46 + 2, per layer |
| FX — petals | 24 | on threes | |
| FX — sparkles | 8 | on threes | Sparkle ignites f85 at her cheekbone |
| FX total | **32** | **8/s** | |
| **Cut total (fresh drawings)** | **80** | **20 layer-summed dps** | BG plates are painted, not redrawn — 0 |
| BG | 2 plates (BG-1 far, BG-2 near) | held | Camera drift is the move, not redraws |

### 1A. GENERATED 001R CHARACTER SET — LANDED (2026-11-14, generation lane)
The planned 48 character drawings now exist as generated files (Horde img2img,
reference-driven from the approved V4 sheet, own-eyes gated). Staged at
`episodes/ep01/cut001r-002r/char/` on branch `cuts/001r-002r-production` (NO MERGE).
- **Genga (6):** G1c, G2, G3, G4b, G5, G6b — all PASS (conditional V3). G4/G6 first
  attempts failed (asymmetric eyes / close-up framing + sheet-text hallucination)
  and were re-probed; the failures are kept under `char/rejected/` as records.
- **Douga (48):** C-01–C-46 + H-01/H-02 — all PASS (conditional V3). 12 dps measured
  from files (48 drawings / 4 s, on twos). Blink confirmed (C-36 open → C-37
  half-closed → C-38 half-open → C-39+ open). Mouths closed pre-f61, moving f61–84
  ("oh. you're here."), closed f85+. End pose C-46 held f93–96.
- **Eye color (owner rule, voice call 2026-11-14 ~17:16 CT):** NOT locked; variation
  is NOT a defect. Default brown/amber (reference: C-15); blue is an accepted
  variant; never fail a drawing on eye color alone. Batch 3 (C-36–C-46, H-01/H-02)
  is all brown-default; earlier batches are mostly blue (accepted variants).
- **No zoompan (owner law, AGENTS.md 2026-11-14 ~16:38 CT):** real drawings on twos,
  no stills with pans/zooms anywhere. The 4% truck-in is a satsuei camera move
  over the BG plate, not a still standing in for motion.
- **Still owed for this cut:** FX layer (24 petals + 8 sparkles, §1) — separate layer,
  not part of the 48. Compositing waits for the satsuei step (post-production).
- **AI share:** character layer 100% AI base (48/48 generated, own-eyes gated);
  cut overall 48/80 = 60% so far (FX 0/32 pending).

## 2. TRANSITION STYLE ONE — INCEPTION ZOOM — 5 s | 168 f (LANE PROPOSAL)

The owner gave the ramp (12 → 24 → 36 → 48 dps, tier ramp V2 → V3 → V4,
landing on 48 by the page turn). The segment lengths below are this lane's
proposal to make that ramp concrete. **The fps switches from 24 to 48 at the
3-second mark** — the 36 and 48 dps phases cannot exist on a 24 fps master
(unique cap 24). The transition is the 48 fps-master exception the line design
allows for ramp moments.

| Beat | Time | Frames | fps | dps | Fresh drawings | What happens |
|---|---|---|---|---|---|---|
| T1 — Diary establish | 0–2 s | f1–48 | 24 | 12 | 24 | Diary closed → open; hands settle on it; the photograph inside is revealed (Tammy's 001R end pose, as a photo). Flip-book feel. Genga: diary closed, diary open, hands on diary, photo revealed. |
| T2 — Zoom begins | 2–3 s | f49–72 | 24 | 24 | 24 | Slow zoom INTO the photograph. The photo's Tammy's eyes begin to move — the first sign it is alive. Genga: zoom mid, eyes first move. |
| T3 — Coming alive | 3–4 s | f73–120 | 48 | 36 | 36 | The photo breathes; Tammy moves inside it; the page begins to lift. Tier V3. Mixed twos/threes at 48 fps (3 drawings per 4 frames). Genga: photo Tammy turns, page begins to lift. |
| T4 — Page turn + land | 4–5 s | f121–168 | 48 | 48 | 48 | The page turns; lands in CUT 101 in full motion at 48 dps, ones at 48 fps. Genga: page mid-turn, page gone, land frame (Quezada mirror — the first frame of 101). |
| **Transition total** | **5 s** | **168 f** | **24→48** | **12→48** | **132** | **+ FX (petals/sparkles as the tier ramps) — counted separately when drawn, not in the 132** |

**Genga total for the transition: 11 keys** (T1: 4, T2: 2, T3: 2, T4: 3).
**What is NOT in the 132:** the FX layer (counted when drawn), the diary-surface
plate (1 held plate), the photograph still (1 still — the photo itself is not a
drawing, the drawings are Tammy moving inside it).

## 3. CUT 101 — QUEZADA, MORNING — 20 s | 480 f @ 24 fps (from the storyboard)

| Layer | Drawings | Rate | Notes |
|---|---|---|---|
| Character (Quezada, twos) | 240 | 12 unique dps | Point extends f1–144; hold f145–288 (breath only); notices f433–480 (head tilt). P-017 CU ending beat f433–480 = 24 of the 240. |
| Stand spectral layer (threes) | 48 | on threes | Blue shape forms f289–432. Separate layer — the Stand is part of the character, not a glow pasted on top. |
| Shimmer swell (SFX layer) | TBD | — | The konte does not number it. Counted when the drawings exist — do not guess it here. |
| **Cut total (fresh drawings)** | **288** | **14.4 layer-summed dps** | 240 + 48 (+ shimmer TBD) |
| BG | Room plate (EP01 scene lane) | held | Mirror + posters; FG bed/pouch |

## 4. THE STRETCH — TOTALS

| | 001R | Transition | CUT 101 | **Stretch total** |
|---|---|---|---|---|
| Screen time | 4 s | 5 s | 20 s | **29 s** |
| Frames | 96 | 168 | 480 | **744 f** |
| Fresh drawings | 80 | 132 | 288 | **500** |
| Unique char dps | 12 | 12 → 48 (ramp) | 12 | — |
| Layer-summed dps | 20 | 26.4 avg | 14.4 | **17.2 avg** |
| Genga keys | 6 | 11 | (konte: point/hold/notice — keys counted when the cut's timing chart is built) | **17+** |

## 5. THE HONEST 48-DPS NOTE — READ THIS BEFORE QUOTING 48

- 48 UNIQUE drawings per second requires a 48 fps master. At 24 fps the cap is
  24 unique/s — that is arithmetic, not opinion.
- This stretch hits 48 unique/s in exactly one place: the transition's last
  2 seconds (T3–T4, 48 fps master). That is the design: the transition is the
  ramp into full motion, and the landing is the 48.
- CUT 101 runs at 24 fps on twos. Its action peaks are 12 unique/s + the Stand
  layer. It does not hit 48, and this lane does not claim it does.
- The episode's 48-dps budget (660 s × 48 = 31,680 drawings) is NOT met by this
  stretch and is not claimed here. This stretch is the METHOD proof (layers
  separated, hybrid AI/draw working, counts honest) — not the budget proof.
  The budget is faced cut by cut, with this counts table repeated per scene.
- DPS is never below 12 undisclosed. Any beat under 12 dps is marked
  universe-language (deliberate) or it fails the gate.

## 6. THE PER-SCENE COUNTS TABLE (every later scene repeats this shape)

| Cut | Seconds | Frames | fps | Char drawings | FX drawings | Total fresh | Unique dps | Layer-summed dps | AI share % |
|---|---|---|---|---|---|---|---|---|---|
| 001R | 4 | 96 | 24 | 48 | 32 | 80 | 12 | 20 | char 100% AI base (48/48 landed); FX 0/32 — cut 60% so far |
| TRANSITION 001R→101 | 5 | 168 | 24→48 | 132 | TBD | 132+ | 12→48 | 26.4 | (first AI-share measurement) |
| 101 | 20 | 480 | 24 | 240 | 48+ | 288+ | 12 | 14.4 | (counted when the cut is built) |
