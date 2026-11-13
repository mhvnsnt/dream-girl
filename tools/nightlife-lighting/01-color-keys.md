# (a) ONE COLOUR KEY PER NIGHT LOCATION

**Rule (standing, from the research):** make one colour key per night location FIRST — a finished, fully coloured painting of one shot (or one lighting situation) that locks in exactly what colours everything will be. That is how the night look stays consistent instead of drifting shot to shot.

**Locations (5):** club, neon street, alley, bar, rooftop. The club is the one exception to "one key" — its key shifts per bar/phrase on the beat grid; its *base* key is defined here and its shift system lives in `02-beat-sync-club.md`.

**LUT status on every key below: PROVISIONAL** (M11). The named LUT is the starting point / reference look for tests, animatics, and look-dev — clearly labelled provisional/template, never a final. Final grade per key needs the owner's eye on graded Dream Girl frames. The extra upgraded variant `lut-33-neon-alley.cube` is NOT part of the approved 30 and must not be substituted for lut-12.

## Shared house values (apply to all five keys unless a key overrides)

| Element | Value |
|---|---|
| Hot pink (house) | `#FF2E9E` — key neon, left side of face, signs |
| Cyan (house) | `#00E5FF` — key neon, right side of face, signs |
| Warm amber (bar/safe) | `#FFB347` — bar interiors, lamp pools, safe/romantic light |
| Gold front rim (Cape Jones dual-light rim, carried over) | `rgb(255,180,80)` = `#FFB450` |
| Cyan back rim (Cape Jones dual-light rim, carried over) | `rgb(0,200,255)` = `#00C8FF` |
| Night ground | Never pure black — deep blue `#0B1026`, deep purple `#1A0B2E`, or sickly green-grey `#1C2420` |
| Skin rule | Skin slightly under-exposed vs the neon (½–1 stop) so colour reads as light, not tint; one clean-ish key (amber or soft white) on the face keeps likeness readable |
| Bloom threshold | High — only the brightest things bloom (sign cores, screens, eyes, phone screens) |
| Practicals rule | Every shot traceable to a visible practical; no mystery white light |

## KEY 1 — THE CLUB (base key; shifts per bar — see 02)

- **Identity:** the re-lightable set (Tokyo Drifter rule). ONE club set, re-lit per scene — pink night, cyan night, red danger night, white interrogation night — instead of a new set per scene. The club's identity is the *sequence* + the house pair, not any single colour.
- **Palette:** hot pink `#FF2E9E` + cyan `#00E5FF` + deep purple `#7B2FF7` + warm amber `#FFB347` (bar shelf only) + cold white `#F4F8FF` (downbeat hit only).
- **Base wash:** deep purple-black `#14081F` ambient, low; haze holds a faint pink/cyan tint in the air.
- **Key light:** wash PARs — the room colour, held per bar/phrase (see 02). Moving-head beams sweep on the beat in the key colour or its complement (pink wash + cyan beams).
- **Rim:** dual-light rim re-tinted per key — pink key → pink rim on the key side, cyan rim on the fill side; gold front `rgb(255,180,80)` kept only on the bar-shelf side where amber lives.
- **AO level:** medium — contact shadows under feet on the dance floor, under the bar counter, in clothing folds. AO does NOT change with the colour key (geometry is constant; colour moves).
- **Practicals:** bar shelf (amber, steady — never changes with the beat), neon sign over the bar (pink, steady), mirror ball (scattered dots), stage spots, DJ booth LED wall, phone screens in the crowd (tiny points of light).
- **Crowd:** monochrome grey/black mass (Durarara rule) + phone/pen lights; leads + neon carry all the colour.
- **Staging:** performer as dark silhouette against the bright LED wall/screen behind them; backlight burst = silhouette moment; crowd as silhouette mass + raised hands.
- **LUT (PROVISIONAL):** `lut-14-purple-neon` — `luts-33-upgraded/lut-33-purple-neon.cube` (tint_key `purple-neon`, multiplier `[0.95, 0.85, 1.05]`). Base key only; each bar's key in the shift sequence is graded through its own palette key (see 02 §3).
- **Reference:** Macross Frontier (flashing stage lights, hologram stage, pen-light crowd); Perfect Blue (bright stage vs seedy club); Tokyo Drifter (re-lightable club, brightness as menace).

## KEY 2 — NEON STREET

