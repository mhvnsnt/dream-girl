# (e) THE JOJO PALETTE-SHIFT SYSTEM + THE DREAM GIRL NIGHT PALETTES

## 1. What JoJo's does (verified)

- **Radical scene-to-scene palette shifts, mood over realism.** Araki (2017 ANN interview) colours "to put more emphasis on giving readers different feelings and impressions through different color combinations." The anime uses "a set of approved palettes for the color shift scenes" (creative director Naokatsu Tsuda, 2017 Anime Boston, via ScreenRant). Shifts are "often associated with moments where the characters are a bit unsure of themselves" and instantly convey uncertainty.
- **No canonical colour schemes** (except a few) — David Production picks the palettes that look best. Influence: Paul Gauguin, who "would discount reality… and create images that used color… to present the best possible style."
- **Dynamic colour scripting:** "using dynamic color scripting to convey emotional states and Stand abilities… prioritize psychological impact over strict continuity"; every Stand gets "a distinct color identity, silhouette, and sound effect."
- **Whole-scene baths + location grading:** Golden Wind has "entire scenes bathed in pink or turquoise"; Part 3 uses "location-specific color grading — Egypt's deserts radiate oppressive heat, while the Indian segments explode with saturated markets"; Morioh uses "warmer, pastel color palettes" so eruptions of violence are "even more jarring."
- **Effects toolkit:** freeze frames during climactic attacks, slo-mo on rushes, graphic on-screen sound-effect text (ゴゴゴゴ) as direct manga-to-motion translation; gothic atmosphere via "lighting and architecture" together.

**What JoJo's does NOT do (stated plainly):** no nightclub/neon lighting design is verified for JoJo's — its contribution is colour-shift/grading/effects, not club lighting. Golden Wind's Naples is a mafia-city *setting* reference, not a lighting reference.

## 2. The shift rules (Dream Girl adoption — JoJo Dialect 2)

These rules are binding. A shift that breaks one is a defect, not a style choice.

1. **Small pre-approved palette set only.** Shifts use ONLY the palettes in §3 below. No new palette per shot, no improvisation.
2. **Shift at the emotional beat, not continuously.** The shift itself is the signal. A shift mid-sentence with no beat reads as a mistake.
3. **Whole-scene baths.** When a palette shifts, the *whole scene* bathes in it — background, characters, light — not one object.
4. **Bold jumps, never random hue rotation.** Pink → cold blue is a jump. Pink → slightly-different-pink is a drift. A hue-rotate slider is banned.
5. **Colour is allowed to be unrealistic on purpose (Gauguin principle):** feeling over realism. This licences selective-colour scenes — character in full colour against a monochrome pink or B&W background, and vice versa.
6. **A shift can signal uncertainty / instability specifically** — useful for underworld/Yakuza tension scenes where a character is unsure or a deal is turning.
7. **Pastel-calm → violent rupture (Morioh principle):** keep the diary-pink soft and pretty, then let the dark pole rupture it. The contrast is the shock. Constant darkness has no rupture in it.
8. **One fixed glow colour per character's power/presence.** Quezada's blue/red spirit bodies already fit this — blue Nigi-mitama (protector) and red Ara-mitama (rage) are his colour identity, and they do not change when the scene palette shifts. The power glow is the anchor; the scene palette moves around it.
9. **Freeze-frame + graphic text instead of animating through a beat.** Hold a dramatic pose as a freeze frame with on-screen graphic symbols (our equivalent of ゴゴゴゴ) instead of animating through every beat. Cheap, cinematic, makes a pose land.
10. **Location grading:** each nightlife location keeps its own grade (see 01) — the audience reads *where* they are by colour before any dialogue. A palette shift never changes which location the audience thinks they're in.

## 3. THE DREAM GIRL NIGHT PALETTES (new — none existed before this lane)

Six named palettes. Machine-readable versions are in `night-palettes.json`. Each palette lists its colours, its mood/meaning, and when it is used. Nightlife palettes are NON-CANONICAL — they are the night's language, not the show's canon look.

### DG-N1 — DIARY PINK NIGHT (the home night palette)
- **Colours:** hot pink `#FF2E9E` (key), diary pink `#FF9EC7` (soft), deep purple ground `#1A0B2E`, warm skin light `#FFD9A8`, cyan accent `#00E5FF` (small, opposite side only).
- **Mood:** allure, presence, the night as the diary's after-dark page. Pretty first, dark second.
- **When:** the default night palette — neon street arrival, club groove sections, any night scene that should feel like Dream Girl rather than like a generic cyberpunk city.
- **Shift into it from:** DG-N2 (doubt resolves), DG-N5 (haze clears).
- **Shift out of it to:** DG-N3 (danger arrives), DG-N4 (rot is revealed).

### DG-N2 — COLD BLUE DOUBT (the uncertainty palette)
- **Colours:** cold blue `#7FB2FF` (key), steel blue `#3A5A8C`, deep blue-black ground `#0B1026`, sickly white `#DCE8FF` (small), hot pink `#FF2E9E` (trace only — a sign far away).
- **Mood:** uncertainty, instability, a deal turning, a character unsure of themselves. The JoJo uncertainty shift, in Dream Girl colours.
- **When:** underworld tension scenes, Yakuza sit-downs before the turn, any beat where a character is unsure — hero or villain.
- **Shift into it from:** DG-N1 (the pink goes cold), DG-N6 (the amber goes out).
- **Shift out of it to:** DG-N1 (doubt resolves), DG-N3 (doubt becomes danger).

