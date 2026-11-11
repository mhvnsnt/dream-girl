# DREAM GIRL — EPISODE 1 — MANGA STORYBOARD (e-konte) v1

> **Status:** STORYBOARD DRAFT v1 — **NO owner approval claimed.** Owner approves
> one cut at a time (PRODUCTION-PLAN.md). This document is the manga the anime is
> built from: panel-by-panel, with drawings, camera, timing, dialogue placement.
> **Do NOT commit to any repo from this lane** — coordinator lands it.
>
> **Sources (read-only scratch clone):** `docs/BIBLE.md`, `docs/CAST.md`,
> `episodes/ep01/PRODUCTION-PLAN.md`, `docs/ANIME-PRODUCTION-STANDARDS.md`,
> `docs/production/MUSE-OPERATING-RULES.md`,
> `docs/production/CHARACTER-RIG-STANDARD.md`, `docs/VISION.md`,
> `docs/production/COLOR-AND-BACKGROUND-STANDARDS.md`.
>
> **Script status:** the script draft is being written in parallel by another lane
> and had **not landed** when this storyboard was drawn. This e-konte is therefore
> built on the PRODUCTION-PLAN + Bible + Vision (Tammy mystery / parasocial intro;
> B&W manga intro over moving pink pulling into colour; side characters carry the
> show; Janae enters ~EP5). Every beat that is NOT in those sources is marked
> **[ASSUMED — map to script draft when it lands]** in the panel notes, and every
> line of dialogue in this document is **STORYBOARD PLACEHOLDER dialogue for
> placement and timing only** — it is NOT script canon and must be replaced /
> approved against the script draft. See §9 Assumption & Flag Log and §10
> Script-Mapping Table.
>
> **Episode working title (storyboard only, not canon):** EP1 — "The Girl in the
> Diary" **[ASSUMED title — owner/script to confirm]**.
> **Runtime target (v1):** 11 min 00 s = 660.0 s = **15,840 frames @ 24 fps**.
> This is a half-length EP1 e-konte. A full 22-minute expansion is a v2 call
> with the owner and the script draft. All cut durations in §8 sum to 15,840 f.
>
> **Cover of record:** `designs/cover-layout-v3.png` / `designs/cover-ep1-default.ora`
> (owner-approved 2026-11-10 16:43 CT) is the EP1 cover. This storyboard opens
> from that cover's language — it does not redesign it.
>
> **VOICE SCOPE UPDATE (owner, 2026-11-11 13:14 CT) — read first, it changes
> every dialogue note in this document:** the show's voices are **AI voiceovers
> from a top-level PROSODY-capable voice-weights system — one voice per
> character, fitted to them (anime voices)**. A **dedicated voice-weights lane
> runs in parallel and owns the system build; this storyboard does NOT build a
> competing voice system** and specifies no model, weights, or vendor. What this
> e-konte DOES do: every dialogue line feeds that system as
> `line → character voice-profile slot → AI voiceover`, and every dialogue note
> below therefore gives the **character's voice-profile slot + prosody/emotion
> direction** (pace, pitch contour, breath, emphasis) instead of assuming
> owner-recorded lines. **The owner gates every character's voice by hearing
> samples** — no voice in this document is claimed approved, cast, or final
> until he has heard its sample and ruled. See §0.7 for the profile slots and
> §11 for the EP1 voice-feed table (every [PH] line mapped to its slot).

---

## 0. HOW TO READ THIS E-KONTE

### 0.1 Panel entry format (every panel has all nine fields)

| Field | Meaning |
|---|---|
| **Panel / Cut** | Panel number (continuous P-001…) + cut number (e.g. CUT 001R). One cut = one continuous camera setup / one timesheet. |
| **Page / position** | Manga-page position in this e-konte (e.g. `p.01, panel 2 of 4, top-right`) + screen position (16:9 frame, 1920×1080). Manga reading order is right-to-left, top-to-bottom, per the show's manga identity; the e-konte pages follow that order. |
| **Drawing description** | What the key animator draws. Character, pose, expression, costume, background, framing — detailed enough to draw from. Likeness anchors are named, never assumed. |
| **Camera** | Shot size, angle, movement/drift, multiplane layer behaviour. Camera MOVES on real drawings — never a Ken Burns pan on a still (banned: ANIME-PRODUCTION-STANDARDS + MUSE-OPERATING-RULES). |
| **Timing** | Frames @ 24 fps + seconds, and the drawing rate (on twos / threes / ones). Holds are stated as holds, with the drawing that holds. |
| **Dialogue / SFX placement** | Speech-balloon / caption / SFX placement in the frame (manga position) AND the timed line for the anime (in/out frames). Placeholder dialogue is marked `[PH]`. |
| **Notes** | Likeness anchor used, art language (PRIMARY diary / SECONDARY buckle — see §0.3), FX, rig piece names, cross-refs. |

### 0.2 Timing law (from ANIME-PRODUCTION-STANDARDS.md — the law, not a suggestion)

- Playback **24 fps**. **On twos = 12 fresh character drawings / second** (standard).
  **On threes = 8 / second** (slow / easy motion, FX, sparkles). **On ones = 24 / second**
  (action peaks only: impacts, runs, Stand manifestations, transformation beats).
- Framerate modulation inside a cut is normal — the timesheet states it per beat.
- **Layers stack:** character + background plates + FX each carry their own drawings,
  so a busy second holds drawings from several layers at once — that is how a cut
  reaches the 40–80 drawings/second *feel* of real anime without any single layer
  running on ones throughout. Every cut ships with its drawing count stated layer
  by layer (§7) so the count is checkable.
- **BANNED as episode content:** a still image held 3+ seconds with only pan/zoom/
  lighting/music; slides with no drawings; anything with no real movement.
  A hold is legal only when it is a *drawn* pose hold inside a cut whose other
  layers are still moving (breath, hair, BG drift, FX) — and the hold length is
  stated in the timesheet.
- Timesheets are per cut: 24 f = 1 s. Frame counts below are exact; seconds are
  frames ÷ 24, rounded to 2 dp.

### 0.3 Art languages (BIBLE.md — never mix them up)

- **PRIMARY — the Diary (the show itself).** Pink diary / journal feeling,
  Sanrio (Hello Kitty) × Sailor Moon packaging, female audience. Intro: B&W manga
  over moving pink; episode pulls into full colour. Detail: **Junji Ito** — cute
  but VERY detailed. Engine/cadence: DBZ (old + new) × Naruto × Sailor Moon ×
  Yu Yu Hakusho × MHA × JoJo — vibe/flow, not style copy. **All characters,
  story, and main visuals live here.**
- **SECONDARY — the Buckle Art (world dressing only).** Janae Vanenburg II's
  hand-sculpted belt buckles: glossy resin cartoon faces, exaggerated lips/lashes/
  cheeks, grillz + braces, stars, crowns, piercings, candy colours, high-gloss
  shine. Lives ONLY on small things — logos, transitions, items, props, signage,
  product shots. **Characters do NOT look like buckles. No buckle faces on people.**
  If a shot could be read as either language, it is PRIMARY unless it is a small
  item / transition / logo — then SECONDARY.
- **Dark pole (underlying light grammar):** Junji Ito + **Tokyo Ghoul + Psycho-Pass-
  style darkness and lighting, done the 2D anime way** — deep drowned-out darks,
  colours swallowed by shadow, hard dramatic light. Sits UNDER and AGAINST bright
  washed-out old-school pastel Sanrio colour. **Style only — NOT a setting change:
  no cyberpunk, no futurism.** The world stays the diary world.
- **Logo (locked):** `DREAM GIRL` in the hand-lettered diary font, **two dots over
  the i in GIRL**, underneath big Japanese `ドリームガール`; mark = **A — BUNNY +
  HEART inside a clean circle** (ring outer 55 / stroke 13, Fibonacci).
  Logo appears on the title card (CUT 000F) and transitions only — never restyled.

### 0.4 Likeness locks used by every drawing (BIBLE.md + CAST.md — check before drawing)

- **TAMMY FUDO (#1, lead, mystery) — sheet of record V4:** eyes **v1** (very large,
  round, glossy, sparkle highlights, thick lashes); nose + lips **v2** (defined
  bridge, rounded highlighted tip, septum hoop; full glossy nude-brown lips —
  owner calibration: ~50% fatter/bigger than v5's first pass); body **v3 = OFFICIAL
  BODY** (thick and curvaceous — full bust, soft waist, thick thighs); outfits ALL
  saved — A: black dress, white filigree; B: black knit off-shoulder sweater +
  spiked / bat-wing heart chokers; C: ribbed off-shoulder sweater-dress. Face:
  soft OVAL, full cheeks, NOT a sharp anime V-face. Brows thin, high-arched, drawn
  on, big lid space. Heavy pink blush draped across cheeks AND nose bridge
  (doll/igari), dewy highlight on nose + cheekbones. Marks: small black CROSS
  tattoo under one eye on the cheekbone; nose piercing; occasional face gems.
  **SKIN: warm brown — LOCKED in every hair colour, every outfit, every form.
  Never lightened (Skin-Tone Lock).** Hair: royal blue (main) / black / pastel
  pink / red *RARE* / blonde / silver — hair colour varies, identity does not.
  Kit: bat-wing heart choker, spiked choker, long coffin nails (often pink/blue),
  off-shoulder knits, drawing tablet. **Presence: PARASOCIAL** — glimpses,
  diary-pages, posts-within-the-show; known ABOUT, not hung out with. That
  distance IS the mystery. She is the centre even while rarely appearing.
- **QUEZADA CHRISTOPHER — Stand user.** Light skin (locked), slim face, light
  stubble, dark eyes usually half-covered by hair. Thick dark dreadlocks, shoulder
  length, several locks ALWAYS hang in front of the face over the eyes (silhouette
  signature). Septum ring, always. **Branch mark: thin black branch/twig tattoo
  under one eye** (under right eye in primary ref; verify per drawing — selfie
  mirroring possible; the mark is non-negotiable). **FULL neck tattoo, heavy dark
  coverage wrapping the whole neck, eye-like symbol at throat, geometric elements
  — never a bare neck.** Hands: letters/symbols tattooed across fingers and backs
  of both hands (bold black lettering; one small triangle on an index finger;
  exact letters partly UNREADABLE in refs — draw lettered fingers as a class,
  specific glyphs only where a ref proves them). Forearm tattoos both sides
  (incl. music-clef-like symbol + geometric pieces). Wardrobe: black gothic
  graphic tees, stacked strapped black pants with chains, huge platform boots,
  crossbody pouch. **Power: TWO spectral light-bodies, BLUE and RED/PINK,
  emanate from him** (Afterglow system, cape-jones) — part of the character,
  not an effect added later. Signature pointing pose.
- **OZZIE BLACKHEART (prod. name Dion Blackhart) — 5'6" CANON (his own word).**
  Base face is the standard in ALL THREE forms; zombie form looks like HIM first,
  less zombified. Forms: BASE (durag, piercings, Cuban chain); #BEAUWAY (wigged —
  long rainbow wig, black cowboy hat, Scream tee, stacked chains); #DEADBEAU
  (zombie — pale grey-green skin, dark-ringed eyes, one small stitched scar,
  piercings intact, tattered black + fishnet, leaf pendant, ruined street).
  **BLOOD LAW: blood from Ozzie is BLACK at all times, in every form. The only
  RED blood is when he BITES someone — the bite's blood.** Perception language:
  he may READ tall in some scenes (framing/presence); canon height never changes.
- **MONTRAY BROOKS — skater.** Dreads + short beard; Quickie Mart cap (Champions
  cap in teacher look); lean skater build; big-grin energy. White patched jumpsuit
  (teacher), yellow headwrap variant, glasses + dread-topknot variant. Board:
  pink board (2018 bowl photo). Role: skate lessons, #universityofskate.
- **BOOCHIE BOO — comedic-relief villain / anti-hero.** Tall afro (mohawk with
  shaved sides in close-up), clear-frame glasses, light mustache + chin scruff,
  light-brown skin, slim face, cross earrings, layered chains + cross pendant,
  flashy dragon-pattern jacket / happi, crossbody pouch, katana as accessory
  (sheathed). Afro Samurai silhouette × Sharp-style slick pimp talk × Eddy
  schemer × yakuza-anime flash; Team Rocket-style comic villain, heart = good,
  loyalty = whoever the angle favours. Scheming grin is an identity anchor.
  **CAVEAT: built from ONE portrait photo; full body is extrapolation until he
  sends a real full-body shot — flag any full-body invention in notes.**
- **TERICO VEGA — NO DRAG (owner correction 2026-11-10 — the drag images on his
  page are memes of other people, not him).** Heavyset build, full thick beard,
  short fade, warm open expression, freckles, left-ear stud. Born Feb 4, 1992
  (age 34). Motto verbatim: "silver has no worth until it's refined." Silver
  ingot stamped REFINED is his motif. Looks: plaid flannel (main), grey hoodie +
  black cap, leather jacket + bow tie + vinyl (host). **Likeness tier: DEFAULT
  (v3 locked) reads almost too realistic — UPGRADED tier pushes 10–20% MORE
  ANIME in eyes + detail at Junji Ito level, same identity. This e-konte draws
  DEFAULT unless a panel says UPGRADED.**
