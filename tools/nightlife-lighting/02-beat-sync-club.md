# (b) BEAT-SYNCED CLUB COLOUR-CHANGE SYSTEM

**Owner order (2026-11-12 22:40 CT):** "a light that's changing to a rhythm or a beat where it's like going from one color to a different color for a few seconds you know how it does in some clubs when it has the different color changing lights to a scene we might do a scene like that so we can really play around with that color keying and lighting and ambient occlusion."

**The one-sentence answer (from the beat-sync research):** in a real club the colour does NOT change on every beat. It changes every **bar or every few bars** (about 2–8 seconds at club tempos) — a snap or a crossfade to a new colour, held while the moving heads sweep and the strobe fires only on the drop. The owner's "for a few seconds" is exactly right, and it is also exactly what keeps the scene safe to watch (§6).

## 1. Pipeline

Pick the track and its BPM → build a **beat grid** (one timestamp per beat, grouped into bars of 4 and phrases of 8/16 bars) → assign a **colour key to each bar or phrase** (not each beat) from the approved palette → set a **transition type per change** (snap or crossfade, with a duration) → drive every light in the club from that timeline (wash = the colour key, moving heads = the colour key + sweep, strobe = drop-only accent, practicals = steady) → run the shot through the ported Cape Jones stack (Levels 0–5, neon LUTs, 16-layer compositor, dual-light rim) with the colour key swapped per bar → **flash-check the finished render before anyone sees it** (§6).

## 2. BPM → beat grid

- **Default BPM for Dream Girl club: 124 BPM** (house centre; 128 is the genre centre of gravity — either is defensible; pick one per track and never change it mid-scene except as a scripted tempo change).
- **Beat grid:** timestamps at every beat (60 ÷ BPM seconds apart), grouped: 4 beats = 1 bar; 4 bars = 1 phrase unit; 8/16 bars = a section (intro / verse / chorus / breakdown / drop). A beat grid is "a timing map: a series of markers that tell your system where every beat lives inside a track."
- **Musical roles, not just timestamps** (the SoundSwitch model): the downbeat of a phrase = colour change (or white hit); every beat = moving-head pan step / wash pulse; snare (beats 2 and 4) = rim-intensity bump; drop = strobe burst. "You are no longer programming songs; you are programming musical roles that any track can plug into."
- **At 24 fps (anime on twos = 12 drawings/sec):** one beat at 124 BPM is 0.484 s ≈ 11.6 frames ≈ 5–6 drawings on twos. One bar is 1.935 s ≈ 46 frames ≈ 23 drawings on twos. A colour *hold* of one bar is therefore ~23 drawings — well within the show's drawings-per-second floor (12/sec) and long enough to read as a colour, not a flicker.

### Beat/bar durations (4/4; beat = 60 ÷ BPM; bar = 240 ÷ BPM)

| BPM | 1 beat | 1 bar (4 beats) | 2 bars | 4 bars | 8 bars |
|---|---|---|---|---|---|
| 120 | 0.500 s | 2.000 s | 4.000 s | 8.000 s | 16.000 s |
| 124 | 0.484 s | 1.935 s | 3.871 s | 7.742 s | 15.484 s |
| 128 | 0.469 s | 1.875 s | 3.750 s | 7.500 s | 15.000 s |
| 130 | 0.462 s | 1.846 s | 3.692 s | 7.385 s | 14.769 s |
| 140 | 0.429 s | 1.714 s | 3.429 s | 6.857 s | 13.714 s |

Read against the owner's words: **"a few seconds" = 1 bar (≈2 s) to 2 bars (≈4 s) at house tempo.** That is the hold time to design to.

## 3. Hold table — how long a colour holds (NEVER per beat)

| Section | Hold | At 124 BPM | Transition | Why |
|---|---|---|---|---|
| Groove / verse | 4 bars (one colour) | 7.7 s | Crossfade 0.5–1.0 s | The floor settles into the colour; faces readable |
| Chorus / lift | 2 bars | 3.9 s | Crossfade 0.3–0.5 s, or snap on the downbeat | The owner's "few seconds" — the default club feel |
| Phrase change | 1 bar | 1.9 s | Snap on the downbeat | The "colour flip" moment; use sparingly |
| Build (16 bars tightening) | 2 bars → 1 bar | 3.9 s → 1.9 s | Crossfade shortening to snap | Energy rises by shortening the hold, not by flashing |
| Drop | 1 bar, strobe accent only | 1.9 s + strobe burst ≤2 s total | Snap + strobe (see §6 limits) | The peak; strobe is the exclamation mark, then back to a held colour |
| Breakdown / slow | 8 bars | 15.5 s | Slow crossfade 2–3 s | One colour breathes; moving heads do the motion |

## 4. Palette — approved set only (JoJo Dialect 2 rule)

