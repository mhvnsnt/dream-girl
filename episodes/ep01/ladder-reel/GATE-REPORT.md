# LADDER REEL — GATE REPORT (6A, 2026-11-15 ~05:00 CT)

## Verdict: GATE FAIL (honest, measured — tooling proof, not a passing deliverable)

The reel is a TOOLING PROOF. It does NOT pass the delivery gate and must not go
to the owner as a passing deliverable. What it proves: the v4 composite template,
the chunked L3 finish, the timing checker, and the safety check all work on real
staged layers. What blocks a pass is named below, with exact routes.

## Deliverable

- `dreamgirl_ep01_ladder_reel.mp4` — 1920x1080, 24fps, 444f, 18.500s,
  sha256 `7aefd1b1fc339cc7a11cd588f6584fc12e69e56e91b8a282cd29c45b4af7d29d`
  (lives in /var/tmp/reel-asm/; symlink in reel/ — home quota exceeded).
- L3 beat: `dreamgirl_ep01_ladder_L3.mp4`, 144f, 6.000s,
  sha256 `080377929762bb1b55f64a57d0743236362e66a929360f9394b57953c5472caa`.
- 48fps experiment: `beat3-48fps.mp4`, 48fps, 288f, frame duplication only,
  sha256 `d8697f6d0a4ae1628cac817e3df86c2bc334049c2b71701f5fc585cbad9d4ade`.

## Measurements

- Timing checker, full reel: HEADLINE 7.73 effective dps (143 spans / 18.5s),
  BELOW BAR vs scene floor 12.0/sec. Per beat: L1 0.333, L2 11.667,
  L3 13.167 (body 12.0 — the only beat at floor), L4 1.25, L5 9.2 dps.
  Frame-map: body 81 unique / 444f; layer-summed drawings mean 6.125/s,
  max 12/s (windows 6–11 at 12/s). Longest hold 74f from f1.
- §0.6: FAIL — L4-V4-mouth-ooze is an UNMARKED SUB-V4 BEAT. L4 measures as a
  technique rung (1.25 dps), not the V4 action beat the design doc calls it.
- A/B push-flag test: A 3.0269 (LARGE) vs B 0.0000 (TINY) — chunking valid.
  L3 chunks 63/63 rc=0; f81 re-rendered alone after a corrupt OOM-kill write.
- Safety: check_flash.py PASS (WCAG 2.3.1 PASS, Japan broadcast PASS,
  0 red flashes).
- Delivery gate (delivery_gate.py v1-dg): 14 checks, 11 pass, 3 violations —
  (1) timing-at-register-floor 7.73 vs 12.0; (2) audit-checklist-readable:
  QC-AUDIT-CHECKLIST.json DOES NOT EXIST in dream-girl
  (docs/production/tooling/) — the gate's own checklist file is missing, a
  tooling gap, not a reel defect; (3) likeness-run-complete: no COMPLETE
  likeness run exists for this reel. Gate record: reel.gate.json.
- Own-eyes gates: L1 f10 PASS, L2 f36 PASS, L4 f48 PASS (tooling proof),
  L5 f25/f42/f60 PASS, L3 sequence advances (f82→f88 mean|diff| 21.93).

## What blocks a pass (exact routes)

1. DESIGN DECISION (parent/design lane): L4 §0.6 FAIL — mark L4 as a
   ladder-rung technique beat with reason, or re-cut L4 to 12dps.
2. TOOLING GAP: QC-AUDIT-CHECKLIST.json missing from dream-girl — the
   delivery gate cannot run its audit check until the checklist lands.
3. LIKENESS: no COMPLETE likeness run for the reel (needs verify_proof.py
   --likeness + comparison sheet; verify_proof.py does not exist in
   dream-girl yet).
4. HEADLINE: full-reel 7.73 dps is below the 12 scene floor by design (ladder
   rungs included); a scene-register pass needs every beat at floor, which
   this ladder deliberately does not do — per-beat numbers are the read.
5. STAGE 6A to branch tools/production-line-v4 under episodes/ep01/ladder-reel/,
   NO MERGE (media lives in /var/tmp — upload from there via gh api).
6. 6B CUT 001R proof still owed (see CHECKPOINT.md — Blender path fix +
   /var/tmp relocation required; home quota exceeded).
