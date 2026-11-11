# Dream Girl Voice Weights System

Owner order 2026-11-11 13:14 CT: "use a top level prosody having voice weights
system to give them anime voices that fit each character using ai voiceovers" +
"we should have the weights in terabox or GitHub or torbox."

## The decision

**Primary: Chatterbox (ResembleAI) — original 500M English, with Turbo (350M) and
Nano (110M) as variants of the same family.**

Why it wins for THIS show:

- **Prosody is a dial, not a hope.** Chatterbox is the only open model with a
  native emotion-`exaggeration` control (0.0 = flat, 1.0 = highly expressive;
  practical band 0.3–0.8, above 0.8 it destabilizes) plus `cfg_weight`
  (voice adherence vs. pacing). Anime expressiveness — shy Tammy at 0.35,
  red-rage Quezada at 0.75 — is one parameter, per line, per form.
- **Zero-shot cloning from ~10 s of reference audio.** No training run per
  character. A voice = base weights + one reference clip + prosody params.
  That is what "voice weights" means here: the per-character weight IS the
  reference clip (small, repo-storable); the base weights are upstream.
- **MIT top to bottom** — code AND weights, no non-commercial asterisk.
- **Already proven in-house.** Wizard Gang EP02's locked voices were rendered
  on this exact system: Narrator/Bill $aber N1, Static, Cipher, Sombra, Ashes,
  Onyx H1 temp (GH Actions run 38115843192). The render script, the reference
  discipline, and the owner-hears-and-approves gate already exist in
  mhvnsnt/wizard-gang-voice-pipe. We reuse them, we don't re-prove them.
- **Fits the owner's free compute.** Turbo runs on ~1 GB VRAM; Nano (110M) is
  CPU-capable at ~3x realtime on 8 cores — the local CPU floor on this VM.
  The original 500M runs on a Kaggle T4 (16 GB).

**Fallback: CosyVoice 2 (FunAudioLLM, 0.5B).** Inline emotion tags
(happy/sad/angry/surprised) that actually change delivery — the best
emotional delivery of the free field in one 2026 head-to-head — Apache-2.0
code. It needs ~8 GB VRAM, so it is a Kaggle-T4 route, not a local route.
If Chatterbox fails a character, CosyVoice 2 is the next attempt, not a
redesign.

## Comparison (researched 2026-11-11; sources in the table)

| System | Prosody control | Zero-shot clone | License (weights) | Runs here | Verdict |
|---|---|---|---|---|---|
| **Chatterbox (original/Turbo/Nano)** | exaggeration dial + cfg_weight; Turbo adds [laugh]/[sigh]/[cough] tags | Yes, ~10 s | **MIT** | Nano CPU; Turbo ~1 GB VRAM; original T4 | **PRIMARY — proven in-house (WG EP02)** |
| **CosyVoice 2 (0.5B)** | Inline emotion tags; instruction-driven style | Yes | Apache-2.0 code; weights per model card | ~8 GB VRAM (Kaggle T4) | **FALLBACK** |
| F5-TTS | Flow-matching naturalness; best English quality in one 2026 test | Yes, 5–15 s | Code MIT; **weights CC-BY-NC (non-commercial)** | ~4–12 GB VRAM | Not selected — license flag + unproven here |
| Fish Speech S2 | 15,000+ free-form emotion tags; near-human in Turing test | Yes, 10–30 s | **Community/research-only weights** | S2 Pro 35B-A3B — too big; S1-mini 0.5B | Not selected — license flag + size |
| IndexTTS / IndexTTS-2 | 8-dim emotion vector; best MOS in its own paper (prosody 3.79, timbre 4.20) | Yes | Custom bilibili license | ~8 GB VRAM | Not selected — license + unproven here |
| Coqui XTTS v2 | Speaker conditioning; older, stable | Yes | **Non-commercial (prototype-only)** — prior checkpoint | ~4 GB VRAM | Not selected — license |
| RVC | Voice conversion (timbre layer on top of a base TTS) | Needs a trained voice model per voice | Varies by model | GPU | Not a standalone system — optional post layer on top of Chatterbox if a character's timbre needs shaping |
| Piper (en_US-lessac-medium) | None — fixed voice | No | Apache-2.0 | CPU, instant | **Smoke-test backend only** (pipeline proof, never a fitted voice) |
| ElevenLabs | Best-in-class hosted voices | Yes | Paid service | API | Not selected — paid; free-weights rule |

Sources: IndexTTS paper (arXiv:2502.05512) MOS/WER tables; rarebuildsoftware.com
"Best Open-Source Voice Cloning Models 2026 — 6 Tested"; builderai.tools
"Best Open-Weight TTS Models in 2026"; ResembleAI Chatterbox repo + model cards;
in-house records (wizard-gang-voice-pipe, VOICE-REGISTRY.md, Onyx canon doc).

## Architecture

```
text + character id
  -> voice_profiles.json        (design target + prosody params per character)
  -> refs/<character>-ref.wav   (the per-character weight: 5-15 s reference clip)
  -> Chatterbox base weights    (ResembleAI/chatterbox [+ nano/turbo] on HF)
  -> voiceover.py               (chunking, exaggeration/cfg_weight, WAV out)
  -> owner listens -> APPROVED / redo (a voice is only "fitted" when he says so)
```

## Weights storage (owner: TeraBox / GitHub / TorBox)

Per the ONE-STORE RULE, a weight counts as stored only when it is 100%
hash-verified on its store AND pull-back is proven (downloaded back and
re-verified). The registry (`production/agent-studio/voices/weights_registry.json`)
is the record; the repo holds the registry, not multi-GB weights in git.