Named palettes, bold jumps, **never a random hue rotation**. The club palette:

| Key name | Colour | Hex | RGB (DMX) | Use |
|---|---|---|---|---|
| PINK | Hot pink (house) | `#FF2E9E` | R255 G46 B158 | Groove, chorus, home colour |
| CYAN | Cyan (house) | `#00E5FF` | R0 G229 B255 | Chorus, phrase flips, complement to pink |
| AMBER | Warm amber | `#FFB347` | R255 G179 B71 | Bar-shelf side, safe/romantic pools, breakdown warmth |
| PURPLE | Deep purple | `#7B2FF7` | R123 G47 B247 | Build, underworld turn, Metalocalypse ground |
| WHITE | Cold white hit | `#F4F8FF` | R244 G248 B255 | Downbeat hit ONLY (1 beat), never a held colour |

A timeline is a *sequence of named keys*, e.g. at 124 BPM: `PINK 4 bars → CYAN 2 bars → PINK 2 bars → PURPLE 2 bars → CYAN 1 bar → WHITE hit (1 beat) → PINK 4 bars`. Every key in the sequence is a full colour key in the REPORT §1 sense (a finished coloured painting of the shot in that light) — the club just has *several* of them, cut together on the grid. The machine-readable example (32 bars at 124 BPM) is `beat-sync-timeline.json` in this folder.

## 5. Fixture split by role (what each light does per key change)

| Fixture | Job | Behaviour per key change |
|---|---|---|
| **Wash / LED PARs** (the room colour) | Base colour of the room; ~70% pars + 30% wash | Snap or crossfade to the new key colour, hold it for the whole bar(s). This is the colour the audience reads. |
| **Wash moving heads** | Sweep the room in the new colour | Same colour as the wash (or its complement — pink wash + cyan beams); sweep on every beat; pan step on the snare. They carry the *rhythm* so the wash can hold still. |
| **Beam / spot moving heads** | Narrow hard beam, gobo patterns | Beam sweeps and gobo spins track the beat; colour wheel changes per step (7 dichroic colours + white). |
| **Strobe** | Visual fragmentation, the exclamation mark | **Off except on the drop**, then only a short burst (§6). Never continuous. |
| **Laser** | Thin straight coloured beams cutting the haze | Sweeps / chases across the room in time with the beat; beams only visible because of haze. |
| **LED strips / pixels** | Per-pixel chase along a strip | Flicker or change colour in sync with the beat; chase patterns run along the strip on the beat. |
| **Practicals** (bar shelf, neon sign, phone screens) | The anchor | **Steady — they do not change with the beat.** The eye always has something constant to hold onto; the scene never reads as a flashing screen. |
| **Ambient occlusion / contact shadow** | The constant | **Does NOT change with the colour key.** AO is geometry (corners, folds, feet on floor) — it stays dark in the same places while the *colour* of the light on top changes. AO is the constant, colour is the variable. |
| **Rim light** | Per-character read of the club colour | Re-colours with the key (pink key → pink rim; cyan key → cyan rim), using the Cape Jones dual-light rim mix re-tinted per key. |
| **Haze / fog** | The medium | Constant low level; beams appear/disappear as fixtures sweep through it. |

### DMX channel model (the in-show equivalent)

DMX512: one universe = 512 channels, each 0–255, re-sent 30–44×/sec. A simple RGB fixture takes 3–4 channels (R, G, B + master dimmer); a moving head takes 15+ (pan, tilt, colour, gobo, dimmer, strobe). In our pipeline the equivalent is a per-fixture, per-frame table: for each light (wash, moving head, strobe, practical) and each beat/bar, an RGB value + intensity + position. That is directly analogous to the Cape Jones living-room LED preset rig (`LED_RemoteRig` with drivable preset/colour/rim/volume props) — only with the preset driven by a **beat grid** instead of by hand.

## 6. Transition types (pick per change, not per scene)

| Type | DMX equivalent | When to use it | How it looks in 2D |
|---|---|---|---|
| **Snap / bump** (0 s) | Fade time 0 — instant value change | Downbeat of a phrase; drop; the LED-remote gag (§7) | One frame the old key, next frame the new key. Hard edge. Only on a musical accent, max ~1 per bar. |
| **Crossfade** (0.3–3 s) | Fade time > 0 — intermediate values sent | Groove changes, breakdowns, verse → chorus | Wash colour dissolves old → new over 7–70 frames. The default — most club colour changes read as a dissolve, not a cut. |
| **Pulse** (intensity only, colour held) | Dimmer channel rides the beat | Every beat, under a held colour | Same colour breathes brighter/dimmer on the kick (±10–20% intensity). Gives rhythm without any colour flicker. Safest rhythm device. |
| **Strobe** (shutter, not colour) | Strobe channel, 1–20 Hz on the fixture | Drop only, ≤2 s burst | White (or key-colour) flashes freezing motion in slices. Highest risk — see §8. Never the default. |
| **Chase / sweep** (position, not colour) | Pan/tilt channels stepping per beat | Every beat/bar | Beams sweep the room while the colour holds. Motion without colour change. |

