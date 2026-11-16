# DEEP STUDY v2 — Ellisar "NOT ENOUGH" (measured from ref-not-enough.wav itself)
Redo of the Dark Feminine song. Owner order 2026-11-15: study the songs IN FULL, IN DEPTH — the v1 study described the reference; this one MEASURES it, and measures our v1 beat the same way, so the rebuild has numbers, not guesses.
Method: numpy/scipy + ffmpeg. No librosa on this box. Script: analyze_ref_v2.py (JSON: analyze_ref_v2.json). Vocal range: measure_voice.py (YIN) on a 200–4000 Hz band-passed 44.1 kHz mono copy (/tmp/ref-vocal-band-44k.wav — intermediate, disposable).
Reference: ref-not-enough.wav, 48 kHz stereo, 187.2 s. Our beat: dream-girl-dark-feminine-beat-RAW.wav, 179.25 s.

## 0. HONESTY NOTES — what is solid, what is not
- SOLID: band shares (total-energy, corrected — see below), section RMS, bassline notes + sub levels, Ellisar verse vocal range, stereo widths, sidechain ratio, overall RMS gap.
- CORRECTED: the first band-share run divided by bin count, which biased everything toward the narrow sub band (it printed "ref chorus 94% sub" — WRONG). The corrected total-energy shares are the ones in §2. The biased run is superseded, not deleted (analyze_ref_v2.json still holds it — do not quote those shares).
- INCONCLUSIVE: drum pattern on the reference — the onset detector cannot separate the kick from the loud bass in the kick band (noisy per-bar counts, low on-beat rate). The v1 claim "four-on-the-floor" is UNVERIFIED by this run, not confirmed. Our beat IS four-on-the-floor by construction (64/64 on-beat, clean).
- INCONCLUSIVE: key by chroma — top candidate A# minor (0.715), biased by the bass-heavy mix. External sources (tunebat/songdata) say Ab major; the bassline notes are mostly consistent with Ab major / F minor. Ab major STANDS.
- LOUDNESS: ffmpeg loudnorm JSON parse failed for both files — no LUFS numbers. RMS comparison (§2) is used instead.
- CHORUS VOCAL: YIN on the chorus window is less reliable than the verse (only 2.5 s voiced, bass harmonics contaminate — 44.7% below C4 is bass, not her voice). The verse window (7.4 s voiced, 94% C4–C5) is the clean read. The chorus median (C4) agrees with the verse (C#4), so the core range C4–D4 is trusted.

## 1. TEMPO + KEY — confirmed
- Tempo: spectral-flux autocorr top = 100–101 BPM (the 2/3-time alias) + a 153.5–154 cluster. Consistent with 150 BPM (v1 + tunebat/songdata). 150 BPM STANDS.
- Key: Ab major STANDS (external sources; chroma inconclusive, see §0).

## 2. THE SPECTRAL BALANCE GAP — the core finding (total-energy band shares + time-domain RMS)
Bands: sub 20–120 Hz, low 120–500, mid 500–2000, pres 2–6 kHz, air 6–16 kHz.

| Section | REF share (sub/low/mid/pres/air) | REF RMS | BEAT share | BEAT RMS |
|---|---|---|---|---|
| intro | 33/25/30/11/2 | 0.128 | 90/7/0/0/3 | 0.117 |
| verse | 26/32/31/10/1 | 0.202 | 90/7/0/1/2 | 0.273 |
| chorus | 76/15/6/2/1 | 0.446 | 87/7/2/1/3 | 0.279 |
| bridge | 33/25/28/12/2 | 0.181 | 90/9/0/0/1 | 0.146 |
| final | 58/15/15/6/5 | 0.424 | 87/7/2/1/3 | 0.279 |

What this means:
- **Our beat has NO midrange instruments.** Mid 0–2% in every section vs the reference verse 31% / chorus 6% / bridge 28%. The beat is sub-bass + kick + hats only — no pads, no leads, no chords audible in the mids. This is exactly what the owner heard: "these instruments you're using are really weak." There are no instruments in the mids to be weak — they are ABSENT.
- **Our beat has no section dynamics.** Chorus RMS 0.279 ≈ verse 0.273 — the same loop at the same level everywhere. The reference lifts 2.2x from verse (0.202) to chorus (0.446), and 3.5x from intro (0.128) to chorus. The reference breathes; ours is a flat loop.
- **Our bass is wrong both ways.** In the chorus our sub is too quiet (beat sub RMS ~0.25 vs ref ~0.4–0.53); in the verse our sub is too dominant (90% of the energy vs ref 26% — the ref verse bass sits BACK and the instruments come forward).
- **Our beat is the same loop repeated.** Verse1, verse2, chorus1, chorus2, final: identical shares and RMS. The reference changes every section.

## 3. THE BASS — measured, per beat (0.4 s at 150 BPM)
- REF chorus1 bassline (per beat): G1 – G#1 – A#1 – G#1 – D#1 – D#1 – E1 – C1, then repeats with a C#1 variation — an 8-beat (2-bar) MOVING pattern, 8 different notes, octave shifts at the chorus entry (D#2/C#2/C2/G2/G#2), brief drop-out gaps. Sub RMS 0.40–0.53, loud and consistent.
- REF verse1 bassline: much quieter (sub RMS 0.11–0.18, 3–4x below the chorus) — the bass sits back in the verse.
- BEAT chorus1 bassline: G#1×4 – F2×4 – C#2×4 – D#2×4, repeating EXACTLY, sub RMS 0.23–0.28 constant. A static 4-note loop, no variation, no octave movement, no gaps, at about HALF the reference's chorus sub level.
- Rebuild target: a moving 8-beat bassline (not a 4-note loop), chorus sub RMS ~0.45, verse sub ~0.15 (3x lift into the chorus), octave movement and rhythmic gaps like the reference. Same key family (Ab major / F minor), NEW notes — never copy the reference bassline.

## 4. DRUMS — inconclusive on the reference (stated plainly)
- Onset detection in the kick/snare/hat bands is unreliable on the reference mix (bass swamps the kick band; per-bar counts noisy). Four-on-the-floor is NOT confirmed by this run. The v1 study's claim stands unverified.
- Our beat: clean four-on-the-floor by construction (kick 64/64 on-beat, hats 16/bar every bar). The hats are metronomic — the reference's hats are NOT 16/bar in every bar (the detector is noisy, but the pattern is clearly not a flat 16ths grid).
- Rebuild: keep the 150 BPM drive, but do NOT assume flat 16th hats everywhere — vary the hat pattern by section, and give the kick/snare room (the reference's drums sit UNDER the bass and vocal, not on top of them).

## 5. ELLISAR'S VOCAL RANGE — MEASURED (YIN, vocal band 200–4000 Hz)
- VERSE (10–30 s): median C#4 (281 Hz). Middle 50%: C#4–D4. Most-sung: C#4, D4, C4, D#4, E4. 94% of voiced frames in C4–C5. Voiced 7.4 s. Clean read.
- CHORUS (40–60 s): median C4 (265 Hz). Middle 50%: B3–C#4. Most-sung: C#4, C4, A#3, B3, D4. Voiced only 2.5 s (bass contamination — see §0).
- **She sings around C4–D4 (260–294 Hz).** That is essentially the SAME range as the theme song's vocal (tenor, mostly ~C4) — the range the owner loves.
- Our v1: Hanami rendered median B4 (498 Hz) — nearly DOUBLE her frequency. Our chorus topline peaked at Ab5 (830 Hz), up to an octave above where she sings. THAT is the chipmunk. The v1 topline (verses C4–Ab4, chorus Eb4–Ab5) was written an octave too high in the chorus.
- **V2 vocal target: core C4–D4, chorus peaks no higher than F4–G4.** The topline must come DOWN about an octave in the chorus. Voice: Hanami unless a lower bank tests better — the range fix is in the NOTES, not just the bank.

## 6. MIX — measured
- Overall level: REF RMS 0.374 vs BEAT RMS 0.261 (same decode) — the reference is ~3 dB louder/denser. Our beat is quieter AND emptier (no mids).
- Stereo: REF chorus corr L/R 0.955, side/mid 0.151 (narrow, centered — the loud chorus is mono-ish, bass and vocal centered). REF verse corr 0.679, side/mid 0.437 (wider — the verse opens up). V2 target: narrow/centered chorus, wider verse.
- Sidechain: REF sub RMS before vs after kick onsets ratio 1.006 — NO ducking. The bass does not pump under the kick. Do NOT add sidechain pumping; the reference doesn't have it.
- Vocal up front: the vocal sits on top of the bass in the reference (median centroid 1696–2057 Hz in the vocal band — present, not buried). V2 mix must keep the vocal on top (owner's 23:13 direction still stands: intro vocal ≥ theme level).

## 7. REBUILD TARGETS (v2 — concrete numbers, no guesses)
1. **Midrange instruments, present in every section except the loudest chorus moments.** Verse mid ~30%, low-mid ~30% (keys/pads/chords — NEW sounds, not the reference's). Chorus mid ≥6% (vocal + instruments still audible over the bass).
2. **Section dynamics.** Intro RMS ~0.13 → verse ~0.20 → chorus ~0.45 (2.2x verse, 3.5x intro). Bridge dips to ~0.18. Final chorus ends on the peak, hard stop.
3. **Bass: moving 8-beat line, chorus sub RMS ~0.45, verse sub ~0.15.** Not a 4-note loop. Octave movement + gaps.
4. **Vocal: core C4–D4, peaks ≤F4–G4.** EN words split per syllable (fixes the illegibility). JP romaji as v1.
5. **Drums: 150 BPM drive, hat pattern varies by section** (not flat 16ths everywhere). Kick/snare under the bass and vocal.
6. **Mix: narrow centered chorus, wider verse; no sidechain pumping; vocal on top; house spine -14 LUFS / -1 dBTP.**
7. **Overall: denser and louder than v1** (ref RMS 0.374 is the bar for density, not a mastering target).

## 8. WHAT v1 GOT WRONG — mapped to the owner's words
- "instruments really weak" → the beat has NO midrange instruments (mid 0–2% vs ref 31% verse). They weren't weak — they were absent.
- "not the same type of bass" → static 4-note loop at half level vs a moving 8-beat line at 2x level, with no verse/chorus lift.
- "chipmunk on crack" → vocal median B4 vs Ellisar's C#4 — nearly an octave too high; chorus topline peaked at Ab5.
- "not legible" → EN words repeated whole per note (no syllabic marks) — known defect, fix in v2 JSON.
- "not mixed" → flat loop, no dynamics, no section contrast, quieter and emptier than the reference.
- "guesswork" → the v1 study measured tempo/key/RMS but never the bass sound, the spectral balance, the drum pattern, or her actual vocal range. This study measures all of them.