- **JANAE VANENBURG II (#2) — enters ~EP5. NOT IN EP1 except the tease in
  CUTS 308/310 (see §5).** For the tease only: long straight black hair past chest,
  dramatic winged liner, full glossy lips, hoops, nose piercing, thick curvaceous
  build, star-buckle studded belt. Her BUCKLE ART is the secondary language
  (see §0.3). Do not draw her face in EP1 — the tease is a buckle / poster /
  phone-screen object, never a character appearance.
- **LIKENESS TIERS (general):** DEFAULT = locked starter likeness, base for all
  everyday art, original always on file. UPGRADED = secondary likeness, same
  anchors, same identity, more features/detail toward that character's ideal
  show read. Art may move between tiers; **identity and anchors NEVER move.**
  Drift (rendering, detail density, minor proportion wobble) is acceptable;
  breaking an anchor is not — the drawing does not ship.

### 0.5 Rig / piece naming (CHARACTER-RIG-STANDARD.md)

- Blender Grease Pencil 2D cutout puppets on rig/template-v1 (37 bones, 24
  drivers, 10-drawing mouth library, 4-state eye sandwich + gaze, pose library).
- Pieces separated from APPROVED cutouts — never one flat image bent as a single
  piece. **Geometric mask-cuts of a flat figure are NOT pieces** (owner rejection
  2026-11-11). Naming: `DG_<CHAR>_<VIEW>_<PART>` (e.g. `DG_TAMMY_FRONT_EYES`,
  `DG_TAMMY_FRONT_MOUTH`, `DG_TAMMY_FRONT_HEADCOMP`). Head comp draw order:
  EYES / MOUTH / HEAD BASE / EARS. Eye library: labelled states + one assembled
  blink cycle. Mouth library: at minimum NEUTRAL + HAPPY phoneme sets.
- Tammy 001R pieces (per PRODUCTION-PLAN): hair-back, hair-front, head/face base,
  eyes set, mouth set, neck/choker, torso/dress, arm L/R (upper/fore/hand),
  legs L/R, boots, tablet+hand.
- Voices / SFX / music are laid in post; clips are built silent. Dialogue timing
  in this e-konte is for lip-sync / mouth-library planning, not a sound mix.
- **VOICES — feed, not build (owner 2026-11-11 13:14 CT):** dialogue lines in this
  e-konte are FEEDSTOCK for the parallel voice-weights lane's prosody-capable
  AI voiceover system (one voice per character, anime voices, fitted to each
  character). This lane builds no voice model, no weights, no recording pipeline.
  Each dialogue entry names `VOX-<CHARACTER>` + prosody/emotion direction
  (see §0.7). The voice-weights lane owns casting-by-sample: the owner hears a
  sample per character and gates it. Until he rules, every voice slot is
  PROVISIONAL. Mouth-library planning uses the line's phoneme shape + prosody
  timing (pauses, stressed syllables, breaths), which the storyboard states
  per line — the voice system supplies the actual audio performance.

### 0.7 Voice-profile slots (prosody-capable AI voiceover — owner 2026-11-11 13:14 CT)

One voice per character. Slots are STORYBOARD directions for the voice-weights
lane, not castings and not approvals. The owner gates each by hearing samples.
Prosody direction is written per line in the panels (pace / pitch / breath /
emphasis / emotion arc); the slot table below is the character's default.
No character's voice is owner-recorded in this document; do not read any
dialogue note as "owner will record this."

| Slot | Character | Default prosody direction (for the voice-weights lane) | EP1 use |
|---|---|---|---|
| `VOX-TAMMY` | Tammy Fudo | Soft, clear anime soprano, close-mic intimate; slow pace, long vowels, breath before a sentence, pitch rises gently at the end of a shy thought and settles low on a true one; almost-whisper on diary lines, never shrill, never flat. Emotion arc: guarded → tender → gone (she leaves before the feeling lands). | Diary captions + 2 short spoken lines only (parasocial rule — she is heard rarely, like a post you replay). |
| `VOX-DIARY` | Diary / caption voice (read as Tammy's written voice) | Same family as VOX-TAMMY but flatter, handwritten pace — reads like a diary entry being read aloud to yourself; pauses at commas, no performance swell. Used for on-screen handwritten captions. If the voice-weights lane folds this into VOX-TAMMY, that is their call — storyboard keeps the slots separate so the choice stays visible. | All handwritten caption lines in the intro + diary inserts. |
| `VOX-QUEZADA` | Quezada Christopher | Low, calm, dry, unhurried baritone; words land flat and then the Stand answers with a low harmonic shimmer (FX, not a second voice). Prosody: short sentences, long pauses between them, emphasis on the verb. Never raised — the power does the shouting. | Act 1–3, Stand beats. |
| `VOX-OZZIE` | Ozzie Blackheart | Warm low voice with a grin in it in BASE form; #BEAUWAY lifts brighter, faster, showier; #DEADBEAU drops to a slow, wet, hollow drawl (still recognisably him — same slot, prosody shift, not a new voice). Laugh is a signature: short, delighted, then cut off. | Act 1–3, transformation beats. |
| `VOX-MONTRAY` | Montray Brooks | Bright, open, big-grin tenor; fast skater cadence, upward lilt, laughs mid-sentence; teacher mode slows down, warms, explains in short bursts. Breathless after a trick, never out of breath in dialogue. | Act 1–2, skate / teacher beats. |
| `VOX-BOOCHIE` | Boochie Boo | Slick, fast-talking, scheming tenor; conspiratorial lean-in on the setup, punchline snapped fast, then a delighted cackle; pauses to let the scheme land. Comic timing is the prosody — the lane should weight pause-length as a parameter. | Act 1–3, scheme beats. |
| `VOX-TERICO` | Terico Vega | Warm, round, hearty baritone; slow, refined, deliberate — "silver refined" pacing; laugh is full and genuine, never forced; sincerity lands by slowing down, not by getting louder. | Act 1–3, host / heart beats. |
| `VOX-JANAE` | Janae Vanenburg II | **RESERVED — no EP1 lines.** Slot defined now so the voice-weights lane does not have to retrofit it at EP5: loud, outgoing, present, big social energy, fast and declarative with a singer's lift. No sample is requested in EP1; the tease in CUT 310 is a silent prop (buckle/poster), never a voice. | EP1: none. EP5+: present. |

SFX / music: separate post layers, not voice slots. Stand manifestation, transformation,
and diary-page sounds are SFX notes in the panels (e.g. `SFX: low shimmer swell`),
never dialogue.

### 0.6 Page map (this e-konte)

| Pages | Content | Cuts | Runtime |
|---|---|---|---|
| p.01–04 | §1 OPENING — B&W manga intro over moving pink, pulling into colour | 000A–000F | 0:00–1:30 (90 s) |
| p.04–05 | §2 CUT 001R — Tammy colour-reveal performance (full timesheet) | 001R | 1:30–1:34 (4 s) |
| p.06–11 | §3 ACT 1 — the side characters carry the show (day in the diary world) | 101–112 | 1:34–5:34 (240 s) |
| p.12–16 | §4 ACT 2 — Quezada's Stand wakes / Ozzie turns / the diary answers | 201–212 | 5:34–9:04 (210 s) |
| p.17–20 | §5 ACT 3 — convergence at the diary page / Tammy glimpse / hook | 301–310 | 9:04–11:00 (116 s) |
| — | §6 ED card + next-episode preview | ED | inside 301–310 total |
| — | §7–§11 Tables, flags, script mapping, voice feed | — | — |

Manga pages are the storyboard's own pagination (p.01…), NOT the in-show diary
pages (those are props inside panels, numbered in-panel as `Diary p.1` etc.).

---

## 1. OPENING — B&W MANGA OVER MOVING PINK, PULLING INTO COLOUR
**Cuts 000A–000F | 0:00–1:30 | 90 s | 2,160 f | manga pp.01–04**
**Rule for the whole opening:** the pink moves, the manga lives. Every B&W panel
sits on a pink layer that is itself animated (drifting wash, travelling sparkles,
scrolling diary paper, breathing ribbons). No panel is ever a still on a still.
Colour does not arrive as a switch — it BLEEDS in, one element at a time
(blush first, then eyes, then hair, then the room), and is complete only on
Tammy's blink in CUT 001R (§2). Manga SFX are hand-lettered in-panel; anime SFX
are timed in the dialogue/SFX field.

### CUT 000A — THE DIARY OPENS (12 s | 288 f | on threes for paper, twos for hand)
**Manga p.01, panels 1–2. Layout: full-bleed diary spread.**

- **P-001 / CUT 000A — p.01, panel 1 (top, wide, full width).**
  Drawing: Extreme close-up of a girl's hands opening a pink diary. Hands are
  Tammy's — warm brown skin (LOCKED, even in B&W the screentone value is her
  mid-brown, never pale), long coffin nails painted pink on one hand / blue on
  the other, stacked thin rings, a spiked choker just visible at the frame's top
  edge. The diary cover is pink with a white bunny+heart mark (SECONDARY-adjacent
  logo object — logo as a physical diary emblem, allowed), washi tape, a ribbon
  bookmark. Inside pages: dense Junji Ito-grade handwritten lines, tiny doodles
  (stars, hearts, a Pain-style figure in the margin — her profile-pic language).
  Background: out-of-focus pink wash with slow-drifting paper fibres.
  Camera: ECU, straight-on, very slow truck-in (12 s, 288 f) — the camera moves,
  the hands move. Multiplane: FG hands (layer 1) / diary pages (layer 2) / pink
  wash + fibres (layer 3, slowest drift).
  Timing: f1–288 (12.0 s). Hands on twos (144 drawings for the open: fingers
  lifting the cover f1–96, pages settling f97–192, thumb stroking the page edge
  f193–288); paper/fibres on threes.
  Dialogue/SFX: No spoken line. Hand-lettered manga caption top-left (diary
  handwriting): *"this is a diary about a girl nobody really knows."* [PH]
  Voice: `VOX-DIARY` — flat handwritten pace, pause after "diary", no swell;
  in f24–144. SFX: soft paper rustle f1–96, placed low under the caption.
  Notes: Likeness anchor — hands/nails/rings are Tammy's kit (Bible). Art
  language PRIMARY; the bunny+heart on the cover is the locked logo mark as an
  object. FX: one sparkle crosses the page f200–240 (threes).
- **P-002 / CUT 000A — p.01, panel 2 (bottom, wide).**
  Drawing: The diary page fills the frame; the handwriting RESOLVES into a
  B&W manga panel-within-the-page: a tiny Tammy at her desk, from behind,
  drawing on her tablet, poster/plushie room around her (her v1 sheet's "RARE
  GLIMPSE" composition). The ink lines of the tiny panel are still being drawn —
  a pen line travels across the panel as we watch (draw-on effect, real drawn
  frames, not a reveal wipe). Galaxy-projector stars on the wall twinkle (twos).
  Camera: same truck-in continues; cut is continuous with P-001 (same camera
  setup — one cut, two manga panels). Multiplane: pen-line layer over the tiny
  panel; room layer behind.
  Timing: f1–288 continuous (panel 2 occupies the lower half of the same 288 f;
  pen draw-on f1–216, stars twinkle throughout on twos).
  Dialogue/SFX: Caption bottom-right, same handwriting: *"she draws the
  people she watches. she never draws herself."* [PH] Voice: `VOX-DIARY`,
  f150–264, quieter than P-001, trailing off. SFX: pen scratch f1–216.
  Notes: [ASSUMED — diary-page framing of the intro; Bible/Vision support the
  diary + B&W-manga intro, the pen draw-on is a storyboard invention to keep
  the opening moving.] Ito detail pass: poster edges, plush stitching, tablet
  screen glare — close-up density only.

### CUT 000B — THE CAST, AS MANGA (15 s | 360 f | on twos)
**Manga p.01, panel 3 → p.02, panels 1–2. Five B&W manga portraits over moving pink.**

- **P-003 / CUT 000B — p.01, panel 3 (right column, tall).**
  Drawing: QUEZADA, B&W manga, full-body pointing pose (v1 sheet pose): dreads
  hanging over his eyes, septum ring, branch mark under one eye, FULL neck tattoo
  with throat eye-symbol, lettered tattooed hands, black gothic tee, stacked
  strapped pants with chains, huge platform boots. Behind him, two faint
  spectral shapes — BLUE (left, calm) and RED/PINK (right, intense) — drawn as
  B&W screentone ghosts at this stage (colour comes later; their SHAPES are
  present from the first frame). Pink background scrolls slowly left-to-right
  behind the panel (real BG movement).
  Camera: Full shot, slight low angle, slow lateral track right following the
  pink scroll; panel edge is a torn diary edge, not a clean rectangle.
  Timing: f1–360 (15.0 s). Quezada on twos: pointing arm extends f1–120 (hold
  the point f121–240, micro-breath in shoulders), head tilts f241–360; spectral
  shapes breathe on threes throughout (their outlines shimmer, 120 drawings).
  Dialogue/SFX: No line. Manga caption, vertical at panel edge: *"Quezada —
  he points, and something points back."* [PH] Voice: `VOX-DIARY`, f48–192.
  SFX: low shimmer swell f240–360 (Stand breathing — SFX, not a voice).
  Notes: Anchors checked — branch mark, neck tattoo, septum, dreads-over-eyes
  all present. Art PRIMARY. [ASSUMED — caption wording; cast order Quezada
  first follows CAST.md roster order.]
- **P-004 / CUT 000B — p.02, panel 1 (top-left).**
  Drawing: OZZIE, B&W manga, BASE form three-quarter close-up: durag, piercings
  (brow/cheek/nose), hoop earring, Cuban chain, wild grin, black-liquid drip at
  the mouth corner (BLACK — blood law, even in B&W the drip is solid black ink,
  never grey-red). Behind him a sliver of rainbow wig and cowboy hat at the
  panel edge (the #BEAUWAY form peeking in, not yet arrived).
  Camera: MCU, eye-level, slow push-in. Multiplane: chain glint layer (twos).
  Timing: f1–360 continuous with P-003 (same cut). Grin widens f1–144 on twos;
  head dips f145–288; drip extends one bead f289–360 on ones (action peak —
  the bead falls in f337–360, 24 drawings on ones for 1 s).
  Dialogue/SFX: Caption: *"Ozzie — the grin arrives before he does."* [PH]
  Voice: `VOX-DIARY`, f200–312. SFX: single low chuckle-beat f289–312 (no voice).
  Notes: Height — frame him at eye level with Quezada's panel; do NOT make him
  read 6'1" (canon 5'6"; perception language is framing, and here the framing
  is neutral). Zombie form NOT in this panel (DEADBEAU is an Act 2 turn).
- **P-005 / CUT 000B — p.02, panel 2 (top-right).**
  Drawing: MONTRAY mid-trick at a bowl lip, B&W manga, shirtless, dreads flying,
  pink board (drawn as B&W with a star/wave graphic — colour arrives later),
  Quickie Mart cap flying off behind him on a ribbon line. Motion lines are
  DRAWN (speed lines as a layer, on twos, travelling).
  Camera: Dynamic low angle, tracking with the trick arc (camera pans up as he
  rises, tilts down as he lands — real camera move on drawn frames).
  Timing: f1–360. Rise f1–120 (twos), air hold f121–216 (pose hold + hair/board
  still moving on twos — legal hold, other layers move), land f217–360 (ones
  for the impact f217–264, twos after).
  Dialogue/SFX: SFX hand-lettered: *"SKRRRT —"* across the landing, f217–264.
  No spoken line. Voice: none.
  Notes: Board graphic + cap are his anchors. [ASSUMED — bowl setting; his
  2018 bowl photo is the ref.]

### CUT 000C — THE SCHEMER AND THE HOST (15 s | 360 f | on twos)
**Manga p.02, panels 3–4.**

- **P-006 / CUT 000C — p.02, panel 3 (bottom-left).**
  Drawing: BOOCHIE, B&W manga, scheme pose: tall afro, clear-frame glasses,
  layered chains + cross pendant, flashy dragon-pattern jacket flowing like a
  robe, crossbody pouch, one finger raised mid-scheme, scheming grin (the
  expression the owner called "funny as hell" — draw it exactly: eyes narrowed,
  grin wide, one brow up). A winged money bag with a heart doodles itself in
  the margin beside him (draw-on, twos). Background: yakuza-anime flash lines,
  B&W.
  Camera: MS, slight dutch angle (5°), slow push-in on the grin.
  Timing: f1–360. Finger rises f1–96 (twos), grin builds f97–240, head tilt +
  eyebrow lift f241–360 (ones for the brow snap f300–312).
  Dialogue/SFX: Caption: *"Boochie — every plan is a good plan until it
  isn't."* [PH] Voice: `VOX-DIARY`, f48–168. SFX: coin glint f240–288.
  Notes: Full body here is extrapolation (one portrait photo only — CAST.md
  caveat); keep the framing MS so no invented full body is needed in the
  intro. Art PRIMARY.
- **P-007 / CUT 000C — p.02, panel 4 (bottom-right).**
  Drawing: TERICO, B&W manga, host pose: heavyset build held (belly in profile
  line, never slimmed), full thick beard, short fade, plaid flannel, holding a
  vinyl record up to the light, warm open smile, silver ingot stamped REFINED
  on a chain at his chest. Stage-light beams (B&W screentone) behind him.
  Camera: MS, eye-level, slow lateral drift left (BG beams move opposite —
  parallax).
  Timing: f1–360. Vinyl lifts f1–144 (twos), smile warms f145–288, vinyl tilt
  catches light f289–360 (glint layer on ones f330–360).
  Dialogue/SFX: Caption: *"Terico — silver has no worth until it's refined."*
  (motto verbatim, CAST.md — NOT [PH], it is his published motto.) Voice:
  `VOX-DIARY`, f72–216, warm and slow. SFX: vinyl crackle f1–72.
  Notes: NO DRAG anywhere. DEFAULT likeness (v3 locked); UPGRADED tier
  (10–20% more anime) is NOT used in the intro — the upgrade is an Act 2/3
  decision, flagged in §9.

### CUT 000D — HER ROOM, HER WORLD (18 s | 432 f | on twos, FX on threes)
**Manga p.03, panels 1–2. The diary world as a place.**

- **P-008 / CUT 000D — p.03, panel 1 (top, wide).**
  Drawing: Tammy's room as a B&W manga establishing shot, drawn from her real
  room (CAST.md): poster walls floor to ceiling (Jujutsu Kaisen, Naruto, K-pop),
  plush mobiles hanging from the ceiling, galaxy projector throwing stars on
  the ceiling, string lights, flower/strawberry garlands, Hello Kitty flip phone
  on the desk, wigs on stands (blue / black / pink / red *RARE*), drawing tablet
  glowing. NO Tammy in the room — her absence is the point (parasocial rule).
  The galaxy stars drift (threes); a plush mobile turns slowly (twos).
  Camera: Wide, high angle, slow 18-second lateral pan across the room (real
  pan on a multiplane BG painted with overscan — the room is wider than the
  frame; the camera travels, nothing slides). Multiplane: FG garland (fast) /
  mid room (camera speed) / BG poster wall + stars (slow).
  Timing: f1–432 (18.0 s). Pan is continuous; mobile turns f1–432; stars drift
  throughout; string-light twinkle on threes.
  Dialogue/SFX: No line. Caption, bottom: *"her room is the diary. the diary
  is her room."* [PH] Voice: `VOX-DIARY`, f96–240. SFX: soft music-box notes
  f1–96 (music layer, not voice).
  Notes: [ASSUMED — room as an establishing cut; grounded in her real room
  description in CAST.md.] Art PRIMARY. Ito detail: poster linework, plush
  stitching, garland petals — dense in the FG layer only.
- **P-009 / CUT 000D — p.03, panel 2 (bottom, wide).**
  Drawing: Close on the desk: the drawing tablet, a half-finished B&W manga
  page on its screen (a Quezada Stand sketch — the blue/red ghosts as ink),
  a pink diary open beside it, the Hello Kitty flip phone lighting up with a
  notification (screen glow is the FIRST colour in the episode — a single warm
  pink glow, f300–432, the colour-bleed beginning). A cup of pens, a spiked
  choker draped over the desk edge, long coffin nails — no, no hand; the chair
  is empty and pushed back, as if she just left.
  Camera: CU, straight-on, slow truck-in on the phone glow.
  Timing: f1–432. Tablet screen flickers subtly (twos); phone lights f300–312
  (ones for the light snap); pink glow grows f313–432 (threes, FX layer).
  Dialogue/SFX: SFX hand-lettered small: *"blip."* f300–312. No spoken line.
  Notes: **Colour-bleed beat 1: the phone glow.** Everything else stays B&W.
  The empty chair is a deliberate parasocial image — flag for the script lane:
  if the script gives Tammy a line here, it must be a diary caption, not a
  scene line (§9, Flag F-03).

### CUT 000E — COLOUR BLEEDS IN (18 s | 432 f | on twos)
**Manga p.03, panel 3 → p.04, panel 1. The pull into colour, element by element.**

- **P-010 / CUT 000E — p.03, panel 3 (inset, small, centred).**
  Drawing: A single B&W manga eye — Tammy's eye, v1 eyes (very large, round,
  glossy) — fills the inset. Colour arrives IN the eye first: the iris blooms
  from grey screentone to warm brown (f1–144, threes, FX colour layer), a
  sparkle highlight ignites (f145–192, ones), the heavy winged liner stays
  black ink throughout (the liner is the anchor — colour never touches it).
  Lashes, top and bottom, are drawn one by one (Ito density, close-up only).
  Camera: ECU, locked — the eye is the whole frame; the movement is colour
  and a slow blink at the end (blink f360–408: close f360–384 on twos, open
  f385–408 on twos — the blink is drawn, 12 drawings).
  Timing: f1–432 (18.0 s). Iris bloom f1–144; highlight f145–192; hold open
  f193–359 (legal hold — iris shimmer layer still moves on threes); blink
  f360–408; hold open f409–432.
  Dialogue/SFX: No line. Caption, tiny, under the eye: *"her eyes were
  already anime."* [PH] Voice: `VOX-DIARY`, f200–312, near-whisper.
  Notes: **Colour-bleed beat 2: iris.** Skin-tone lock: the skin around the
  eye, when it colours in CUT 000F, is her warm brown — the eye panel must
  not pre-lighten it. Likeness: v1 eyes + wing geometry legislated as a rule
  (Bible settei method).
- **P-011 / CUT 000E — p.04, panel 1 (top, wide).**
  Drawing: Tammy from behind at her desk (the v1 sheet's "RARE GLIMPSE"
  composition, now in motion): royal-blue hair — **colour-bleed beat 3: her
  hair colours first among her features**, blue blooming strand by strand
  f1–216 (threes, hair-front and hair-back as separate colour layers so strands
  bloom at different rates); her shoulders rise and fall with breath (twos);
  her hand moves the stylus across the tablet (twos, 108 drawings for the
  stroke); the room behind her stays B&W except the galaxy stars, which are
  now faint pink (beat 2.5). She does NOT turn around. We do not see her face.
  Camera: MS from behind, slight high angle, slow push-in.
  Timing: f1–432. Hair bloom f1–216; breath cycle f1–432 (two full breaths,
  9 s each, twos); stylus stroke f96–336.
  Dialogue/SFX: No spoken line. SFX: stylus scratch f96–336 (low). Caption:
  none — silence is the line here.
  Notes: [ASSUMED — back-view as the colour-bleed vehicle; the composition is
  from her v1 sheet, the motion is storyboard invention.] Hair colour: royal
  blue is her main (CAST.md); the bloom must not drift to pastel pink.

### CUT 000F — TITLE CARD (12 s | 288 f | on twos, FX on threes)
**Manga p.04, panel 2 (full page).**

- **P-012 / CUT 000F — p.04, panel 2 (full-page title card).**
  Drawing: Full-bleed pink diary paper (now FULL COLOUR — the pull is
  complete in the background). Centre: the locked logo — `DREAM GIRL` in the
  hand-lettered diary font, two dots over the i in GIRL, underneath big
  Japanese `ドリームガール`, bunny+heart mark in a clean circle beside it.
  Around the logo, a collage frame in the cover-v3 language: her hair-study
  stickers (blue/pink/red), the Hello Kitty flip-phone sticker, diary
  sparkles/hearts — all cut clean (Clean Extraction Standard: no rectangle
  crop carrying sheet paper onto the card). At the bottom, a small B&W manga
  strip (three tiny panels: Quezada pointing / Ozzie grinning / Montray
  landing) — the manga theme carried into the title, per the Bible
  (manga carries into the anime only through intro and transitions).
  Camera: Locked title framing; the collage elements drift in on threes
  (stickers float to rest f1–192); logo holds f1–288; a soft light sweep
  crosses f200–288 (FX, threes).
  Timing: f1–288 (12.0 s). Stickers settle f1–192; hold f193–288 (legal hold —
  sparkle layer still moves on threes; light sweep f200–288).
  Dialogue/SFX: No spoken line. SFX: a single soft chime f1–24. Voice: none.
  Notes: Logo/masthead are LOCKED — do not restyle. The title card is the
  last B&W-manga-dominant image; everything after it is full-colour anime
  (CUT 001R is the first full-colour performance). Runtime check: intro
  total 288+360+360+432+432+288 = 2,160 f = 90 s ✓.

---

## 2. CUT 001R — TAMMY, COLOUR-REVEAL PERFORMANCE (THE PIPELINE PROOF CUT)
**4 s | 96 f | manga p.04, panel 3 → p.05 | PRODUCTION-PLAN.md CUT 001R, verbatim scope**
**Scope (from the plan, not expanded):** idle weight shift, breath, head turn
toward camera, one blink, hair sway. Character on twos (**48 drawings**), room BG
plate (2 parallax layers), sparkle/petal FX on threes. Purpose: prove the whole
pipeline end to end on the lead before any other character is rigged. Owner
verdict gates CUT 002. The draft v1 weight-shift clip
(`cut001-tammy-weight-shift/`, 72 drawings, 6 s — one painted figure bent as a
single piece on a flat pink card, no scene, no 16:9 layout, no separate limb
pieces, no multiplane) is **superseded by this cut and is not built on**.
**Placement:** CUT 001R is the first cut after the title card — the colour
reveal lands ON Tammy, in her room, in full colour, in 16:9.

### 2.1 Layout (the frame the 48 drawings live in)

- **Setting:** Tammy's room, diary space — pink, ribbons, plush shelf (plan
  §CUT 001R step 4). BG plate, 2 layers with overscan for a slow real camera
  drift (camera moves, drawings don't slide): **BG-1 (far):** poster wall +
  galaxy-projector stars + window light (painted wider than frame, 120%
  overscan); **BG-2 (near):** plush shelf + garland + ribbon (foreground
  parallax, moves fastest). Both plates are FULL COLOUR here — the pull into
  colour completed on the title card; Tammy is the first character seen in it.
- **Character:** Tammy, full body, standing in her room, 3/4 front, facing
  slightly away from camera at the start, turning toward it. Outfit B (black
  knit off-shoulder sweater + spiked / bat-wing heart chokers) — her v2 outfit,
  taken from her real blue-hair close-up photo. Hair royal blue (main). Tablet
  in her left hand, held low at her side (her kit — the tablet is part of her,
  not a prop added for the cut). Boots: black platforms (fullbody-v1 completion).
  Skin: warm brown, locked. Face: V4 composite (v1 eyes / v2 nose+lips / v3 body).
- **Camera:** MS (mid shot, head to mid-thigh — the V4 sheet's framing, which
  ends at mid-thigh; the fullbody-v1 completion supplies legs/boots below the
  frame edge only if the drift reveals them — it does not in this cut). Eye-level,
  straight-on. **Slow real drift:** camera trucks in 4% over 96 f and drifts
  2% left (BG parallax proves the move — BG-1 moves slower than BG-2; the
  character does NOT slide). No pan on a still — the character is redrawn
  every 2 frames.
- **Rig pieces (plan step 1, from `tammy-figure-fullbody-v1.png` + tablet):**
  `DG_TAMMY_FRONT_HAIR_BACK`, `DG_TAMMY_FRONT_HAIR_FRONT`,
  `DG_TAMMY_FRONT_HEADCOMP` (EYES / MOUTH / HEAD BASE / EARS),
  `DG_TAMMY_FRONT_EYES` (library: open / half / closed / blink cycle),
  `DG_TAMMY_FRONT_MOUTH` (library: closed / soft smile — no speech in this cut,
  so the mouth stays in the neutral→soft-smile set),
  `DG_TAMMY_FRONT_NECK_CHOKER`, `DG_TAMMY_FRONT_TORSO`,
  `DG_TAMMY_FRONT_ARM_L` / `ARM_R` (upper/fore/hand, tablet+hand on L),
  `DG_TAMMY_FRONT_LEG_L` / `LEG_R`, `DG_TAMMY_FRONT_BOOTS_L` / `BOOTS_R`.
  Each piece eye-checked against the source figure (plan step 1). Pieces are
  separated properly — geometric mask-cuts of the flat figure are NOT pieces.

### 2.2 The performance, beat by beat (96 f, 48 character drawings on twos)

| Beat | Frames | Seconds | What happens (drawn) | Genga (keys) |
|---|---|---|---|---|
| A. Settle + breath in | f1–24 | 0.00–1.00 | She stands, weight on her left leg, right knee soft. Chest rises on an in-breath; shoulders lift 2 mm; hair-front sways 1 strand. Tablet hand still. | G1 (f1, settle pose), G2 (f13, breath peak) |
| B. Weight shift | f25–48 | 1.00–2.00 | Weight transfers left → right: hips shift 3 cm screen-right, left knee straightens, right knee bends, torso counter-rotates 3°, head stays level (her balance is the performance). Hair-back swings with the hips, 1-frame lag. | G3 (f25, shift start), G4 (f37, shift mid), G5 (f48, weight on right, settled) |
| C. Head turn toward camera | f49–72 | 2.00–3.00 | Head turns from 3/4-away to 3/4-toward camera: chin lifts 2°, eyes lead the turn (gaze arrives f61, head follows f65–72). Hair-front strands part as the head turns; one strand catches on her choker and releases. Breath out across the turn. | G5 (f48, pre-turn) → G6 (f72, turned, eyes on camera) |
| D. One blink + hair settle | f73–96 | 3.00–4.00 | **The blink:** eyes close f73–80 (4 drawings on twos: half → closed), hold closed f81–84 (2 f, 1 drawing held), open f85–92 (4 drawings: half → open), hold open f93–96. On the open, her gaze is DIRECTLY on camera for the first time in the episode — the parasocial look, held 4 frames and then the cut ends (do not hold it longer; the mystery is that she looks and the cut leaves). Hair sway settles f73–96 (hair-back 3 drawings, hair-front 2). Breath out completes; weight stays right. | G6 (f72, turned) → blink drawings f73–92 → end pose f96 (= G6 refined, eyes open on camera) |

**Genga total: 6 keys** (G1 f1, G2 f13, G3 f25, G4 f37, G5 f48, G6 f72) — per plan
step 3. **Douga: 48 character drawings on twos** (one fresh character drawing
every 2 frames across 96 f). Hair sway is its own mini-cycle inside the 48
(hair-back and hair-front are separate layers with their own drawings, counted
inside the 48 — see §7; the hair does not add drawings beyond the 48, it
allocates 10 of them).

### 2.3 Panels (manga p.04 panel 3, p.05 panels 1–2)

- **P-013 / CUT 001R — p.04, panel 3 (bottom strip, wide).**
  Drawing: Tammy mid weight-shift (beat B, ~f37): hips right, torso
  counter-rotated, hair-back mid-swing, tablet low in her left hand, room BG
  in full colour behind her (plush shelf left, poster wall right, galaxy stars
  faint in daylight). Her face is still 3/4-away; the viewer sees her cheek,
  the cross tattoo under her eye, the winged liner from the side. Expression:
  neutral, breathing, unbothered — she does not know she is being watched yet.
  Camera: MS, eye-level, truck-in 4% (see §2.1). Multiplane: BG-2 garland
  crosses the frame edge (fastest layer).
  Timing: f25–48 of the cut (1.00–2.00 s within CUT 001R; episode time
  1:31–1:32). Character on twos (12 drawings in this beat).
  Dialogue/SFX: No spoken line. No caption — the room sound is the line.
  SFX: soft room tone + one petal landing (threes). Voice: none.
  Notes: Likeness anchor — V4 composite; skin warm brown; hair royal blue.
  This is the panel the key animator draws first (G4 is the hardest key: hips,
  counter-rotation, and hair lag in one drawing).
- **P-014 / CUT 001R — p.05, panel 1 (top, large).**
  Drawing: Tammy mid head-turn (beat C, ~f65): eyes have arrived at camera,
  head still travelling — the gaze-leads-the-head beat, the most anime frame
  in the cut. Eyes: v1, very large, round, glossy, sparkle highlights; winged
  liner flicking out; lashes top and bottom. Blush draped across cheeks and
  nose bridge (visible now in colour — heavy pink, doll/igari). Lips: full,
  glossy, nude-brown, soft pout, closed. One hair strand caught on the
  bat-wing heart choker. Background: BG-1 poster wall, slightly blurred by
  the truck-in (depth, not a filter — the BG plate is painted with the blur).
  Camera: MS pushing to MCU across the turn (the truck-in tightens the frame
  as her face arrives — camera and performance arrive together).
  Timing: f49–72 (2.00–3.00 s within the cut; episode 1:32–1:33). Twos
  (12 drawings). The gaze-arrival frame is f61 — mark it on the timesheet
  (see §2.4).
  Dialogue/SFX: No spoken line. Caption, handwritten, bottom of panel:
  *"oh. you're here."* [PH] Voice: `VOX-TAMMY` — soft, close-mic, slow,
  breath before "oh", pitch settles low on "here"; in f61–84 (she speaks as
  the head arrives and the blink begins — the line bridges beats C and D).
  Prosody: `VOX-TAMMY / tender-guarded / breath-first / low settle`.
  SFX: none under the line.
  Notes: **First Tammy spoken line in the show — and it is 3 words.** The
  parasocial rule is the direction: she addresses the viewer the way a post
  addresses a follower, then the cut leaves. Mouth library: the line uses
  closed → O ("oh") → soft smile ("you're here") — 3 mouth shapes, all in
  the existing library. If the script draft gives her a different first line,
  this panel's mouth shapes and the f61–84 timing are re-timed to it (§10,
  map M-001R); the head-turn and blink do NOT move.
