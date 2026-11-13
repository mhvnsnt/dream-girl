# (c) AMBIENT OCCLUSION — the AO method for Dream Girl 2D

**Plain words (the owner's "oculant lighting"):** ambient occlusion is the soft darkening in corners, creases, and wherever two surfaces touch — under a chin, where feet meet the floor, in a jacket fold, in a grimy alley corner. Light can't reach into a tight spot, so it goes darker. It is not a shadow cast by one lamp; it is "this place is tucked away, so less general light gets in." In 2D it is painted as **contact shadows**.

**Why AO matters most for Dream Girl night:** it is the single cheapest way to get the "almost-3D, deep" feel in 2D. Heavy AO in alley corners, under neon signs, around feet on wet pavement, in hair and clothing folds — dark, grungy, grounded. It is also the **constant** in the club system: AO stays dark in the same places while the colour key moves (see 02 §5).

## 1. Starting point — the Cape Jones 2D approximation

Cape Jones has **no true 3D AO** (gap M3). What it has is a 2D-plate approximation, recorded in its docs as:

> **"AO interior band <12px darkened 25%"** — an interior band under 12 px wide, darkened 25%, plus a "contact/AO" pass name in the compositor stack.

That is the starting point. It is **not** adopted as-is. It is re-measured below for Dream Girl, and the re-measurement changes three things: the width, the depth, and the layer it lives on.

## 2. What changes for Dream Girl — and why

| # | Cape Jones approximation | Dream Girl re-measurement | Why it changes |
|---|---|---|---|
| 1 | Band width fixed at <12 px | **Band width scaled to the frame, not fixed in px.** Reference frame 1080 px tall (horizontal 1920×1080): interior band **16–20 px** in the alley, **12–16 px** on the street, **8–12 px** in the bar/rooftop, **10–14 px** in the club. Vertical 1080×1920: multiply by 1.78 (frame height 1920) — alley **28–36 px**. State the width as **% of frame height** in the spec (alley 1.5–1.9%, street 1.1–1.5%, bar/rooftop 0.7–1.1%) so it survives re-framing. | A fixed 12 px means something different at 1080×1920 than at 1920×1080, and different again on a close-up vs a wide shot. Dream Girl delivers every preset vertical + horizontal (see 07), so a px-fixed band would be wrong in one orientation by construction. |
| 2 | Darkened 25% everywhere | **Darkened by location, not one value:** alley **40–45%**, neon street **30–35%**, club **25–30%**, bar **20–25%**, rooftop **15–20%**. | The alley is the grungiest, darkest key — 25% reads as clean there. The rooftop is open sky — 25% reads as dirty there. AO depth is part of the location's colour key, not a global constant. |
| 3 | AO as a pass name inside the compositor stack | **AO as its own painted layer + its own adjustable compositing layer (Durarara rule).** Building/contact shadows live on a separate layer whose darkness is adjustable per scene without repainting — the shadow layer is a *control*, not a baked value. | Dream Girl re-lights the same set per scene (Tokyo Drifter re-lightable club; alley in pink vs cyan). If AO is baked into the colour pass, re-lighting means repainting. If AO is its own layer, re-lighting means sliding one control. |
| 4 | (Implicit) AO as a uniform interior band | **Two AO shapes, not one:** (i) **contact shadow** — a hard-ish dark line right at the contact point (feet on floor, chin on neck, body on wall), 2–4 px at 1080p, darkest; (ii) **occlusion gradient** — a soft falloff widening out from the contact (the band above), fading to zero. | A uniform band reads as a dirty outline. Real AO is darkest at the contact and falls off with distance — the two-shape version is what makes a character look *grounded* instead of *outlined*. |
| 5 | Tuned to Cape Jones figures (suit #FFFFFF, cowl #3E1473, skin #E5B28C) | **Re-measured per Dream Girl character/skin tone (M9).** Tammy and Janae are thick, curvaceous Black women whose skin tone is held as in real photos, never whitewashed; their hair is high-volume (wigs, afro). AO on darker skin under pink/cyan neon behaves differently from AO on Cape Jones's #E5B28C skin under gold/cyan rim — the demo lane measures the actual darkening per character before locking numbers. | Every Cape Jones value is tuned to a different body and palette. Inheriting the numbers would inherit the wrong look. The numbers in §3 are starting values for the demo lane to prove or correct, not finals. |

## 3. AO specification table (starting values — demo lane proves/corrects)

Reference frame: 1920×1080 horizontal (scale ×1.78 for 1080×1920 vertical). "Band" = occlusion-gradient width; "contact" = hard contact line width; "darken" = multiply darkening at the deepest point.

| Location | Band (px @1080p) | Contact line (px) | Darken | Falloff |
|---|---|---|---|---|
| Alley | 16–20 | 3–4 | 40–45% | Short, hard — grime stops fast |
| Neon street | 12–16 | 2–3 | 30–35% | Medium — wet pavement softens it |
| Club | 10–14 | 2–3 | 25–30% | Medium — haze softens it |
| Bar | 8–12 | 2 | 20–25% | Long, soft — warm light wraps |
| Rooftop | 8–12 | 2 | 15–20% | Long, soft — open sky, little tuck |

## 4. Where AO goes (placement list — every night shot checks this list)

- **Corners:** alley corners, wall/floor joins, ceiling corners in the bar, roof-edge joins. The darkest AO in the frame lives in corners.
- **Creases:** jacket folds, clothing folds, where a sleeve meets a torso, where a collar meets a neck.
- **Contact points:** feet on the floor (especially feet on wet pavement — the contact line + a wet reflection *under* the AO, not over it), a body leaning on a wall, a hand on a bar counter, a character sitting on a stool.
- **Under a chin / under hair:** hair meets forehead, chin meets neck, wig meets scalp. Hair AO is what keeps high-volume hair from reading as a helmet.
- **Feet on wet pavement:** contact line darkest, then the wet reflection smeared *below* the feet, then the AO gradient. Order matters: AO grounds the foot; the reflection doubles the sign.
- **Hair / clothing folds:** AO inside every fold, darker on the side away from the key light.
- **Under neon signs:** the wall directly under a sign gets AO where the sign meets the wall — the sign glows, the join stays dark, and that contrast is what makes the sign read as mounted, not pasted.
- **Around practicals:** where a bar shelf meets the wall, where a vending machine meets the pavement.

## 5. How AO is painted / built (method)

1. **Painted contact shadows (2D):** hand-painted as a dark line/shade where surfaces meet, on the AO layer. Cel-shaded: the AO shape is a bold, designed shape with a hard edge at the contact, softening outward — not a soft airbrush blob.
2. **Shadow layer (compositing):** building shadows and contact shadows sit on a **separate, adjustable layer** in Natron/the satsuei pass (Durarara rule — building shadows on a different layer, darkness adjusted per scene). The compositor exposes one control: AO depth (the §3 darken value), adjustable per shot without repainting.
3. **Glow-layer complement (Lain rule):** paint the subject in shadow, then carve highlights out in a saturated screen-colour. AO is the shadow the highlights are carved out of — the two layers are a pair, not two independent passes.
4. **AO never moves with the club colour key.** AO is geometry. When the wash changes pink → cyan, the AO layer is untouched; only the wash/rim/glow layers above it change. That is the owner's "play around with that color keying and lighting and ambient occlusion" — the AO is the constant, the colour key is the variable.
5. **AO is multiplied, not added.** AO darkens (multiply blend) — it never adds light. If a shot's AO layer is brightening anything, the layer is built wrong.

## 6. AO vs the other dark things (do not confuse them)

| Thing | What it is | How it differs from AO |
|---|---|---|
| **Cel shadow** | The shadow side of a form under the key light (one flat darker shade, hard edge) | Cast by a *light direction*; moves when the key moves. AO does not move. |
| **Cast shadow** | A shadow thrown by an object onto another surface (character's shadow on the wall) | Has a direction and a source; AO has no direction, only tuck. |
| **Dirt / grime pass** | Surface texture — dirt, stains, wear on a surface | AO is *where light can't reach*; dirt is *what the surface is made of*. Both live in the alley, but they are different layers (see 06). |
| **Vignette** | Darkening at the frame edges | A framing choice; AO is per-surface, inside the frame. |

## 7. Gate

A night shot passes the AO gate when: (a) every item on the §4 placement list that appears in the shot has AO; (b) feet read as *standing on* the floor, not pasted on it; (c) the character does not vanish into the background in the darkest key (alley) — rim + AO together, not AO alone, do that work; (d) the AO depth matches the location's row in §3 within ±5%.
