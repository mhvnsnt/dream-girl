# How to upgrade the poster figures — explained

Plain words. No jargon. This is the answer to: the V2 figures look like
little stick people — how do you get the art to look more, and what can
you do?

## What you saw

The V2 posters are good posters. The backgrounds, the boombox, the night
sky, the dusk town — those read. The people don't. Tammy is a circle head
on a black rectangle. Janae is the same shape with a belt. Ollie the
skater is literally a stick figure on a board. Valerie is an oval with
hair bars.

They read as stick people for five plain reasons:

1. **No skeleton.** A stick figure has a straight spine and straight
   limbs. A real body never stands straight — the hips tip one way, the
   shoulders tip the other, the weight sits on one leg. That bend is
   what makes a figure look alive, and the V2 figures don't have it.
2. **No proportions.** The V2 heads, bodies, arms and legs are whatever
   size felt right in the moment. Real artists measure the body in
   head-lengths — the head is the ruler, everything else is a number of
   heads tall or wide. Without that ruler, arms come out too short and
   bodies come out too long.
3. **No torso.** A stick figure has no chest and no hips — just a line.
   A real torso is two masses, the ribcage and the pelvis, squashed
   together like a bean. The bean bends, one side pinches, the other
   side stretches. That pinch-and-stretch is the whole trick of a
   standing body.
4. **No real outline.** The V2 figures are built from circles and
   rectangles. A body outline is a curve that never stops changing —
   shoulder to waist to hip to knee to ankle is one long flowing line.
   Circles and rectangles can't draw that line. Only curves can.
5. **The face is a sticker.** The V2 faces are a couple of dots on a
   circle. A real anime face is built, piece by piece, in the right
   places: big eyes at the right height, brows above them, blush across
   the cheeks and the nose, full lips, the little marks that make it
   Tammy and not just any girl.

## What real artists do — the research

Everything below is pulled from real sources, not made up. The sources
are listed at the bottom.

**The head is built, not drawn.** Andrew Loomis, the artist whose books
taught generations of illustrators, builds a head from a ball with the
sides cut flat and a jaw block fitted under it. The eye line sits at the
exact middle of the whole head. From the eye line to the chin is half
the head, and that half splits into three equal pieces: brow to nose,
nose to mouth, mouth to chin. That is the frame every face hangs on.

**The body is measured in heads.** The head is the ruler. A real adult
is about seven and a half heads tall. Loomis's ideal figure is eight.
Anime stretches or squeezes that number on purpose: a teen is about
six heads, a shonen hero seven and a half to eight, a shojo heroine
eight to nine, long and graceful. On the eight-head stack the marks
land in the same place every time: chin at one head, chest at two,
belly button at three, hips at four — the exact halfway point — knee
at six, feet at eight. Shoulders are about two heads wide.

**Anime changes the face, not the ruler.** Anime grows the top of the
head, shortens the lower face, and makes the eyes much bigger. The eye
line drops from the halfway mark to about 55 to 60 percent down the
head. One anime eye is a quarter to a third as tall as the whole face.
The eyes sit one eye-width apart. The nose sits about two-thirds down
the face, the mouth about a third of the way from the nose to the chin.
That is why an anime face reads as anime and not as a realistic face
with big eyes pasted on.

**Gesture comes first, anatomy second.** Stan Prokopenko (Proko), who
teaches figure drawing to millions of artists, says gesture is the
movement between things, not the things themselves. Before you draw
any body part, you draw ONE line — the line of action, a C-curve or an
S-curve — that carries the whole pose. Then the bean: the ribcage and
the pelvis as one flowing shape that squashes on one side and stretches
on the other when the body bends. Then the mannequin: head, ribcage,
pelvis box, limb cylinders. Then flesh, then clothes, then hair.
"When you draw a straight line for the back, your character looks like
they swallowed a broomstick." The V2 figures are exactly that: straight
lines for backs.

**The layers are separate.** Studio Orange builds a shot as separate
layers — background plate, character drawings, effects — and puts them
together at the end. Our own showcase builder does the same thing:
background first, fills and shadows under the figures, figures placed
with their faces protected (nothing is allowed to cover a face), contact
shadows under the feet, text last. That is how a real character can sit
on a procedural background and still look like herself.

## The Call of Duty lesson — you spotted this one

You said it yourself: the Python poster script is the same idea as Call
of Duty's custom emblem editor. You are right, and the research backs
you up all the way.

Black Ops 2's Emblem Editor gives the player a FIXED SET of flat shapes
— circles, squares, shields, stars, curved lines, icons — stacked in up
to 32 LAYERS. Every layer can be moved, scaled, rotated, flipped,
switched between outline and fill, moved up or down in the stack, made
more or less see-through, and coloured from a colour picker. Black Ops 1
had 30 layers; Black Ops 2 expanded it to 32.