- **Identity:** the Tokyo night street — tall, dense, enclosing. Vertical neon dominates (see 07). The city towers over the character.
- **Palette:** hot pink `#FF2E9E` + cyan `#00E5FF` + sickly green `#8FBF3F` (fluorescent spill) + deep blue ground `#0B1026`.
- **Base wash:** cold blue-grey `#232B3A` ambient, low; sickly-green fluorescent wash at ground level.
- **Key light:** neon practicals — pink sign left, cyan sign right, hard line down the cheek. On-camera sign dimmed, off-camera sign at full brightness (Blade Runner rule: the sign you see is the motivation; the sign you don't see is the light).
- **Rim:** hot pink rim on the sign side, cyan rim on the opposite side; yellow backlight `rgb(255,220,90)` as the separation tool on purple-washed stretches (Edgerunners rule).
- **AO level:** heavy — alley-corner darkening, feet on wet pavement, hair/clothing folds, under every sign. The "almost-3D" ingredient is doing its heaviest work here.
- **Practicals:** vertical neon signs (stacked up building faces), vending machine (cyan), headlights (warm white sweep), phone screens, traffic signals.
- **Ground:** wet pavement — every sign reflected as a vertically smeared, darker, wobblier copy; reflections double the colour for free.
- **Spill rule (mandatory):** every sign spills onto façade, sidewalk, parked cars, and the edge of the nearest face — even if the sign itself is out of frame. A sign with no spill reads as a poster, not a light.
- **LUT (PROVISIONAL):** `lut-02-night-city` — `luts-33-upgraded/lut-33-night-city.cube` (tint_key `night-city`, multiplier `[0.8, 0.85, 1.05]`).
- **Reference:** Edgerunners (clashing palette pairs, purple wash + yellow rim); Akira (per-source colour versions, 327 colours); Ghost in the Shell (wet city, sickly green base, reflection doubling); Durarara (density, monochrome crowds).

## KEY 3 — ALLEY

- **Identity:** the grungiest, darkest key — the Junji Ito / underworld pole. Low-key / chiaroscuro: most of the frame black, one hard source doing the work, deep shadows, hard shadow shapes.
- **Palette:** sickly green `#8FBF3F` + hot pink `#FF2E9E` (one sign, far end) + deep purple-black `#14081F` + cold white `#DCE8FF` (one bare bulb).
- **Base wash:** near-black green-grey `#141A16` ambient, lowest of all five keys. Keep the ground dark; deep blacks are a feature, not a flaw to lift.
- **Key light:** ONE bare bulb over the scene (Black Lagoon rule) OR one pink neon sign at the far end of the alley. Never both at full strength — one hard source, almost no fill.
- **Rim:** thin cold-white rim from the bulb, or pink rim from the far sign. Rim is the only thing keeping the character readable — non-negotiable.
- **AO level:** HEAVIEST of all keys — alley corners, creases, contact points, feet on wet pavement, hair/clothing folds all darkened hard (see 03 for the re-measured numbers). AO is what makes the alley feel dirty and lived-in instead of clean.
- **Practicals:** one bare bulb (flickering optional — Psycho-Pass rule: a flickering malfunctioning streetlight as key = dread), one neon sign at the far end, a phone screen, a doorway shaft cutting the dark.
- **Ground:** wet, reflective, grimy — dirt + grime passes ON (see 06; this key is the proof of the dirt override).
- **Shadow layer:** building shadows on their own adjustable compositing layer (Durarara rule) — darkness adjustable per scene without repainting.
- **LUT (PROVISIONAL):** `lut-12-neon-alley-pink-cyan` — `luts-33-upgraded/lut-33-neon-alley-pink-cyan.cube` (tint_key `neon-pink-cyan`, multiplier `[0.95, 0.85, 1.05]`). This is the flagship nightlife key.
- **Reference:** Black Lagoon (one-bulb dive bar, muzzle flash as practical light, red = violence); Lain (glow-layer lighting, red splotches in shadows); Psycho-Pass (flickering streetlight, sickly green hologram glow).

## KEY 4 — BAR (interior)

- **Identity:** the quiet bar — restraint, not overload. The Bebop key. Warm amber pools inside, cold neon outside the windows. The safe/romantic pole of the night.
- **Palette:** warm amber `#FFB347` + pink neon kicker `#FF2E9E` + cool teal/indigo base `#1B2A3A` + deep blue `#0B1026`.
- **Base wash:** cool teal/indigo `#1B2A3A`, low; amber lamp pools on top.
- **Key light:** warm amber lamps (tungsten pools) — hard tungsten interiors playing against neon exteriors. One pink neon kicker from the window sign.
- **Rim:** amber rim from the lamp side, pink rim from the window side.
- **AO level:** light-medium — contact shadows under glasses/counter, in clothing folds, where a body meets the bar stool. Softer than the alley; the bar is clean enough to sit in.
- **Practicals:** bar shelf (amber bottles, steady), neon beer sign in the window (pink, steady), jukebox, cigarette glow, phone screen.
- **Staging:** hide the eyes in shadow at the tense beat; let shoulders/posture carry it (Bebop noir rule). Rack focus and floor-level angles for cinematic camera in 2D.
- **Light painted, not filtered:** reflections and neon spill are deliberate paint strokes on the background, not a glow filter (Bebop rule).
- **LUT (PROVISIONAL):** `lut-07-rainy-night` — `luts-33-upgraded/lut-33-rainy-night.cube` (tint_key `rainy-night`, multiplier `[0.8, 0.85, 1.05]`) — the rain-on-window version; dry-bar variant grades through the same key with the amber lifted. (If a dedicated warm-bar LUT is cut later, it replaces this provisional assignment on owner approval.)
- **Reference:** Cowboy Bebop (amber lamp pools + pink neon kicker, painted light, restraint); Cabaret / Stardust (smoke + neon + amber whiskey light, all three at once); Black Lagoon Yellow Flag bar (neon outside, bare-bulb dark inside).

## KEY 5 — ROOFTOP

- **Identity:** the open-air key — skyline, horizon, one vertical sign. Horizontal parallels dominate (skyline, horizon) against one vertical (a single sign or antenna) for the contrast shot (see 07).
- **Palette:** cold blue `#7FB2FF` + magenta `#FF2E9E` + deep blue ground `#0B1026` + cool white moonlight `#DCE8FF`.
- **Base wash:** cool blue `#1A2438` ambient, low; moisture in the air traps a faint pink/cyan tint (GitS rule: haze as a layer that holds light).
- **Key light:** moonlight (cold blue, parallel — a Sun light, see 07) + one magenta neon sign on the roof edge. Intimacy = palette change (cool blue + magenta, Edgerunners David–Lucy rule), not just dimming.
- **Rim:** cold-blue rim from the moon side, magenta rim from the sign side.
- **AO level:** light — contact shadows at feet on the roof surface, in clothing folds, where a body meets a roof edge / AC unit. The open sky means less tucked-away darkness than the alley; AO is for grounding, not grime.
- **Practicals:** rooftop sign (magenta), antenna beacon (red, slow pulse — NOT a strobe), city skyline glow below, phone screen.
- **Ground:** roof surface — wet after rain preferred (reflection doubling), with dirt/grime at the edges (roof grime is allowed; see 06).
- **LUT (PROVISIONAL):** `lut-27-stormy-night` — `luts-33-upgraded/lut-33-stormy-night.cube` (tint_key `stormy-night`, multiplier `[0.8, 0.85, 1.0]`) for storm/rain rooftop; clear-night variant grades through `lut-29-cyan-cyber-light` — `luts-33-upgraded/lut-33-cyan-cyber-light.cube` (tint_key `cyan-cyber`, multiplier `[0.85, 1.05, 1.2]`).
- **Reference:** Edgerunners (David–Lucy moon scene, cool blue + magenta); Ghost in the Shell (Kusanagi on the ledge overlooking the neon city); Akira (searchlight glare through smog, layered planes for scale).

## LUT assignment table (all PROVISIONAL per M11)

| Location | LUT (provisional) | Upgraded file | tint_key | Multiplier |
|---|---|---|---|---|
| Club (base) | lut-14-purple-neon | `luts-33-upgraded/lut-33-purple-neon.cube` | purple-neon | [0.95, 0.85, 1.05] |
| Neon street | lut-02-night-city | `luts-33-upgraded/lut-33-night-city.cube` | night-city | [0.8, 0.85, 1.05] |
| Alley | lut-12-neon-alley-pink-cyan | `luts-33-upgraded/lut-33-neon-alley-pink-cyan.cube` | neon-pink-cyan | [0.95, 0.85, 1.05] |
| Bar | lut-07-rainy-night | `luts-33-upgraded/lut-33-rainy-night.cube` | rainy-night | [0.8, 0.85, 1.05] |
| Rooftop (storm) | lut-27-stormy-night | `luts-33-upgraded/lut-33-stormy-night.cube` | stormy-night | [0.8, 0.85, 1.0] |
| Rooftop (clear) | lut-29-cyan-cyber-light | `luts-33-upgraded/lut-33-cyan-cyber-light.cube` | cyan-cyber | [0.85, 1.05, 1.2] |

**Not cleared without its own approval:** `lut-33-neon-alley.cube` (extra upgraded variant, no checklist entry). Do not substitute it for lut-12.

## The colour script for the night arc (sequence-level plan)

One colour key per location is the per-shot rule; the colour script is the sequence-level map that says when the show is pink/B&W and when it flips to neon night, in story order:

1. **Pink day** (diary/pink, B&W manga accents) — home base.
2. **Dusk** — pink desaturating, amber pools appearing, first neon sign flickering on. The bridge.
3. **Neon street** (Key 2) — arrival in the night city. Foreshadowing in EP1/EP2 lives here.
4. **Bar** (Key 4) — the quiet interior; the safe pole; exposition and tension in amber.
5. **Club** (Key 1 + beat-sync shifts) — the loud pole; euphoria, then the turn.
6. **Alley** (Key 3) — the dark pole; the underworld; the Junji Ito rupture.
7. **Rooftop** (Key 5) — the open-air release; cool blue + magenta; intimacy or aftermath.
8. **Pink again** — dawn / return to day. The night was non-canonical; the day is home.

**Colour timing (GitS discipline):** lock the grade per location and hold it across every shot in that location. A colour-timing pass checks consistency before delivery — a street shot graded like the alley is a defect, not a variation. The club is the only location whose grade is allowed to move inside the scene, and only on the beat grid (see 02).

## Per-source colour versions (Akira rule — applies to every key)

The same outfit/skin is painted differently under each light source — a jacket lit by a pink sign is a different paint mixture from the same jacket lit by a cyan vending machine or an amber bar lamp. A colour key is not one version per character; it is one version per character **per light source**. The demo lane proves this per key: Tammy and Janae each get a per-source paint sheet (pink-lit, cyan-lit, amber-lit, green-lit) before any night shot is graded.
