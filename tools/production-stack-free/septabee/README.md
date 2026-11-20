# Septabee — free DAW (music / SFX stage)

**Status 2026-11-20: DOCUMENTED, binary NOT yet pulled.**
The official download host blocks this VM's egress (Cloudflare 403 — see
"Download status" below). The live-browser lane must click the download
through on the real site; this doc gives it the exact URLs, the expected
hashes, and the verify steps. Do NOT fake a pull — the binary lands only
when a real download verifies against the hashes below.

## Identity

- **Tool:** Septabee — free digital audio workstation (DAW)
- **Developer:** Lost Robot (solo dev)
- **Official site:** https://septabee.nekoweb.org
- **Wiki / docs:** https://septabee.miraheze.org/wiki/Main_Page
- **Changelog:** https://septabee.miraheze.org/wiki/Changelog
- **Version in this doc:** **B31 TEST** (`B_T31`) — current build per the
  official `latest` manifest fetched 2026-11-20 (see below)
- **Public release:** 2026-09-01, as an "open alpha beta gamma delta"
- **Effort claimed by dev:** ~20,000 hours over ~5 years
- **Platforms:** Linux + Windows. No macOS build (community reports Wine works).
- **Price:** free. No account, no sign-up, no card.

## Licence — log honestly, never a gate

Free-as-in-beer, **NOT open source** — the code is not published.
The community Nix derivation records the licence as `unfree`
(`lib.licenses.unfree`). Free to download and use; source unavailable,
so it cannot be audited, fixed, or forked.

## Download URLs (official, from the site's `latest` manifest)

The official site is a WASM loader page — the download links are NOT in
the page HTML. The site's JavaScript fetches a `latest` manifest at
`https://septabee.nekoweb.org/latest`. Fetched 2026-11-20 ~08:18 EST:

```
B31 TEST
linux https://downloads.septabee.com/SEPTABEE_DOWNLOADS/septabee_linux_B_T31.7z
linux-offline https://downloads.septabee.com/SEPTABEE_DOWNLOADS/septabee_linux_B_T31_offline.7z
windows https://downloads.septabee.com/SEPTABEE_DOWNLOADS/septabee_windows_B_T31.7z
windows-offline https://downloads.septabee.com/SEPTABEE_DOWNLOADS/septabee_windows_B_T31_offline.7z
```

Download size reported in press coverage: 15–25 MB.

## Expected SHA-256 (verify every download against these)

Pinned by the community Nix derivation
(`JuxGD/septabee-nix`, `septabee.nix`, version `B_T31`), which fetches
the official files above. SRI hashes from that file converted to hex
2026-11-20:

| Build | SHA-256 (hex) |
|---|---|
| Linux online `septabee_linux_B_T31.7z` | `c9a30f68a0b56677608982aa258928d7dc17a3c2f7be8f8e721ae34d62cf0a05` |
| Linux offline `septabee_linux_B_T31_offline.7z` | `49b834c8309835250ee1a89c11359896976962dc21e6127a6e35b7fcaa68fa1c` |

SRI originals (same values): online
`sha256-yaMPaKC1ZndgiYKqJYko19wXo8L3vo+OchrjTWLPCgU=`, offline
`sha256-Sbg0yDCYNSUO4aicETWYlpdpYtwh5hJ6bjW3/Kpo+hw=`.
If a fresh download does not match, do NOT stage it — record the mismatch.

## What it is / what it does

- Node-based patch-cable dataflow / modular DSP engine — build instruments
  and effects from modules (SineDemo, Wavetable, Partials, Filter, Delay,
  Convolution, Dynamics, Gatefruit, Limiter, Matrix, Passionfruit,
  Phase Generator, Pomegranate, SF2 Player, FFT Spectral, Envelope
  Follower/Generator, Note Track, and more per the wiki).
- Unlimited oscillators; microtonal piano roll; SoundFont (SF2) playback;
  sample-accurate modulation.
- Written in the dev's own language, B++; sandboxed design the dev calls
  "impossible to fully crash the program" / "don't lose work".
- JACK support added in B_T9. Offline builds exist from B_T5 onward.
- Dev's own words: "violently unfinished" early access.

## Stage it serves

**Music / SFX stage for Dream Girl and the other shows.** The Dream Girl
theme is locked and the two new songs were rejected — a DAW is relevant
to making replacement songs and SFX, but Septabee is experimental; it is
a candidate instrument for that work, not a proven one. Do not oversell.

