# CHECKPOINT — CUT 111 ROUND 1 IMPROVEMENT (V2 → V2-fixed)
Lane: CUT 111 Round 1 (subagent), spawned by Quality Loop Run 116, 2026-11-15 ~06:40 CT.
Workdir: ~/workspace/_cut111-round1-20261115/
Stage target: ~/workspace/_panels-fill-20261114/repo/episodes/ep01/cut111-ozzie-poster/ on branch cuts/panels-fill. NO MERGE, no PR.
Resume point: v1 lane ~/workspace/_cut111-fill-20261115/ (CHECKPOINT.md + FRAME-MAP.md read); v1 commit a797626.
Owner has NOT approved CUT 111. Tier before: V2 (honest; self-grade V3 does NOT hold — V3 floor is 42+ dps). Target: V2-FIXED (same landing state as CUT 110 Round 1).

## GAPS (Quality Loop Run 116, measured)
1. C-beat poster cells (f289–312, plus late-B f240 area): poster changes image — spiky wild rainbow hair, hat detached/floating below chin, no tee/body — vs A/B poster (hat ON head, long straight rainbow hair, Ghostface tee, front face with wide eyes). Re-slot C-beat poster cells to match A/B poster. Touch ONLY the poster. Ozzie's snap on ones (f289–312, 0 identical pairs) and f289 hard cut (32.66% diff) stay EXACTLY as-is.
2. Re-frame final D cells so poster is FULLY in frame at f479 (last frame shows only a sliver of profile face at right edge). Money image = two faces facing each other (cf. f400). D push-in must not overshoot.
3. Fold in: clean tiny illegible pseudo-text bottom-right on f289 poster as part of C re-slot; check ~10px white strip on f400 left edge, trim if it recurs in D cells.
4. KEEP D profile poster (f313–f480): front→profile turn reads as poster turning to look at him — the beat, not a defect. Do NOT "fix" back to front.
5. NOT a redo item: doorway (K2/K3/K4 wide shots f193/f289/f313) reads as coherent wall element — leave it.

## KEEP (never regress)
- 12.50 unique/sec (250 unique), C beat on ones, flash pass (0 A-B-A strobe triples), walk/notice/snap/grin beats, likeness lock (deep-brown skin, durag, piercings, chain, black tee, cargo pants — skin never lightened), f215–217 eye-shift hold.
- OUT OF SCOPE: VOX-OZZIE (no voice ref exists; rustle stand-in stays). Cut stays held at V2-fixed pending voice ref or owner call.

