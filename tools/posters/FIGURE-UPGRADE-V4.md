# How V4 upgrades the figure — Tammy's next self-portrait

Plain words. This is the answer to: V3 is cool, how do you upgrade it
even more, make it even more detailed, and what else do you pull in and
wire in to do it?

## The framing first — these are HER self-portraits

Tammy is an artist in the show. The poster figure styles are her
self-portraits of herself. Artists change art styles and try drawing
different things, so each version is Tammy drawing herself a different
way — not a ladder she climbs, a set of styles she tries.

- **V1/V2 — the stick-figure self-portrait.** A circle head on a black
  rectangle. The first thing a kid draws of herself.
- **V3 — the mannequin self-portrait.** Seven heads tall, bean torso,
  one flowing outline, tapered limbs, layered hair, face built last.
  It reads like a funny Canadian/American cartoon — Foster's Home for
  Imaginary Friends mixed with one of those funny Canadian cartoons:
  almost not very detailed, but trying for detail. Thick outlines,
  simple shapes, one or two detail accents. That is exactly what V3
  is, and the owner is right that it is cool as its own style.
- **V4 — her next art style.** Same mannequin underneath, drawn with
  everything a more careful artist adds: real cel shading, outline
  weight that changes along the line, detailed anime eyes, hands with
  fingers, feet with shape, hair with strands and shine, clothes with
  folds, and a pose that pushes further. V4 is the same girl, the same
  style family, drawn with more care — one rung closer to the real-art
  cutout, still a drawing, still hers.

That framing matters because it sets the ceiling honestly: V4 is not
"the real Tammy." The real Tammy lives in the approved V4 cutout art.
V4 is the best the procedural figure gets before the likeness itself
has to come from real art.

## What V3 already does — and what it leaves out

V3 fixed the five stick-figure problems (skeleton, proportions, torso,
outline, face) and added the emblem-art discipline (many layers,
outline toggle, transparency, over-scaling, negative space,
outside-in). What it still does not have:

1. **No shading.** Every area is one flat colour. A real drawing
   decides where the light is and puts a shadow on the other side.
2. **One outline weight.** Every line is the same thickness, so
   nothing in the drawing says what is near, what is far, or what is
   heavy.
3. **Simple eyes.** One iris, one pupil, one highlight, one lash
   line. A real anime eye is a stack: heavy tapering lash, vertical
   iris cropped by the lid, dark rim at the top, light pool at the
   bottom, one hard highlight, and a shadow band under the lid.
4. **Mitten hands.** The hands are skin-coloured ellipses. No palm,
   no fingers, no knuckles.
5. **Slipper feet.** The boots are silhouettes with one sole line. No
   toe cap, no laces, no shape to the foot.
6. **Hair in masses.** The hair is big shapes with a few strand
   lines. No highlight band, no shadow under the cap, no strand tips.
7. **Clothes with no folds.** The outfits are flat shapes. No fold
   lines, no hem shading, no seams.
8. **A polite pose.** The sway is small. Nothing reaches toward the
   viewer.

## What V4 adds — the research

Everything below is pulled from real sources, listed at the bottom.

**Cel shading is a shape decision.** Two tones, not a gradient: a base
colour and one darker partner, drawn as a deliberate region with a
hard edge. Decide the light direction out loud — light from the
upper left — and every shadow answers to it. One partner tone per
region, same hue family, clearly darker. Shadows go under the chin,
beneath the fringe, on the far side of the torso and limbs, under
each hair clump, inside sleeves. A third tone is a refinement, not a
requirement. And the shadow colour is never just a darker version of
the base: shift the hue toward purple/blue, or the shadow reads muddy.
The darkest part of the picture is the contact shadow where two
objects meet — where a collar meets a neck, where hair rests on a
shoulder — a narrow dark band exactly at the contact does more for
solidity than any cast shadow.

**Rim light separates the subject from the background.** A thin strip
of a lighter, often warmer colour along the edge on the side facing
away from the main light — light spilling around the form from
behind. It works best when the background is dark and the rim is
bright, and it is one thin stroke per edge, used sparingly, only
along edges the light could actually reach.