## Install / verify steps (for the machine that pulls it)

1. Download the Linux `.7z` (online build first; offline build if the
   DAW will run without network — the offline build bundles what the
   online build would fetch at runtime, e.g. LLVM).
2. `sha256sum septabee_linux_B_T31.7z` — must equal the hash above.
3. `7z x septabee_linux_B_T31.7z` (needs p7zip). The archive extracts to
   a `linux/` directory containing the `septabee` binary.
4. Runtime deps (per the Nix derivation): JACK2, PipeWire, Vulkan
   loader, Wayland or X11 (`wayland`, `libxkbcommon`, `libx11`),
   `libpng`, `freetype`, `lilv`, `zstd`, `ncurses`.
5. Launch probe (headless): `xvfb-run -a ./linux/septabee` with a
   timeout and record what happens honestly. It is a GUI app; a headless
   probe may only prove it starts, not that it is usable.
6. Stage the verified `.7z` to the GitHub Release
   `production-stack-free-20261120` (repo `mhvnsnt/dream-girl`) with
   size + sha256 in the release notes, and update this doc with the
   landed size/hash.

## Honest limits vs a real DAW (Reaper / FL Studio / Ableton / LMMS)

- **No third-party plugin support — no VSTs.** Reverb and other effects
  must be built from scratch inside its modular engine.
- **Early access, "violently unfinished"** — the dev says so; expect
  bugs, breaking changes, and a roadmap that twists rather than running
  straight.
- **Solo-dev bus factor, ~5 years of one person's work.** No company,
  no support desk; Discord community only.
- **Eccentric, steep UI** — node dataflow with a navigation scheme the
  dev compares to a game map; coverage calls it bewildering and the
  tutorial video required viewing.
- **Not open source** — cannot be audited or patched in-house.
- **No macOS build.** Linux + Windows only.
- **Download host is Cloudflare-gated** (see below) — fetching it
  programmatically is fragile; the site itself is deliberately awkward
  (autoplays music, hides the click zone "like it's 1994").
- What it is NOT: a drop-in replacement for a mature DAW. What it IS:
  a free, genuinely unusual modular sound-design sandbox with real
  depth (microtonal, sample-accurate modulation, unlimited oscillators)
  that could serve experimental music/SFX if it proves stable in use.

## Download status — honest failure record (2026-11-20)

- 2026-11-20 ~08:21 EST, from this VM via curl: every request to
  `downloads.septabee.com` returns **HTTP 403 Forbidden, body
  "Your request was blocked."** (Cloudflare, `CF-RAY:
  a5d7c21fef42675e-ATL`). Tried 3 variants, all 403: plain curl;
  browser User-Agent + `Referer: https://septabee.nekoweb.org/`;
  HTTP/1.1 + Windows Chrome User-Agent + Referer.
- The official site itself (`septabee.nekoweb.org`) and its `latest`
  manifest fetch fine from this VM (HTTP 200) — only the downloads
  host blocks.
- Wayback Machine route also dead the same day: web.archive.org
  returns "Internet Archive: Temporarily Offline" (2026-11-20 ~08:23 EST).
- Community packages exist but fetch from the same blocked host:
  Nix flake `JuxGD/septabee-nix` (also Codeberg) and `Ap6661/septabee-flake`;
  Flatpak builder at `tangled.org/fuller.tngl.sh/septabee-flatpak`
  (listed as unmaintained on the wiki); AUR entry listed on the wiki.
- **Next step:** live-browser download (see `BROWSER-QUEUE.md`).
  No binary was staged to the release — there is nothing to stage yet.

## Sources (checked 2026-11-20)

- Official site https://septabee.nekoweb.org (+ `latest` manifest, B31 TEST)
- Wiki https://septabee.miraheze.org/wiki/Main_Page (release 2026-09-01;
  community packages: Flatpak / NixOS / AUR)
- https://cdm.link/septabee-is-here/ (CDM, "violently unfinished",
  20,000 hours, free-as-in-beer not open source)
- https://sonicstate.com/news/2026/09/04/septabee-a-free-daw/ (15–25 MB)
- https://bedroomproducersblog.com/2026/09/08/septabee-daw/
- https://github.com/JuxGD/septabee-nix (`septabee.nix` — pinned URLs,
  hashes, runtime deps, `unfree` licence, `linux/` layout)
