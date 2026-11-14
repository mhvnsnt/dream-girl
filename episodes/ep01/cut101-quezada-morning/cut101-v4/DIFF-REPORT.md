# DIFF-REPORT — CUT 101 v4 (genga keys)

Measured on 512×288 grayscale downscales of the 2048×1152 keys.
`changed>10` = % of pixels whose gray level moved more than 10 (a real
line/pose change, not noise). A pair passes the REAL-DRAWINGS gate when the
difference is a named drawing change, not a transform of the same pixels
or a background/camera move alone. K6→K7 is the boarded shot change to the
P-017 close-up (camera + framing change is the point there, and the face,
eyes, and hands are newly drawn in the CU).

## Key pairs

| pair | mean_absdiff | changed>10 | changed>30 | named change |
|---|---:|---:|---:|---|
| K1 f001 → K2 f048 | 11.92 | 20.7% | 10.0% | Right arm leaves side (elbow 90°, forearm up, hand open); head turns further to mirror; eyes open |
| K2 f048 → K3 f096 | 33.09 | 50.5% | 30.7% | Arm rises through the arc to diagonal; finger starts to extend; torso/head re-drawn |
| K3 f096 → K4 f144 | 29.89 | 49.0% | 27.2% | Arc completes: arm straight up, index finger up, other fingers curled; reflection points back |
| K4 f144 → K5 f216 | 5.83 | 13.7% | 4.1% | Hold/breath: arm angle changes (elbow bends, forearm vertical), chest breath, eyes half-lid — smallest pair, still a new drawing, not a transform |
| K5 f216 → K6 f336 | 17.40 | 30.4% | 14.1% | Blue Stand half-forms in the mirror behind the reflection (hood, wisps, raised glowing arm) |
| K6 f336 → K7 f456 | 74.24 | 88.7% | 69.8% | SHOT CHANGE to P-017 close-up: face in mirror, eyes widen, Stand hand overlaps pointing hand, spectral fingers between his fingers |
| K7 f456 → K8 f480 | 16.97 | 36.9% | 15.3% | Face settles (surprise → calm recognition, mouth closes to slight frown); Stand fully resolves (hooded form + own pointing hand visible) |

## Gate statement

All 7 consecutive pairs show a named drawing change with real pixel
movement (minimum 13.7% changed>10 on the hold pair, which is a breath +
arm-angle redraw, not a slide). No pair differs only by a transform of the
same pixels. The contact sheet (`contact-sheet-keys.jpg`) shows the
differences visibly: the arm arc f001 → f048 → f096 → f144 is a changing
silhouette, and the Stand appears, forms, and resolves across K6 → K7 → K8.
