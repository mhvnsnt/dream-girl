# Scriptboard — free script + storyboarding app (pre-production boards stage)

**Status 2026-11-20: DOCUMENTED, binary NOT yet pulled.**
The itch.io file list is not exposed to text fetch, and curl to itch.io
is rate-limited from this VM (HTTP 429 — see "Download status" below).
The live-browser lane must download it from the itch page; this doc
gives it the exact page, version, and what to record. File name, size,
and sha256 are UNKNOWN until a real download lands — do not guess them.

## Identity

- **Tool:** Scriptboard — a free script and storyboarding app
- **Developer:** Keves (same dev as AnimLab — the free Toon Boom
  Harmony-style app; AnimLab is a separate pull, not this lane)
- **Page (verified by search 2026-11-20):**
  https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app
- **Version in this doc:** **v1.0.2** — devlog "Scriptboard Update v1.0.2",
  published 2026-03-29
  (https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app/devlog/1472850/scriptboard-update-v102)
- **Rating on itch:** 4.0 / 5 stars (1 total rating)
- **Price:** free. No AI, no account, no online access required.
- **Platforms: WINDOWS ONLY — see the headline limit below.**

## Headline limit — Windows only

The dev's own words on the itch page: "it does not use any sort of AI,
does not require any sort of account or online access, and **requires a
windows PC at the moment**." He wanted iPad/tablet compatibility but
calls it "a bit over my head for fees and legal junk". There is no
Linux build and no macOS build. For this pipeline (Linux VM,
phone-first) Scriptboard can only run on a Windows machine, or under
Wine (untested — do not claim it works until someone actually runs it).
This limits its value here even though the tool itself fits the stage.

## What it does (v1.0.2, per the devlog)

- Script writing + storyboarding in one app, so writers and board
  artists work together; files export and share between team members.
- **Timeline:** frame-accurate — clips and keyframes magnetically snap
  to absolute frame boundaries; dynamic zoom up to 1000x (minutes →
  seconds → individual frames); true NLE track rules (empty tracks fall
  through to the Outliner sequence).
- **Media:** large-file imports moved to background CPU threads with an
  "Importing…" indicator; audio waveforms analysed in the background.
- **Project saves:** rewritten asset pipeline, "platform agnostic"
  project saves; moving projects and exporting animatics "highly
  stable and universally cross-platform".
- **Drawing:** pro-level brush engine (textures stable under zoom),
  custom brushes with scatter / spacing / flow / rotation, importable
  custom alpha textures; resizable sidebar layout.
- **Script:** instant "Go to Script" navigation from a board panel to
  the scene in the editor; adjustable script font size; auto page
  numbering; page-break visual reference; collapsible scenes.
- **Intent (dev's words):** "This app intends to compete with the big
  boys out there, allowing free access to high-end tools for the
  community."

## Stage it serves

**Pre-production boards stage** for Dream Girl episodes (and the other
shows): script → storyboard panels → animatic. It is the boards-side
companion to the animation stack — the step before frames exist.

## Install / verify steps (for the machine that pulls it)

1. Open the itch page above in a real browser (see BROWSER-QUEUE.md).
2. Download the Windows build from the page's Files section. Record
   the EXACT file name, byte size, and sha256 — this doc must be
   updated with them; until then they are unknown.
3. Note: the build is **unsigned** — Windows SmartScreen will warn.
   The dev: "I just don't have the money right now to go toward
   getting certification through Windows." He suggests verifying the
   file on VirusTotal.
4. No account or online access is needed to run it.
5. Stage the verified file to the GitHub Release
   `production-stack-free-20261120` (repo `mhvnsnt/dream-girl`) with
   size + sha256 in the release notes, and update this doc.
6. Linux/Wine probe (optional, honest): try running it under Wine on
   the VM and record the result — do not claim Linux support either
   way until tested.

## Honest limits vs Storyboard Pro (Toon Boom)

- **Windows-only** — the single biggest gap for this pipeline.
  Storyboard Pro is cross-platform; Scriptboard is one OS.
- **Solo hobby project, prototype status** — one dev, made for his own
  use and shared; updates "over time", no release cadence promised.
- **Tiny adoption signal** — 1 itch rating total. No studio track
  record, no published source or licence statement found on the page.
- **Unsigned build** — SmartScreen warnings; trust rests on the dev's
  word + VirusTotal, not a certificate.
- **Scope is boards + script only** — it is not an animation tool.
  (Its sibling AnimLab is the animation side; that is a separate pull.)
- What it IS: a free, genuinely capable boards tool on paper —
  frame-accurate NLE timeline, real brush engine, script↔board
  linking, animatic export — that credibly targets the Storyboard Pro
  workflow at $0, if the Windows-only limit is acceptable.

## Download status — honest failure record (2026-11-20)

- 2026-11-20 ~08:16 EST, text fetch of the itch page works (description
  + devlog readable), but the page's **Files section is empty in text
  fetch** — the file list is not exposed; no file name, size, or
  download URL could be read from it.
- 2026-11-20 ~08:21 EST, curl to the itch page from this VM returns
  **HTTP 429 Too Many Requests** (Cloudflare, `CF-RAY:
  a5d7c25a6a8f2973-LAX`). That is a hard stop for the curl route — no
  further curl retries were made.
- Web search for the file name / size / a mirror or GitHub copy
  (2026-11-20) found nothing — no Keves GitHub for Scriptboard, no
  mirror. Only the itch page itself.
- **Next step:** live-browser download from the itch page
  (see `BROWSER-QUEUE.md`). No binary was staged to the release —
  there is nothing to stage yet.

## Sources (checked 2026-11-20)

- https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app
  ("requires a windows PC at the moment", unsigned-build note)
- https://kevesdev.itch.io/scriptboard-free-script-and-storyboarding-app/devlog/1472850/scriptboard-update-v102
  (v1.0.2 feature list, 2026-03-29)
- itch.io animation-tools listings (Scriptboard, "A Free Script and
  Storyboarding App", Keves, 4.0/5, 1 rating)