**Recommended default recipe for the Dream Girl club scene:** crossfade wash (0.5 s) every 2 bars + pulse on the beat + moving-head sweep per beat + snap only on phrase downbeats + strobe only on the drop. That reads as a real club, holds the owner's "few seconds" per colour, and stays inside the safety limits.

## 7. THE CLUB EXCEPTION to the one-colour-key-per-location rule

**Standing rule (01 §colour keys):** one colour key per night location — that is how the night look stays consistent shot to shot.

**Club exception:** the club is the one location whose colour key **shifts per beat-grid unit within the scene**, while every other night location keeps one fixed key.

- **Street, alley, bar, rooftop:** one fixed key each. No shifting.
- **Club:** a *sequence* of keys on the beat grid (pink → cyan → pink → purple…), each key a full approved key in its own right, cut/crossfaded on bars as in §3. The club's *identity* is the sequence + the house pair, not any single colour.
- **Why the exception is safe for consistency:** the shift is (a) confined to one location, (b) confined to a named palette (pink/cyan/amber/purple/white), (c) locked to the beat grid (changes only on bar/phrase lines, never mid-bar, never random), and (d) the AO, the practicals and the set geometry never change — only the wash/rim colour does. A viewer can always tell they are in the same club because the room, the AO and the bar sign are constant.

### The LED Remote gag — the diegetic DMX controller (canon)

Cape Jones SHOW-BIBLE §8 canon: "THE CLUB: he's sitting in the club, everybody's dancing… changing the club's lights with it." The remote *is* the diegetic DMX controller: in-story, a character pressing the remote is why the club colour changes on the beat. That gives the colour shifts a cause inside the scene instead of an unexplained effect, and it ties the beat-sync system to existing canon rather than inventing a new one. The living-room LED preset rig (preset 0–3, violet/RED/BLUE/BROKEN_STREETLIGHT, rim driver, volume box) is the proven pattern to re-apply per set — the club version is the same rig with the preset driven by the beat grid instead of by hand. In the timeline spec, a snap change may be annotated `trigger: "led-remote"` when the gag character presses the remote on camera.

## 8. SAFETY — MANDATORY (photosensitivity). The flash check is a gate, not polish.

**This is the highest-risk lighting in the whole nightlife brief. The flash check is not optional and not a polish step — it is a gate before showing, every time.**

### The rules (two overlapping standards — satisfy both)

- **WCAG 2.3.1:** content must not contain anything that flashes more than three times in any one second period, or the flash is below the general flash and red flash thresholds. A **general flash** is a pair of opposing changes in relative luminance of 10% or more where the darker image is below 0.80 relative luminance. A **red flash** is any pair of opposing transitions involving a saturated red (people are more sensitive to red flashing, so it gets its own stricter test). Content passes if there are ≤3 general flashes and/or ≤3 red flashes in any 1-second period, **or** the flashing area is small — combined flashing area ≤0.006 steradians (25% of a 10° visual field, ≈341×256 px on a 1024×768 reference screen). Level AAA (SC 2.3.2) is stricter: zero tolerance for >3 flashes/second regardless of size/brightness.
- **Japan broadcast guidelines (post-Pokémon Shock, 1997):** "Flashing images, especially those with red, should not flicker faster than three times per second. If the image does not have red, it still should not flicker faster than five times per second. Flashing images should not be displayed for a total duration of more than two seconds. Stripes, whirls and concentric circles should not take up a large part of the television screen."
- **Why these numbers exist — the Pokémon Shock:** *Pokémon* S1 Ep. 38 ("Dennō Senshi Porygon," aired 16 Dec 1997) had a scene ~20 minutes in where Pikachu's Thunderbolt made the screen flash red and blue at **about 12 Hz for approximately six seconds**; **685 viewers were taken to hospitals**, two hospitalised for more than two weeks; the episode has never been rebroadcast anywhere and the anime went on a four-month hiatus. A club scene that copies real-club strobe rates (10–20 Hz) at full frame would be repeating the exact failure mode.

### What is safe / what must never be done

