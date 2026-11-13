# Dream Girl — SFX Seed Library: SOURCE.md
Workdir: `~/workspace/_anime-studio-stack-20261112/sound/sfx/`
Seeded: 2026-11-12/13 by the SOUND STACK lane. 16 files, 547,674,298 B (~522 MiB),
every file verified with ffprobe (valid PCM WAV, durations below).

## License — read before shipping anything
**Sonniss GDC bundle licence, version 2.0, effective 27 August 2026**
(read at https://sonniss.com/gdc-bundle-license/ on download day):
- Royalty-free, commercial use, unlimited projects for life, **no attribution required**.
- You MAY edit the sounds and ship them synchronised inside finished work (the show).
- You may NOT sell or give away the sounds as sounds — including edited versions
  inside a sample pack, asset pack, or template.
- You may NOT use the sounds to train an AI/ML model.
- These files are samples from the vendors' full paid libraries; the bundle licence
  is NOT CC0 and NOT public domain. Keep this file next to the library.

## Where the files came from
- Official source: Sonniss GDC Game Audio Bundle, https://gdc.sonniss.com/
  (2026 bundle: 7.47 GB, 347+ files, five zips; back catalogue 2015–2024, 200 GB+).
- **Download route used:** the community mirror https://gamesounds.xyz/
  (Directory Lister mirror of the GDC bundles 2015–2023), bundle
  "Sonniss.com - GDC 2021-2023 - Game Audio Bundle", harvested with
  `sfx/harvest.sh` (re-runnable; skips files already present).
- **Why the mirror:** the official gdc.sonniss.com page is a JS app — its raw HTML
  (13 KB) contains no direct .zip/.wav URLs, so curl cannot download from it.
  The official page needs a browser lane (click the Download buttons) or the
  Google Drive mirror it links. The mirror files are the vendors' own WAVs,
  byte-identical to the bundle contents per Sonniss ("straight from the source").
- Every file below keeps its original vendor filename (URL-decoding only).

## The files (all ffprobe-verified 2026-11-12)

### foley/ — Sonic Bat "Videogame Foley Essentials Vol. I" + SmartSoundFX "Everyday Life 01"
| File | Size | Dur | Format | Dream Girl use |
|---|---|---|---|---|
| `SBvfe1_Jiggling Belt Buckle 004.wav` | 1,067,396 | 1.39 s | 192 kHz 32-bit float mono | **Janae's belt buckle** — chain/buckle jiggle (CUT 000B) |
| `SBvfe1_Door Handle D 002.wav` | 726,120 | 0.94 s | 192 kHz 32-bit float mono | Door handle, Tammy's room / school doors |
| `BOTTLE Glass Open Scratch 01.wav` | 779,926 | 2.32 s | 48 kHz 24-bit stereo | Glass/prop handling |
| `SHELVE Open Close Soft 01.wav` | 883,180 | 2.67 s | 48 kHz 24-bit stereo | Shelf/diary-box open-close |

### foley-footsteps/ — RYK-Sounds "Footstep"
| File | Size | Dur | Format | Dream Girl use |
|---|---|---|---|---|
| `wooden floor 1 loop.wav` | 549,364 | 2.07 s | 44.1 kHz 24-bit stereo | School floor footsteps (loop) |
| `grass 3 single step 3.wav` | 217,432 | 0.82 s | 44.1 kHz 24-bit stereo | Outdoor steps |
| `mud 1 loop.wav` | 818,722 | 3.09 s | 44.1 kHz 24-bit stereo | Wet-ground steps (loop) |
| `snow 7 single step 2.wav` | 238,762 | 0.90 s | 44.1 kHz 24-bit stereo | Winter/crunch steps |

### foley-everyday/ — SmartSoundFX "Everyday Life 01"
| File | Size | Dur | Format | Dream Girl use |
|---|---|---|---|---|
| `LADDER Metal Small Rattle.wav` | 1,617,722 | 5.23 s | 48 kHz 24-bit stereo | Metal rattle (chain-adjacent, Ozzie) |
| `TOILET Flush 01.wav` | 1,674,402 | 5.42 s | 48 kHz 24-bit stereo | Bathroom ambience detail |

### ambience-school/ — West Wolf "Quiet School Ambiences"
| File | Size | Dur | Format | Dream Girl use |
|---|---|---|---|---|
| `AMBRoom_School Classroom - Room Tone - SCR01, School Classroom, Summer Vacation, Quiet, Empty, Lights Off, Afternoon_WWA_QSRT_Neumann KM184_ORTF.wav` | 193,594,280 | 336.0 s | 96 kHz 24-bit stereo | **Tammy's classroom — the quiet room tone** (long bed, trim to cue) |
| `AMBRoom_School Corridor - Room Tone - SC07, School Corridor, Summer Vacation, Distant Voices, Busy Street, Afternoon_WWA_QSRT_Usi Pro_AB.wav` | 110,649,868 | 192.0 s | 96 kHz 24-bit stereo | School hallway murmur + distant street |
| `DOORWood_School Classroom-Door-CD03, Old Wooden Door, Squeaky, Opening, Closing, Recorded From The Classroom_WWA_QSRT_Neumann KM184_XY_3.wav` | 11,537,048 | 20.0 s | 96 kHz 24-bit stereo | Classroom door squeak open/close |

### ambience-roomtone/ — 344 Audio "UK Residential Room Tones"
| File | Size | Dur | Format | Dream Girl use |
|---|---|---|---|---|
| `AMBRoom_Bedroom, Groundfloor, Doors & Windows Closed_344 Audio_UK Residential Room Tones.wav` | 104,236,396 | 180.0 s | 96 kHz 24-bit stereo | **Tammy's room tone** — quiet interior bed |
| `AMBRoom_Groundfloor, Downstairs, Windows Closed_344 Audio_UK Residential Room Tones.wav` | 104,243,872 | 180.0 s | 96 kHz 24-bit stereo | Interior room tone, second room |

### ambience-dark/ — 344 Audio "Haunting Ambiences Vol. 2"
| File | Size | Dur | Format | Dream Girl use |
|---|---|---|---|---|
| `Heavy Water Churning, Deep, Ocean Drones, Wind.wav` | 14,839,808 | 25.8 s | 96 kHz 24-bit stereo | Dark-pole low drone bed (Junji Ito pole) |

## What is NOT here yet (gaps, with the exact reason)
- **Epic Impacts / Whooshes** (344 Audio "Epic Impacts Vol. 1", CB Sound Design
  "Whoosh And Push"): the harvest run was killed mid-way — the mirror's directory
  listing fetch for "Haunting Ambiences Vol. 2" hung for 6+ minutes (one curl
  process, no data), so the later harvest steps never ran. Re-run
  `./sfx/harvest.sh` to continue (already-downloaded files are skipped).
- **Diary paper / pen-scratch Foley** (the CUT 000A Foley list): no paper/page/pen
  files exist in the harvested libraries' listings — the "Everyday Life 01"
  keyword search found none (and "pen" matched "Open" on the first pass, which
  mis-filed two files; fixed, dupes removed by SHA-256). Paper Foley still needs
  a source: Freesound CC0 (see below) or a recorded take.
- **Skateboard / concrete SFX** (Montray, CUT 000B): not in this seed; same next step.
- **Cicadas / summer ambience**: not in this seed; same next step.

## Sources NOT downloaded, and why (do not re-try blindly)
- **Freesound (freesound.org)** — 500,000+ files, per-file CC (filter CC0).
  NOT downloaded: downloads require a free account + API key. That is an
  owner-side step (create the account, hand the lane the API key via the secure
  flow) — the lane does not create accounts. This is the #1 next source for
  paper/pen/skate/cicada Foley.
- **99Sounds (99sounds.org)** — free curated packs. NOT downloaded: pack pages
  route downloads through Gumroad (`99sounds.gumroad.com/l/...`), whose free
  ($0) checkout flow is JS-gated and exposes no direct file URL to curl.
  Needs a browser lane (open the Gumroad page, complete the $0 checkout,
  download the zip) — no account or card needed for free packs, but it is a
  click-through, not a curl.
- **Sonniss official 2026 bundle (7.47 GB, five zips)** — NOT downloaded whole:
  official page is JS-gated (see above); needs a browser lane or its Google
  Drive mirror. The 2021–2023 mirror seed above covers the same licence.
- **BBC Sound Effects Archive** — NOT used: RemArc licence is free for personal /
  educational / research only; **commercial use needs a separate BBC licence**.
  Reference only, never shipped.
- **Adobe free SFX (10,000 sounds), Mixkit, Krotos free packs, Zapsplat** —
  not attempted this run; Mixkit's pages are Cloudflare-gated for curl
  ("Just a moment..." on the paper page, 2026-11-12). Browser lane can try them.

## Housekeeping notes
- The 96 kHz / 24-bit ambience beds are big (104–193 MB each) because they are
  3–5.6-minute pro recordings. For the show, trim to cue length and render the
  mix at 48 kHz / 24-bit; do not ship the raw 96 kHz files in the episode.
- The Sonic Bat Foley files are 192 kHz / 32-bit float mono — same rule: use,
  don't ship raw.
- Delivery spec for the show (REPORT §4.2⑪): **−14 LUFS**. The Tammy motif
  proof render already ships a −14 LUFS copy (`proof/tammy-leitmotif-lufs14.mp3`).
