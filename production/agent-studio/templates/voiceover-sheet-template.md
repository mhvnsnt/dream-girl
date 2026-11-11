# VOICEOVER SHEET TEMPLATE — Dream Girl
<!-- Deep-wire 2026-11-11. Gap-audit §17: no voiceover sheet template
existed — this repo's side of the voice system. The sound + voice director
owns this sheet (production/agent-studio/roles/sound_voice_director.yaml).
This sheet FEEDS the voice-weights system; it does not replace it.
Voices: docs/production/VOICE-WEIGHTS-SYSTEM.md (Chatterbox primary, one
voice per character). Rendering: production/agent-studio/voices/voiceover.py
(owned by the voice-weights lane). Clips are built SILENT; voices are laid
in post. No voice is "fitted" until the owner hears a sample and says so. -->

## Header
- Episode / Part / Cut: EP__ / EP__-P__ / CUT ___
- Sheet file: `episodes/ep01/voiceover/ep01_p1_cut___vo_v1.md`
- Script source: `episodes/ep01/script/ep01-p1.md` (lines are quoted from the locked script — never invented here)
- Status: DRAFT / QUEUED / RENDERED / OWNER-HEARD

## Rows (one per line; copy the VOX slot exactly from voices/voice_profiles.json)
| # | Line (exact script text) | Character | VOX voice-profile slot (id) | Form preset (if any) | Prosody / emotion direction (exaggeration, cfg_weight, variant) | Take / audio file | Sample status | Owner sample verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | | tammy | tammy | — | ex 0.35, cfg 0.5, original — shy, narrow range | | profile-only / queued / rendered | not heard / APPROVED / redo |
| 2 | | janae | janae | — | ex 0.55, cfg 0.5, original — outgoing, singer's bounce | | | |

## VOX slot reference (from voices/voice_profiles.json — do not re-decide here)
| Character | Profile id | Default prosody | Form presets | Reference clip |
|---|---|---|---|---|
| Tammy Fudo | tammy | ex 0.35, cfg 0.5 | — | MISSING (0/8 held at wiring time) |
| Janae Vanenburg II | janae | ex 0.55, cfg 0.5 | — | MISSING |
| FREAKYT | freakyt | ex 0.60, cfg 0.5 | — | MISSING |
| Quezada Christopher | quezada | ex 0.35, cfg 0.5 | blue_calm ex 0.35 / red_intense ex 0.75 (same voice) | MISSING |
| Ozzie Blackheart | ozzie | ex 0.45, cfg 0.5 | base 0.45 / BEAUWAY 0.65 / DEADBEAU 0.30, cfg 0.7 (one voice) | MISSING |
| Montray Brooks | montray | ex 0.55, cfg 0.5 | — | MISSING |
| Boochie Boo | boochie | ex 0.60, cfg 0.5 (sincere gear 0.40) | — | MISSING |
| Terico Vega | terico | ex 0.50, cfg 0.5 (punchlines 0.60) | — | MISSING |

## Rules
- A row whose character has no reference clip is "profile-only" — no render claim, no fitted claim.
- Prosody direction comes from the profile + the line's emotion; per-line overrides are noted in the row, never baked into the profile.
- Owner sample verdict is HIS words, quoted. A voice is only "fitted" when he hears a sample and says so — one character at a time.
- Never clone a celebrity voice. Script dialogue is character dialogue; the system voices characters, never the owner.
- Lip-sync handoff: the voice-weights lane delivers timed audio (+ phoneme/timing data if its system produces it); the puppet consumes it via the mouth-library driver (docs/RIG-SYSTEM.md). If no timing data arrives, record that gap here — never invent timings.
- Render queue: production/agent-studio/voices/render-queue.json (Tammy first).