## METHOD (v1 lane's proven notes)
- Crop by EVEN DIVISION, 12px inset (gutter detection FAILS on Ozzie's black clothing).
- Assembly: fit-within-1080 on black, 480-frame symlink sequence, ffmpeg libx264 CRF 18, -vsync cfr -r 24.
- Flash check with TRUE A-B-A test (diff_check.py).
- Generation: built-in only (Horde 1 attempt timed out in v1; Gemini 403 — do NOT chase). *_silent.mp4 is gitignored — do NOT force-add; SFX mp4 is the deliverable.

## SCOPE FINDING (own-eyes, grid-by-grid, ~06:55 CT — EXPANDS gap 1)
- The wrong poster is NOT confined to C + late-B. Grid views prove the SAME wrong poster (spiky wild rainbow hair, grey face, black cowboy hat detached/floating below the chin, no tee, tiny pseudo-text) in ALL of B2 (12/12), B3 (12/12), B4 (12/12), C1 (12/12), C2 (12/12) + K3-r2 key (f289).
- GOOD poster confirmed in B1 (12/12), A8 (9/9), K2-r2 (f193), K4-r2 (f313), D1–D7 profile poster (f313/f400/f459): hat ON head, long straight rainbow hair, Ghostface tee (front) / profile (D), no text.
- So the fix covers B2+B3+B4+C1+C2+K3-r2 = 59 drawings, f219–f312. Fixing only C + f240-area would leave the poster changing image mid-notice (good f193–217, wrong f219–288, fixed f289) — the same defect moved, not fixed. The brief's "late-B f240 area" is where the loop spotted it; the grid evidence is the full extent. Recorded here + will be in GATE-REPORT.
- METHOD: grid-level image edits (media.generate_image, canvas = v1 grid webp, ref = refs/poster-good-front.png), then re-crop by even division (same layouts as v1 crop_grids.py). TEST on B2 first (1 call), gate it, then batch the rest. Per-cell edits are the fallback if grid layout drifts.
- D7 reframe: REGENERATE D7 as a fresh grid (D7-r2) with framing pulled back so the poster is FULLY in frame at f479 (ref: refs/poster-good-profile.png / f400 two-faces money shot). 11 cells slotted f459–479, same slots as v1 D7.
- WHITE STRIP (gap 3, measured): near-white (~250) vertical band at the LEFT edge of 14 cells — C1 col 1 (f290/f294/f298, ~8px), D4 col 1 (f393/f399/f405, ~8px — f400's cell is D4-r3c1), D5 col 1 (f411/f417/f423/f429, ~10px), D6 col 1 (f435/f441/f447/f453, ~4px). Grid white panel border surviving the 12px inset. FIX: 12px trim on all four sides of EVERY PNG cell at assembly (CUT 110 R1 precedent was 14px; 12px clears the max 10px band), then re-measure to verify. Keys (webp, single images, no grid crop) NOT trimmed.
- [x] 06:40 CT — Lane start. Coordinator CHECKPOINT.md CUT 111 entry + Run 116 evaluation (~/memory/2026-11-15.md) read. Write test PASS (workdir created, .write-test landed). Disk 121G/150G (82%).
- [x] ~07:10 CT — GRID EDITS DONE + GATED. B2/B3/B4/C1/C2 grid edits + K3-r2 key edit all landed; posters now CORRECT in every panel (hat on, straight rainbow hair, Ghostface tee, chains, front face, no text). Eye-gated worst-drift cells (B4-r3c3 18.8%, C2-r1c1 14.2%, C1-r2c2 11.1%, B2-r3c3/r1c1): poses/expressions preserved, drift is re-render texture only. B3 edit kept exact size (1920x1280); B2/B4/C1 edits returned 1376x1824 (resized by backend) — re-cropped by even division at returned size, cells clean (no gutter slivers, no white strip introduced). Grid-edit method VERDICT: works; Ozzie-left drift 2.4–18.8% (texture), poster-right 12.5–25.2% (intended change).
- [x] ~07:15 CT — D7-r2 + D7-r3 FRESH GRIDS: both FAILED the framing bar — poster visibility varies by column (col 1–2 sliver, col 3 half, col 4 full) and BOTH added a ceiling lamp (BG break, instruction ignored). r2/r3 col-4 panels are the correct full-poster two-faces framing. D7-r2/r3 RETAINED as spares, not slotted whole.
- [x] ~07:18 CT — D7 REFRAME EDIT on v1 D7 grid: FAILED — rows 1/3 poster still sliver; r2c3 LOST OZZIE ENTIRELY (poster-only panel). Edit backend preserves framing too strongly to pull back. Retained as a failed edit, NOT slotted.
- [x] ~07:20 CT — D7 SETTLE PLAN (fallback, lamp-free): lamp-removal grid-edit on D7-r2 LANDED + GATED — lamp gone in all 12 panels (faint wall shading where it was), Ozzie/poster/expressions preserved. Slot plan: v1 D7 f459–f467 (5, sliver, unchanged) + r2-nolamp f469 r1c3 / f471 r2c3 / f473 r3c3 (half poster) + f475 r1c4 / f477 r2c4 / f479 r3c4 (FULL poster) — framing settles half×3 → full×3; end frame f479 = two faces, poster fully in frame. Expression step-back at f475 (smile→big grin) reads as the grin renewing on the reveal; disclosed.
- [x] Extract + own-eyes inspect v1 frames (f193/f215/f217/f240/f289/f313/f385/f387/f400/f479).
- [x] Re-crop no-lamp D7-r2 → cells-r1/d7-grin-end-nolamp/ (12 cells, 320x584); R1 framemap written + validated (250 unique, 480f, holds f215/f385, 12.50/sec; 65 substitutions: K3-r2 1 + B2/B3/B4/C1/C2 58 + D7 6); all sources resolve; timesheet.csv regenerated (250 rows).
- [ ] Assembly RUNNING (assemble_r1.py — 12px trim on PNG cells, rustle wav reused, CRF 18, -vsync cfr -r 24); then re-gate (ffprobe + diff_check + flash A-B-A + own-eyes frames + audio RMS); stage.
- [ ] Fix 1: C-beat poster re-slot (C1/C2 + late-B f240 area) — poster matches A/B, Ozzie snap untouched.
- [ ] Fix 2: final D cells re-frame — poster fully in frame at f479.
- [ ] Fix 3: f289 pseudo-text clean; f400 white strip check/trim.
- [ ] Re-assemble (silent + SFX), re-measure unique/sec, re-run flash test, re-verify audio placement, own-eyes re-gate.
- [ ] GATE-REPORT.md + DIFF-REPORT.md + SHA256SUMS; stage to cuts/panels-fill (same paths, new hashes — v1 mp4s SUPERSEDED), verify by API read-back (ls-remote + blob hashes). NO MERGE, no PR.
- [ ] Record redo in BOTH checkpoints (this file + coordinator checkpoint): round 1, gaps, lane id, tier V2 → V2-fixed.