Players built whole faces and mascots out of those flat shapes. A
realistic eye took three curved-line shapes, a circle for the pupil,
and a see-through square laid over the top to make depth. The tricks
the best emblem artists used:

- **Outline toggle.** One button turns a solid shape into a thin border.
  That is how you get line work out of flat shapes.
- **See-through layers for depth.** A half-transparent shape over
  another shape makes shading, glow, and depth without any new shape.
- **Over-scaling past the edge.** Make a shape bigger than the canvas
  and let the border cut it off — that is how you get a perfectly clean
  straight edge or a curve that looks like it goes on forever.
- **Negative space.** Put a shape the same colour as the background on
  top of your art and it cuts a hole in it — sharper angles than any
  shape in the set can draw on its own.
- **Outside-in.** Big forms first, then the silhouette, then the focal
  feature — the eye, the mouth — then the little accents last. The most
  important layers go at the bottom. A mascot or comic face takes 20 to
  28 layers. A simple logo takes 12 to 16. And the rule the best
  builders live by: if the subject isn't readable BEFORE the last
  details go on, don't add more details — rebuild the big shapes.

Our script is the same trick as code. A poster is a recipe: a list of
shapes, each with a colour, a place, a size, a rotation, a layer. The
game stores an emblem as 32 layer records — shape, colour, position,
rotation, scale. Our script stores a poster the same way. The only
difference is the emblem artist picks the shapes by hand and we write
them down in a recipe so the poster comes out the same every time.

And here is the correction, owned plainly: the V2 generator used the
simple shapes too simply. That was lazy. The shapes were never the
problem — a circle and a curved line can build an eye, and 32 of them
can build a face. The problem was using five shapes where twenty were
needed, and drawing the face first instead of last. Phase 2 fixes that:
same shapes, same script, used the way the emblem artists use them.

## The three upgrade paths — and where each one tops out

**Path A — a better procedural mannequin.** Build the figure the way
the research says: measure it in heads, draw one line of action first,
build the bean torso, draw the limbs as shapes that get thinner from
shoulder to wrist and thigh to ankle, draw the outline as one long
curve instead of stacked rectangles, layer the hair in masses, and
build the face last, piece by piece, in the right places. This makes a
much better figure. It stops looking like a stick person and starts
looking like a person.

Its honest ceiling: it is still a mannequin. It can hold Tammy's
colours, her blue hair, her chokers, her boots — but it cannot hold
Tammy's face. A likeness lives in tiny differences no recipe can write
down: the exact shape of her eyes, the exact curve of her mouth. The
mannequin gets you a good-looking girl on a poster. It never gets you
Tammy.

**Path B — real character art on procedural backgrounds.** Stop drawing
the figure in the script. Take our actual approved art — Tammy's V4
cutout, Janae's d45-based cutout, Valerie's keeper portraits, Quezada's
cutout — and put it on a procedural background the way the showcase
builder does: background first, shadows under the feet, face protected,
nothing covering the likeness, text last. The character layer is real
art. The background and effects layer is procedural. That is the Studio
Orange idea, and it is the only path where the likeness holds, because
the likeness was never redrawn — it was placed.

Its honest ceiling: you can only use art that already exists. Every new
pose needs a new piece of real art. The posters get better, but the
figure work doesn't get faster — the art still has to be made by hand
or by AI first.

**Path C — AI draws the figure layer.** The AI poster pack does this:
the figure is generated, the poster is finished by hand. That is the
AI pack's job, not this lane's. Its ceiling is the AI pack's ceiling —
it can make new poses fast, but every figure has to be checked against
the likeness lock, because AI drifts.

The ladder, short version: stick figure → mannequin → real art → real
anime poster. The demos below show the first three rungs side by side
so you can see the jump, not just read about it.

## What the demos show

Phase 1, in this lane:

- **4 upgraded procedural posters** — Tammy, Valerie, Janae, Quezada —
  drawn with the researched method: 7-head mannequin, bean torso, one
  flowing outline, tapered limbs, layered hair, face built last. Same
  600×850, same PIL script, no AI, no photos.
- **4 real-art composite posters** — the approved cutouts on procedural
  backgrounds, layered the showcase way, faces protected, likeness
  held, never slimmed, skin tone held.
- **1 comparison sheet** — the V2 stick-figure Tammy next to the
  upgraded procedural Tammy next to the real-art Tammy. The ladder in
  one picture.

Phase 2, next: the V3 Python script pack, 24 to 36 posters, same
method, using the emblem-art techniques properly — more layers, outline
toggle, see-through depth, over-scaling, outside-in, focal feature
last. The demos prove the method; the pack uses it.

## Tier call — recorded

The upgraded procedural pack (28 posters) IS the V2 pack — saved as V2.
The AI pack's tier label is OPEN — the tier doc called it V2, V2 is
taken now. That is the owner's call, not this lane's.