| Weight | Store | Status 2026-11-11 |
|---|---|---|
| Chatterbox original (ResembleAI/chatterbox @ 5bb1f6ee) | Hugging Face (upstream) -> GitHub Release mirror `voice-weights-chatterbox-v1` | Mirror: download in progress at build time; registry updated when verified |
| Chatterbox Nano (ResembleAI/chatterbox-nano @ 71ccd1d0) | Hugging Face (upstream) -> same Release | Same as above |
| Chatterbox Turbo (ResembleAI/chatterbox-turbo @ 749d1c1a) | Hugging Face (upstream) | Not mirrored — speed variant, mirror on demand |
| Per-character reference clips | `production/agent-studio/voices/refs/` in the repo (small files, like WG `refs/`) | ALL 8 MISSING at build time — see refs/README.md |
| TorBox | — | API key DEAD (403, Google-sign-in account) — TorBox is BLOCKED unless a working route appears. Recorded, not claimed. |
| TeraBox | — | Browser-only upload — no route from this environment. Recorded, not claimed. |

## Render routes (in order)

1. **Local CPU floor — Chatterbox Nano** (`voiceover.py`, variant nano). The
   only route that renders on this VM without a GPU. 4 cores / ~1.5 GB free RAM
   is tight; Nano is the one variant small enough to attempt. One real attempt
   per render; OOM is recorded, not retried in a loop.
2. **Kaggle T4** — Chatterbox original/Turbo on the owner's Kaggle GPU
   (30 hrs/week; quota state checked at render time; GPU-tier cron
   Fri 2026-11-13 18:30 CST). Kernel pattern follows the mguide GPU tier.
3. **GitHub Actions** — `voice-render.yml` (mirrored from WG's proven
   workflow). **BLOCKED until Dec 1: Actions minutes are exhausted** (owner's
   call on any billing change). The file is landed so the route is ready.
4. **Piper smoke test** — proves script -> audio plumbing only. Never a voice.

## Per-character status (2026-11-11)

Profiles exist for all 8 cast in `voice_profiles.json` (design targets from
CAST.md + BIBLE.md + agent-studio character specs only — no acoustic fact
about any real person is claimed). **Reference clips: 0/8 held.** Until a
reference exists, a character has a profile, not a voice. Proof lines are
queued in `render-queue.json` (Tammy first, then Janae).

Voice design highlights: Tammy 0.35 (shy, narrow emotion range); Janae 0.55
(outgoing, singer's bounce); FreakyT 0.60 (rapper swagger); Quezada dual
presets (blue calm 0.35 / red intense 0.75, same voice); Ozzie one voice,
three form presets (base 0.45 / BEAUWAY 0.65 / DEADBEAU 0.30); Montray 0.55;
Boochie 0.60 (sly schemer, sincere gear at 0.40); Terico 0.50 (polished, dry).

## Consent + hard rules

- The owner secures permission from every real person himself. When he says a
  reference is cleared, it is cleared — never re-ask, never make him prove it.
- **Never clone a celebrity voice.** Enzo Amore, Lio Rush, Damian Priest,
  Shotzi Blackheart, Keiji Mutoh are style references for OTHER shows' characters,
  not voice donors for Dream Girl. Bill $aber voices Wizard Gang's Narrator/Ashes,
  not Dream Girl.
- Stand-in donors are CC0 / public-dataset speakers, named in the profile,
  clearly labeled stand-ins. The Onyx precedent (CREMA-D actor 1073) is the
  template: same method, different donor speaker per character.
- Chatterbox outputs carry ResembleAI's PerTh watermark (survives MP3
  compression). That is a feature for this show: synthetic voices stay
  identifiable as synthetic.
- **Owner-hears-it gate.** No voice is "fitted", "locked", or "canon" until the
  owner hears a sample and says so — one character at a time, like the WG
  voice registry (locked voices are never overwritten; a new take is a new file).

## Inventory (what already existed — found 2026-11-11)

- Chatterbox proven in-house (WG EP02 locked voices; render script +
  GH Actions workflow in mhvnsnt/wizard-gang-voice-pipe).
- Bill $aber reference: billsaber-ref.wav (720,078 B) in WG repo refs/ —
  Wizard Gang ONLY.
- Onyx temp voice: CREMA-D actor 1073 donor, Chatterbox ex 0.35, GH Actions
  run 38115843192 — the donor method template.
- Theory voice checks: theory-voice-check-1.m4a (1,034,649 B),
  theory-voice-check-2.m4a (1,248,300 B) — Wizard Gang Theory, precedent only.
- William Carlin podcast ref (aaron-ruben-ref.m4a, 614,194 B) — Wizard Gang
  Aaron Ruben, precedent only.
- Piper en_US-lessac-medium.onnx (63,201,294 B) local — smoke backend only.
- voice-clone-work/ (old Chatterbox weights + Bill $aber workdir): GONE
  (swept); HF cache 1.7 MB — NO Chatterbox weights were on disk at build time.
- XTTS v2: prototype-only license. ElevenLabs: paid service, not used.

## Files

- `docs/production/VOICE-WEIGHTS-SYSTEM.md` — this doc
- `production/agent-studio/voices/voice_profiles.json` — 8 character profiles
- `production/agent-studio/voices/voice_profiles.schema.json` — schema
- `production/agent-studio/voices/validate_profiles.py` — stdlib-only validator
- `production/agent-studio/voices/voiceover.py` — the runner
- `production/agent-studio/voices/weights_registry.json` — weights + stores
- `production/agent-studio/voices/voice-render.yml` — GH Actions render workflow
- `production/agent-studio/voices/render-queue.json` — proof queue (Tammy first)
- `production/agent-studio/voices/refs/README.md` — reference policy + status
- `production/agent-studio/voices/requirements.txt` — chatterbox-tts + torch
