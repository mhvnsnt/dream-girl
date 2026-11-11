# BACKGROUND ART BRIEF TEMPLATE — Dream Girl
<!-- Deep-wire 2026-11-11. Gap-audit §6: zero background plates existed —
Tammy's room had no design, no plate, no prop list. The background artist
owns this brief (production/agent-studio/roles/background_artist.yaml).
TOOLCHAIN POINTER: painting/drawing tools for plates (Krita, Blender Grease
Pencil, OpenToonz/Tahoma2D) are owned by the dedicated toolchain lane
(owner order 2026-11-11 13:42 CT): docs/production/STUDIO-TOOLCHAIN.md +
setup script + proofs. That doc does NOT exist on main yet — when it
lands, this brief's tool lines point at it; until then, name no tool as
installed or proven. Do not build a competing toolchain doc here. -->

## Header
- Episode / Part / Cut: EP__ / EP__-P__ / CUT ___
- Location: [first location: Tammy's room — diary space: pink, ribbons, plush shelf]
- Location settei: [file path — one settei per location BEFORE its plates]
- Brief file: `episodes/ep01/backgrounds/<location>/brief_v1.md`
- Status: DRAFT / OWNER-REVIEW / LOCKED

## Location settei (the design before the paint)
- Room/layout sketch or reference:
- Props list (each prop needs its own settei if it moves or is held):
- Color script: lighting condition for this location (day / night / interior / dark-pole) + style plate reference (docs/production/COLOR-AND-BACKGROUND-STANDARDS.md)
- Diary language notes (what makes this place read as the show's diary world, not a generic room):

## Plates (one file per layer; every plate overscanned)
| Layer | File | Overscan (px beyond frame) | Parallax speed / move | Status |
|---|---|---|---|---|
| Foreground (fg) | `<location>_fg_v1.png` | | | |
| Midground (mid) | `<location>_mid_v1.png` | | | |
| Background (bg) | `<location>_bg_v1.png` | | | |
- Moving elements on separate layers: [clouds / petals / light / ... — never baked into the static plate]
- Reuse: plates are reused per location across cuts (COLOR-AND-BACKGROUND-STANDARDS.md).

## Camera
- Intended camera drift for this location: [slow real camera drift — camera moves, drawings don't slide]
- Multiplane setup: [layer stack order + parallax plan; tool per STUDIO-TOOLCHAIN.md when it lands]

## Tools (pointer only — do not edit into a toolchain here)
- Paint/draw: per docs/production/STUDIO-TOOLCHAIN.md (PENDING — toolchain lane, owner order 2026-11-11 13:42 CT).
- Until it lands: briefs describe the plates; no tool is claimed installed, configured, or proven running from this repo.

## Handoff
- Plates go to compositing (`compositing` node in pipeline/graph.py) as fg/mid/bg layers.
- A location with no settei gets no plates. A plate with no overscan is not a plate.