| | Safe | Never |
|---|---|---|
| Colour-change rate | **≤0.5 colour changes/sec** — 1 change per 1–2 bars (≈0.25–0.5 changes/sec at 124 BPM), the §3 table | Colour snap on every beat (≈2/sec) as a full-screen change; any sustained rate >3 changes/sec |
| Transition | Crossfade 0.3–3 s (no luminance pair = no flash) | Hard snap between two high-luminance colours (e.g. full white ↔ full red) repeated |
| Strobe | Drop-only burst, **≤2 seconds total**, ≤3 flashes in any 1 s, small area (a fixture / a beam, not the whole frame), never red | Full-frame strobe at 10–20 Hz; any strobe longer than 2 s; red strobe at any rate above 3/s; strobe with no warning |
| Red | Red used as a held wash (a colour, not a flash); red flashes ≤3/s, small area | Saturated-red flashing, red ↔ blue alternation (the exact Pokémon Shock pattern), red covering most of the frame while flashing |
| Luminance jumps | Keep the darker state above 0.80 relative luminance, or keep the change under 10% luminance, or keep the flashing area under 25% of a 10° field | Large-area, high-contrast light↔dark alternation (bright white frame ↔ near-black frame) |
| Duration | Any flashing element capped at 2 s, then back to a held colour | Sustained flashing for the length of a song/section |
| Warning | On-screen photosensitivity warning before the episode/scene (Macross Frontier's film carries one) | Showing a strobe scene with no warning |

### The flash check (how to run it — mandatory on every club render)

1. Render the club sequence.
2. Count flashes in every rolling 1-second window (count in 10 s and divide by 10 is the accepted shortcut) → confirm ≤3 general and ≤3 red flashes in any 1 s, and no flashing element longer than 2 s.
3. Run the render through an analyser: the **Photosensitive Epilepsy Analysis Tool (PEAT)** (free, Windows, from the Trace Center / Univ. of Wisconsin) or the **Harding FPA** service (fee-based, the broadcast-industry test). PEAT captures the video and analyses it frame by frame; Harding FPA is what broadcasters use for clearance.
4. **No club render is shown to the owner or posted until it passes this check.** If it fails, fix in this order: slow the colour-change rate (bars, not beats) → lengthen the crossfade → shrink the flashing area → dim the strobe → cut the strobe.

**Design consequence worth stating plainly:** the safety limits and the owner's "few seconds" per colour point the same way. A per-bar/per-2-bar colour change with crossfades (≈0.25–0.5 changes/sec) is **6–12× under** the 3/sec limit. The dangerous version (per-beat snap + full-frame strobe) is not the better club look — it is the worse one *and* the unsafe one. Safety does not cost us the effect; it *is* the reason the effect works.

## 9. Beat-sync timeline spec (format)

The timeline is a list of segments keyed to the beat track. Each segment names: start bar, length in bars, colour key, transition into it (type + duration), fixture behaviour, and optional trigger. The machine-readable example is `beat-sync-timeline.json` (124 BPM, 32 bars: intro 8 bars pink → verse 8 bars pink/cyan → chorus 8 bars pink/cyan/purple → drop 4 bars + strobe burst → breakdown 4 bars amber). Any track plugs into the same format: change the BPM and the segment list, keep the rules.

**Required fields per segment:** `start_bar`, `bars`, `key` (PINK/CYAN/AMBER/PURPLE/WHITE), `transition` (`snap` | `crossfade`, `duration_s`), `wash`, `moving_heads`, `strobe` (`off` | `burst`, `duration_s`, `max_flashes_per_s`), `practicals` (always `steady`), `ao` (always `constant`).

**Invariants (a timeline that breaks one is rejected, not graded):**
- No segment shorter than 1 bar. No colour change mid-bar. No colour change on a beat.
- Colour-change rate ≤0.5/sec across the whole timeline.
- Strobe only in a `drop` segment, ≤2 s, ≤3 flashes/s, small area, never red.
- WHITE key only as a 1-beat downbeat hit, never held.
- AO = constant and practicals = steady in every segment.

## 10. What the build/demo lane needs (checklist)

1. A track + BPM (default 124 BPM house) and a beat grid (beats → bars → 8/16-bar phrases).
2. A named colour-key sequence on that grid from the approved palette, one key per 1–4 bars, crossfade 0.3–1.0 s, snap only on phrase downbeats.
3. The club set (gap M1) with the LED-preset rig pattern re-applied: wash colour, rim colour, volume density driven per key.
4. Fixture layer split per §5.
5. The LED Remote gag as the in-story cause of the changes (canon).
6. Dance afterglow presets CJ-09/10/11 as motion flavour; JoJo Dialect 2 as the palette-shift authority.
7. **Flash check on every render (PEAT or Harding FPA) before showing — §8.**
8. A watch-and-timestamp pass for the anime references (Macross Frontier Ep. 1 + a concert episode; Perfect Blue Double Bind scene) if the owner wants anime-first proof of the look.

## Honest limit (inherited from the beat-sync research)

No anime source found in this pass explicitly describes lights changing colour in time with the beat. Macross Frontier (flashing stage lights) and Perfect Blue (stage-vs-club contrast, flash-cutting) are the verified anime references; the beat-grid timing is designed from real-club/DJ literature, not from an anime production source. The Edgerunners club scene is a LEAD only.