- **P-015 / CUT 001R — p.05, panel 2 (bottom, wide).**
  Drawing: Tammy post-blink (beat D, f96 end pose): eyes open, DIRECTLY on
  camera, soft smile (mouth closed, corners lifted 1 mm — the smallest smile
  that reads). Hair settled, one strand still moving (the last hair drawing,
  f95–96). Weight on her right leg, tablet at her side, choker catching the
  window light. Sparkle/petal FX: three petals drift across the frame (threes)
  and one sparkle ignites at her cheekbone and fades (the Ito-detail close-up
  is the whole frame, so the sparkle is small — one, not a shower). Room BG:
  BG-2 garland still, BG-1 stars faint.
  Camera: MCU, eye-level, truck-in complete (4% total). Hold the end pose
  f93–96 only — the cut ends on the look, it does not linger (the episode
  cuts away on the look; the linger would break the mystery).
  Timing: f73–96 (3.00–4.00 s within the cut; episode 1:33–1:34). Twos for
  the blink (f73–92, 10 drawings), hold f93–96 (1 drawing held 4 f).
  Dialogue/SFX: No new line — the *"oh. you're here."* line ends f84; f85–96
  are silent except room tone. SFX: petal drift (threes), sparkle f85–92.
  Voice: `VOX-TAMMY` line ends f84; no voice f85–96.
  Notes: End pose = G6 refined. This frame is the CUT 001R delivery still
  (contact-sheet frame 48) and the owner-gate frame: if this frame is wrong
  (likeness, skin, eyes, hair), the cut does not pass, whatever the motion
  does. Skin-tone check on this frame specifically (§9, Flag F-01).

### 2.4 CUT 001R timesheet (96 f — every drawing numbered; the checkable record)

Character on twos = a fresh character drawing every 2 f. `C-nn` = character
drawing n (48 total). `H` = hair layer drawing (counted inside the 48, see §7).
`BG` = background plate (2 layers, painted plates — no per-frame redraw; the
drift is the camera move, stated as BG shift per frame). `FX` = sparkle/petal
layer on threes (a fresh FX drawing every 3 f; 32 total = 24 petal + 8 sparkle).

| Frames | Time | Character drawing | Action | BG / FX |
|---|---|---|---|---|
| f1–2 | 0.00–0.08 | C-01 (G1) | Settle pose, weight L, breath in begins | BG drift 0.04%/f; FX: 1 petal enters |
| f3–4 | 0.08–0.17 | C-02 | Chest rises | BG drift continues |
| f5–6 | 0.17–0.25 | C-03 | Shoulders lift | FX drawing 2 (threes) |
| f7–8 | 0.25–0.33 | C-04 | Hair-front strand sways | — |
| f9–10 | 0.33–0.42 | C-05 | Breath builds | FX drawing 3 |
| f11–12 | 0.42–0.50 | C-06 | Chest near peak | — |
| f13–14 | 0.50–0.58 | C-07 (G2) | **Breath peak** (key) | FX drawing 4 |
| f15–16 | 0.58–0.67 | C-08 | Breath out begins | — |
| f17–18 | 0.67–0.75 | C-09 | Shoulders settle | FX drawing 5 |
| f19–20 | 0.75–0.83 | C-10 | Weight pre-shift (hips loosen) | — |
| f21–22 | 0.83–0.92 | C-11 | Left knee softens | FX drawing 6 |
| f23–24 | 0.92–1.00 | C-12 | Breath cycle ends | — |
| f25–26 | 1.00–1.08 | C-13 (G3) | **Shift start** (key), hips begin right | FX drawing 7 |
| f27–28 | 1.08–1.17 | C-14 | Hips 1 cm right | — |
| f29–30 | 1.17–1.25 | C-15 | Left knee straightens | FX drawing 8 |
| f31–32 | 1.25–1.33 | C-16 | Torso counter-rotates 1° | — |
| f33–34 | 1.33–1.42 | C-17 + H-01 | Hair-back lags, swings (H-01 = hair-layer drawing 1) | FX drawing 9 |
| f35–36 | 1.42–1.50 | C-18 | Hips 2 cm right | — |
| f37–38 | 1.50–1.58 | C-19 (G4) | **Shift mid** (key — hardest drawing) | FX drawing 10 |
| f39–40 | 1.58–1.67 | C-20 | Right knee bends | — |
| f41–42 | 1.67–1.75 | C-21 | Torso counter-rotates 3° | FX drawing 11 |
| f43–44 | 1.75–1.83 | C-22 | Hair-back follows through | — |
| f45–46 | 1.83–1.92 | C-23 | Weight nearly right | FX drawing 12 |
| f47–48 | 1.92–2.00 | C-24 (G5) | **Weight on right, settled** (key) | — |
| f49–50 | 2.00–2.08 | C-25 | Head turn begins, eyes still away | FX drawing 13 |
| f51–52 | 2.08–2.17 | C-26 | Chin lifts 1° | — |
| f53–54 | 2.17–2.25 | C-27 | Head 1/4 turned | FX drawing 14 |
| f55–56 | 2.25–2.33 | C-28 | Hair-front parts | — |
| f57–58 | 2.33–2.42 | C-29 | Head 1/2 turned | FX drawing 15 |
| f59–60 | 2.42–2.50 | C-30 | Eyes begin to lead | — |
| f61–62 | 2.50–2.58 | C-31 | **Gaze arrives on camera (f61)** | FX drawing 16 |
| f63–64 | 2.58–2.67 | C-32 | Head follows, strand catches choker | `VOX-TAMMY` line begins f61 |
| f65–66 | 2.67–2.75 | C-33 | Head 3/4 turned | FX drawing 17 |
| f67–68 | 2.75–2.83 | C-34 | Strand releases from choker | — |
| f69–70 | 2.83–2.92 | C-35 | Breath out across the turn | FX drawing 18 |
| f71–72 | 2.92–3.00 | C-36 (G6) | **Turned, eyes on camera** (key) | — |
| f73–74 | 3.00–3.08 | C-37 | Blink: eyes half-closed | FX drawing 19 |
| f75–76 | 3.08–3.17 | C-38 | Blink: eyes 3/4 closed | — |
| f77–78 | 3.17–3.25 | C-39 | Blink: eyes nearly closed | FX drawing 20 |
| f79–80 | 3.25–3.33 | C-40 | Blink: eyes closed | — |
| f81–84 | 3.33–3.50 | C-40 held | Eyes closed, held (1 drawing, 4 f) | FX drawing 21 (f81–83) |
| f85–86 | 3.50–3.58 | C-41 | Blink: eyes half-open | Sparkle ignites f85 |
| f87–88 | 3.58–3.67 | C-42 | Blink: eyes 3/4 open | FX drawing 22 |
| f89–90 | 3.67–3.75 | C-43 | Blink: eyes nearly open | — |
| f91–92 | 3.75–3.83 | C-44 | Blink: eyes open, gaze direct | FX drawing 23 |
| f93–94 | 3.83–3.92 | C-45 | End pose, soft smile forms | — |
| f95–96 | 3.92–4.00 | C-46 + H-02 | End pose held, last hair strand settles (H-02 = hair-layer drawing 2) | FX drawing 24 (petal) + sparkle layer |

**Count note (honest):** rows f1–92 give 44 fresh body/face drawings
(C-01–C-44, with C-40 held f81–84); f93–96 give C-45 + C-46 = **46 fresh
body/face drawings**, and the plan's **48** is reached by the two hair-layer
drawings H-01 (f33–34) and H-02 (f95–96) — the plan counts character drawings
per layer, so 46 + 2 = 48 (see §7, CUT 001R row). If the production lane counts
only body/face drawings, the honest number is 46 and the cut is 2 drawings
short of the plan's 48 — the lane adds the 2 hair-layer drawings (already in
the plan as "hair sway as its own mini-cycle") and the count closes. Do not
fudge this: the contact sheet must show 48 numbered character drawings
(C-01–C-46 + H-01–H-02), and the drawing-count card must list the layers
separately.
**Deliverables for CUT 001R (plan step 6):** MP4 (24 fps, 4 s, 96 f)
+ contact sheet of all 48 character drawings + drawing-count card. Owner
verdict gates CUT 002.