**Outline weight is how a drawing says what is heavy.** Heavier on
the underside and where forms overlap, lighter along the top edges.
The outline is clearly darker than the smallest details. Press harder
on the outline and the features, leave the small stuff light — that
difference in weight is what makes a drawing look deliberate rather
than traced. Foster's Home used exactly this: a "thick and thin"
line technique, thick outlines and vibrant palettes making the
characters pop against detailed backgrounds, with every character
passing the silhouette test — blacked out, you still know who it is.

**The Foster's/Canadian-cartoon read, researched.** Craig McCracken
(Powerpuff Girls, Foster's Home) built Foster's on vector art:
hand-drawn on paper, cleaned up in Illustrator, animated in Flash.
The look: thick-lined, retro-pop, inspired by 1950s UPA cartoons and
Saul Bass; characters that look like they could have been drawn by a
kid, moving with high-budget fluidity; simple shapes (Bloo is a blue
cylinder with eyes) against incredibly detailed, hand-painted
Victorian backgrounds. The style's rule: the character is simple, the
world is detailed, and one or two detail accents carry the
personality. V3 already lives in that family. V4 keeps the family
and adds the accents the family leaves room for: the shading, the
line weight, the fingers, the folds.

**Anime eyes are a stack, not a dot.** Mark the gap first (one eye
width between the eyes). The upper lash line is the heaviest shape —
a thick tapering stroke, heaviest toward the outer corner, inner
corner light and open. The iris is a vertical shape, cropped by the
upper lid, with a darker rim at the top where the lash casts shadow,
a lighter pool at the bottom where light collects, and ONE hard
highlight on the light side (two highlights means a confused eye).
Under the upper lash line, a soft shadow band across the top of the
eye white and the top of the iris — the detail beginners skip, and
it is what grounds the iris inside the socket instead of floating on
the surface. The lower lid is thinner and shorter than the upper.
Brows do more for expression than most beginners expect.

**Hands are a box, not five sausages.** Block the palm as a flat box
with a wedge for the thumb muscle, wider at the knuckles than at the
wrist, then hang the fingers off it. The four knuckles sit on a
curve, never a straight line. Each finger has three segments, roughly
2:1.5:1 from base to tip, bulging slightly at the joints. At rest the
fingers curl slightly, each one a little more than the one before —
the little finger is always the most bent. The hand is about the same
length as the face; the fingers are about the same length as the palm.
A pointing finger is a foreshortening trap: the extended index reads
too short unless you exaggerate its length.

**Foreshortening is the next pose trick.** A limb coming toward the
viewer reads shorter and wider. Quezada's signature point is the
place to use it: one arm reaching out of the poster toward the
viewer, the pointing finger foreshortened — short, wide, fingertip
first.

## The V4 method, in order

V4 does not rewrite the mannequin. It imports the V3 builder
(`make_figures_v3.py` — one source of truth) and adds detail passes
on top of the finished V3 figure, in this order:

1. **Stronger line of action** — more sway (16 instead of 10–12),
   hips and shoulders tipping further apart, so the C-curve reads.
2. **Cel shading** — light from the upper left, one partner tone per
   region, hue-shifted toward purple, hard edges, contact shadows at
   every seam.
3. **Rim light** — one thin warm stroke along the far silhouette.
4. **Outline weight** — the torso and hair outlines re-traced with
   width that changes along the line (heavy at the bottom and where
   forms overlap, light on top).
5. **Face detail** — the eye stack (lash taper, iris rim + pool,
   second highlight, lid shadow band, lower lid), shaped brows,
   nose bridge shading, expressive mouth, defined blush.
6. **Hands with fingers** — palm box, knuckle arc, three-segment
   fingers with staggered curl; Quezada's foreshortened point.
7. **Feet with shape** — toe cap, sole highlight, laces/straps/
   buckles per character.
8. **Hair detail** — extra strands, highlight band on top, shadow
   under the cap, strand tips.
9. **Clothing folds** — fold lines, hem shading, seams and zippers.

## What V4 is not

- It is not the real art. The mannequin's ceiling is still the
  mannequin: it can hold the colours, the hair, the chokers, the
  boots — it cannot hold Tammy's actual face. Path B (real-art
  composites) is still the only place likeness fully holds.
