# DREAM GIRL — LIGHTING SYSTEM

**Status:** v1, staged 2026-11-12 (Production pull-in, Batch C). Format adapted from
Mochiichao Diamond `show/bible/LIGHTING-SYSTEM.md` (spine laws, lighting keys
location×time, shift protocol, takeover sources, per-scene sheet + gate, open items) —
the format only. Every key below is Dream Girl's own: diary/pink, B&W manga, Junji Ito
detail, Sanrio brightness, Tokyo Ghoul + Psycho-Pass darkness. No Mochiichao keys,
locations, or canon are used here.

Read with: `docs/bible/COLOR-SYSTEM.md` (Part 2 system + colour gate) and
`docs/bible/EP-COLOUR-SCRIPT-FORMAT.md` (per-episode colour scripts; the lighting plot
cites colour-script beats).

---

## 0. THE SPINE — THE SHOW'S LIGHT LAWS (from BIBLE.md)

- **L1 — Diary-bright pastel by default.** Bright, washed-out, old-school pastel Sanrio
  color is the show's default light. A scene is diary-bright unless the script says
  otherwise.
- **L2 — When a scene goes dark, the Ghoul/Psycho-Pass darkness takes the colors down
  with it.** Deep drowned-out darks, colors swallowed by shadow, hard dramatic light —
  done the 2D anime way. Style only: no cyberpunk, no futurism.
- **L3 — Protected identity colours are never tinted.** Skin tones (Skin-Tone Lock),
  Dion's black blood, Quezada's marks, Valerie's fangs/teeth/lips/nose, logo/mark — a
  light that moves one of these is an error, not a mood. (COLOR-SYSTEM §b.)
- **L4 — The intro light is B&W manga over pink.** Characters as black-and-white manga
  drawings over moving pink backgrounds; the episode pulls into full color.
- **L5 — Selective-colour light is a scripted decision.** A character in full canon
  colour against a pink/B&W background (or the reverse) happens because the colour
  script says so, never because a comp pass felt like it.
- **L6 — Sketch light is paper light.** Sketch transitions read as drawings on paper:
  line on white/pink, a full-color item popping onto white. No cinematic grade inside a
  sketch beat.
- **L7 — Takeover sources take over, then release.** A power/light source (Quezada's
  light-bodies, a buckle gloss pop, logo sparkle) may own a scene's light while it
  fires — then the scene releases back to its location key. Nothing stays taken over.

## 1. SECONDARY RESEARCH — WHAT THE NAMED REFERENCES PROVE

Only the references BIBLE.md names, and only what the bible states about them:

- **Sailor Moon / Sanrio:** bright pastel packaging; light is soft, washed, high-key —
  the diary default (L1).
- **Junji Ito:** detail density in close-ups; light goes hard and dramatic when the
  detail does — the close-up is where darkness and hard light are allowed to bite.
- **Tokyo Ghoul / Psycho-Pass:** the dark pole — drowned-out darks, colors swallowed by
  shadow, hard dramatic light, 2D anime way (L2).
- **DBZ / Naruto / Yu Yu Hakusho / MHA / JoJo:** action light as event — a power firing
  becomes the scene's light while it fires (L7).

## 2. THE SYSTEM (a) — LAWS TRANSLATED TO THE DIARY WORLD

- Every scene has ONE location×time key (§3). The key is chosen at board/colour-script
  time, not in comp.
- Grades are built from the sampled palette (`docs/bible/IDENTITY-KIT.md`) around the
  key — never from a generic anime LUT.
- Rim/fill light is situational and motivated by the scene (a power, a window, a
  streetlight), never a fixed house rim.
- No baked shadows in character art — shadows live at composite (same discipline as
  the rig standard: pieces are lit by the scene, not by their own paint).

## 3. THE SYSTEM (b) — LIGHTING KEYS (LOCATION × TIME)

