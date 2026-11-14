# PLACEMENT / SCALING — MEASURED, NEVER HAND-PLACED

**Lane:** Real Studios Deep-Dive, 2026-11-14
**Owner order behind this:** placement and scaling get done wrong by hand 5–6
times and the owner ends up giving pixel directions (G2 photo, 2026-11-14
~14:19 CT: the photo hung out of the book instead of sitting on the page).
Top-priority gap: find the REAL industry-standard way and wire it in.

## How to read this document

Same labelling rule as the base doc: **[PROVEN]** (named public source + URL),
**[INFERRED]**, **[UNMEASURED]**. No number guessed.

## 1. The field guide — the studio's measuring ruler [PROVEN]

- **Field-Size Graticule / Field Guide.** A grid printed on plastic, used to
  check field sizes of artwork and to determine the EXACT location of the
  camera centre over the artwork. Two graticules: **12 field and 16 field**.
  Bold lines 1" apart on both, thin lines ½" apart. Compass notation N/S/E/W
  tells the camera department which direction the camera travels over the art.
  [PROVEN — Mark T. Byrne, *The Art of Layout and Storyboarding* (1999),
  "Field Size Graticule" chapter, via Scribd:
  https://www.scribd.com/document/469679011/Animation-The-Art-of-Layout-and-Storyboarding-pdf]
- **Fields.** Layout paper is a "field": 12 and 16 field are the common sizes;
  15 field is more common now than 16. TV work is mostly 12 field (cost);
  features use 15/16, up to 24 field for multi-plane or bi-pack shots. A pan
  is referred to by the initial paper size, however long it is.
  [PROVEN — same source]
- **Cut-off guides.** A complete set from 6 field to 16 field shows how much
  of the image the screen will see. TV and cinema cut-off guides come in the
  set; layouts are usually done from 6–12 field in TV. [PROVEN — same source]
- **The Academy Grid + Television Cutoff (Filmation system).** The layout
  artist works with the Academy Grid (the area to work in) and the Television
  Cutoff (the picture the screen sees). "Never go beyond the 12 Field line
  with your cutoff guide." On an animation camera, a replica of the same chart
  plus a pantograph lets the cameraman accurately determine the camera's
  position relative to the art. [PROVEN — *Filmation Layout Manual* (1985),
  on archive.org:
  https://dn790007.ca.archive.org/0/items/FilmationLayoutManual/Filmation%20Layout%20Manual_text.pdf]
- **Camera moves are NUMBERS, not nudges.** A move is stated as field +
  compass offsets, e.g. "move from 12 field to a 7 field 2 north and 3 east"
  — the Television Cutoff moves east 3 and north 2. [PROVEN — Filmation manual]
- **Tilt field guides.** A chart showing the maximum degree of camera tilt
  for each field (e.g. 90° vertical tilt = 8¾ field maximum). [PROVEN —
  Filmation manual]
- **Rules that are numbers:** "Never truck less than three field." N/S moves
  start 6 inches south of centre. [PROVEN — Filmation manual]

**What this means for us [INFERRED]:** real studios never place by eye. The
layout carries a field grid; every position is a field number + N/S/E/W
offset; the camera move is written on the timesheet in those numbers. Our
digital equivalent: every composite records its placement as NUMBERS (surface
corners in pixels + the transform), and the layout carries a digital field
guide (a grid overlay at the frame size, with centre + cut-off marks).

## 2. Homography — the math that puts a flat thing onto a flat surface [PROVEN]

- A homography is a 3×3 matrix mapping points in one image to the
  corresponding points in another. When two views show the same flat thing
  (a wall, a painting, a sheet of paper), exactly one transformation turns
  one view into the other. It is a projective transformation: the far edge
  shrinks while the near edge stays large. [PROVEN —
  https://opencv.too.foo/11-homography/]
- **Four correspondences are exactly enough:** the matrix has 9 entries but
  8 degrees of freedom; four matched points (8 equations) solve it. In
  OpenCV the whole procedure is one call: `cv2.findHomography(src, dst)`,
  and the warp is `cv2.warpPerspective(src, H, size)`. For the exact 4-point
  case, `cv2.getPerspectiveTransform(src, dst)`. [PROVEN — same source;
  https://staging.learnopencv.com/wp-json/wp/v2/posts/1575]
- **The document-scanner recipe** (the same problem as our photo-on-a-page):
  page detection = find the four corner correspondences (blur → Canny →
  dilate → largest convex quadrilateral); order the corners (x+y smallest =
  top-left, x+y largest = bottom-right, y−x smallest = top-right, y−x
  largest = bottom-left); solve the 4-point homography; inverse-warp.
  [PROVEN —
  https://visionbook.icsgen-ai.org/part-1-image-processing/module-05-geometric-transformations/section-5.6.html]
- **This is the G2 fix, generalized:** measure the surface's four corners on
  the plate, map the overlay's four corners onto them, warp. The overlay
  then has the surface's perspective by construction — it cannot be pasted
  straight-on by accident. [INFERRED application of the proven math]

## 3. Blender precision placement (the 3D side) [PROVEN]

- **Numeric entry:** the Transform panel (N key) takes exact Location /
  Rotation / Scale numbers; G then an axis then a typed number moves an
  object an exact distance (G, Z, 2.5 = 2.5 units on Z). [PROVEN —
  https://www.techbloat.com/how-to-move-in-blender.html ;
  https://foodblogalliance.com/how-to-move-objects-in-blender/]
- **Snapping:** Shift+Tab / magnet icon; snap elements Increment, Vertex,
  Edge, Face, Volume; snap target Closest / Center / Median. [PROVEN — same
  sources; https://kitchendemy.com/how-to-measure-in-blender/]
- **Object > Align Objects:** aligns objects along axes / by bounding boxes.
  [PROVEN — https://umatechnology.org/wp-json/wp/v2/posts/2092659]
- **Constraints** (Child Of, Copy Location) for dynamic, automatic alignment;
  Empty objects as pivot points; Measure tool + scene units for real-world
  sizes. [PROVEN — same sources]

**What this means for us [INFERRED]:** in the headed Blender studio, no
object is ever placed by dragging. Placement = type the numbers in the N
panel, or snap to a vertex/edge, or align to a guide Empty. A lane that
drags a prop into place and calls it done has not placed it.

## 4. The "sits on" check [INFERRED from the G2 correction + the proven math]

A composite passes placement only if, own-eyes:
1. The overlay's edges are parallel to the surface's edges IN THE SURFACE'S
   PERSPECTIVE (the homography guarantees this if the corners are right).
2. The overlay is inside the surface bounds — OR deliberately sticking out
   per the cut's story (the loose-photo slide), with the slide motion drawn.
3. There is a contact shadow under the overlay on the surface (blurred,
   offset, low opacity) — without it, anything floats.
4. The lighting on the overlay matches the plate (no bright photo on a dim page).
5. Continuity holds: nothing the overlay implies (a photo sticking out of a
   closed book) contradicts the previous frame.

## 5. The wired-in tools (this lane, proven running)

- **`work/place_on_surface.py`** — CLI: plate + overlay + 4 measured plate
  corners → homography warp → contact shadow → output + JSON placement
  record (the audit trail: corners, inset, shadow, output hash). Needs only
  Pillow + numpy + OpenCV (all present: Pillow 10.2.0, numpy 1.26.4,
  cv2 5.0.0).
- **`work/measure_quad.py`** — measures a surface's four corners from the
  plate pixels (blur → Canny → dilate → largest convex quadrilateral,
  corners ordered TL/TR/BR/BL). Prints the top N quads so the operator
  picks the right surface instead of trusting the largest blindly.
- **`work/proof_g2.py`** — proof on the real G2 case (plate_diary_open.png,
  tammy-photo.png). Measured left-page quad (896×512 plate):
  (437,182) (684,81) (789,243) (527,334). Photo quad derived from it by
  recorded arithmetic (not hand-picked corners).
- **Proof results (own-eyes, 2026-11-14):**
  - `work/proof_g2_neat.png` — PASS. The photo sits ON the left page,
    inside the bounds, edges parallel to the page in perspective, contact
    shadow present. This is what G2 should have been.
  - `work/proof_g2_slide.png` — PASS. Same quad translated (−25,+30): the
    loose photo slid and sticks out past the page's bottom-left edge, still
    in the page's perspective, still sitting on the surface. This is the
    owner's slide story, made deliberate instead of accidental.
  - The original G2 failed exactly because it was pasted nearly straight-on
    and too big — the two things a homography from measured corners makes
    impossible.

## 6. The placement rule for the studio (standing, from this research)

1. **Measure first:** surface corners come from measure_quad.py, a field
   guide, or the layout — never from a hand guess.
2. **Compute, don't drag:** place_on_surface.py (2D) or N-panel numeric
   entry / snapping (3D). The transform is a number in a record file.
3. **Record it:** every composite ships its placement record (corners,
   inset, shadow, hash) next to the output.
4. **Gate it with the sits-on check** (§4) — a placement defect is never
   waived as "acceptable" (G2 lesson).
5. **The story picks the corners:** a photo that sticks out does so because
   the cut's story says it slid — and the slide is drawn. Deliberate, not
   accidental.

## Sources

- Byrne, Mark T. *The Art of Layout and Storyboarding* (1999), Field-Size
  Graticule / Field Guide / Cut-off Guides chapters —
  https://www.scribd.com/document/469679011/Animation-The-Art-of-Layout-and-Storyboarding-pdf
- *Filmation Layout Manual* (1985), Academy Grid / Television Cutoff / Tilt
  Field Guides / camera moves as field numbers —
  https://dn790007.ca.archive.org/0/items/FilmationLayoutManual/Filmation%20Layout%20Manual_text.pdf
- Homography explainer — https://opencv.too.foo/11-homography/
- LearnOpenCV, "Homography examples using OpenCV" —
  https://staging.learnopencv.com/wp-json/wp/v2/posts/1575
- Vision Book, "Document Scanner from Scratch" (corner detection + ordering
  + getPerspectiveTransform) —
  https://visionbook.icsgen-ai.org/part-1-image-processing/module-05-geometric-transformations/section-5.6.html
- Blender precision movement — https://www.techbloat.com/how-to-move-in-blender.html
  ; https://foodblogalliance.com/how-to-move-objects-in-blender/
  ; https://kitchendemy.com/how-to-measure-in-blender/
  ; https://umatechnology.org/wp-json/wp/v2/posts/2092659
