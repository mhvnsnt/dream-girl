# Quezada Puppet v10 — 360° Turnaround — Gate Report

**Owner order:** 12:05 CT Nov 12 — "let me see a video going around that motherfucker so I can see what's wrong with it."
**Video:** `proof/quezada-puppet-v10-turnaround.mp4` — 1280×1280, 24fps, 192 frames, 8.000s, 864,298 B, sha256 `fc2bb03d96575a1e7633053d60ae94629b59b056cb4e9f30feec36ebe67d221b`.
**Source:** 96 rendered frames (turn_f0001–turn_f0096), each held 2×. Frames 1–10 at 640px, frames 11–96 at 512px (OOM forced the drop; upscaled to 1280 with lanczos). Guides + overlay HIDDEN. EEVEE, ortho camera, 360° orbit (3.75°/frame).
**Puppet rendered:** CURRENT v10 (the BROKEN layering) — exactly as the owner asked, to see what's wrong from all angles. The eye re-layering fix is a separate lane; nothing was fixed in this lane.
**Gate:** own-eyes, full frames + 3× zoomed face crops at f1 / f7 / f13 / f37 / f61 / f85 / f96.

## 1. EYES — owner: "a little bit not placed correctly" — CONFIRMED, and the cause is the layering

- **Placement (height/position):** the eyes sit at the correct eye-line height and roughly correct horizontal positions. They are NOT misplaced up/down or left/right in any gross way.
- **The real problem is LAYERING, not position.** The eye planes render IN FRONT OF the dread strands. Measured in the blend data: FRONT eyes z = −0.05, hair/dreads z = −0.045 — the eyes are 0.005 BU in front of the dreads. The eye should sit ON THE FACE with the dreads IN FRONT (dreads hang over the eyes). It is inverted.
- **What it looks like on screen (front, f1 / f7 / f96):** the eye shapes appear pasted ON TOP of the dark dread strands instead of sitting on the face behind them. The viewer's-left eye (his right eye) is the clearest case — the eye shape overlaps a dread strand and the dread does NOT cross in front of it. It reads as a "floating eye on hair."
- **3/4 (f13, f85):** the near eye shows the same inversion — the dread strands that should cross in front of the eye are behind it.
- **Size:** the v10 FRONT eye is small (0.0211 BU wide vs the old 0.0477 — the study's eye is ~10% of head width). At full-body scale the eyes are small dark shapes among the dreads and hard to read. That smallness + the layering inversion together make the eye look wrong.
- **Which eye, which dread:** BOTH eyes in FRONT view; the viewer's-left eye (his right eye) is the most visible case, sitting on top of the dread strand that hangs down the left side of the face (viewer's left). In TQ (f13) the near eye (viewer's right side of the face) sits on top of the dread strands hanging over the near side of the face. The offset is the full layering inversion (0.005 BU) — the eye is a whole plane in front of the dread, not a few pixels off.

## 2. OPEN EYE — owner: "something about the OPEN EYE looks wrong" — CONFIRMED

- The OPEN EYE is the eye that looks wrong. It is the viewer's-left eye (his right eye) in the front views — the more visible one.
- Why it looks wrong: (1) it sits ON TOP OF a dread (the layering inversion above); (2) it is partially covered by dread strands, but the parts that show are the eye shape pasted over the dread, so it reads as disconnected from the face; (3) it is small, and the dread strands cross through/around it.
- In the TQ view (f13) the near open eye shows the same thing — it sits on the face but the dread strands that should cross in front of it are behind it.

## 3. NOSE — owner: "might be placed weird" — NOT a placement error; it is too faint

- **Placement is CORRECT.** Front (f1 / f7 / f96): the nose is centered on the face midline, at the correct height between the eyes and the mouth. 3/4 (f13): in profile the nose is a small bump at the front of the face, correctly positioned.
- **The issue is visibility, not placement.** The nose is a faint, small vertical line/shading — almost invisible at full-body scale. It reads as a nose but it is VERY subtle. The owner's "might be placed weird" is not confirmed as a placement error; the nose is underdrawn / too faint, not misplaced.

## 4. WHAT LOOKS GOOD — owner: tattoos, beard, mouth — CONFIRMED GOOD, do not regress

- **Tattoos — GOOD.** The full dark neck tattoo with the eye symbol at the throat reads clearly in the front views (f1 / f7 / f96) and the 3/4 views. Arm/hand lettering is visible. Placed correctly, reads as tattoos.
- **Beard — GOOD.** The stubble/beard texture on the chin and jaw reads well in the front views. It gives the face the right texture.
- **Mouth — GOOD.** A thin straight line, centered under the nose, at the correct height. Reads correctly in all front angles (f1 / f7 / f85 / f96) and the 3/4 (f13). Placement is correct.

## 5. OTHER FINDINGS

- **Side angles vanish (f25 at 90°, f73 at 270°).** At exactly 90° and 270° the puppet is a thin vertical sliver — the flat planes are edge-on and nearly invisible. This is INHERENT to a 2D cutout puppet (flat planes have no thickness), NOT a render defect. Disclosed plainly: the turnaround has two "vanishing" moments at the sides. The owner will see the puppet disappear at the sides.
- **Back view works (f49, 180°).** The back reads as a coherent back figure — dreads down the back, black tee, strapped pants, platform boots. Good.
- **Back 3/4 (f37 at 135°, f61 at 225°).** The back of the head is a flat pale oval (the head base seen from behind) with dreads on the sides. It reads as a back view but the back of the head is a bit flat/blank.
- **Dreads tied in topknot (TQ view, f13).** In the TQ view the dreads are tied up in a topknot at the back of the head — the known pre-existing v9 deviation (dreads should hang over the eyes, not tied up). Owner already knows about this; not new.
- **Cheek crack.** A faint vertical line/crack on the cheek is visible in the 3/4 view (f13) — the known 2–3px crack fragment at the edge of the eye crops. Negligible at full-body scale, visible in the 3× zoomed crop.
- **Framing.** The puppet stays centered and fully in frame (head to boots) at all angles. The orbit is smooth and steady. No framing defects.
- **Spectral shapes (Nigi/Ara).** In the front view (f1) the blue spectral shape (left) and faint red shape (right) are visible on either side of the puppet. They appear/disappear as the view changes (they are part of the FRONT view pieces, so they only show in the front quadrant). Correct for the FRONT view.
- **VIEW switching by quadrant (verified):** f1–f12 FRONT, f13–f36 TQ, f37–f60 BACK, f61–f84 TQ, f85–f96 FRONT. Matches the orbit angles (3.75°/frame).

## 6. RENDER NOTES (honest)

- 96 frames rendered in 12-frame chunks (each a separate Blender invocation) after the single-process 96-frame render was OOM-killed at frame 10. Three chunk Blenders were also OOM-killed mid-chunk (frames 11–22, 23–34, 71–82 partial). Two runtime restarts killed the chunk runner mid-pass. The runner is idempotent (skips frames on disk); it was re-run until 96/96.
- Mixed source resolution: frames 1–10 are 640px, frames 11–96 are 512px. The first 10 frames (front angles, the face inspection) are the sharper ones. All upscaled to 1280 with lanczos for the video.
- Memory pressure: 4 concurrent Blenders from other lanes at times; MemAvailable as low as 1501MB. Renders were sequenced solo per chunk; no other lane's work was killed (NEVER-KILL-IN-PROGRESS).
- **NOT fixed in this lane:** the eye-on-dread layering (fix lane owns it), the topknot dreads, the cheek crack, the nose faintness. This turnaround shows the CURRENT v10 as-is, per the owner's order.

## 7. GATE VERDICT

- **The turnaround does its job:** it shows the v10 puppet from all angles, and it CONFIRMS the owner's diagnosis — the open eye sits on top of a dread (layering inverted, eyes 0.005 BU in front of the dreads). The nose is NOT misplaced (it is too faint). Tattoos, beard, and mouth are good and must not regress.
- **The video is a faithful inspection proof of the current v10.** It is NOT a show clip and NOT a fixed puppet.
- **Staged to branch `rig/quezada-puppet-v10` (PR #86) as an additional commit. Do NOT merge — the owner judges it first.**