### DG-N3 — HOT RED DANGER (the violence palette)
- **Colours:** hot red `#FF2E2E` (key), deep red `#8C0F0F`, near-black ground `#140505`, cold white `#F4F8FF` (small, hard), hot pink `#FF2E9E` (trace — the pink turned to blood).
- **Mood:** violence about to happen, danger, blood. Red is the secondary accent everywhere else; here it is the whole scene.
- **When:** confrontations, muzzle-flash frames, the moment before violence erupts, the Morioh rupture (pastel calm → this).
- **Safety note:** red is NEVER a flashing colour (see 02 §8). DG-N3 is a *held wash* — a colour, not a flash. Red ↔ blue alternation is banned outright (the Pokémon Shock pattern).
- **Shift into it from:** DG-N1 or DG-N2 (the rupture), DG-N5 (the haze turns red).
- **Shift out of it to:** DG-N1 (aftermath, pink returns) or DG-N4 (the wound festers).

### DG-N4 — SICKLY YELLOW-GREEN ROT (the corruption palette)
- **Colours:** sickly yellow `#D8C84A` (key), sickly green `#8FBF3F`, muddy brown `#4A3A28`, near-black green-grey ground `#141A16`, cold white `#DCE8FF` (small, harsh).
- **Mood:** corruption, moral rot, a place that is wrong, physical rot (cheap, lived-in, slightly rotten). Yellow = moral rot, green = physical rot.
- **When:** seedy club interiors (the Perfect Blue Double Bind rule — sickly yellow, harsh lines, designed to be repulsive), grimy interiors, fluorescent-lit cheap rooms, the underworld pulling a character in.
- **Shift into it from:** DG-N1 (the pretty night curdles), DG-N6 (the amber goes sick).
- **Shift out of it to:** DG-N3 (rot becomes violence) or DG-N1 (escape back to pink).

### DG-N5 — PURPLE HAZE (the operatic / euphoria palette)
- **Colours:** deep purple `#7B2FF7` (key), magenta `#C44DFF`, violet ground `#14081F`, gold accent `#FFB450` (small), cyan `#00E5FF` (small, beams).
- **Mood:** euphoria, operatic scale, the club at its peak, the Metalocalypse ground. Dark purple/black/grey ground with one hot colour popping.
- **When:** club chorus/peak sections, stage performances, large-scale night exteriors, any scene that should feel huge.
- **Shift into it from:** DG-N1 (the pink deepens), DG-N6 (the room goes dark and purple).
- **Shift out of it to:** DG-N1 (the comedown), DG-N3 (euphoria turns).

### DG-N6 — AMBER BAR SAFE (the safe / romantic palette)
- **Colours:** warm amber `#FFB347` (key), tungsten orange `#E8821A`, cool teal/indigo base `#1B2A3A`, pink neon kicker `#FF2E9E` (window only), deep blue `#0B1026`.
- **Mood:** safe, intimate, romantic, nostalgic. The Bebop trick — warm amber is the third colour, reserved for bar interiors and safe pools.
- **When:** bar interiors, quiet conversations, romantic beats, any night scene that should feel safe before the night turns.
- **Shift into it from:** DG-N2 (doubt settles), DG-N4 (escape from rot).
- **Shift out of it to:** DG-N2 (safety fails), DG-N4 (the amber goes sick).

## 4. Palette-shift table (quick reference)

| From → To | Meaning | Example beat |
|---|---|---|
| DG-N1 → DG-N2 | Pink goes cold | A deal starts turning; a character doubts |
| DG-N1 → DG-N3 | Rupture | Pastel calm → violence erupts (Morioh) |
| DG-N1 → DG-N4 | The night curdles | The pretty club reveals its seedy back room |
| DG-N2 → DG-N1 | Doubt resolves | She decides; the pink comes back |
| DG-N2 → DG-N3 | Doubt becomes danger | The sit-down goes wrong |
| DG-N4 → DG-N3 | Rot becomes violence | The corrupt room erupts |
| DG-N1 → DG-N5 | The pink deepens | Club chorus; the night gets operatic |
| DG-N6 → DG-N2 | Safety fails | The amber goes out; the room goes cold |
| DG-N6 → DG-N4 | The amber goes sick | The safe bar reveals its rot |
| Any → DG-N1 | Return | Aftermath; dawn approaches; home |

## 5. Selective colour (the spot-colour rule, licensed by JoJo's)

- **Character in full colour, background monochrome** (all pink, or all B&W manga) — the character is the only real thing in the scene.
- **Character monochrome, background in full canon colour** — the world is real, the character is lost in it.
- Anchors still hold: always back to pastel pink + B&W manga, ends on the title card. Selective-colour scenes are flourishes in the middle, never the ending.
- A selective-colour scene is a *palette shift* (rule §2.2 applies): it happens at an emotional beat, in a named palette, never continuously.

## 6. What a shift is NOT

- Not a hue rotation. Not a filter sweep. Not a per-frame gradient.
- Not a new palette per shot. Six palettes. That's the set.
- Not a substitute for lighting a scene. A shifted palette still needs rim, AO, practicals, and a key light — the palette is *which* colours, not *whether* there is light.