- It is not a new style family. V4 stays inside the V3 family
  (funny cartoon, thick outlines, simple shapes) and adds detail
  accents — the Foster's rule. A V4 poster next to a V3 poster
  should read as the same artist drawing more carefully, not as a
  different show.
- It does not change the old packs. V1, V2, V3 and the AI pack are
  untouched. V4 is a fourth pack and a fourth self-portrait style.

## Canon notes recorded in this lane

- **JANAE, not Jae.** Her name is JANAE (Janae Vanenburg II). "Jae"
  is only a nickname some people call her — never the primary name.
  Every V4 poster label, manifest, filename, and doc says JANAE.
  (Owner correction 2026-11-14 ~14:07 CT.)
- **Quezada is light-skinned.** Pale like his original art; a paler
  tan is fine; NEVER darker brown. The V3 figure used skin
  (132, 88, 60) — too dark. V4 uses pale skin (208, 172, 140).
  (Owner correction 2026-11-14 ~13:54 CT, binding.)
- **Wall rule (owner 2026-11-14 ~14:09 CT).** Real-art posters on
  Tammy's wall are HERSELF ONLY — she can put her own real-art
  cutout up. No real-art posters of the other cast on her wall:
  real art of them is too recognizable and the audience would ask
  why she has a poster of Quezada on her wall. Python-script
  posters of anybody ARE fine — sneaky, you have to look closely
  to see who it is, they could be anybody. So every poster gets a
  wall flag: WALL (Python anyone / real-art Tammy only) or
  EXAMPLE-ONLY (real-art of the other cast). The only exception:
  if a cast member becomes famous in-universe, a real-art poster
  of them makes sense. All V4 Python figure posters are wall-safe.
- Tammy and Janae thick, never slimmed, skin tone held as in real
  photos, never lightened. Valerie: eyes covered by her hair wherever
  the style allows, yaeba fangs where the mouth shows, thick, never
  slimmed. Bleached dread tips on Quezada are canon.

## Sources

V4 research (new):

1. Foster's Home art style — thick-and-thin line, silhouette test,
   vector shapes + detail accents, UPA/Saul Bass influence:
   https://manualdobruxo.com.br/fosters-home-for-imaginary-friends-characters-why-were-still-obsessed-with-them-18db
   https://wintercyclingcongress2016.org/why-fosters-home-for-imaginary-friends-characters-still-define-modern-animation-ywf
   https://achievers.amway.com/bloo-from-fosters-home-for-imaginary-friends-why-we-love-to-hate-him-eas
   https://www.thesbcommunity.com/interviews/mccracken.html (McCracken interview: hand-drawn → Illustrator vector → Flash; thick black outlines of Powerpuff vs the looser Foster's line)
2. Cel shading, two-tone bands, hue-shifted shadows, rim light,
   contact shadows:
   https://www.strayspark.studio/blog/how-to-get-anime-toon-look-blender
   https://reigncreativellc.com/blog/digital-coloring-techniques/
   https://artstyles.com/guides/how-to-draw-anime-art-style
   https://animepapa.com/article/best-practices-for-creating-your-own-anime-inspired-digital-art/
3. Anime eye construction — lash weight, iris stack, lid shadow band,
   one highlight:
   http://biorust.com/tutorials/anime-eyes/
   https://lavaritte.com/blogs/how-to-draw-anime-eyes/
   https://skyryedesign.com/art/drawing/anime-eyes-drawing/
   https://toonstream.org/how-to-master-anime-drawing-step-by-step/
4. Hands — palm box, knuckle arc, three-segment fingers, staggered
   curl, line weight:
   https://pixelorbyt.com/hand-drawing-ideas/
   https://draw.How/hand/

Carried from V3 (FIGURE-UPGRADE-EXPLAINED.md): Loomis head + 8-head
figure, anime proportions/toushin, Proko gesture/line of action/bean,
BO2/BO3 emblem techniques and build guides, Studio Orange layering,
repo sources (BIBLE.md, CAST.md, POSTER-TIERS.md, animator-craft
report, physics levels, pull-in catalog, showcase builder).
