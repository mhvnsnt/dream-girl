# Dream Girl Studio Presets — the studio's language
Owner order 2026-11-13 ~21:17 CT: save the studio like a real studio would —
singers, producers, orchestration, engineering/mixing — as reusable presets
in the repo, so everything can be revisited, grown, and branched. A preset
is only listed READY if it was rendered and proven. Anything OPEN is marked
OPEN, never faked.

## Singers (the voices)
| Preset | Voice | Status | What it is |
|---|---|---|---|
| `singers/DG-Male-Singer-01-RAW/` | LIEE MM 2.8 (DiffSinger) | READY | Dry vocal, NO plugins/effects. Tenor (low tenor, baritone warmth). Range F3–F#4, median C4, tessitura A#3–E4. Full render + test phrase in folder. |
| `singers/DG-Male-Singer-01-MIXED/` | Same voice + full chain | READY | Avanna shaping + v2 mix chain + 3x vocal-up. Full mixed vocal + test phrase in folder. |
| `singers/DG-Female-Singer-01-RAW/` | TBD (different bank) | OPEN | The more-feminine voice, later. Bank not chosen. |
| `singers/DG-Female-Singer-01-MIXED/` | TBD | OPEN | Depends on the RAW twin. |
| (slots) | Male Singer 2 / 3 | OPEN | New male singers get their OWN RAW + MIXED folders. |

Naming: RAW = voice only, dry. MIXED = same voice WITH the chain on it.
The two always sit side by side so they can never be mixed up. The owner
hears the LIEE vocal as male — his ear rules over the voicebank label.
Never claim Avanna sang anything: she is the style reference, not the
voicebank. The official Avanna path (Vocaloid 5 + Avanna V3, official
Authorizer only) stays OPEN.

## Producers (the sound)
| Preset | Status | What it is |
|---|---|---|
| `producers/Dream-Girl-Producer-Pack-01/` | READY | The theme song's production identity — the series' main producer for now. 150 BPM, F minor, TV-size 99.6 s / 62 bars, deko + YAMEII × itsoktocry × neptune babii + dreamy pink Sailor Moon. Template (MIDI + stems + build script) in folder. |
| `producers/DG-Producer-Pack-02/` | OPEN | Second producer identity, later. |
| `producers/DG-Producer-Pack-03/` | OPEN | Third producer identity, later. |

## Orchestration (the instruments)
| File | Status | What it is |
|---|---|---|
| `orchestration/ORCHESTRATION.md` | READY | The instrument palette + per-section orchestration from `build_theme.py` (808s, detuned-saw pads, plucks, piano, arps, risers, impacts, sparkle, reverb). Real synthesis, no samples. |

## Engineering (the mix)
| Preset | Status | What it is |
|---|---|---|
| `engineering/DG-Vocal-Chain-v2/` | READY | Shaping + v2 mix chain (HP 150, mud cut, EQ 3k/5k/8k/12k, de-ess 6.5k, comp −18/3:1, chorus, delay 300 ms, Haas, limiter 0.89). |
| `engineering/DG-Vocal-Up-3x/` | READY | Vocal-forward 3x (gain +6 dB, parallel comp, presence +2 dB, sidechain duck). Current intro level. |
| `engineering/DG-Vocal-Up-2x/` | READY | Vocal-forward 2x, gentler (gain +4 dB, presence +1.5 dB). The middle level. |
| `engineering/DG-Loudnorm-House/` | READY | House spine −14 LUFS / −1 dBTP. Locked. |
| `engineering/DG-Fade-In-1Bar/` | READY | Vocal entrance fade, 1 bar (1.6 s @150 BPM), equal-power. |

## How to use
1. New song: start from Producer Pack 1 (template + structure + palette).
2. Render the vocal with a singer's RAW preset, then run its MIXED preset.
3. Mix with the engineering presets (chain → vocal-up → loudnorm; fade-in
   on entrances that hit too loud). Gate the same way every time (window
   RMS vs the beat, presence band, LUFS/true peak, tails).
4. Save the new song's renders + a short note on what branched.

## How to branch a new preset
- New singer: copy a RAW + MIXED folder pair, new voicebank, new proof
  renders (test phrase + full line). Flip to READY only when the renders
  exist in the folder.
- New producer: copy the Pack 1 folder structure, new reference blend /
  tempo / key / palette / personality, new proof track.
- Never overwrite a READY preset. Never list an OPEN preset as ready.
- Reference chain home (owner's 20-DSP doc):
  `show/production/tooling/music-wave/VOCAL-CHAIN-DIGITAL-FAIRY-YAMEII-DEKO-20DSP.md`.

## STANDING RULE — the data decides the voice, never the label
A voice's gender/range is decided by MEASURED pitch data, never by the
voicebank's label or the synthesizer's default. A Vocaloid/synth voicebank
labeled female can still produce male voices — the data decides, and the
data lives in the preset description.
- The mistake this fixes: the LIEE vocal was assumed female because the
  voicebank is labeled female-presenting. The owner heard male, the
  measurement proved tenor (EN F3–F#4, median C4, tessitura A#3–E4),
  and the assumption is now dead. Never assume again.
- Every singer preset carries its measured range in its description/
  metadata (right next to the voice itself) so anything reading the preset
  understands what it is working with BY DATA.
- New singer, new measurement: YIN pitch tracking on the raw vocal stem,
  same method as the VOCAL-RANGE report (`~/workspace/_dg-vocal-range-20261113/VOCAL-RANGE.md`).
  No range claim without a measurement.

## Provenance
- Built from: theme song v1 (branch `music/theme-song-v1`, commit 7dc5162)
  + v2 vocal (branch `music/theme-song-v2-vocal`, HEAD ab0d53e) + v2.1/v2.2
  vocal-up + fade-in. Workdirs: `~/workspace/_dreamgirl-theme-song-20261113/`,
  `~/workspace/_dreamgirl-theme-vocal-avanna-20261113/`,
  `~/workspace/_dreamgirl-theme-vocal-up-v21-20261113/`.
- This library lives on branch `music/studio-presets`. NO MERGE.
