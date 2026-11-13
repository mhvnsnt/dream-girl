# (d) THE LIGHTING PASS OVER DRAWINGS (Metalocalypse technique)

**The technique (verified):** for *The Doomstar Requiem*, Brendon Small "wanted the animation to look theatrical. To achieve this, he asked the animators to add heavy lighting effects" — enough that it "could easily pass as a theatrical feature." The mechanism is: **a lighting pass (glow / rim / haze / coloured wash) layered over the drawings is what makes limited animation read cinematic.** Cinematic feel comes from light, not from more drawings.

**The Dream Girl version:** the same method, with Akira's discipline — glow plotted per source, not sprayed everywhere — and with the show's own palette (hot pink + cyan) instead of Metalocalypse's red.

## 1. When it runs

**Post-production, at the satsuei (compositing) stage — after the drawings are done, before the final grade.** The lighting pass is not drawn into the character cels and it is not a filter applied at export. It is a compositing pass in Natron (the free compositor already wired in the Dream Girl studio stack for satsuei), run over the finished drawings per shot, keyed to that shot's colour key (see 01).

Order of operations per shot:

```
drawings (Tahoma2D) → clean-up / ink → cel colour → cel shadow
  → LIGHTING PASS (this file) → LUT / grade → colour timing check → final
```

The lighting pass never changes a drawing. It only adds light layers over it. If a drawing is wrong, the lighting pass does not fix it — it makes the wrongness more visible, which is the point of the pause-frame test.

## 2. Pass order — what each layer does

Run in this order. Each layer is its own compositing layer so any one can be adjusted or disabled per shot without touching the others.

| # | Layer | What it does | Blend / rule | Notes |
|---|---|---|---|---|
| 1 | **Cel shadow** (drawn, not a pass layer) | The shadow side of every form under the key light — one flat darker shade, hard edge (cel/toon shading). The shadow shape *is* the lighting design. | Painted per light source (Akira per-source rule) | A diagonal slash across a face from a blind, a pink wedge from a sign — designed shapes, not airbrush. |
| 2 | **AO / contact shadow** | Darkens corners, creases, contact points (see 03). | Multiply; depth per location (§3 table in 03) | The constant. Never moves with the club colour key. Own adjustable layer. |
| 3 | **Dirt / grime** | Surface dirt, stains, wear, wet grime on streets/walls (see 06). | Multiply, low opacity; alley/street only | OFF in the bar/rooftop except at edges. Explicitly overridden ON for nightlife (see 06). |
| 4 | **Rim light** | Thin bright line along hair, jaw, shoulder — the far edge, following the 3D form, bending slightly inward where the form curves. | Add / Screen; colour = key colour (pink/cyan/gold per key) | Non-negotiable in every night shot. Dual-light rim mix (gold front + cyan back) re-tinted per key. |
| 5 | **Coloured wash** | The key colour washed over the lit side — pink from the left sign, cyan from the right, meeting in a hard line down the cheek. | Soft Light / Overlay at low opacity; hard edge where two washes meet | Never flood the frame in one even colour. One wash per visible practical, falling off fast with distance. Skin slightly under-exposed so colour reads as light. |
| 6 | **Glow (per-source)** | Soft luminous halo around each bright source + coloured spill on nearby walls/faces. Airbrushed glow plotted per source (Akira discipline). | Add (Glow); Gaussian blur of the bright layer | Every neon sign: white-hot core + coloured glow spill + bloom halo + coloured wash on whatever is near it. If a sign has no spill, it reads as a poster. |
| 7 | **Bloom** | Soft halo/spill around the brightest things only. | Threshold high; blur + add back | Only sign cores, screens, eyes, phone screens. Threshold high so only the brightest things bloom — too much washes the frame out. |
| 8 | **Haze / volumetric shafts** | Visible beams through smoke/haze/rain; light shafts as translucent wedges, brighter at the source, fading with distance, *interrupted* by anything standing in them. | Add; soft edge | One strong shaft per shot is enough; more than two or three turns to mush. Backlit works best (beam toward camera). Parallel shafts slant the same way per shot (see 07). |
| 9 | **Wet reflection** | Vertically smeared, darker, wobblier copy of each sign on wet pavement/water. | Screen at low opacity, vertical smear + ripple | Painted as deliberate strokes (Bebop rule), not a filter. Doubles the colour for free. |
| 10 | **Light wrap** | Bright background bleeds a few pixels *over* a foreground character's edge so they feel inside the light. | Screen, 2–4 px at 1080p | The compositing cousin of the wet reflection — sells "inside the light" vs "pasted on it." |
| 11 | **LUT / grade** | The location's provisional LUT (see 01 table), applied last. | Per 01; PROVISIONAL per M11 | Colour only, no spatial effect. |
| 12 | **Colour timing check** | Hold the grade per location across shots (GitS discipline). | Human gate, not a layer | A street shot graded like the alley is a defect. |

## 3. What each layer buys (in one line each)

- **Rim:** separation — the character reads against the dark background.
- **Coloured wash:** the neon *is* the light — faces painted by the signs, not tinted by a filter.
- **Glow + bloom:** the sign is really on — luminous, not flat paint.
- **Haze / shafts:** the "deep, atmospheric, almost-3D" ingredient — the air itself carries light.
- **Wet reflection:** doubles the colour, makes the city feel deep, for free.
- **AO + dirt:** grounds the character and dirties the city — the grungy pole.
- **Light wrap:** the character is *inside* the light, not cut out and pasted on it.

## 4. Rules for the pass

1. **Glow is plotted per source, not sprayed.** Every glow has a named source (the pink bar sign, the cyan vending machine). A glow with no source is removed.
2. **One strong shaft per shot.** More than two or three shafts turns to mush.
3. **Bloom threshold stays high.** Only the brightest things bloom.
4. **The wash never floods.** If the whole frame is one even colour, the wash layer is wrong — pull it back until the dark ground returns.
5. **Skin rule (hard):** one clean-ish key on the face (amber or soft white) even in a neon scene, or skin goes sickly green/magenta and the likeness lock breaks.
6. **The pause-frame poster test:** after the pass, pause any frame. If it doesn't work as a poster, the pass isn't done.
7. **The pass is per shot, per key.** The club's beat-sync shifts (see 02) mean the wash/rim/glow layers change per bar — the pass is re-run per bar-segment with the new key, while the AO/dirt layers stay untouched.

## 5. What the pass is NOT

- Not more drawings. Limited animation + a lighting pass reads cinematic; more drawings + no lighting pass reads flat.
- Not a filter. A filter floods the frame; the pass is per-source, per-layer, plotted light.
- Not a fix for a wrong drawing. It makes wrongness more visible.
- Not the Cape Jones compositor copied. The port lane owns the 16-layer compositor and the Levels 0–5 ladder; this pass *specifies the layer order and rules the ported stack must implement* on Dream Girl plates. Where the ported stack already has a layer (god rays, bloom/glow-with-spill, grade-linked haze, wet reflection — Effects V2 systems 1–4), the demo lane uses it; where it doesn't (per-source glow plotting, dirt pass, AO layer control), the build lane adds it.