---

## 3. ACT 1 — THE SIDE CHARACTERS CARRY THE SHOW
**Cuts 101–112 | 1:34–5:34 | 240 s | 5,760 f | manga pp.06–11**
**Act idea [ASSUMED — map to script draft]:** a day in the diary world, told
through the side characters. Tammy does not appear in a scene in Act 1 — she
appears as a diary page, a phone screen, a poster, a thing someone is looking
at. That is the parasocial rule working: the episode is ABOUT her without her
being IN it. Each cut introduces one character's ordinary day and ends on the
small strange thing that will pull Act 2 together: everyone in town is drawing,
posting, or dreaming about the same girl.
**Colour:** full colour from here on. Diary-bright pastel by default; the dark
pole (Ito/Ghoul/Psycho-Pass darkness) is used only in CUT 109 (Boochie's night
scheme) and as a shadow under CUT 112's ending.

### CUT 101 — QUEZADA, MORNING (20 s | 480 f | twos, Stand on threes)
**Manga p.06, panels 1–2.**

- **P-016 / CUT 101 — p.06, panel 1 (top, wide).**
  Drawing: Quezada's room, morning light. He stands at a mirror in a black
  gothic graphic tee, stacked strapped pants, platform boots; dreads hang over
  his eyes; septum ring catches light; FULL neck tattoo visible above the tee
  collar, throat eye-symbol centred. He points at the mirror (signature pose),
  checking the point. In the mirror, his reflection points back — and a half
  second late, a BLUE spectral shape behind the reflection points too (the
  Stand, waking up, threes). Background: posters, chains on a hook, crossbody
  pouch on the bed.
  Camera: MS, eye-level, slow push-in on the mirror. Multiplane: FG bed/pouch /
  mid Quezada / BG mirror + posters.
  Timing: f1–480 (20.0 s). Point extends f1–144 (twos); hold f145–288 (breath
  only); blue shape forms f289–432 (threes, 48 drawings); Quezada notices it
  f433–480 (head tilt, twos).
  Dialogue/SFX: Line [PH]: *"…you're early."* Voice: `VOX-QUEZADA` — low,
  flat, unhurried, emphasis on "early", long pause before it; in f433–480.
  Prosody: `VOX-QUEZADA / dry-calm / pause-first / verb stress`. SFX: low
  shimmer swell f289–432 (Stand forming). Mouth: neutral → slight frown.
  Notes: Anchors — branch mark, neck tattoo, septum, dreads-over-eyes,
  lettered hands (the pointing hand shows finger letters). [ASSUMED — mirror
  scene; the Stand waking is the Act 2 setup, placed here per Bible power
  design.] Art PRIMARY.
- **P-017 / CUT 101 — p.06, panel 2 (bottom, small).**
  Drawing: Close on the mirror: the blue light-body's hand overlaps Quezada's
  pointing hand — two hands, one gesture, the spectral one translucent and
  glowing at the edges. His eyes (half-covered by dreads) widen 1 mm.
  Camera: CU, locked. Timing: f433–480 within the cut (the last 2 s, 48 f,
  twos, 24 drawings — the panel is the cut's ending beat, not a separate cut).
  Dialogue/SFX: No new line. SFX: shimmer peaks f460–480.
  Notes: The Stand is part of the character, not an effect added later —
  the hand overlap is drawn as anatomy (spectral fingers between his fingers),
  not a glow pasted on top.

### CUT 102 — MONTRAY, THE BOWL (20 s | 480 f | twos, impact on ones)
**Manga p.06, panel 3 → p.07, panel 1.**

- **P-018 / CUT 102 — p.06, panel 3 (bottom, wide).**
  Drawing: Skate park, morning. Montray in his white patched jumpsuit +
  Champions cap, arms open, teaching two kids (#universityofskate — the kids
  are background characters, drawn simply, no likeness locks). His pink board
  leans on the bowl lip. He demonstrates a stance: knees bent, arms out, big
  grin. Dreads + short beard; lean skater build.
  Camera: Wide → MS, tracking with him as he steps onto the board (camera
  pans right, real move on a multiplane park BG with overscan).
  Timing: f1–480. Steps on f1–120 (twos); stance demo f121–288 (twos, grin
  builds); pushes off f289–480 (twos, board rolls).
  Dialogue/SFX: Line [PH]: *"like this — knees soft, eyes up. the board
  does the scared part for you."* Voice: `VOX-MONTRAY` — bright teacher mode,
  slowed, warm, short bursts, upward lilt on "eyes up"; in f121–288.
  Prosody: `VOX-MONTRAY / teacher-warm / burst pace / grin audible`.
  SFX: wheels on concrete f289–480. Mouth: grin / open (teacher shapes).
  Notes: [ASSUMED — lesson scene; grounded in his Quickie Mart lessons.]
- **P-019 / CUT 102 — p.07, panel 1 (top, wide).**
  Drawing: Montray mid-trick at the bowl lip (echo of his v1 sheet): airborne,
  shirtless under the open jumpsuit top, dreads flying, board under his feet,
  cap still on (it stays on — the cap is an anchor, it does not fly off here;
  the intro's flying cap was a different moment). Kids watch from below,
  cheering (small figures, arms up).
  Camera: Low angle, tracking the arc (pan up f1–240, tilt down f241–480).
  Timing: f1–480 within CUT 102 (second half — the cut is continuous;
  episode time runs on). Rise f1–144 (twos), air f145–288 (hold + hair/board
  moving), land f289–384 (ones for impact f289–336, twos after), roll away
  f385–480.
  Dialogue/SFX: Kids cheer (SFX, not voiced lines — crowd walla, f289–384).
  Montray line [PH]: *"SEE?!"* Voice: `VOX-MONTRAY` — bright, breathless,
  one-word punch; f337–384. Prosody: `VOX-MONTRAY / triumph / breathless`.
  Notes: Impact on ones is the action peak — 48 drawings for the 2 s of
  landing (f289–384 = 96 f, ones for f289–336 = 48 drawings, twos after).

### CUT 103 — TERICO, THE SHOP (18 s | 432 f | twos)
**Manga p.07, panel 2.**

- **P-020 / CUT 103 — p.07, panel 2 (middle, wide).**
  Drawing: A record shop / his hosting corner. Terico in plaid flannel, full
  beard, short fade, heavyset build held in every line (belly, broad shoulders),
  holding a vinyl up, talking to a customer (background character, back to
  camera). Silver ingot REFINED on a chain. Warm stage-light beams from a
  small lamp. He laughs — full, genuine, head back 5°.
  Camera: MS, eye-level, slow drift left (BG record shelves parallax).
  Timing: f1–432. Vinyl lift f1–120; talk f121–312 (mouth library: happy
  phonemes); laugh f313–432 (head back, shoulders shake on twos).
  Dialogue/SFX: Line [PH]: *"this one? this one refines you. put it on,
  you'll hear it."* Voice: `VOX-TERICO` — warm, round, slow, deliberate;
  laugh is genuine, not forced; sincerity by slowing down. In f121–312,
  laugh f313–384. Prosody: `VOX-TERICO / warm-deliberate / laugh-real`.
  SFX: vinyl crackle under the talk.
  Notes: Motto is NOT spoken here (it was the intro caption) — do not repeat
  it as dialogue. NO DRAG. DEFAULT likeness.

### CUT 104 — BOOCHIE, THE SCHEME (22 s | 528 f | twos, brow snap on ones)
**Manga p.07, panel 3 → p.08, panel 1.**

- **P-021 / CUT 104 — p.07, panel 3 (bottom, wide).**
  Drawing: Street corner, daytime. Boochie in his dragon-pattern jacket +
  crossbody pouch, leaning on a wall, pitching a scheme to two background
  characters (backs to camera, listening). Tall afro, glasses, chains + cross
  pendant, scheming grin building. A winged money-bag-with-heart doodle floats
  in a thought bubble above him (hand-drawn, PRIMARY — it is his motif, not a
  buckle face; the bag has no face).
  Camera: MS, slight dutch (5°), slow push-in on the grin.
  Timing: f1–528. Lean f1–120; pitch f121–360 (mouth: fast schemer shapes);
  finger raise f361–456 (twos); grin peak + brow snap f457–528 (ones for the
  snap f480–492).
  Dialogue/SFX: Line [PH]: *"okay, okay — hear me out. we don't sell the
  thing. we sell the STORY about the thing."* Voice: `VOX-BOOCHIE` — slick,
  fast, conspiratorial lean-in on "hear me out", punchline snapped fast on
  "STORY", delighted pause after. In f121–360. Prosody:
  `VOX-BOOCHIE / slick-fast / lean-in + snap / pause-for-scheme`.
  SFX: coin glint f457–480.
  Notes: [ASSUMED — street-pitch scene; his Eddy-schemer recipe.] The
  listeners never turn around — they are not cast, they are the town.
- **P-022 / CUT 104 — p.08, panel 1 (top, small).**
  Drawing: Close on Boochie's face: the scheming expression (eyes narrowed,
  grin wide, one brow up) — the exact expression the owner laughed at. The
  thought-bubble money bag flutters its wings once (twos).
  Camera: CU, locked. Timing: f457–528 (last 3 s of the cut, twos).
  Dialogue/SFX: No new line — his laugh [PH] *"heh. HEH."* Voice:
  `VOX-BOOCHIE` — delighted cackle, cut off short; f480–528.
  Notes: This CU is the Boochie likeness-check frame for Act 1 (glasses,
  afro, grin — all anchors in one frame).

### CUT 105 — OZZIE, DAYLIGHT (20 s | 480 f | twos)
**Manga p.08, panel 2.**

- **P-023 / CUT 105 — p.08, panel 2 (middle, wide).**
  Drawing: Ozzie BASE form, daytime street, durag, piercings, Cuban chain,
  black tee, leaning against a wall with one foot up, scrolling his phone.
  He looks up, grins — the grin arrives before he does (intro caption paid
  off). Behind him, a poster on the wall: a rainbow wig and cowboy hat
  (a #BEAUWAY poster — an object, not a transformation yet). He is framed at
  eye level with the street — he reads present, not tall (5'6" canon; the
  wall behind him is a normal-height wall, and he is shorter than the door
  frame beside him — the scale is honest).
  Camera: MS, eye-level, slow drift right.
  Timing: f1–480. Scroll f1–192 (thumb moves on twos); look up f193–288;
  grin f289–480 (grin builds on twos, laugh at the end).
  Dialogue/SFX: Line [PH]: *"y'all see this? …yeah. yeah, that's the one."*
  Voice: `VOX-OZZIE` — warm low voice, grin in it, delighted short laugh
  after "one"; in f289–480. Prosody: `VOX-OZZIE / BASE-grin / laugh-cut-off`.
  SFX: phone blip f193–216.
  Notes: What he sees on the phone is NOT shown yet — the phone screen is
  angled away. The reveal is CUT 112. [ASSUMED — phone as the Act 1 thread.]

### CUT 106 — THE DIARY PAGE (18 s | 432 f | threes for paper, twos for hand)
**Manga p.08, panel 3.**

- **P-024 / CUT 106 — p.08, panel 3 (bottom, wide).**
  Drawing: A diary page, held open by an unseen hand (a side character's hand
  — not Tammy's; the nails are short, unpainted, a background character's).
  The page is a B&W manga page Tammy drew: Quezada's Stand sketch (blue/red
  ghosts as ink — the same sketch from CUT 000D's tablet). Handwritten caption
  on the page: *"he doesn't know they can see them yet."* The page is being
  passed around — the hand turns it, the paper bends (real drawn bend, threes
  for the paper, twos for the fingers).
  Camera: CU on the page, locked; the paper moves, the camera does not.
  Timing: f1–432. Page settles f1–144; handwriting is already there (no
  draw-on — this page is finished); page turn begins f288–432 (threes).
  Dialogue/SFX: Caption read aloud [PH]: *"he doesn't know they can see them
  yet."* Voice: `VOX-DIARY` — flat handwritten pace; f96–240. No character
  speaks — the diary speaks. SFX: paper bend f288–432.
  Notes: **This is the episode's thesis image: Tammy drew the cast before the
  cast knew.** [ASSUMED — diary-page-as-plot-device; grounded in her artist
  canon (she colours/draws Naruto fanart on a tablet) and the intro's diary
  framing.] The hand is deliberately NOT Tammy's — flag if the script assigns
  this page to a named character (§10, M-106).

### CUT 107 — QUEZADA, THE RED ONE (22 s | 528 f | twos, Stand on ones at peak)
**Manga p.09, panels 1–2.**

- **P-025 / CUT 107 — p.09, panel 1 (top, wide).**
  Drawing: Quezada on a rooftop at golden hour. He points — and this time the
  RED/PINK spectral light-body manifests fully beside him, mirroring his
  pointing pose, intense/rage (v1 sheet's red guardian). The BLUE one hovers
  behind, calm. Both are translucent, glowing at the edges, drawn as bodies
  (anatomy, not glow blobs) — Afterglow language from cape-jones. Quezada's
  face: calm, eyes half-covered by dreads, branch mark visible. His neck
  tattoo catches the sunset.
  Camera: Wide → MS, low angle (he reads tall here — Quezada, not Ozzie; no
  height rule conflicts), slow push-in.
  Timing: f1–528. Point f1–120; red form coalesces f121–360 (threes → twos
  as it solidifies); full manifestation f361–480 (ones for the flare
  f361–408); hold f481–528 (both forms breathing on threes).
  Dialogue/SFX: Line [PH]: *"…there you are."* Voice: `VOX-QUEZADA` — low,
  flat, the quietest line in the episode; the power does the shouting. In
  f361–408, under the flare. Prosody: `VOX-QUEZADA / quiet-flat / power-loud`.
  SFX: flare swell f361–408, low harmonic shimmer after.
  Notes: **First full Stand manifestation in colour.** The red/blue pair must
  match the v1 sheet (blue = calm/protection, red-pink = intense/rage).
- **P-026 / CUT 107 — p.09, panel 2 (bottom, small).**
  Drawing: Close on the two spectral hands overlapping Quezada's pointing hand
  — three hands, one gesture (blue left, red right, his in the middle). The
  sunset catches the red one's knuckles.
  Camera: CU, locked. Timing: f481–528 (last 2 s, twos).
  Dialogue/SFX: No line. SFX: shimmer holds.
  Notes: Echo of P-017 (mirror hands) — the rhyme is deliberate: the Stand
  went from mirror to rooftop.

### CUT 108 — MONTRAY, THE KIDS DRAW HER (20 s | 480 f | twos)
**Manga p.09, panel 3 → p.10, panel 1.**

- **P-027 / CUT 108 — p.09, panel 3 (bottom, wide).**
  Drawing: Back at the skate park, late afternoon. The two kids from CUT 102
  sit on the bowl edge drawing in a sketchbook — and what they are drawing is
  TAMMY: a child's crayon version of her (big eyes, blue hair, choker) —
  drawn in the kids' hand (simple lines, PRIMARY language, not a buckle face).
  Montray leans over, cap shadowing his eyes, big grin fading into curiosity.
  His pink board rests against the bowl.
  Camera: MS, high angle looking down at the sketchbook, slow push-in.
  Timing: f1–480. Kids draw f1–288 (crayon strokes on twos); Montray leans
  in f289–384; his grin fades f385–480 (expression change on twos — the
  acting beat).
  Dialogue/SFX: Kid line [PH] (background character — voice slot:
  `VOX-DIARY`? No. Kids are background characters with no voice slot; their
  line is delivered as a captioned line, not a voiced line — see notes):
  *"we all draw her. everybody does."* Caption only, no VOX slot (background
  characters are not voiced in EP1 — the voice-weights lane voices the seven
  slots in §0.7 only; if the script gives the kids lines, the lane adds a slot
  and the owner gates it — flagged §9, F-07). Montray line [PH]: *"…
  everybody?"* Voice: `VOX-MONTRAY` — bright → suddenly quiet, the grin
  gone from the voice; in f385–480. Prosody:
  `VOX-MONTRAY / bright-to-quiet / grin-drops`.
  Notes: **The turn: the town is all drawing the same girl.** [ASSUMED —
  kids-drawing-her scene; the "everybody draws her" beat is storyboard
  invention to make the parasocial theme visible.]
- **P-028 / CUT 108 — p.10, panel 1 (top, small).**
  Drawing: Extreme close-up of the crayon Tammy: big round eyes, blue hair,
  a tiny cross under one eye (the kid remembered the cross — the anchor
  survives even a child's drawing). The crayon lines are wobbly and true.
  Camera: ECU, locked. Timing: f385–480 (last 4 s, threes for the crayon
  texture shimmer — the paper is still).
  Dialogue/SFX: No line. SFX: none.
  Notes: The cross tattoo in a child's drawing is the likeness-lock proof:
  anchors survive drift, even into crayon.

### CUT 109 — BOOCHIE, NIGHT SCHEME (18 s | 432 f | twos; dark pole)
**Manga p.10, panel 2.**

- **P-029 / CUT 109 — p.10, panel 2 (middle, wide).**
  Drawing: Night. Boochie under a streetlight, dragon-pattern jacket catching
  the light, pitching the same scheme — but now the lighting is the DARK POLE:
  Tokyo Ghoul / Psycho-Pass-style 2D darkness — deep drowned-out darks, colours
  swallowed by shadow, hard dramatic light on his glasses and grin. The
  street behind him goes black except a single lit window. His shadow stretches
  long and wrong (Ito edge — the shadow has too many fingers; it is a drawing
  choice, flagged, not a mistake: the shadow is his scheme made visible).
  Camera: MS, low angle, slow push-in (the darkness closes in as the camera
  moves — the BG darkens 10% across the cut, a grade move, not a lighting
  change on the character).
  Timing: f1–432. Pitch f1–288 (fast schemer mouth shapes); shadow stretches
  f289–384 (twos); grin in the dark f385–432 (hold + glint layer).
  Dialogue/SFX: Line [PH]: *"night's when the story sells itself. you just
  gotta be standing there when it does."* Voice: `VOX-BOOCHIE` — slick,
  slower at night, conspiratorial, the cackle held back; in f1–288.
  Prosody: `VOX-BOOCHIE / night-slick / slow-conspiratorial / cackle-held`.
  SFX: streetlight hum f1–432 (low).
  Notes: **First dark-pole cut.** The shadow-with-too-many-fingers is a
  deliberate Ito image — if the owner/script rejects it, the shadow is redrawn
  normal and the cut still works (§9, F-05). NO buckle language here.

### CUT 110 — TERICO, THE SONG (22 s | 528 f | twos)
**Manga p.10, panel 3 → p.11, panel 1.**

- **P-030 / CUT 110 — p.10, panel 3 (bottom, wide).**
  Drawing: Evening, Terico's hosting corner, now a small stage. Terico in
  leather jacket + bow tie, holding the vinyl from CUT 103, introducing a
  song. Warm stage light, heavyset build held, full beard, short fade. A
  small audience (background silhouettes) listens. He holds the vinyl up —
  and the vinyl's label is a tiny diary page (a Tammy drawing, B&W, on the
  label — the diary keeps turning up on objects).
  Camera: MS, eye-level, slow drift right (audience parallax).
  Timing: f1–528. Intro f1–240 (mouth: warm host shapes); vinyl lift
  f241–384; smile f385–528.
  Dialogue/SFX: Line [PH]: *"this one's for the girl nobody knows — and
  everybody knows."* Voice: `VOX-TERICO` — warm, round, slow, sincere by
  slowing down; the line lands quiet, not loud. In f1–240. Prosody:
  `VOX-TERICO / warm-sincere / slow-lands-quiet`.
  SFX: audience murmur f385–528 (walla, not voiced).
  Notes: **The thesis line of Act 1, spoken aloud.** [ASSUMED — line wording;
  the paradox (nobody knows / everybody knows) is the Bible's parasocial
  rule in one sentence.]
- **P-031 / CUT 110 — p.11, panel 1 (top, small).**
  Drawing: Close on the vinyl label: the tiny B&W Tammy drawing on it —
  big eyes, blue hair as ink hatching, cross under the eye. The label turns
  slowly (the vinyl rotates, twos).
  Camera: CU, locked on the rotating label. Timing: f241–384 (6 s, twos).
  Dialogue/SFX: No line. SFX: vinyl crackle.
  Notes: The diary-on-objects motif (phone, sketchbook, vinyl) is the
  episode's visual rhyme — it pays off in CUT 112.

### CUT 111 — OZZIE, THE POSTER MOVES (20 s | 480 f | twos, ones at the turn)
**Manga p.11, panel 2.**

- **P-032 / CUT 111 — p.11, panel 2 (middle, wide).**
  Drawing: Ozzie BASE form, evening street, same wall as CUT 105 — but the
  #BEAUWAY poster on the wall (rainbow wig, cowboy hat) now seems to have
  MOVED: the poster's eyes are looking at him (Ito edge — the poster is a
  printed poster, the "movement" is a 2-frame eye shift, drawn, not a trick
  of light; whether it really moved is left open). Ozzie notices, does a
  double-take (ones for the snap f288–312), then grins — he likes it.
  His durag, piercings, chain all catch the streetlight.
  Camera: MS, eye-level, push-in on the double-take.
  Timing: f1–480. Walks past f1–192; notices f193–288 (twos); double-take
  f289–312 (ones); grin f313–480.
  Dialogue/SFX: Line [PH]: *"oh, you lookin' at me now? …good. look."*
  Voice: `VOX-OZZIE` — warm low, grin in it, delighted; the second sentence
  is a dare, pitch drops. In f313–480. Prosody:
  `VOX-OZZIE / BASE-grin / dare-drops-low`.
  SFX: poster-paper rustle f193–216 (is it the wind? left open).
  Notes: **#BEAUWAY tease — the wigged form is announced by a poster, not
  arrived yet.** The transformation itself is Act 2 (CUT 205). [ASSUMED —
  poster-moves beat; the Ito edge is storyboard invention, flagged §9 F-05.]

### CUT 112 — THE PHONE SCREEN (20 s | 480 f | twos)
**Manga p.11, panel 3 (bottom, wide). Act 1 button.**

- **P-033 / CUT 112 — p.11, panel 3 (bottom, wide).**
  Drawing: Ozzie's phone, held in his hand (his hand — piercings, chain at
  the wrist, black tee cuff). The screen shows Tammy's page: a post of her —
  blue hair, off-shoulder knit, drawing tablet — with the caption *"death
  sonata"* and the like count climbing (the numbers tick up, drawn, twos —
  1K likes becoming 1,001, 1,002…). The screen glow lights his grin from
  below (dark-pole lighting: his face half in shadow, half in phone light).
  Behind him, out of focus, the street; in the far background, a figure
  that might be Quezada's blue light-body, or might be a streetlight.
  Camera: CU on the phone, then a slow tilt up to Ozzie's face (real camera
  move, f288–480).
  Timing: f1–480. Phone fills frame f1–288 (likes tick on twos); tilt up
  f289–432; his face in phone light f433–480 (hold + grin).
  Dialogue/SFX: No spoken line. Caption on the phone screen (her post, not
  dialogue): *"death sonata"* (her real bio — CAST.md, NOT [PH]).
  Voice: none — the post is read, not spoken. SFX: phone blips as likes tick
  (f96–288, threes).
  Notes: **Act 1 button: the whole town is looking at the same girl through
  the same screen.** The like-count ticking is the parasocial theme made
  countable. [ASSUMED — phone-screen button; grounded in her real page
  (7.4K followers, 1K-like post) and the Bible's parasocial rule.] Act 1
  total check: 480+480+432+528+480+432+528+480+432+528+480+480 = 5,760 f
  = 240 s ✓.

---

## 4. ACT 2 — THE DIARY ANSWERS
**Cuts 201–212 | 5:34–9:04 | 210 s | 5,040 f | manga pp.12–16**
**Act idea [ASSUMED — map to script draft]:** the strange thing from Act 1
stops being background. Quezada's Stand is seen by someone else; Ozzie turns;
the diary page Tammy drew starts matching things that happen. The act is built
on rhymes: every Act 2 cut rhymes with an Act 1 cut (mirror → rooftop,
poster → transformation, phone → diary). The dark pole deepens through the act
— by CUT 212 the pastel is mostly gone from the frame edges, and the centre
holds.

### CUT 201 — SOMEBODY SAW (18 s | 432 f | twos)
**Manga p.12, panel 1.**

- **P-034 / CUT 201 — p.12, panel 1 (top, wide).**
  Drawing: Rooftop, night (rhyme of CUT 107's golden-hour rooftop). Quezada
  stands with both light-bodies (blue calm left, red-pink intense right),
  pointing at the skyline. Below, on the street, a background character
  (a kid from the skate park — same kid who drew Tammy, now in the distance)
  looks up, points up, mouth open. The kid SAW the Stand. Quezada follows
  the kid's gaze down, and his calm breaks for 6 frames (eyes widen — the
  first time his flat face moves fast, ones f288–312).
  Camera: Wide, high angle (rooftop above, street below — two planes, real
  depth), slow push-in on Quezada's face.
  Timing: f1–432. Stand breathing f1–192 (threes); kid points f193–288
  (twos); Quezada notices f289–360 (ones for the eye-widen f288–312, twos
  after); hold f361–432.
  Dialogue/SFX: Kid line: captioned only, no VOX slot (background character —
  see P-027 note / §9 F-07): *"THERE — up there —"* [PH caption]. Quezada
  line [PH]: *"…so. they can see them now."* Voice: `VOX-QUEZADA` — low,
  flat, the pause after "so" is the whole performance; in f289–432.
  Prosody: `VOX-QUEZADA / flat-breaks / pause-is-the-line`.
  SFX: low shimmer, then silence f289–312 (the shimmer cuts out when he
  notices — the sound design is the beat).
  Notes: **The diary page from CUT 106 comes true:** *"he doesn't know they
  can see them yet"* — now he knows. [ASSUMED — payoff structure.]

### CUT 202 — MONTRAY, THE BOARD REMEMBERS (20 s | 480 f | twos)
**Manga p.12, panel 2.**

- **P-035 / CUT 202 — p.12, panel 2 (middle, wide).**
  Drawing: Skate park, night. Montray alone, sitting on the bowl edge, pink
  board across his knees, looking at the kids' sketchbook (the crayon Tammy
  from CUT 108). He turns the page — and the next page is ANOTHER Tammy
  drawing, this one older, in ink (Tammy's hand, not the kids' — the ink
  lines are Ito-dense, the crayon was wobbly; the difference is drawn, not
  captioned). His grin is gone; he is thinking. Dreads fall over his face.
  Camera: MS, high angle, slow push-in on the sketchbook.
  Timing: f1–480. Sits f1–144 (breath, twos); page turn f145–288 (threes
  for paper); looks at the ink drawing f289–480 (hold + eye movement, twos).
  Dialogue/SFX: Line [PH]: *"who taught y'all to draw her like that? …
  that's not a kid's drawing."* Voice: `VOX-MONTRAY` — bright voice gone
  quiet, teacher mode turned detective; slow, low. In f289–480. Prosody:
  `VOX-MONTRAY / quiet-detective / bright-gone`.
  SFX: paper turn f145–288.
  Notes: [ASSUMED — ink-page reveal; the two-hands-on-one-sketchbook idea
  (kids + Tammy) is the storyboard's way of saying the diary is passing
  hand to hand. If the script assigns the sketchbook differently, re-time
  here — §10, M-202.]

