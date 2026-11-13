# GATE REPORT — MONTRAY SKATE v3 (final polish pass)

Clip: `proof/montray-skate-v3.mp4` — 288f / 12.00s / 24fps / 1280×1280 /
18,686,211 B / sha256
031bf9b2bc48ae7ff2bd25094f890a61bae9a7c4b39866a362a085657be1b6e7

v3 = the v1 key spine retimed with eased spacing + holds ≥12f + Natron satsuei
(grade + glow + FX speed-lines at the Beat C peak + grain). Assembled from the
288 satsuei-rendered frames (all full-PIL-load verified at 1280×1280 before
encode; ffmpeg -threads 2, crf 18, memory-light so the guardian Blender render
was never starved).

## 1. SAFETY — PASS both rules (check_flash.py, proof/montray-skate-v3-safety.json)
- General flashes 5 total, max 2/s (worst window 3.417–4.417s), longest run 0.0s
- Red flashes 0/s, peak saturated red 0.04% @f109
- WCAG 2.3.1 PASS + Japan PASS. Better margin than v1 (v1 was exactly at the
  3/s WCAG limit); same margin as v2 (2/s).

## 2. DPS — 13.92 measured from the decoded file
- 167 drawings / 12.00s = 13.92 dps (by construction from assemble_v3.py
  v3-plan.json; confirmed by measurement: 166 change boundaries at th 10.0,
  clean separation — hold-copy noise ≤0.07, only 13 diffs in the 3–15 band,
  smallest real change well above 15).
- Per beat (by construction): A 36 | B 36 | C 58 (71 keys − 13 redundant) |
  D 36 + 1 Beat C chain cell = 167.
- Below the 42+ V3 floor — structural: v3 is the v1 spine retimed, not a
  chain-rebuilt cut (only 1 valid inbetween chain found across all gaps).

## 3. SMOOTHNESS — measured (same OpenCV method as the parent watch)
- Mean diff 33.04 (pre-satsuei 36.77, v2 54.08, v1 38.54); median 42.82;
  max 92.16 (v2 105.33, v1 110.14).
- Calm <10: 42.2% (v2 11.3%, v1 38.3%) — the big win; >60: 20.9%
  (v2 50.4%, v1 33.1%).
- Per-second means: s0 42.3, s1 40.8, s2 23.2, s3 31.0, s4 30.1, s5 13.3,
  s6 50.6, s7 55.1, s8 32.1, s9 31.8, s10 29.9, s11 15.4. Calm seconds 5 + 11
  = the 12f end-of-beat holds. Worst seconds 6–7 = Beat C peak on ones, by
  design. The satsuei grade pulled the >60 share down from 33.1% (pre-satsuei)
  to 20.9%.

## 4. LIKENESS — PASS own-eyes (6 full-size gate frames, gate/full-v3/)
- f001 B&W bowl edge (board in hand, dreads, beard, chains, cargos);
  f096 B&W/pink ollie-setup crouch (dreads whipping back);
  f144 airborne peak (full color, dreads fanned, wave+star board, sunset);
  f216 wide orbit (bowl aerial, city skyline);
  f250 landing big grin (hero moment, dreads sideways, chains);
  f288 final very-wide close (bowl + skyline at sunset).
- All hold: dreads w/ lighter tips, full beard, two gold chains, black
  cargos, wave+star board (same board throughout), deep warm brown skin
  never lightened. No slimming.

## 5. MOVEMENT — PASS own-eyes
- 6 sampled frames = 6 different poses/positions. No held slides; holds are
  deliberate (≥12f end-of-beat, 4 total; max hold 12f+).
- No panel-flip jumpiness: one locked framing per beat, framing change =
  deliberate cut.

## DISCLOSED DEFECTS (carried, not hidden)
- beatc-g1-09 red/orange deck underside (1 frame, carried from v1 — the
  color fix was attempted twice and abandoned, recorded in the checkpoint).
- f288 closing pose reads as standing on the board at bowl center (v1 panel-12
  wobble note — acceptable as the closing pose).
- Beat C peak still carries the biggest jumps (s6–s7 means 50–55) — ones by
  design; the peak is the fastest part of the run.

## TIER (honest)
- **V2** — intro/transition/surrounding. Production dps 13.92 is below the
  42+ V3 floor; post is strong (satsuei grade + deflicker + FX, safety PASS
  with margin) and pre-production is locked. The owner judges smoothness vs
  dps when it lands — the smoothness numbers above (mean 33.04, calm 42.2%)
  are better than v1 (38.54 / 38.3%) and far better than v2 (54.08 / 11.3%).
- v1 stays the approved cut until the owner approves v3.
