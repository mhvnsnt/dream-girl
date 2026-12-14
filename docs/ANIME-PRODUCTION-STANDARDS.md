# DREAM GIRL — Real Anime Production Standards (anti-slideshow)

Owner mandate 2026-11-10: This must be a **real anime**, not a Microsoft Word slideshow. No still image held for 3–4 seconds with only camera pans, lighting, and music. Actual drawings per second / frames per second, moving backgrounds, proper camera work, everything an anime needs.

Research compiled from sakuga sources, studio pipelines (Shirobako-style, RETAS, modern digital), and influence shows (DBZ, Naruto, Sailor Moon, Yu Yu Hakusho, JoJo, MHA).

## Timing / Drawings Per Second (the core of the anime look)
- Playback is 48 fps.
- **On ones (48 unique drawings/second) is the target.** Every frame
  a new drawing. That is the bar for this show — the smooth, full-motion
  look, not the cheap TV standard.
- **On twos at 48 fps (24 drawings/second)** for normal dialogue and
  everyday movement.
- **On fours at 48 fps (12 drawings/second) is the floor, not the
  rule** — only when a shot calls for it: a hold, a slow drift, a
  quiet beat. 12 a second is never the default and never the standard.
- Framerate modulation is common: switch between ones/twos/fours
  inside a cut, but the cut never drops to the floor unless the shot
  itself asks for it.
- Timesheets (288 frames = 6 seconds at 48 fps) track every drawing
  hold. Keyframes (genga) + in-betweens (douga).
- Banned: single still held 3+ seconds with only Ken Burns pan/zoom/lighting. That is the named failure mode.

## Pipeline Stages (nothing missing)
1. **E-konte / Storyboard** — manga-style pages first (our current art style). Timing in seconds + frames.
2. **Layout** — camera, character placement, background brief, timesheet.
3. **Settei** — locked model sheets before any animation.
4. **Genga (key animation)** — extremes of movement.
5. **Douga (in-betweens)** — fill the timing.
6. **Shiage (ink/paint)** — color.
7. **Compositing** — multiplane, effects, camera moves.
8. **Post** — grade, sound.

## Camera, Backgrounds, Depth (what makes it anime, not a still)
- **Multiplane / parallax**: Separate layers (foreground, mid, background) move at different speeds. Digital equivalent of Disney multiplane camera. Called multi / michaku / etc. in Japanese sheets.
- **Pans, tracking shots, following shots, slides** on individual book layers.
- **Moving backgrounds**: clouds, effects, parallax on pans.
- **Camera angles**: low, high, dutch, tracking, truck, pedestal, tilt — planned in layout, not just post pan on a still.
- Influences to study:
  - Yu Yu Hakusho / Naruto / JoJo: dynamic angles, impact frames, speed lines, pose holds.
  - Sailor Moon: transformation sequences, soft lighting, expressive eyes.
  - DBZ / MHA: power auras, impact frames, camera shake on hits.
  - Classic multiplane for depth in establishing and chase scenes.

## Tools to Wire (expanded from PIPELINE-TOOLS.md)
- **OpenToonz** (Ghibli-based): exposure sheets, full 2D pipeline, perfect for real timing.
- **Blender Grease Pencil + cutout puppets**: frame-by-frame or rigged 2D on bones. Multiplane via layers/planes.
- **Toon Boom Harmony / Storyboard Pro**: professional timing and camera.
- **Live2D Cubism**: puppet style for certain characters/cuts.
- **ComfyUI image-to-video or first/last frame tools** (Kling, etc.) only as starting points — must be cleaned into real drawn frames or used sparingly. Prefer traditional or hybrid.
- **Clip Studio Paint**: manga storyboards + animation timeline.
- Existing: cape-jones VFX, Mochiichao pipeline, Gumball cutout reference.

## Muse / Production Rules
- Every cut must have actual drawing changes at the full rate (48
  drawings per second on ones for hero motion; 12 per second only
  when the shot calls for it).
- Storyboards and key art feed into layouts with timesheets.
- Backgrounds are multi-layer for parallax.
- No slideshow outputs accepted.
- Study specific influence cuts for cadence before generating motion.

This file is the law alongside the Bible. Pull real timing practice into every animation pass.

## DRAWING-RATE LAW (owner, Dec 14 2026, 2:02 PM CT) — supersedes every "12 dps floor/bar"

Owner's words (verbatim): "Aren't we supposed to be reaching 24 to 48 drawings per second, not just 12 on most scenes? Some scenes are okay at 12 FPS based on study, but for what we're aiming towards animation wise, Metalocalypse, anime, stuff like Uzumaki and other animes, Yu Yu Hakusho and stuff like that, JoJo's Bizarre Adventure, like they're way more than 12 drawings per second, and only a certain percentage or certain scenes of the show would be hitting 12 drawings per second. Most of them would be hitting higher than that. And document that in a repo in the making of the show, the agents, MD, and everything, because you keep getting lazy."

- **Target: on ones.** Most scenes get a new real drawing on every frame: 24 unique drawings a second at 24 fps playback, 48 at 48 fps playback (the Nov 10 standard in `docs/ANIME-PRODUCTION-STANDARDS.md`).
- **12 a second only where the study supports it** (a hold, a quiet beat, a slow drift) and only for a minority of scenes. Each such cut writes its reason in its `drawings.json` (`target_reason`). 12 is never a default, a bar to aim at, or a reason to call a cut finished.
- **Real drawings only** (REAL DRAWINGS + LIKENESS LAW): crops, slides, zooms, rigid pieces moving alone and interpolation never count.
- **Measured, not claimed.** Every cut gets a `drawings.json`; `tools/drawings/gate.py` counts real drawing changes per second (camera moves and rigid slides removed) and writes `evidence/drawing-rate.txt`. A cut below its target stays "in production" and is never reported as finished or delivered; a cut marked "deliverable" below target fails the gate. Reports give the real count and how many drawings are missing.
- Older text in this repo that names 12 dps as the scene floor or bar (TIMING-STANDARD, timing_rules.json, timing_check.py, PRODUCTION-LINE-V4, QC docs) is superseded by this law; those files keep their history and point here.