### CUT 203 — TERICO, THE REFINING (15 s | 360 f | twos)
**Manga p.12, panel 3.**

- **P-036 / CUT 203 — p.12, panel 3 (bottom, wide).**
  Drawing: Terico's corner, night. He holds the silver ingot REFINED up to
  the lamp (rhyme of CUT 110's vinyl lift — same gesture, different object).
  The ingot catches the light and throws a reflection onto the wall — and the
  reflection is a Tammy silhouette (big eyes, blue hair as a shadow shape).
  He sees it, lowers the ingot slowly, and smiles — not surprised, almost
  relieved, like a song resolving. Heavyset build, beard, fade — all held.
  Camera: MS, eye-level, slow push-in on the reflection.
  Timing: f1–360. Ingot lift f1–120; reflection forms f121–240 (threes,
  FX light layer); he sees it f241–312; smile f313–360.
  Dialogue/SFX: Line [PH]: *"there she is. silver always knew."* Voice:
  `VOX-TERICO` — warm, slow, the smile audible; in f241–360. Prosody:
  `VOX-TERICO / warm-resolve / smile-audible`.
  SFX: soft chime as the reflection forms (f121–144).
  Notes: The reflection is light, not a ghost — it is drawn as a light
  shape on the wall, and it vanishes when he lowers the ingot (f313–360
  the wall is plain again). Do not stage it as a haunting.

### CUT 204 — BOOCHIE, THE PLAN CHANGES (18 s | 432 f | twos)
**Manga p.13, panel 1.**

- **P-037 / CUT 204 — p.13, panel 1 (top, wide).**
  Drawing: Boochie's night corner (rhyme of CUT 109, same streetlight, now
  darker). He is mid-pitch to the same two listeners — and he STOPS mid-
  sentence, finger still raised, because he has just seen the diary page
  (CUT 106's page, now in one listener's hand — the page has travelled to
  him). His scheming grin freezes, then reforms into a different grin: the
  opportunist's grin. The winged money bag in his thought bubble flutters,
  then the bag's wings fold (the scheme just changed shape).
  Camera: MS, dutch 5°, push-in on the freeze.
  Timing: f1–432. Pitch f1–192; freeze f193–264 (hold + breath only — legal
  hold, the money-bag wings still move); new grin f265–432 (twos, brow snap
  on ones f360–372).
  Dialogue/SFX: Line [PH]: *"—wait. wait. if everybody's drawing the same
  girl… then the girl's the product."* Voice: `VOX-BOOCHIE` — slick, fast,
  then the pause after "wait" is long, then faster than before on "product".
  In f1–192 and f265–432. Prosody:
  `VOX-BOOCHIE / slick-freeze / pause-then-faster / opportunist-grin`.
  SFX: streetlight hum; coin glint f360–384.
  Notes: **Boochie's turn: from selling a story to selling the girl's story.**
  He is still the comic-relief opportunist (heart = good, loyalty = the angle)
  — the line is a scheme, not a threat, and the staging must keep it funny
  (the money-bag wings folding is the joke). [ASSUMED — scheme pivot.]

### CUT 205 — OZZIE TURNS: #BEAUWAY (20 s | 480 f | twos, transformation on ones)
**Manga p.13, panels 2–3. The act's action peak.**

- **P-038 / CUT 205 — p.13, panel 2 (middle, wide).**
  Drawing: Ozzie BASE form under the streetlight (rhyme of CUT 111's wall).
  The #BEAUWAY poster behind him ripples — and this time it is NOT ambiguous:
  the rainbow wig in the poster LIFTS off the poster wall in drawn strands
  (rainbow hair as a physical, drawn thing, on ones for the lift f144–192),
  and settles onto his head. His durag is gone in the same beat (it falls,
  drawn, f144–168). His grin widens. The cowboy hat (from the poster) drops
  from above and he catches it one-handed (ones f240–264). Piercings and
  Cuban chain stay — the face stays HIS (base face is the standard in all
  forms).
  Camera: MS, eye-level, push-in; the camera shakes 2% on the hat catch
  (impact shake, drawn — the BG shifts 2% for 6 f, f240–246).
  Timing: f1–480. Poster ripples f1–144 (threes); wig lifts f144–192 (ones);
  durag falls f144–168; hat catch f240–264 (ones); #BEAUWAY pose (hat tipped,
  grin, chains) f265–480 (twos, hold + breath).
  Dialogue/SFX: Line [PH]: *"oh — NOW we're talking."* Voice: `VOX-OZZIE` —
  #BEAUWAY prosody: brighter, faster, showier than BASE, pitch lifted;
  in f265–360. Prosody: `VOX-OZZIE / BEAUWAY-bright / showy-lift`.
  SFX: wig-lift shimmer f144–192; hat-catch thump f240–246; chain jingle
  f265–288.
  Notes: **First on-screen transformation.** Transformation grammar: the
  poster gives him the form (the world hands him his alter ego) — do not
  stage it as a Sailor Moon stock transformation; it is a 20-second, in-
  scene, drawn change, on ones only at the lift/catch peaks. Blood law:
  no blood in this cut. Height: he reads the same height before and after
  (5'6" canon; the hat adds height, the man does not).
- **P-039 / CUT 205 — p.13, panel 3 (bottom, small).**
  Drawing: Close on #BEAUWAY Ozzie tipping the black cowboy hat, rainbow wig
  falling over one shoulder, Scream tee, stacked chains + bracelets. His grin
  is delighted, not menacing. The wig strands are drawn individually (Ito
  density, close-up only).
  Camera: CU, locked. Timing: f360–480 (last 5 s, twos).
  Dialogue/SFX: Laugh [PH]: *"HA!"* Voice: `VOX-OZZIE` — BEAUWAY laugh,
  short, delighted; f360–384. Prosody: `VOX-OZZIE / BEAUWAY-laugh`.
  Notes: This CU is the #BEAUWAY likeness-check frame (face stays his —
  compare against the DION close-up v1 / body+outfit sheet).

### CUT 206 — THE STAND ANSWERS (15 s | 360 f | twos, flare on ones)
**Manga p.14, panel 1.**

- **P-040 / CUT 206 — p.14, panel 1 (top, wide).**
  Drawing: Quezada on the street below the rooftop (he came down). Both
  light-bodies flank him (blue left, red-pink right). The kid from CUT 201
  stands in front of him, pointing up at the red one, not afraid — delighted.
  Quezada looks at the kid, then at his own hands (lettered fingers), then
  points WITH the kid — three hands pointing at the red light-body, which
  pulses once (flare on ones f240–264) and settles.
  Camera: MS, eye-level, slow push-in on the three pointing hands.
  Timing: f1–360. Kid points f1–120; Quezada looks f121–192; points with
  him f193–288 (twos); flare f240–264 (ones, inside the point); settle
  f289–360.
  Dialogue/SFX: Quezada line [PH]: *"point with me. it likes being seen."*
  Voice: `VOX-QUEZADA` — low, calm, the warmest he has sounded; emphasis
  on "seen". In f193–288. Prosody: `VOX-QUEZADA / calm-warm / seen-stress`.
  SFX: flare swell f240–264.
  Notes: Rhyme of P-026 (three hands). The Stand's rule is now spoken:
  it likes being seen — the parasocial theme, in the power's own grammar.

### CUT 207 — THE DIARY WRITES ITSELF (18 s | 432 f | threes for paper, twos for ink)
**Manga p.14, panel 2.**

- **P-041 / CUT 207 — p.14, panel 2 (middle, wide).**
  Drawing: A diary page, alone on a desk (no hand — the page is the actor).
  Handwriting appears on the blank page, line by line, in Tammy's handwriting
  (the pen is not visible; the ink draws itself — draw-on, threes for the ink
  line travelling, twos for the page breathing). The lines read: *"he pointed.
  the boy saw. the wig came off the wall."* — the episode, so far, written
  down as it happened. The last line writes itself slower, and stops
  mid-sentence: *"and then—"* (the pen line hangs, unfinished, f384–432).
  Camera: CU on the page, locked; the ink moves, the camera does not.
  Timing: f1–432. Line 1 writes f1–120; line 2 f121–240; line 3 f241–360;
  line 4 begins f361–384 and stops f384–432 (hold on the unfinished line).
  Dialogue/SFX: Lines read aloud [PH] as they write: Voice: `VOX-DIARY` —
  flat handwritten pace, each line a little quieter, the last line trailing
  off unfinished; f1–384. Prosody: `VOX-DIARY / flat-quieting / trails-off`.
  SFX: pen scratch under each line (threes).
  Notes: **The diary is not predicting — it is recording, in real time, in
  her hand.** Whether Tammy is writing it now or wrote it before is left
  open (the mystery). [ASSUMED — self-writing diary; grounded in the diary
  framing + her artist canon. If the script gives this a different mechanism,
  this cut is the one to rewrite — §10, M-207.] No Tammy appears. No voice
  other than VOX-DIARY.

### CUT 208 — MONTRAY RIDES TO HER (20 s | 480 f | twos, run on ones)
**Manga p.14, panel 3 → p.15, panel 1.**

