# (g) THE PARALLELLING BUILD

**Owner order (2026-11-12 22:40 CT):** "all type of vertical and horizontal paralleling things like that."

**Honest headline (from the paralleling research):** "vertical and horizontal paralleling" is **not a standard lighting term** — no source found uses that exact phrase. The research records **four likely meanings**, and they converge in practice: in a neon night scene, a set of parallel vertical neon tubes IS vertical light placement AND parallel vertical lines in composition AND (in 3D) parallel light shafts. The judgment in the research ranks **(a) + (c) together** as most likely — vertical AND horizontal light placement, delivered as vertical AND horizontal versions — with (d) second and (b) third as the *phrase* but first as a *technique* to use. This file builds the convergent version: all four, as one system.

## 1. The four meanings (all built)

### (a) Vertical vs horizontal light placement / direction

The **orientation of the light source itself** in the frame: a neon tube, LED strip, light bar, or practical mounted **vertically** (standing up) versus **horizontally** (lying across). Orientation changes which way the light falls, which way shadows stretch, which edges catch rim light, and whether the coloured wash on a face is a vertical stripe or a horizontal band. At bigger scale: **vertical light shafts** (beams down from above — streetlight cone, club spot from the ceiling, god rays through smoke) versus **horizontal light bands** (a wash sweeping across — a neon sign's glow across a wall, headlights sweeping a street, a row of signs lighting a block at one height).

**Placement rule per location (binding):**

| Location | Dominant orientation | What it looks like |
|---|---|---|
| Neon street / alley | **Vertical** | Tall narrow signs stacked up building faces, glowing columns of colour; rain falling through them; vertical smear of reflections on wet asphalt. The city towers and traps. |
| Club / bar interior | **Horizontal** | Shelf strips, counter under-glow, horizontal light bars over the dance floor, the crowd as a horizontal band. The city stretches out. |
| Rooftop | **Horizontal + one vertical** | Horizontal skyline + horizon, against one vertical (a single sign or antenna) for the contrast shot. |

**House pair split by orientation:** hot pink vertical tubes on the street, cyan horizontal bars in the club — or the reverse per scene — so orientation itself becomes a colour cue the audience reads without thinking.

**Rim direction follows placement:** vertical tubes give vertical rim edges (along a jaw, a shoulder, a hair strand); horizontal bars give a horizontal rim band (across shoulders, across a forehead). Nightlife presets add vertical-tube and horizontal-bar rim directions to the figure-matched preset table (S5 front, S6 back, S8 cool_front — see §2).

### (b) Parallel light — parallel rays (Blender Sun = parallel)

**Parallel light is light whose rays all travel in the same direction, parallel to each other, as if from infinitely far away.** The opposite is a point light (a bulb), whose rays spread out and get dimmer with distance. Parallel light has **no falloff** (just as bright far away as close), its **position doesn't matter — only its direction** — and all the shadows it casts are **parallel to each other**.

**Blender rule:** Blender's **Sun** light is the parallel light — "Its light rays are parallel and emitted from an infinitely far away, making the shadows mostly flat. The Sun light can be rotated to determine the direction." "All of the light rays moving in a single direction over the entire scene… the location of the Sun lamp in the scene does not matter, only the direction that it points to establish the angle of the light. The shadows are all parallel as well."

**Dream Girl 3D night rig (spec for the build lane):**
- **One cyan Sun light**, low angle, from the street side — the far-source key for every night exterior.
- **One hot-pink Sun or Area light**, opposite side — the clash source.
- Their **directions are the shot's lighting spec**, written down per location like the figure-matched preset directions (overhead / front / back / cool_front). A shot spec that doesn't name the two Sun directions is incomplete.
- **2D plates:** light shafts drawn as **parallel bands, never as a random fan** — all shafts in one shot slant the same way, matching the Sun direction; rain lit by a parallel source falls as parallel streaks.
- **Why it matters for "almost-3D":** parallel shadows are the tell that a scene has one strong distant source. Diverging shadows say "bulb nearby"; parallel shadows say "city light / moon / far sign."

**The vertical/horizontal link:** a parallel light's direction IS a vertical-or-horizontal choice — a Sun pointing straight down gives vertical shafts; a Sun pointing sideways gives horizontal bands. (b) and (a) are the same decision stated in 3D terms vs 2D terms.

### (c) Vertical + horizontal versions of every preset (the delivery rule)

The Cape Jones figure-matched presets (S1–S8) were each rendered **vertical 1080×1920** and **horizontal 1920×1080** (Mars's order 2026-10-31 23:00 CDT: "we'll continue to build on those in vertical and horizontal ways"). The lighting itself does NOT change between orientations — same rim RGB, same gains, same direction, same cel bands, same rim method (`rim = dilate(figure,6) − figure`). What changes is **framing and fit**: the vertical and horizontal files are the **same lit figure, re-framed**, with a no-crop fit rule (figure fully inside canvas, source fitted not cropped; backdrop is a blurred cover of the same room only; figure layer never cropped).

**Delivery rule for Dream Girl nightlife (binding):** every nightlife preset is delivered in **both** versions from birth — not retrofitted later:

| Version | Size | Use |
|---|---|---|
| **Vertical** | 1080×1920 (9:16) | Phone / Reel / TikTok — how the owner and the audience watch |
| **Horizontal** | 1920×1080 (16:9) | Widescreen cinema cut — the Metalocalypse lesson ("pause a frame and say wow") |

**Fit spec (copied from the figure-matched pattern):**
- Source canvas 1260×1660 per scenario (on-room composite).
- Vertical: full source fitted to 1080×1423, scale 0.8571, paste (0,248). Backdrop behind it is a blurred cover of the same room only. Figure margins > 0, no edge touch.
- Horizontal: full source fitted to 820×1080, scale 0.6506, paste (550,0). Backdrop behind it is a blurred cover of the same room only. Figure margins > 0, no edge touch.
- No-crop rule: figure fully inside canvas, source fitted not cropped; the backdrop blur is room only; the figure layer itself is never cropped.
- **Known defect carried forward (recorded, not hidden):** the figure-matched report records source JSON figure_alpha_px = 374,127 vs measured lit-transparent alpha = 408,573 (S4: 423,488) — rim expansion in the lit file is the likely cause; both values recorded. The demo lane re-measures this on Dream Girl plates and records both values the same way.

**Nightlife presets first:** S5 magenta-rose (rim 255,178,229 — closest to the house hot pink), S6 cyan dual backlight (rim 0,200,255 — the house cyan), S8 cool-blue night (rim 160,200,255) — each re-run on a Dream Girl plate (values are Cape-Jones-tuned; M9 says re-measure per Dream Girl character/skin tone) and delivered vertical + horizontal, each with **two rim-direction variants**: vertical-tube rim (rim along vertical edges, pink) and horizontal-bar rim (rim band across shoulders/forehead, cyan).

| Preset | Room / thing | Rim RGB | Direction | Gain |
|---|---|---|---|---|
| S5 | Colour magenta-rose | 255,178,229 | front | 1.25,0.70,0.90 |
| S6 | Colour cyan dual backlight | 0,200,255 | back | 0.90,1.05,1.15 |
| S8 | Colour cool-blue night | 160,200,255 | cool_front | 0.85,0.95,1.20 |
| DG-V | Nightlife vertical-tube rim (new) | 255,46,158 (hot pink) | vertical_tube | TBD on Dream Girl plate |
| DG-H | Nightlife horizontal-bar rim (new) | 0,229,255 (cyan) | horizontal_bar | TBD on Dream Girl plate |

DG-V and DG-H are new Dream Girl presets defined by this system; their gains are set by the demo lane on a real plate, not guessed here.

### (d) Parallel lines in composition — and the noir stripe

Parallel lines in the frame are sets of lines running the same way — a row of vertical neon tubes, a row of horizontal blind slats, building edges, rain streaks, the smeared vertical reflections of signs on wet pavement. Direction carries feeling (standard cinematography language):

- **Vertical lines:** power, height, strength, growth, dignity, stability. "Tall, vertical lines: strength and dignity."
- **Horizontal lines:** restful, balance, harmony, calm, peace, timelessness; also travel, momentum, displacement.
- **Parallel diagonals:** action energy, violence, conflict.
- **Converging parallels:** perspective depth, journey, infinity (vanishing point — a street of buildings receding).

**The noir-stripe shot (the one (d) technique that is a *lighting* effect, not just framing):**

A hard pink or cyan source chopped by blinds / a fence / a fire escape into **parallel stripes across a character's face** — the venetian-blind gobo translated to the underworld/Yakuza night. The classic noir version: "a venetian-blind gobo throws a stark barred pattern across a character or a room to build mood"; "Venetian blinds often cast stripes like prison bars across characters' faces"; "the power of Venetian blinds lies in the way they cut those shadows in parallel stripes… painting bevelled prison bars' shadows over our morally dubious heroes." It needs a **hard point source** (diffused light blurs the pattern away) and works as horizontal or diagonal stripes — "a visual metaphor for bars, suggesting that the character is trapped in a prison of their own making or by fate."

**Noir-stripe spec (Dream Girl):**
- Source: hard hot-pink or cyan practical (a sign, a bare bulb) behind a blind / fence / fire-escape slat.
- Pattern: parallel stripes across the face — cheekbones, nose, lips — hard-edged, high contrast.
- Use: underworld/Yakuza tension scenes, interrogation beats, any shot where a character is trapped. One noir-stripe shot per night arc minimum — it is the underworld signature.
- Safety: stripes are static (they don't move or flash); the stripe pattern must not take up a large part of the screen while flashing (Japan broadcast guideline — see 02 §8). The noir stripe never strobes.
- **Wet pavement as the parallel machine:** every vertical sign gets a vertical smeared reflection below it — one vertical tube becomes a vertical parallel pair (sign + reflection), doubling the parallels for free.

**Parallels rule per location (summary, binding):** street/alley = vertical parallels dominate (neon tubes, building edges, rain, vertical wet reflections); club/bar = horizontal parallels dominate (light bars, shelf strips, counter glow, crowd as a horizontal band); rooftop = horizontal (skyline, horizon) against one vertical (a single sign or antenna).

## 2. What to ask the owner (one question, when the parent presents this)

"When you said vertical and horizontal paralleling — did you mean the light bars/tubes themselves standing up vs lying down, or the presets delivered vertical (phone) and horizontal (widescreen)?" Either answer lands on the same build; the question only decides which one gets named first. **Do not hold the wire-up for the answer** — the convergent build above covers both.

## 3. Build checklist (for the demo/build lane)

1. Nightlife presets S5/S6/S8 on Dream Girl plates (re-measured per character/skin tone — M9), each with vertical-tube and horizontal-bar rim variants (DG-V / DG-H).
2. Each preset delivered vertical 1080×1920 AND horizontal 1920×1080, no-crop fit rule, blurred-room backdrop.
3. Two parallel directional lights in the 3D night rig: one cyan Sun (low, from the street side) + one hot-pink Sun/Area (opposite side), directions written into the shot spec.
4. Parallel shafts drawn as parallel bands in 2D, all slanting the same way per shot.
5. Placement rule per location: street/alley vertical, club/bar horizontal, rooftop horizontal + one vertical.
6. One noir-stripe shot (hard pink/cyan through blinds/fence/fire-escape, parallel stripes across a face).
7. Wet-pavement vertical reflections on every street shot.

## Honest limits (inherited from the paralleling research)

1. The exact phrase "vertical and horizontal paralleling" appears in no source found. The four meanings are reconstructions; the ranking is judgment.
2. No anime-specific source was found tying vertical-vs-horizontal neon orientation to a named technique. The anime evidence is descriptive; the cinematography sources are live-action film/photo and the parallel-light sources are Blender/photography docs — applied to anime here by analogy, labelled as such.
3. The figure-matched preset PNGs were NOT viewed (pixels not checked); the numbers above come from the report text.
4. "Paralleling" could also be a mishearing of "parallel editing" (cutting between two simultaneous scenes) — an editing term, not a lighting one; considered and set aside because the owner named it inside a lighting list. Recorded here so the parent can raise it if his clarification points that way.