| Key | Location × time | Light | Colour behaviour |
|---|---|---|---|
| DIARY-PINK-DAY | Diary world, day | Soft high-key pastel wash; diary paper #F6E2DA / pink field #FFF0F6 | Bright washed-out Sanrio; one dominant pink per screen |
| DIARY-PINK-NIGHT | Diary world, night | Pink held, value dropped; lamps/windows as warm pools | Pink stays the dominant; darks stay warm, never cyberpunk |
| BW-MANGA-INTRO | Intro, any time | Hard manga ink (#151617) on moving pink | Characters B&W; backgrounds moving pink; pulls into colour across the intro |
| SELECTIVE-CHARACTER | Selective-colour beat | Character key: full canon colour, lit normally; background key: pink-or-B&W flat | The flip direction is scripted per beat (EP-COLOUR-SCRIPT-FORMAT §2.4) |
| SELECTIVE-BACKGROUND | Selective-colour beat (reverse) | Character key: B&W flat; background key: full canon colour or pink, lit normally | The reverse flip; same rule — scripted, never improvised |
| DARK-POLE | Dark scene, any location | Deep drowned-out darks; hard dramatic light; colors swallowed by shadow | Ghoul/Psycho-Pass darkness, 2D anime way; world stays the diary world |
| SKETCH | Sketch transition | Paper light: line on white/pink, no cinematic grade | A full-color item may pop onto white; logo sparkles swirl, dreamy, no words |
| BUCKLE-GLOSS | Buckle/item/logo surface | High-gloss candy pop; sharp specular | Secondary language only; small surfaces |

**Key values TBD (never filled silently):** numeric key/rim/fill intensities per key are
not locked on main yet. The table above is the key SET and its behaviour; numbers are
set per key by owner-approved lighting tests and recorded here when they land.

## 4. THE SYSTEM (c) — COLOUR-SHIFT PROTOCOL (HOW A SCENE SHIFTS)

A shift is a named, justified event — never a grade drift:

1. **Name it:** the shift is entered in the episode colour script as a spark
   (`SELECTIVE-FLIP`, `NON-CANON-CHANGE`, `BUCKLE-POP`, `LOGO-SPARKLE`) with its
   direction.
2. **Frame it:** the lighting sheet records the in/out frame addresses of the shift.
3. **Release it:** every shift releases back to its location key — the intro always
   returns to pastel pink + B&W manga and ends on the title card (CUT 000F, P-012).
4. **One change per cut:** a beat may move location OR temperature, not both, across a
   cut boundary (EP-COLOUR-SCRIPT-FORMAT F1).
5. **Protected anchors hold through the shift** (L3) — a shift that lightens a skin tone
   or recolors Dion's blood fails the gate.

## 5. THE SYSTEM (d) — TAKEOVER SOURCES IN THE DIARY WORLD

Sources that may own a scene's light while they fire (L7), then release:

| Source | Behaviour while firing | Release |
|---|---|---|
| Quezada's light-bodies (blue + red spectral) | Their colour becomes the scene light — rim, spill, grade shift | Back to the location key when the bodies withdraw |
| Belt-buckle gloss pop | Candy-color gloss flash on the item's surface; the pop is the light | Back to the scene key; the pop is a beat, not a grade |
| Logo sparkle / swirl | Sparkles + swirl carry their own dreamy light | Back to the scene key |
| Dark-pole event | Ghoul/Psycho-Pass darkness takes the colors down | Back to diary-bright when the moment passes |

Hexes for Quezada's light-bodies are TBD in the identity kit — the takeover RULE is
locked; the values are sampled when art exists.

## 6. THE SYSTEM (e) — LIKENESS-TIER BEHAVIOUR UNDER LIGHT

- Likeness tiers (DEFAULT / UPGRADED, COLOR-SYSTEM §e) read under each key the same way
  they read under each grade: tiers are decided at lock time, on paper — light never
  moves a character between tiers.
- Junji Ito detail is a close-up light behaviour: detail density + hard dramatic light
  arrive together, close-ups only. A wide shot does not carry close-up detail light.

## 7. THE SYSTEM (f) — EP01 LIGHTING PLOT (scaffold, not filled)

The EP01 lighting plot is episode work, not format work. Its shape, when written:

- One row per scene: scene → colour-script beat(s) → location×time key (§3) → shift
  invocations (§4, named + justified) → takeover sources (§5) → gate result.
- EP01 Part 1 / Part 2 get separate plots when the episode is split (11-minute runtime
  lock, CAST.md owner 2026-11-11 13:31/13:33 CT).

## 8. THE SYSTEM (g) — LIGHTING SHEET FORMAT + GATE

### 8.1 Per-scene lighting sheet (production format)

```
scene:          <scene / CUT-###>
colour_beats:   <beat line(s) from EP##-COLOUR-SCRIPT.md>
key:            <location×time key from §3>
shift:          <shift-protocol invocation, if any — named + one-line justification + in/out frames>
takeover:       <takeover source, if any — §5>
protected:      <anchors checked: skin tones / Dion blood / Quezada marks / Valerie / logo>
```

### 8.2 Lighting gate checklist (per scene, at composite)

- ☐ Key is named and is a §3 key; the scene's grade cites its colour-script beat(s).
- ☐ Shift (if any) is named, framed with in/out addresses, and releases to the key.
- ☐ Protected anchors hold under the light (L3) — checked against the character sheets.
- ☐ Takeover source (if any) releases; nothing stays taken over.
- ☐ Intro scenes: B&W manga over pink at the start, pulling into colour, back to pink +
  B&W, ending on the title card (CUT 000F, P-012).
- ☐ No baked shadows in character art; shadows at composite.

## 9. WIRING MAP — WHERE THIS DOC PLUGS IN

- `docs/bible/COLOR-SYSTEM.md` — the colour system this lighting serves.
- `docs/bible/EP-COLOUR-SCRIPT-FORMAT.md` — the per-episode colour scripts whose beats
  the lighting plot cites.
- `docs/bible/IDENTITY-KIT.md` + `identity-kit.json` — the sampled palette the keys are
  built from.
- Episode packages (`episodes/ep01/…`) — the per-scene lighting sheets land beside the
  beat sheet / cue sheet / colour script.

## 10. OPEN ITEMS (never filled silently)

- Numeric key/rim/fill intensities per §3 key.
- Quezada light-body hexes (takeover values follow the sample).
- EP01 Part 1 / Part 2 lighting plots (episode work).
- Subtitle/UI light treatment (follows the subtitle colour discipline, also TBD).