## Sources

Figure construction, proportions, and gesture:

1. Andrew Loomis, *Drawing the Head and Hands* (1956) and *Figure
   Drawing for All It's Worth* (1943) — head construction (ball and
   plane), the 8-head ideal figure. Method summary:
   https://gridmakerpro.com/grids/artist-guides/loomis-head/
   and https://gridmakerpro.com/grids/artist-guides/figure-proportion/
   (Loomis's books are free to read in full on archive.org.)
2. Anime proportions and the head-count (toushin) system:
   https://cindyzhu.com.au/guides/how-to-draw-anime-cartoon
   https://www.mangaka.online/blog/how-to-draw-manga-characters/
   https://gridmypic.com/blog/grid-drawing-anime-manga
3. Gesture, line of action, the bean, mannequin construction (Proko /
   Stan Prokopenko):
   https://skyryedesign.com/art/drawing/figure-drawing-online-complete-guide-to-learning-practice/
   https://www.proko.com/community/topics/mannequin-help
   https://manualdobruxo.com.br/stop-overthinking-it-easy-drawings-of-people-that-actually-look-human-ij3
   https://wintercyclingcongress2016.org/how-to-draw-gesture-why-your-sketches-feel-stiff-and-how-to-fix-it-11za

Vector curves in Python:

4. aggdraw — anti-aliased bezier paths on PIL images:
   https://pypi.org/project/aggdraw/1.4.1/
   https://adithyab.in/setting-up-pil-and-aggdraw.html
   (Not installed on this machine — the v3 demos use the proven
   Catmull-Rom spline from the V2 generator instead. aggdraw is the
   next technical step, not a blocker.)
5. psd-tools uses aggdraw to rasterize bezier vector masks:
   https://deepwiki.com/psd-tools/psd-tools/2.3-data-flow

Call of Duty emblem editor:

6. Shacknews, "Black Ops 2 customization and the quest for Prestige"
   (2012, game design director David Vonderhaar) — 32 layers, 150+
   shapes, RGB colour mixing, transparency:
   https://www.shacknews.com/article/75950/black-ops-2-customization-and-the-quest-for-prestige?id=28955078
7. MP1st, "New Black Ops 2 Multiplayer Details" (2012) — 32 layers,
   flip/move/rotate/scale/copy-paste, transparency:
   https://mp1st.com/news/new-black-ops-2-multiplayer-details-game-modes-challenges-player-card-theater-and-prestige
8. "Why Emblems on Call of Duty Black Ops 2 Became the Game's Real
   Identity" — the eye from three curved lines + circle pupil +
   see-through square, outline toggle, over-scaling past the border,
   most important layers at the bottom:
   https://manualdobruxo.com.br/why-emblems-on-call-of-duty-black-ops-2-became-the-games-real-identity-1r31
9. BO2 Emblem Converter guide — work outside-in, big forms first,
   focal feature last, 12–16 layers for a logo, 20–28 for a mascot
   face, rebuild the big forms if it doesn't read:
   https://www.bo2emblem.online/guides/bo2-emblem-converter
10. BO2 emblem format (GitHub) — 32 fixed layer records, each a shape
    ID + RGBA colour + position + rotation + scale:
    https://github.com/totalling/black-ops-2-emblem-swapper/blob/HEAD/README.md

Repo sources (already in the dream-girl repo):

11. `docs/BIBLE.md` — Tammy / Janae / Valerie face and body canon,
    skin-tone lock, body fidelity, settei package, Ito formula,
    likeness tiers, logo, cover layout system.
12. `docs/CAST.md` — per-character face spec, body spec, anchors,
    wardrobe.
13. `docs/production/POSTER-TIERS.md` — V1–V6 poster tiers, tier =
    weakest phase.
14. `docs/research/COVER-DESIGN-NEGATIVE-SPACE-2026-11-10.md` —
    professional cover devices (sunburst, screentone, contact shadow,
    props at feet, FG/MG/BG layering).
15. `~/workspace/research_notes/animator-craft-alive-acting-20261114-1731/report.md`
    — whole-face acting (eyes + brows + mouth + head angle together),
    blink/dart/hold timing, secondary motion last.
16. `~/workspace/_physics-study-anime-20261114/work/PHYSICS-LEVELS.md`
    — physics ladder P0–P5, hair/cloth settle rules, per-character
    assignments.
17. `~/workspace/_anime-rig-pullin-20261114/` (PULLIN-CATALOG.md) —
    COA Tools 2 cutout puppet rigging, MPFB2 parametric bases,
    Wiggle 2 RTX.
18. `designs/build_showcase_v13.py` — the existing compositing method:
    background → fills under figures → figures with face keep-out zones
    → contact shadows → text last.
