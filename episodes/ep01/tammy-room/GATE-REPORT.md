# GATE REPORT — Tammy's Room, Camera-Mapped 3D Room (v4)
# Lane: _tammy-room-cameramap-20261112 | 2026-11-12 (evening, CT)
# Branch: room/tammy-room-cameramap (stage only — DO NOT merge; owner judges)

## What this is
Tammy's 000D room art (pink, plushes, chair, posters, wigs, tablet, string
lights) given REAL DEPTH via camera mapping (2.5D): the 2D plate is projected
from the hero camera onto flat cards in 3D space (UV Project modifier), and a
virtual camera moves through the room so the layers parallax like a real
space. Material is shadeless (Emission) so it reads as 2D — no CG lighting.
Room: X 0–6 (left→right), Y 0–5 (back wall→camera), Z 0–3 (floor→ceiling).
Hero camera: (3.0, 5.0, 2.0) → (3.0, 0, 1.0), 32mm.

## Deliverables (in this workdir; staged copies under proof/ + room/)
- tammy_room_cameramap.blend (99,513 B) — room scene + DeskSetup scene.
  Two scenes in one blend: "Scene" (room, hero + PathCam) and "DeskSetup"
  (desk close-up, top-down ortho projector).
- renders/hero_v2.png (883,374 B, 960x412) — hero still, matches the plate.
- renders/path4_f001.png / f024 / f048 / f072 / f096 (960x412) — path key stills.
- renders/desk_hero.png (1,270,047 B, 720x1000) — desk close-up hero.
- proof/tammy-room-camerapath-v4.mp4 (1,747,812 B, 640x276, 24fps, 4.0s,
  h264, sha256 972cd14c4b136dff528eadba79fc70c83b192da15c7c1cf776229b4911f3ae88)
  — 96-frame camera-path test clip.
- proof/frames/f0001–f0096.png (640x275) — the 96 sequence frames.

## Camera path (v4 keys, quaternion rotation)
- f001 hero (3.0,5.0,2.0) → (3.0,0,1.0), 32mm
- f024 pan left (1.4,4.8,1.9) → (2.0,0,1.1), 32mm
- f048 pan right (4.6,4.8,1.9) → (4.0,0,1.1), 32mm
- f072 zoom wigs (3.75,3.0,1.3) → (3.75,0,1.0), 70mm
- f096 truck tablet (3.3,2.4,1.4) → (3.3,0,0.65), 50mm
Continuous moves, no cuts. 96f @ 24fps = 4s.

## Own-eyes gate (all PASS)
- Hero v2: matches the plate — plush shelves left, poster wall + wigs
  (blue/black/pink) centre, desk + tablet, bean bag, K-pop right wall,
  mobiles + string lights + galaxy projector ceiling, moon/star rug.
- f024 / f048 (pans): room reads as a real space; poster wall, wigs, desk,
  bean bag, K-pop wall all visible. KNOWN LIMIT: a corner streak-smear
  remains (~25–35% of frame, bottom-right on f024, bottom-left on f048) —
  near-floor at a glancing angle, the camera-mapping limit. Smaller than
  v1's half-frame smear; not clean.
- f072 (wigs): three wigs LARGE and centred on their stands, posters
  around, plushies below. The "orbit into the wigs" shot.
- f096 (tablet/desk): tablet LARGE and READABLE centre-left on the desk,
  phone below-left, pens/sticky notes/books, desk drawers right, wigs
  top-left, posters behind, bean bag right. Desk reads as a real desk.
- f0036 (mid-pan) / f0060 (mid-zoom): full room / wigs-centred, both correct.
- Sequence frames 1–96: brightness-verified, 96/96 good (no black, no
  flat-pink). Segment means: f001–f024 166.5, f025–f048 ~160–170,
  f049–f072 ~150–168, f073–f096 145–154 (darker = close-ups, expected).
- Desk hero: tablet LARGE centre-left showing Tammy's "SPIRIT draft /
  rough sketch" hooded-figure drawing; open diary with handwritten
  notes/stars/moons/hearts; Hello Kitty flip phone; Hello Kitty pen cup;
  sticky notes; spiked choker; chair back. Reads as a real desk from above.

## Root causes found and fixed (this lane)
1. WRONG PLANE ROTATIONS (v1): walls got the floor's rotation and vice
   versa (BackWall was a horizontal plane at Z=1.5; DeskTop was vertical
   at Y=1.3). Rebuilt as build_room_v2.py with correct rotations; geometry
   verified by printed bounds. Same bug in build_desk.py FLAT — fixed.
2. WRONG AIM TARGETS (v3): the plate's content does not sit where the
   geometry boxes are. The plate is MIRRORED left-right vs room X, and the
   UV Project maps by hero-camera rays. Measured (map_plate.py): wigs are
   on the BackWall at (3.55, 0, 1.0), NOT (2.5, 0, 1.5); the tablet is on
   the BackWall at (3.3, 0, 0.65), NOT on the DeskTop plane (which shows
   the plate's plush/plant region). v4 aims at the measured points.
3. EULER WRAP (v3): rotation keyframed as Euler angles; f024 Z=-172.9deg
   to f048 Z=+172.9deg interpolates through 0deg, spinning the camera
   ~346deg into the void (black frames f0034+, pink-wash frame f0012).
   Fixed with quaternion keyframes.
4. QUATERNION SIGN (v4): Blender F-curves lerp quaternion components raw;
   consecutive keys that are negations (q / -q) pass through ZERO at the
   segment midpoint → identity rotation → black frame (f0036, f0060, the
   exact midpoints). Fixed with sign continuity (negate when dot < 0).
5. OOM kills (x2) + disk-quota wall (1x) + runtime restart (1x): worked
   around with one-render-per-process, chunked sequence (<=12–16 frames
   per Blender), and resume-from-gap (never restart completed frames).
   Disk freed by the coordinator mid-lane (121G → 103G).

## Known limits (honest)
- Corner streak-smear on the pans (see above) — glancing-angle limit.
- The desk/tablet in the ROOM projection is a flat painting on the back
  wall (the tablet image lives there, not on the desk geometry). The
  dedicated desk close-up (DeskSetup scene, top-down ortho projector) is
  the proper tablet shot; the room path's f096 trucks into the painted
  tablet and reads cleanly.
- The room is a 2.5D camera map, not a full 3D room: extreme angles will
  break the illusion (cards are flat). The tested path stays inside the
  working range.
- Hero stills are 960x412 (the plate is 2352x1008); a full native-res hero
  re-render is still owed when the VM is quieter (noted in the checkpoint).

## Verdict
GATE: PASS for the owner to judge. The room reads as a real space, the
parallax holds on pan/orbit, and it still looks like the 000D art (pink,
plushes, posters, wigs, tablet). The clip is a test, not a show clip
(STOP ORDER: no show videos until rig/puppet proven).