- **P-042 / CUT 208 — p.14, panel 3 (bottom, wide).**
  Drawing: Montray on his pink board, riding through the night streets toward
  the lit window from CUT 109 (the single lit window — now we learn whose it
  is: the diary room's window, galaxy-projector stars visible in it). He
  rides fast (ones for the push f1–96), then cruises (twos), dreads flying,
  cap on, sketchbook under one arm. The street blurs past in multiplane
  (FG railings fast / mid shops / BG window slow — the window never gets
  closer until the last 4 seconds, then it grows).
  Camera: Tracking shot alongside him (camera moves at his speed — real
  tracking on a multiplane BG with overscan), then a slow push toward the
  window.
  Timing: f1–480. Push f1–96 (ones); cruise f97–384 (twos); window grows
  f385–480 (twos, BG scale change — the BG plate is painted with overscan
  and scaled, the character is redrawn).
  Dialogue/SFX: Line [PH]: *"if everybody's drawing her — somebody oughta
  go see if she's real."* Voice: `VOX-MONTRAY` — bright, breathless from
  riding, determined under the grin; in f97–240. Prosody:
  `VOX-MONTRAY / breathless-determined / grin-under`.
  SFX: wheels on concrete f1–480 (fast, then steady).
  Notes: [ASSUMED — ride-to-her-window; the lit window is CUT 109's window,
  re-identified here. The storyboard does not show him arriving — Act 3
  does that.]
- **P-043 / CUT 208 — p.15, panel 1 (top, small).**
  Drawing: Close on the window: galaxy-projector stars on the ceiling inside,
  a silhouette at the desk (Tammy's silhouette, from behind — hair shape,
  no face), the tablet glowing. Montray's reflection appears in the glass
  (small, below, looking up).
  Camera: CU on the window, locked. Timing: f385–480 (last 4 s, twos).
  Dialogue/SFX: No line. SFX: wheels stop f460–480.
  Notes: The silhouette is a SHAPE, not a likeness — do not draw her face
  here. The parasocial rule: he sees her shape, not her.

### CUT 209 — BOOCHIE SELLS THE STORY (15 s | 360 f | twos)
**Manga p.15, panel 2.**

- **P-044 / CUT 209 — p.15, panel 2 (middle, wide).**
  Drawing: Boochie, night, same streetlight — now with a small crowd (the
  two listeners + the kid + two more background silhouettes). He holds up
  the diary page (CUT 106's page — it has travelled to him, and he is holding
  it like a product). The winged money bag in his thought bubble now wears a
  tiny crown (the scheme upgraded itself). He is mid-pitch, finger raised,
  grin at full scheming wattage. The dark pole is still there (hard light on
  glasses/grin, darks drowned out) but the crowd's faces are lit warm — the
  joke keeps it from going horror.
  Camera: MS, dutch 5°, slow push-in.
  Timing: f1–360. Page held up f1–120; pitch f121–312; grin peak f313–360.
  Dialogue/SFX: Line [PH]: *"ladies and gentlemen — the diary. the girl.
  the whole story. get in early."* Voice: `VOX-BOOCHIE` — slick, fast,
  showman now (a crowd changes his prosody — louder, broader, the cackle
  closer to the surface); in f121–312. Prosody:
  `VOX-BOOCHIE / showman-loud / cackle-near`.
  SFX: crowd murmur (walla) f121–360.
  Notes: [ASSUMED — crowd pitch.] The page he holds is a COPY in his hand —
  the original is still Tammy's; do not draw him owning her diary (flag §9
  F-04: the diary's custody must be settled by the script — who holds the
  original, who holds copies, and whether Tammy knows).

### CUT 210 — TERICO SINGS HER NAME (18 s | 432 f | twos)
**Manga p.15, panel 3.**

- **P-045 / CUT 210 — p.15, panel 3 (bottom, wide).**
  Drawing: Terico's stage, night. He stands at the mic (not the vinyl now —
  the mic is the host's instrument), leather jacket + bow tie, warm stage
  light, and he says her name for the first time in the episode — *"Tammy"* —
  and the room (audience silhouettes) goes quiet in a drawn way (the
  background characters' motion stops for 12 frames, f192–204, while Terico
  and the mic still move — a held-background beat, legal because the
  foreground is alive). A single spotlight narrows onto him.
  Camera: MS → CU across the line (slow push-in, f1–432).
  Timing: f1–432. Intro f1–144; the name f145–192 (the word *"Tammy"* lands
  on f168, held 24 f — the name is given 1 full second); quiet f193–288;
  smile f289–432.
  Dialogue/SFX: Line [PH]: *"her name is Tammy. …Tammy Fudo. and if you're
  drawing her too — you're not alone."* Voice: `VOX-TERICO` — warm, round,
  slow; the name is spoken gently, not announced; the second sentence is
  the comfort. In f145–288. Prosody:
  `VOX-TERICO / warm-gentle / name-given-time / comfort-slow`.
  SFX: room quiet f193–204 (all walla cuts out for 12 f); soft chord f289–312.
  Notes: **First time her full name is spoken aloud in the episode.**
  [ASSUMED — name-reveal placement; her name is canon (CAST.md), the
  placement is storyboard choice.] Mouth: the name uses the T/A/M shapes —
  the mouth library must have them (check against the 10-drawing library in
  the rig standard; if T is missing, add it — §9 F-06).

### CUT 211 — OZZIE, #DEADBEAU STIRS (15 s | 360 f | twos; dark pole)
**Manga p.16, panel 1.**

- **P-046 / CUT 211 — p.16, panel 1 (top, wide).**
  Drawing: Ozzie #BEAUWAY, night street, rainbow wig, cowboy hat, Scream tee,
  stacked chains. He laughs — and the laugh CATCHES: his skin pales to
  grey-green at the edges (DEADBEAU stirring — pale grey-green skin,
  dark-ringed eyes, one small stitched scar appearing at his jaw, piercings
  intact). The change is a 3-second colour/line shift (f144–216, threes for
  the skin shift, twos for the face), NOT a full transformation — DEADBEAU
  does not arrive in EP1; he STIRS. Black liquid beads at the corner of his
  mouth (BLACK — blood law; a single bead, solid black ink, f240–288 on
  ones for the bead forming). He wipes it away with the back of his hand,
  looks at his hand (black on his knuckles), and grins — he knows what it is.
  Camera: MS → CU (push-in across the stir, f1–360).
  Timing: f1–360. Laugh f1–144; skin shift f145–216; bead forms f240–288
  (ones); wipe + look f289–360.
  Dialogue/SFX: Laugh, then line [PH]: *"oh. there you are too."* Voice:
  `VOX-OZZIE` — BEAUWAY bright, then the DEADBEAU stir drops the prosody:
  slower, hollower, still him (same slot, prosody shift — §0.7). In
  f289–360. Prosody: `VOX-OZZIE / BEAUWAY-to-DEADBEAU-stir / hollow-drop`.
  SFX: low hollow tone under the shift f145–216.
  Notes: **DEADBEAU is a stir, not an arrival.** The corrected DEADBEAU
  reference (approved 2026-11-10 16:12 CT) is the lock: face is Dion's living
  face, NOT decayed; all liquid BLACK, zero red/brown. If the script wants
  the full zombie form in EP1, this cut is the one to expand — and the owner
  must rule on it first (§9, F-08). Do not expand it in the storyboard.

### CUT 212 — THE WINDOW OPENS (18 s | 432 f | twos)
**Manga p.16, panel 2 (bottom, wide). Act 2 button.**

- **P-047 / CUT 212 — p.16, panel 2 (bottom, wide).**
  Drawing: The diary room's window, from outside (Montray's viewpoint, rhyme
  of P-043). The window OPENS — a hand (Tammy's hand: warm brown skin, long
  coffin nails pink/blue, stacked rings — the same hand as P-001) pushes it
  open from inside. Galaxy-projector stars spill out onto the street (pink
  starlight, threes). Montray, below, looks up (small figure, cap, board
  under his arm). He waves — one hand, small. The hand at the window does
  NOT wave back. It rests on the sill for 4 seconds (f288–384, hold — the
  hand breathes, twos, so the hold is legal), then withdraws (f385–432) and
  the window stays open, empty, stars still spilling.
  Camera: Wide, low angle (street below, window above), slow push-in on the
  window.
  Timing: f1–432. Montray arrives f1–144; window opens f145–240 (twos);
  hand rests f241–384 (breath on twos); withdraws f385–432.
  Dialogue/SFX: No spoken line. Caption, handwritten, bottom: *"she opened
  the window. she didn't come out."* [PH] Voice: `VOX-DIARY` — flat, quiet;
  f241–384. Prosody: `VOX-DIARY / flat-quiet / window-line`.
  SFX: window latch f145–168; stars shimmer f241–432 (threes).
  Notes: **Act 2 button: she acknowledges the town and stays inside.**
  The hand is the only Tammy body part in Act 2 — the parasocial rule holds.
  Act 2 total check: 432+480+360+432+480+360+432+480+360+432+360+432
  = 5,040 f = 210 s ✓.

---

