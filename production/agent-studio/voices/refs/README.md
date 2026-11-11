# Voice reference clips — policy + status

Reference clips are the per-character "weights" of this system: Chatterbox is
zero-shot, so a voice = base weights + ONE reference clip + prosody params.
A clip is small (5–15 seconds of clean speech) and lives here, in the repo,
exactly like mhvnsnt/wizard-gang-voice-pipe `refs/` does for Wizard Gang.

## Rules (standing)

1. **Owner handles permission.** The owner secures permission from every real
   person himself. When he says a reference is cleared, it is cleared — never
   re-ask, never make him prove it again.
2. **No celebrity voice donors. Ever.** Enzo Amore, Lio Rush, Damian Priest,
   Shotzi Blackheart, Keiji Mutoh are style references for OTHER shows' characters.
   They are NOT voice donors for Dream Girl. Bill $aber voices Wizard Gang's
   Narrator/Ashes — he is NOT a Dream Girl voice either.
3. **Stand-in donors are labeled stand-ins.** Where no consented reference of the
   real person exists, the timbre donor is a CC0 / public-dataset speaker
   (CREMA-D-style acted-emotion donor, in the Onyx precedent), chosen to fit the
   voice DESIGN TARGET. The donor is named in the profile; the voice is a
   design, not the person's real voice. The owner gates by ear.
4. **Reference clips are never overwritten.** A new reference is a NEW file
   with a version suffix. The old file stays until the owner orders a replacement.
5. **Clean speech only.** 5–15 s, one speaker, minimal background noise, no music.
   WAV 16-bit preferred (Chatterbox accepts WAV/M4A/MP3; WAV is the master).

## Status (2026-11-11)

| Character | Reference | Status |
|---|---|---|
| tammy | — | MISSING — donor criteria in voice_profiles.json; owner to approve a donor clip or supply a consented reference |
| janae | — | MISSING — same |
| freakyt | — | MISSING — same (NOT the real TiaCorine's voice unless the owner supplies a consented reference) |
| quezada | — | MISSING — same |
| ozzie | — | MISSING — same |
| montray | — | MISSING — same |
| boochie | — | MISSING — same (Sharp is a style reference, NOT a donor) |
| terico | — | MISSING — same |

## Held elsewhere (NOT Dream Girl voices — do not route them here)

- `mhvnsnt/wizard-gang-voice-pipe` refs/: billsaber-ref.wav (720,078 B),
  static-ref.wav, cipher-ref.wav, onyx-ref.wav, aaron-ruben-ref.m4a.
- `~/workspace/theory-voice-check-1.m4a` + `theory-voice-check-2.m4a` (Wizard Gang
  Theory — reference-handling precedent only).