## 5. ACT 3 — CONVERGENCE AT THE DIARY PAGE
**Cuts 301–310 | 9:04–11:00 | 116 s | 2,784 f | manga pp.17–20**
**Act idea [ASSUMED — map to script draft]:** everyone converges — not on
Tammy (she stays inside the mystery) but on the diary page: the page Tammy drew
is now in the town's hands, and the town draws itself back onto it. The act
ends on a second Tammy glimpse (CUT 001R's rhyme — a head turn, a blink, a look
at camera) and a hook: the diary's last line finishes itself, and it names
Janae — the EP5 arrival, teased as an object only. Colour: full diary pastel
returns for the convergence (the dark pole recedes to the frame edges), except
CUT 306 (Ozzie's night beat), which keeps it.

### CUT 301 — THE PAGE TRAVELS (12 s | 288 f | twos, paper on threes)
**Manga p.17, panel 1.**

- **P-048 / CUT 301 — p.17, panel 1 (top, wide).**
  Drawing: A montage-in-one-cut (manga page with three small panels inside the
  cut — the cut's camera is the page itself): the diary page passes hand to
  hand — kid → Montray → Terico → Boochie — each hand drawn differently (kid's
  small hand, Montray's tattooed hand, Terico's broad hand, Boochie's ringed
  hand). The page bends as it travels (threes). Each hand holds it for 4
  seconds (96 f per hand, twos for the fingers).
  Camera: CU on the travelling page, locked; the hands enter/exit frame.
  Timing: f1–288. Kid f1–96; Montray f97–192; Terico f193–240 (short hold);
  Boochie f241–288.
  Dialogue/SFX: No spoken lines. Caption: *"the page went around the town
  like a song."* [PH] Voice: `VOX-DIARY`, f48–192. SFX: paper bends.
  Notes: Custody flag (§9 F-04) applies — this montage assumes copies travel
  and the original stays Tammy's. If the script says otherwise, re-stage.

### CUT 302 — QUEZADA DRAWS BACK (12 s | 288 f | twos)
**Manga p.17, panel 2.**

- **P-049 / CUT 302 — p.17, panel 2 (middle, wide).**
  Drawing: Quezada, rooftop, dawn light now (the night is ending). He holds a
  pen — and DRAWS on the diary page: he adds the kid to the sketch (the kid
  pointing up at the Stand — the sketch now contains its own witness). The
  blue light-body leans over his shoulder, watching the pen; the red one
  holds the page steady with a spectral finger (drawn anatomy, not a glow).
  His dreads hang over his eyes; branch mark, neck tattoo, septum all visible.
  Camera: MS, over-the-shoulder, slow push-in on the pen.
  Timing: f1–288. Pen strokes f1–240 (twos, draw-on); he stops, looks at
  the drawing f241–288.
  Dialogue/SFX: Line [PH]: *"now it's true."* Voice: `VOX-QUEZADA` — low,
  flat, satisfied (the flattest satisfaction in the episode); f241–288.
  Prosody: `VOX-QUEZADA / flat-satisfied / true-stress`.
  SFX: pen scratch f1–240; shimmer f241–288.
  Notes: **The town draws itself into her diary.** The rhyme is CUT 106
  (her page) → CUT 302 (his addition). The drawing he adds must be drawn in
  HIS hand (gothic line, heavier) vs her hand (Ito-dense) — two hands, one page.

### CUT 303 — MONTRAY AT THE DOOR (10 s | 240 f | twos)
**Manga p.17, panel 3.**

- **P-050 / CUT 303 — p.17, panel 3 (bottom, wide).**
  Drawing: Montray at the diary room's front door (not the window — he came
  around). He knocks once (f1–48, ones for the knock), waits, cap in his hands
  now (he took it off — respect, drawn: cap held, dreads visible, short beard).
  The door does not open. A diary page slides UNDER the door from inside
  (f144–240, threes for the paper sliding) — a fresh page, blank except one
  line in her handwriting: *"thank you for coming."* He picks it up, reads it,
  grins — the big grin, back for the first time since CUT 108.
  Camera: MS, eye-level, locked on the door; the page slide is the movement.
  Timing: f1–240. Knock f1–48; wait f49–144 (breath, twos); page slides
  f145–192; he reads f193–240.
  Dialogue/SFX: Line on the page, read aloud [PH]: *"thank you for coming."*
  Voice: `VOX-DIARY` — flat, warm (the warmest diary line — the flatness
  breaks, just a little); f193–240. Prosody:
  `VOX-DIARY / flat-warm / thank-you-breaks`.
  Montray line [PH]: *"…anytime."* Voice: `VOX-MONTRAY` — bright, quiet,
  grin audible; f217–240 (overlapping the diary line's end — the two voices
  overlap for 24 f, a deliberate duet: her written voice + his spoken one).
  SFX: knock f1–24; paper slide f145–192.
  Notes: **She answers without opening the door.** The parasocial rule, kept
  to the last: contact through paper, not presence. [ASSUMED — door scene.]

### CUT 304 — TERICO CLOSES THE NIGHT (12 s | 288 f | twos)
**Manga p.18, panel 1.**

- **P-051 / CUT 304 — p.18, panel 1 (top, wide).**
  Drawing: Terico's stage, dawn. He holds the vinyl from CUT 110 up one last
  time, then sets it down gently (the set-down is the beat — f192–288, slow,
  twos). The audience silhouettes are leaving (background figures walking out,
  twos). He looks at the diary page in his other hand (the page from CUT 301's
  montage — it reached him), smiles, and tucks it into his jacket pocket
  (over his heart — the gesture is drawn, not captioned).
  Camera: MS, eye-level, slow drift left.
  Timing: f1–288. Vinyl up f1–96; set down f97–192; page tucked f193–288.
  Dialogue/SFX: Line [PH]: *"goodnight, Tammy. wherever you are — goodnight."*
  Voice: `VOX-TERICO` — warm, slow, a lullaby pace; in f97–288. Prosody:
  `VOX-TERICO / warm-lullaby / goodnight-slow`.
  SFX: vinyl set-down f192–216 (soft thump); footsteps leaving f97–288.
  Notes: He says goodnight to someone who is not there — and means it. The
  pocket gesture is the heart beat (keep it wordless).

### CUT 305 — BOOCHIE'S LAST PITCH (12 s | 288 f | twos)
**Manga p.18, panel 2.**

- **P-052 / CUT 305 — p.18, panel 2 (middle, wide).**
  Drawing: Boochie, dawn street, dragon-pattern jacket, the crowd gone except
  one listener (the kid). He is NOT pitching anymore — he is folding the diary
  page carefully (threes for the paper fold) and handing it BACK to the kid
  (the page goes home, not into a sale). The winged money bag in his thought
  bubble has its wings folded and is asleep (tiny "Z" — a drawn joke, one
  letter). His grin is soft, not scheming — the anti-hero showing.
  Camera: MS, eye-level, slow push-in.
  Timing: f1–288. Fold f1–144; hand back f145–240; soft grin f241–288.
  Dialogue/SFX: Line [PH]: *"nah. this one's not for sale. some stories
  you just… hold."* Voice: `VOX-BOOCHIE` — slick voice gone soft, slow,
  the cackle nowhere; in f145–288. Prosody:
  `VOX-BOOCHIE / slick-to-soft / cackle-gone / hold-lands`.
  SFX: paper fold f1–144.
  Notes: **Boochie's heart beat (Bible: heart = good).** The scheme ends by
  not selling. [ASSUMED — hand-back beat; the "not for sale" line is the
  storyboard's answer to CUT 204's "the girl's the product" — the arc closes.]

### CUT 306 — OZZIE, DAWN, BOTH FORMS (10 s | 240 f | twos; dark pole receding)
**Manga p.18, panel 3.**

- **P-053 / CUT 306 — p.18, panel 3 (bottom, wide).**
  Drawing: Ozzie at dawn, streetlight going out (the light clicks off f1–24,
  ones for the click). He is BETWEEN forms: rainbow wig half on (strands
  lifting away, threes), durag half back on (drawn as a transition — the wig
  strands and the durag coexist for 4 seconds, f96–192, which is impossible
  in real life and correct in anime: the form change is a drawn dissolve, not
  a costume change). His skin is his own colour again (DEADBEAU stir gone —
  the grey-green recedes f1–144, threes). He tips the cowboy hat to the
  streetlight (goodbye to the night), then the hat is gone too (it was the
  poster's — it returns to the poster, drawn, f193–240: the hat lifts off his
  head and settles back onto the poster wall, which is now just a poster again).
  Camera: MS, eye-level, slow drift right.
  Timing: f1–240. Light off f1–24; skin recedes f1–144; wig/durag dissolve
  f96–192; hat returns f193–240.
  Dialogue/SFX: Line [PH]: *"night shift's over. …same time tomorrow, poster."*
  Voice: `VOX-OZZIE` — BASE prosody returning (warm low, grin in it); the
  second sentence is to the poster, fond. In f145–240. Prosody:
  `VOX-OZZIE / BASE-returns / fond-to-poster`.
  SFX: light click f1–24; hat settle f216–240.
  Notes: **Forms return to the poster.** #BEAUWAY and the DEADBEAU stir are
  night forms; dawn returns him to BASE. Blood law: no blood in this cut
  (the black bead from CUT 211 is gone — wiped away there, not carried here).

### CUT 307 — TAMMY, SECOND GLIMPSE (12 s | 288 f | twos) — rhyme of CUT 001R
**Manga p.19, panel 1 (large).**

- **P-054 / CUT 307 — p.19, panel 1 (large, top).**
  Drawing: Tammy in her room, dawn light, full colour. She stands at the
  window (the window from CUT 212, now from INSIDE): royal-blue hair, Outfit
  C (ribbed off-shoulder sweater-dress — the third saved outfit, used here so
  the two Tammy performance cuts do not repeat a costume), bat-wing heart
  choker, tablet in her left hand, held low. She does the CUT 001R performance
  in miniature — weight shift (f1–96, twos), breath (f1–288, two breaths),
  head turn toward camera (f97–192, eyes lead, head follows — the same
  gaze-leads-the-head beat as CUT 001R, f145 is the gaze-arrival frame), one
  blink (f193–240: close f193–204, hold f205–210, open f211–228, hold f229–240),
  hair sway settling (f241–288). She looks at camera for the last 4 seconds
  (f193–288) — longer than CUT 001R's 4-frame look, because this is the
  episode's closing look, and she has earned it. Then she smiles — the same
  1-mm soft smile as P-015 — and turns back to her desk (f265–288, the turn
  away is the cut's ending: she leaves first, again).
  Camera: MS → MCU across the turn (same truck-in grammar as CUT 001R: 4%
  over the cut, BG parallax proving the move). BG: room, 2 layers (poster
  wall + plush shelf, overscan).
  Timing: f1–288 (12.0 s). Character on twos (144 drawings in this cut —
  it is a 12-second version of the 4-second 001R performance; the drawing
  count is in §7). The blink is 12 drawings (f193–228 on twos).
  Dialogue/SFX: No spoken line. Caption, handwritten, bottom: *"thank you
  for drawing me."* [PH] Voice: `VOX-TAMMY` — soft, close-mic, slow, the
  warmest she has sounded; breath before "thank", low settle on "me";
  in f193–288 (she speaks as the blink ends and the look lands). Prosody:
  `VOX-TAMMY / soft-warmest / breath-first / low-settle`.
  SFX: room tone; one petal (threes) f241–288.
  Notes: **Second Tammy performance cut — and the last image of her in EP1.**
  Rhyme, not repeat: same beats as 001R, different outfit (C), different
  room angle (window, inside), longer look, and she turns AWAY at the end
  (001R ended on the look; this one ends on her leaving — the mystery
  re-asserts itself). Likeness: V4 composite; skin warm brown; hair royal
  blue. This frame (f240, eyes open on camera, soft smile) is the episode's
  closing Tammy still — the owner-gate frame for Act 3, paired with P-015.

### CUT 308 — THE DIARY FINISHES THE SENTENCE (12 s | 288 f | threes for ink, twos for page)
**Manga p.19, panel 2.**

- **P-055 / CUT 308 — p.19, panel 2 (middle, wide).**
  Drawing: The diary page from CUT 207, alone on the desk. The unfinished
  line — *"and then—"* — finishes itself: the ink writes *"…somebody new
  walked in."* (f1–192, threes, draw-on). The page breathes (twos). A new
  blank page turns itself (f193–288, threes) — and on the new page, a single
  word writes itself in her handwriting: *"Janae."* (f240–288, threes — the
  word is written slowly, letter by letter, J-a-n-a-e, 48 f for 5 letters.)
  The word is the hook. No face, no figure — a NAME, in handwriting, is the
  whole tease.
  Camera: CU on the page, locked; the ink moves, the camera does not.
  Timing: f1–288. Sentence finishes f1–192; page turns f193–240; *"Janae."*
  writes f241–288.
  Dialogue/SFX: Lines read aloud as they write [PH]: *"…somebody new walked
  in."* then *"Janae."* Voice: `VOX-DIARY` — flat handwritten pace; the
  name is read slower, one syllable at a time (Ja-nae, 2 beats); f1–288.
  Prosody: `VOX-DIARY / flat / name-slowed`.
  SFX: pen scratch (threes) under each line.
  Notes: **The EP5 hook, as a written name only.** Janae does NOT appear —
  no face, no figure, no voice (VOX-JANAE has no EP1 lines, §0.7). The
  name is the tease the task allowed ("a tease if supported" — supported
  here by the diary's own handwriting, the show's established device).
  If the script names a different EP5 arrival, this word is swapped and
  nothing else in the act moves (§10, M-308).

### CUT 309 — ED CARD (12 s | 288 f | threes)
**Manga p.19, panel 3 → p.20, panel 1. §6 ED lives here.**

- **P-056 / CUT 309 — p.19, panel 3 (bottom, small) + p.20, panel 1.**
  Drawing: ED card: full-bleed pink diary paper (the title-card paper from
  CUT 000F, returned). Centre: the locked logo (DREAM GIRL + ドリームガール +
  bunny+heart mark) small, at the top. Below it, the episode's closing image:
  the diary page from CUT 308, with *"Janae."* written on it, reproduced
  small — the hook, held. Around it, diary sparkles/hearts drift (threes).
  At the bottom, in handwriting: *"to be continued — ep. 2"* [PH] (the
  wording is storyboard placeholder; the script/owner set the real ED line).
  No characters. No faces.
  Camera: Locked ED framing; sparkles drift (threes); a soft light sweep
  crosses f192–288 (FX, threes).
  Timing: f1–288 (12.0 s). Hold f1–288 (legal hold — sparkle layer + light
  sweep move throughout).
  Dialogue/SFX: No spoken line. SFX: soft chime f1–24; music-box notes
  f24–288 (music layer). Voice: none.
  Notes: ED card reuses the CUT 000F title paper (same asset, recoloured
  nothing — the paper is the paper). Logo locked, do not restyle.

### CUT 310 — NEXT-EPISODE PREVIEW (12 s | 288 f | twos) — the Janae tease, as objects
**Manga p.20, panel 2 (bottom, wide).**

- **P-057 / CUT 310 — p.20, panel 2 (bottom, wide).**
  Drawing: Next-episode preview, as a shop window (SECONDARY language, objects
  only): a display of glossy resin BELT BUCKLES — cartoon faces with
  exaggerated lips/lashes/cheeks, grillz + braces, stars, crowns, piercings,
  candy colours, high-gloss shine (Janae's real buckle art, from
  `cast-refs/janae-buckle-*`). The buckles sit on a studded belt, on a velvet
  cushion, in a pink shop window. A small hand-lettered sign in the window:
  *"new maker in town — ep. 2"* [PH]. The buckles glint (glint layer, twos —
  the high-gloss shine moves as the camera drifts). NO Janae. NO face that is
  a person. The buckles are objects, and they are the whole preview.
  Camera: CU on the window display, slow drift right (the glints move opposite
  — parallax on a still life, the camera moves, the objects are drawn).
  Timing: f1–288 (12.0 s). Glints travel f1–288 (twos); drift is continuous.
  Dialogue/SFX: No spoken line. Caption, bottom: *"next time — somebody new
  walks in."* [PH] Voice: `VOX-DIARY`, f96–240, flat, a little faster than
  usual (a preview lifts the pace). Prosody: `VOX-DIARY / flat-preview / lift`.
  SFX: shop-bell chime f1–24.
  Notes: **This is the full extent of Janae in EP1: her buckles, in a window,
  as objects.** The secondary language is doing its proper job (world dressing
  + in-show promotion for her real buckles, per the Bible). If the script
  wants a bigger EP1 tease, it must come through the owner — do not add her
  face, her voice, or her figure to EP1 in the storyboard (§9, F-02).
  Act 3 total check: 288+288+240+288+288+240+288+288+288+288 = 2,784 f
  = 116 s ✓. Episode total check: 2,160 + 96 + 5,760 + 5,040 + 2,784
  = 15,840 f = 660 s = 11:00 ✓.

---

## 6. ED CARD + NEXT-EPISODE PREVIEW — see CUTS 309–310 above (§5)

The ED card (CUT 309) and the next-episode preview (CUT 310) are staged as
cuts, not as an afterthought, so they carry timesheets, drawing counts (§7),
and voice-feed entries (§11) like every other cut. The preview's buckle
window is the episode's last image; the episode's last WORD is the diary's
*"Janae."* (CUT 308) — the name, not a face.

---

## 7. DRAWING-COUNT SUMMARY (per cut — layer by layer, checkable)

**How to read it:** `Char` = fresh character drawings in the cut (twos = 12/s,
threes = 8/s, ones = 24/s at peaks; holds are NOT fresh drawings). `BG` = painted
background plates / multiplane layers in the cut (assets, not per-frame redraws
— a plate is painted once and the camera moves on it; overscan included).
`FX` = fresh effects-layer drawings (sparkle / petal / shimmer / ink draw-on /
glint — threes unless the panel says otherwise). `Total fresh` = Char + FX
(the drawings a checker can count on the timesheet + contact sheet). BG plates
are listed separately because they are not counted the same way — a cut with
2 BG plates and 48 character drawings does not have 50 drawings per second;
it has 48 character drawings across its duration plus 2 painted plates.
**Layer-stack note:** a busy second holds drawings from several layers at once
(character twos + FX threes + BG drift), which is how the cut reaches the
40–80 drawings/second *feel* of real anime. The per-second feel for a cut is
(Char rate + FX rate) — e.g. CUT 001R: 12/s char + 8/s FX = 20 fresh drawings/s
across layers, plus 2 BG plates in motion.

| Cut | Dur (s / f) | Char | BG plates | FX | Total fresh | Rate note |
|---|---|---|---|---|---|---|
| 000A | 12 / 288 | 144 | 3 | 32 | 176 | Hands twos; paper/fibres threes |
| 000B | 15 / 360 | 180 | 2 | 40 | 220 | Twos; Stand shimmer threes |
| 000C | 15 / 360 | 180 | 2 | 30 | 210 | Twos; brow snap ones f300–312 |
| 000D | 18 / 432 | 36 | 3 | 48 | 84 | Room, no lead char; stars/mobile twos–threes |
| 000E | 18 / 432 | 72 | 2 | 48 | 120 | Eye blink + back-view breath, twos; colour bloom threes |
| 000F | 12 / 288 | 0 | 1 | 32 | 32 | Title card; stickers/light threes |
| **001R** | **4 / 96** | **48** | **2** | **32** | **80** | **Twos (48 = C-01–C-46 + H-01–H-02, §2.4); FX threes = 32 (24 petal + 8 sparkle)** |
| 101 | 20 / 480 | 200 | 2 | 40 | 240 | Twos; Stand forms threes |
| 102 | 20 / 480 | 220 | 2 | 20 | 240 | Twos; landing impact ones f289–336 |
| 103 | 18 / 432 | 180 | 2 | 12 | 192 | Twos |
| 104 | 22 / 528 | 220 | 2 | 20 | 240 | Twos; brow snap ones f480–492 |
| 105 | 20 / 480 | 180 | 2 | 12 | 192 | Twos |
| 106 | 18 / 432 | 60 | 1 | 24 | 84 | Hand twos; paper threes |
| 107 | 22 / 528 | 240 | 2 | 48 | 288 | Twos; manifestation flare ones f361–408 |
| 108 | 20 / 480 | 160 | 2 | 16 | 176 | Twos |
| 109 | 18 / 432 | 160 | 2 | 16 | 176 | Twos; dark pole |
| 110 | 22 / 528 | 200 | 2 | 16 | 216 | Twos |
| 111 | 20 / 480 | 200 | 2 | 16 | 216 | Twos; double-take ones f289–312 |
| 112 | 20 / 480 | 120 | 2 | 24 | 144 | Twos; likes tick threes |
| 201 | 18 / 432 | 160 | 2 | 24 | 184 | Twos; eye-widen ones f288–312 |
| 202 | 20 / 480 | 160 | 2 | 16 | 176 | Twos; page turn threes |
| 203 | 15 / 360 | 120 | 2 | 16 | 136 | Twos; reflection threes |
| 204 | 18 / 432 | 160 | 2 | 12 | 172 | Twos; brow snap ones f360–372 |
| 205 | 20 / 480 | 220 | 2 | 24 | 244 | Twos; wig lift + hat catch ones |
| 206 | 15 / 360 | 140 | 2 | 16 | 156 | Twos; flare ones f240–264 |
| 207 | 18 / 432 | 24 | 1 | 48 | 72 | Ink draw-on threes; page twos |
| 208 | 20 / 480 | 220 | 3 | 16 | 236 | Push ones f1–96; cruise twos; tracking multiplane |
| 209 | 15 / 360 | 130 | 2 | 12 | 142 | Twos |
| 210 | 18 / 432 | 160 | 2 | 8 | 168 | Twos; 12-f background hold f193–204 |
| 211 | 15 / 360 | 140 | 2 | 12 | 152 | Twos; skin shift threes; bead ones f240–288 |
| 212 | 18 / 432 | 120 | 2 | 24 | 144 | Twos; stars threes |
| 301 | 12 / 288 | 96 | 1 | 16 | 112 | Hands twos; paper threes |
| 302 | 12 / 288 | 110 | 2 | 12 | 122 | Pen strokes twos |
| 303 | 10 / 240 | 80 | 2 | 8 | 88 | Knock ones f1–48; page slide threes |
| 304 | 12 / 288 | 100 | 2 | 8 | 108 | Twos |
| 305 | 12 / 288 | 100 | 2 | 8 | 108 | Fold threes |
| 306 | 10 / 240 | 90 | 2 | 8 | 98 | Dissolve threes; light click ones f1–24 |
| 307 | 12 / 288 | 144 | 2 | 12 | 156 | Twos (12-s rhyme of 001R); blink 12 drawings |
| 308 | 12 / 288 | 12 | 1 | 32 | 44 | Ink draw-on threes; page twos |
| 309 | 12 / 288 | 0 | 1 | 24 | 24 | ED card; sparkles/light threes |
| 310 | 12 / 288 | 0 | 1 | 24 | 24 | Buckle window; glints twos |

**Episode totals (41 cuts): character drawings 5,286; FX drawings 906;
total fresh drawings 6,192; BG plate instances 78 across the cuts, reusing
~22 unique painted locations/plates** (Tammy's room, rooftop day/night,
skate park day/night, record shop/stage, street corner day/night, diary
desk/page, shop window, etc. — paint once per location, reuse across cuts,
per COLOR-AND-BACKGROUND-STANDARDS.md). **Average fresh-drawings rate:
6,192 ÷ 660 s ≈ 9.4 fresh drawings/second across all layers** — the average
is low because diary-page, title, ED, and preview cuts are intentionally
quiet; performance cuts run 12/s character + 8/s FX = 20/s across layers,
and action peaks run on ones (24/s) in their beat only. If a checker finds a
cut whose character rate falls below twos for moving character action (not a
legal hold, not a page/ink cut), that cut fails the standard and is redrawn —
the table is the check.

**CUT 001R reconciliation (read with §2.4):** the plan says 48 character
drawings on twos for 96 f. The timesheet's body/face rows give 46 fresh
drawings (C-01–C-46, C-40 held f81–84). The remaining 2 are hair-layer
drawings H-01 (hair-back follow-through, f33–34) and H-02 (hair-front settle,
f95–96), drawn as separate hair-layer drawings on the same frames — the plan
counts character drawings per layer and names hair sway as its own mini-cycle,
so 46 + 2 = 48. The contact sheet must number all 48 (C-01–C-46 + H-01–H-02)
and the drawing-count card must list the layers separately. If the production
lane counts only body/face, the honest number is 46 and the cut is 2 short —
add the 2 hair-layer drawings; do not renumber the body drawings to hide it.

## 8. EPISODE TIMING TOTALS (frame-accurate)

| Block | Cuts | Duration | Frames @24fps |
|---|---|---|---|
| Opening (B&W manga → colour) | 000A–000F | 1:30 (90 s) | 2,160 |
| CUT 001R (colour-reveal proof) | 001R | 0:04 (4 s) | 96 |
| Act 1 (side characters carry) | 101–112 | 4:00 (240 s) | 5,760 |
| Act 2 (the diary answers) | 201–212 | 3:30 (210 s) | 5,040 |
| Act 3 (convergence + hook + ED) | 301–310 | 1:56 (116 s) | 2,784 |
| **EP1 v1 TOTAL** | **41 cuts** | **11:00 (660 s)** | **15,840** |

Per-cut durations are stated in every panel header and in §7; the block sums
above were added from those per-cut figures (intro 288+360+360+432+432+288 =
2,160; Act 1 = 5,760; Act 2 = 5,040; Act 3 = 2,784; total 15,840). If the
script draft changes any cut's duration, the changed cut's row in §7 and its
block total here are re-added — the total is a sum, not a target to fudge.
Panels: P-001–P-057 (57 panels across 41 cuts).

## 9. ASSUMPTION & FLAG LOG (everything this storyboard invented or left open)

Every item below is either an assumption the script draft must confirm/replace
or a standing production flag. **None of these is owner-approved.** Items marked
[ASSUMED] are storyboard inventions, grounded where stated, and are the first
things the script-mapping pass (§10) must resolve.

| ID | Item | Status / what must happen |
|---|---|---|
| A-01 | Episode working title "The Girl in the Diary" | [ASSUMED title — owner/script to confirm or replace.] |
| A-02 | 11-minute v1 runtime (half-length EP1) | [ASSUMED scope — full 22-min expansion is a v2 call with owner + script.] |
| A-03 | All Act 1–3 scene beats (mirror, bowl lesson, shop, street pitch, phone, rooftop, kids drawing, night scheme, vinyl, poster, diary page travelling, door, stage, window, convergence) | [ASSUMED — built on Bible/Vision/Cast only; the script draft is the authority. Map every beat in §10; beats the script contradicts are cut or rewritten, not defended.] |
| A-04 | All dialogue lines marked [PH] | [ASSUMED placeholder dialogue for placement/timing/voice-feed only — NOT script canon. Replace against the script draft; re-time mouth shapes + VOX prosody per line.] |
| A-05 | Diary-page-as-plot-device (Tammy's drawn page travels; diary writes itself in CUT 207; diary finishes the sentence in CUT 308) | [ASSUMED mechanism — grounded in her artist canon + diary framing. If the script gives the diary a different mechanism, CUTS 106/207/308 are the rewrite points.] |
| A-06 | Colour-bleed order (phone glow → iris → hair → room) | [ASSUMED staging of the Bible's "pulls into colour" — the Bible states the pull, not the order. Owner/script may reorder the bleed; the title card + 001R endpoints do not move.] |
| A-07 | Boochie shadow with too many fingers (CUT 109) + poster eyes moving (CUT 111) | [ASSUMED Ito images — deliberate, flagged. If owner/script rejects either, redraw the shadow normal / the poster still and the cut still works.] |
| F-01 | CUT 001R gate frame (P-015, f96) + Act 3 gate frame (P-054, f240): skin-tone + likeness check on those two frames specifically | Standing check. Skin warm brown, v1 eyes, V4 composite. If either frame is wrong, the cut does not pass. |
| F-02 | Janae in EP1 = buckles/poster/name only (CUTS 308, 310). No face, no figure, no voice. | Hard boundary per Bible (enters ~EP5). Any bigger EP1 tease needs the owner, not the storyboard. |
| F-03 | Tammy speaks only 3 words in CUT 001R + 1 caption line in CUT 307 (plus diary captions). No scene dialogue for her in EP1. | Parasocial rule. If the script gives her a scene line, it must be a diary caption or the rule is renegotiated with the owner — do not silently add scene dialogue. |
| F-04 | Diary custody: who holds the original vs copies (CUTS 106, 204, 209, 301, 305) | OPEN — script must settle it. Storyboard assumes copies travel, original stays Tammy's. |
| F-05 | Dark-pole usage: CUT 109, CUT 211, edges of CUT 212, CUT 306 (receding). | Style only, per Bible. No cyberpunk/futurism. If a cut's darkness reads as setting change, re-grade it. |
| F-06 | Mouth library: the name "Tammy" (T/A/M shapes, CUT 210) + "Janae" (J/N shapes, CUT 308 caption — caption only, no mouth) | Check the 10-drawing mouth library (rig standard) for T; add it if missing before CUT 210 is animated. |
| F-07 | Background characters (kids, listeners, audience, customer) have captioned lines only, no VOX slots | The voice-weights lane voices the seven slots in §0.7 only in EP1. If the script gives a background character a voiced line, the lane adds a slot and the owner gates it by sample — do not voice them by default. |
| F-08 | DEADBEAU: stir only in EP1 (CUT 211), never a full transformation | Standing boundary. Full zombie form in EP1 needs an owner ruling first. |
| F-09 | Terico UPGRADED likeness (10–20% more anime) NOT used in EP1 | Deferred decision. EP1 draws DEFAULT (v3 locked). The upgrade is an Act 2/3 decision for a later episode or a v2 pass, with the owner. |
| F-10 | Boochie full body = extrapolation (one portrait photo only) | Standing caveat (CAST.md). Intro keeps him MS so no invented full body is needed; any full-body Boochie in later cuts must be flagged the same way until he sends a real full-body photo. |
| F-11 | CUT 001R FX count: timesheet §2.4 lists 24 petal-layer drawings; §7 lists 32 FX (24 petal + 8 sparkle) | Reconciled in §7. The contact sheet + count card must list petal and sparkle layers separately. |
| F-12 | Draft v1 weight-shift clip (`cut001-tammy-weight-shift/`, 72 drawings, 6 s) is superseded by CUT 001R | Do not build on it (flat bent figure, no scene, no 16:9, no pieces, no multiplane — NOTES.md). |

## 10. SCRIPT-MAPPING TABLE (for when the script draft lands)

The script lane maps its draft onto this table, one row per cut. Until a row is
marked MAPPED, the storyboard beat stands as [ASSUMED] (§9). A row marked
CONFLICT means the script contradicts the storyboard — the script wins and the
storyboard row is rewritten (the storyboard does not defend an assumed beat
against the script). Dialogue mapping is line-by-line: script line → panel →
VOX slot + prosody (see §11 for the feed format).

| Map | Cut | Storyboard beat (v1) | Script draft beat (fill in) | Status |
|---|---|---|---|---|
| M-000 | 000A–000F | B&W manga intro over moving pink → colour bleed → title card | | UNMAPPED |
| M-001R | 001R | Tammy 4 s: weight shift + breath + head turn + blink + hair sway; line *"oh. you're here."* (f61–84, VOX-TAMMY) | | UNMAPPED |
| M-101 | 101 | Quezada mirror, blue Stand wakes | | UNMAPPED |
| M-102 | 102 | Montray bowl lesson + trick | | UNMAPPED |
| M-103 | 103 | Terico record shop, vinyl + laugh | | UNMAPPED |
| M-104 | 104 | Boochie street pitch + scheme grin | | UNMAPPED |
| M-105 | 105 | Ozzie daylight, phone, #BEAUWAY poster | | UNMAPPED |
| M-106 | 106 | Diary page passed around (Quezada Stand sketch) | | UNMAPPED |
| M-107 | 107 | Quezada rooftop, red Stand manifests | | UNMAPPED |
| M-108 | 108 | Kids draw Tammy; "everybody draws her" | | UNMAPPED |
| M-109 | 109 | Boochie night scheme, dark pole | | UNMAPPED |
| M-110 | 110 | Terico stage, vinyl label, thesis line | | UNMAPPED |
| M-111 | 111 | Ozzie, poster moves, double-take | | UNMAPPED |
| M-112 | 112 | Phone screen, likes ticking (Act 1 button) | | UNMAPPED |
| M-201 | 201 | Kid sees the Stand; "they can see them now" | | UNMAPPED |
| M-202 | 202 | Montray, ink page in the sketchbook | | UNMAPPED |
| M-203 | 203 | Terico, ingot reflection (Tammy silhouette) | | UNMAPPED |
| M-204 | 204 | Boochie, "the girl's the product" pivot | | UNMAPPED |
| M-205 | 205 | Ozzie turns #BEAUWAY (poster wig + hat) | | UNMAPPED |
| M-206 | 206 | Stand answers; "it likes being seen" | | UNMAPPED |
| M-207 | 207 | Diary writes itself; *"and then—"* unfinished | | UNMAPPED |
| M-208 | 208 | Montray rides to her window | | UNMAPPED |
| M-209 | 209 | Boochie sells the story to a crowd | | UNMAPPED |
| M-210 | 210 | Terico speaks her name: "Tammy Fudo" | | UNMAPPED |
| M-211 | 211 | Ozzie, DEADBEAU stirs (black bead) | | UNMAPPED |
| M-212 | 212 | Window opens; hand rests, withdraws | | UNMAPPED |
| M-301 | 301 | Diary page travels hand to hand | | UNMAPPED |
| M-302 | 302 | Quezada draws the kid into the sketch | | UNMAPPED |
| M-303 | 303 | Montray at the door; page slides under | | UNMAPPED |
| M-304 | 304 | Terico closes the night; "goodnight, Tammy" | | UNMAPPED |
| M-305 | 305 | Boochie hands the page back; "not for sale" | | UNMAPPED |
| M-306 | 306 | Ozzie dawn; forms return to the poster | | UNMAPPED |
| M-307 | 307 | Tammy second glimpse (12-s rhyme of 001R) | | UNMAPPED |
| M-308 | 308 | Diary finishes: "somebody new walked in" / "Janae." | | UNMAPPED |
| M-309 | 309 | ED card | | UNMAPPED |
| M-310 | 310 | Preview: buckle shop window (Janae tease, objects only) | | UNMAPPED |

## 11. VOICE FEED — EP1 LINES TO THE VOICE-WEIGHTS LANE (owner 2026-11-11 13:14 CT)

**This section is feedstock, not a voice system.** The dedicated voice-weights
lane owns the prosody-capable AI voiceover system build (one voice per
character, anime voices, fitted to each character). This storyboard supplies
each line as `line → VOX slot → prosody/emotion direction → timing`, and
nothing else. **The owner gates every character's voice by hearing samples —
no voice is approved, cast, or final until he has heard its sample and ruled.**
All lines below are [PH] storyboard placeholder dialogue (§9 A-04) unless
marked otherwise (Terico's motto in CUT 000C and Tammy's *"death sonata"* bio
in CUT 112 are published text, not [PH] — they are still fed through the same
VOX slots for the read, and the lane treats them as text to voice, not as
script canon). Background characters have no VOX slot in EP1 (§9 F-07).
`VOX-JANAE` has **no EP1 lines** — the slot is reserved for EP5 (§0.7).

| # | Panel / Cut | VOX slot | Line ([PH] unless noted) | Prosody / emotion direction | Timing (episode) |
|---|---|---|---|---|---|
| V-01 | P-001 / 000A | VOX-DIARY | *"this is a diary about a girl nobody really knows."* | Flat handwritten pace; pause after "diary"; no swell | f24–144 of 000A |
| V-02 | P-002 / 000A | VOX-DIARY | *"she draws the people she watches. she never draws herself."* | Quieter than V-01; trailing off | f150–264 of 000A |
| V-03 | P-003 / 000B | VOX-DIARY | *"Quezada — he points, and something points back."* | Flat; pause at the dash | f48–192 of 000B |
| V-04 | P-004 / 000B | VOX-DIARY | *"Ozzie — the grin arrives before he does."* | Flat; slight lift on "grin" | f200–312 of 000B |
| V-05 | P-006 / 000C | VOX-DIARY | *"Boochie — every plan is a good plan until it isn't."* | Flat; dry on "isn't" | f48–168 of 000C |
| V-06 | P-007 / 000C | VOX-DIARY | *"Terico — silver has no worth until it's refined."* (motto verbatim, not [PH]) | Warm and slow | f72–216 of 000C |
| V-07 | P-008 / 000D | VOX-DIARY | *"her room is the diary. the diary is her room."* | Flat; second sentence quieter | f96–240 of 000D |
| V-08 | P-010 / 000E | VOX-DIARY | *"her eyes were already anime."* | Near-whisper | f200–312 of 000E |
| V-09 | P-014 / 001R | VOX-TAMMY | *"oh. you're here."* | Soft, close-mic; breath before "oh"; low settle on "here"; tender-guarded | f61–84 of 001R (ep. 1:32–1:33) |
| V-10 | P-016 / 101 | VOX-QUEZADA | *"…you're early."* | Low, flat; long pause before; verb stress on "early"; dry-calm | f433–480 of 101 |
| V-11 | P-018 / 102 | VOX-MONTRAY | *"like this — knees soft, eyes up. the board does the scared part for you."* | Teacher-warm; short bursts; upward lilt on "eyes up" | f121–288 of 102 |
| V-12 | P-019 / 102 | VOX-MONTRAY | *"SEE?!"* | Bright; breathless; one-word triumph | f337–384 of 102 |
| V-13 | P-020 / 103 | VOX-TERICO | *"this one? this one refines you. put it on, you'll hear it."* | Warm, round, slow, deliberate; laugh after (f313–384) | f121–312 of 103 |
| V-14 | P-021 / 104 | VOX-BOOCHIE | *"okay, okay — hear me out. we don't sell the thing. we sell the STORY about the thing."* | Slick-fast; lean-in on "hear me out"; snap on "STORY"; pause after | f121–360 of 104 |
| V-15 | P-022 / 104 | VOX-BOOCHIE | *"heh. HEH."* (laugh) | Delighted cackle, cut off short | f480–528 of 104 |
| V-16 | P-023 / 105 | VOX-OZZIE | *"y'all see this? …yeah. yeah, that's the one."* | Warm low, grin in it; delighted short laugh after "one" | f289–480 of 105 |
| V-17 | P-024 / 106 | VOX-DIARY | *"he doesn't know they can see them yet."* | Flat handwritten pace | f96–240 of 106 |
| V-18 | P-025 / 107 | VOX-QUEZADA | *"…there you are."* | Quietest line in the episode; flat; power does the shouting | f361–408 of 107 |
| V-19 | P-027 / 108 | VOX-MONTRAY | *"…everybody?"* | Bright → suddenly quiet; grin drops from the voice | f385–480 of 108 |
| V-20 | P-029 / 109 | VOX-BOOCHIE | *"night's when the story sells itself. you just gotta be standing there when it does."* | Night-slick; slower, conspiratorial; cackle held back | f1–288 of 109 |
| V-21 | P-030 / 110 | VOX-TERICO | *"this one's for the girl nobody knows — and everybody knows."* | Warm-sincere; slow; lands quiet, not loud | f1–240 of 110 |
| V-22 | P-032 / 111 | VOX-OZZIE | *"oh, you lookin' at me now? …good. look."* | BASE-grin; second sentence a dare, pitch drops | f313–480 of 111 |
| V-23 | P-034 / 201 | VOX-QUEZADA | *"…so. they can see them now."* | Flat-breaks; pause after "so" is the performance | f289–432 of 201 |
| V-24 | P-035 / 202 | VOX-MONTRAY | *"who taught y'all to draw her like that? …that's not a kid's drawing."* | Quiet-detective; bright voice gone; slow, low | f289–480 of 202 |
| V-25 | P-036 / 203 | VOX-TERICO | *"there she is. silver always knew."* | Warm-resolve; smile audible | f241–360 of 203 |
| V-26 | P-037 / 204 | VOX-BOOCHIE | *"—wait. wait. if everybody's drawing the same girl… then the girl's the product."* | Slick-freeze; long pause after "wait"; faster on "product" | f1–192 + f265–432 of 204 |
| V-27 | P-038 / 205 | VOX-OZZIE | *"oh — NOW we're talking."* | BEAUWAY-bright; faster, showier, pitch lifted | f265–360 of 205 |
| V-28 | P-039 / 205 | VOX-OZZIE | *"HA!"* (laugh) | BEAUWAY laugh; short, delighted | f360–384 of 205 |
| V-29 | P-040 / 206 | VOX-QUEZADA | *"point with me. it likes being seen."* | Calm-warm (warmest he sounds); stress on "seen" | f193–288 of 206 |
| V-30 | P-041 / 207 | VOX-DIARY | *"he pointed. the boy saw. the wig came off the wall."* + unfinished *"and then—"* | Flat, each line quieter; last line trails off unfinished | f1–384 of 207 |
| V-31 | P-042 / 208 | VOX-MONTRAY | *"if everybody's drawing her — somebody oughta go see if she's real."* | Breathless-determined; grin under | f97–240 of 208 |
| V-32 | P-044 / 209 | VOX-BOOCHIE | *"ladies and gentlemen — the diary. the girl. the whole story. get in early."* | Showman-loud; broader; cackle near the surface | f121–312 of 209 |
| V-33 | P-045 / 210 | VOX-TERICO | *"her name is Tammy. …Tammy Fudo. and if you're drawing her too — you're not alone."* | Warm-gentle; name given 1 full second (f168); comfort-slow | f145–288 of 210 |
| V-34 | P-046 / 211 | VOX-OZZIE | *"oh. there you are too."* | BEAUWAY → DEADBEAU-stir; slower, hollower, still him | f289–360 of 211 |
| V-35 | P-047 / 212 | VOX-DIARY | *"she opened the window. she didn't come out."* | Flat, quiet | f241–384 of 212 |
| V-36 | P-048 / 301 | VOX-DIARY | *"the page went around the town like a song."* | Flat | f48–192 of 301 |
| V-37 | P-049 / 302 | VOX-QUEZADA | *"now it's true."* | Flat-satisfied; stress on "true" | f241–288 of 302 |
| V-38 | P-050 / 303 | VOX-DIARY + VOX-MONTRAY | Diary: *"thank you for coming."* (flat-warm; flatness breaks a little) / Montray: *"…anytime."* (bright, quiet, grin audible; overlaps diary line f217–240) | Duet: written voice + spoken voice overlap 24 f | f193–240 of 303 |
| V-39 | P-051 / 304 | VOX-TERICO | *"goodnight, Tammy. wherever you are — goodnight."* | Warm-lullaby; goodnight-slow | f97–288 of 304 |
| V-40 | P-052 / 305 | VOX-BOOCHIE | *"nah. this one's not for sale. some stories you just… hold."* | Slick-to-soft; cackle gone; "hold" lands | f145–288 of 305 |
| V-41 | P-053 / 306 | VOX-OZZIE | *"night shift's over. …same time tomorrow, poster."* | BASE-returns; fond to the poster | f145–240 of 306 |
| V-42 | P-054 / 307 | VOX-TAMMY | *"thank you for drawing me."* (caption, spoken as the look lands) | Soft-warmest; breath before "thank"; low settle on "me" | f193–288 of 307 |
| V-43 | P-055 / 308 | VOX-DIARY | *"…somebody new walked in."* then *"Janae."* (name slowed, Ja-nae, 2 beats) | Flat; name slowed | f1–288 of 308 |
| V-44 | P-057 / 310 | VOX-DIARY | *"next time — somebody new walks in."* | Flat-preview; a little faster (preview lift) | f96–240 of 310 |

**Voice-feed totals:** 44 voice entries (V-01–V-44) across 8 slots in use
(VOX-TAMMY 2, VOX-DIARY 15, VOX-QUEZADA 5, VOX-OZZIE 6, VOX-MONTRAY 5,
VOX-BOOCHIE 5, VOX-TERICO 5, VOX-JANAE 0 — reserved). Tammy's scarcity is
deliberate (parasocial rule): she is heard twice in 11 minutes, plus the
diary captions that carry her written voice. **Owner gate:** the voice-weights
lane brings one sample per slot (8 samples, VOX-JANAE's sample deferred to
EP5 prep — it may be brought early, but the owner is not asked to gate it in
EP1); no slot is used in a cut until its sample is heard and ruled. If the
owner rejects a sample, the lane re-fits that slot — the storyboard's lines,
timings, and prosody directions do not change, only the voice behind them.
**Mouth-library check for the feed:** the feed's phoneme shapes are the ones
the rig's 10-drawing mouth library must cover; T (V-33 "Tammy") is flagged
in §9 F-06.

---

## 12. DELIVERY NOTE (for the coordinator)

- **File:** `episodes/ep01/storyboard-e-konte-v1.md` in this workdir
  (`~/workspace/_deepwire-storyboard-20261111/`). **Not committed to any repo
  by this lane — coordinator lands it.**
- **What it is:** a complete v1 e-konte for EP1 (57 panels, 41 cuts, 11:00 /
  15,840 f): the full B&W-manga-over-moving-pink opening pulling into colour
  (§1), CUT 001R with a frame-accurate 96-frame timesheet (§2), Acts 1–3
  (§3–§5), ED + preview (§6), drawing-count tables (§7), timing totals (§8),
  assumption/flag log (§9), script-mapping table (§10, all rows UNMAPPED —
  the script draft had not landed), and the voice feed (§11, 44 entries).
- **What it is not:** script canon (all dialogue is [PH] placeholder unless
  noted as published text); owner-approved (nothing in it is claimed approved);
  a voice system (the voice-weights lane owns that — §0.7, §11 are feedstock
  only); a 22-minute episode (v1 is 11 minutes; expansion is a v2 call).
- **Next steps for the coordinator / parent:** (1) land the file; (2) hand §10
  to the script lane the moment its draft lands and mark rows MAPPED/CONFLICT;
  (3) hand §11 to the voice-weights lane as its EP1 line list; (4) put CUT 001R
  (§2) in front of the owner first — his verdict gates CUT 002, per the
  production plan.
- **Checkpoint:** `~/workspace/_deepwire-storyboard-20261111/CHECKPOINT.md`
  (updated through delivery).

*— End of storyboard-e-konte-v1 —*
