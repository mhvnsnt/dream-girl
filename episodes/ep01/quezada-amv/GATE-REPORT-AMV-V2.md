# AMV v2 — GATE REPORT (Quezada "ROCKSTARSH!T" music-video edit pass)

## Deliverable
- File: `assembly/quezada-amv-v2.mp4` (the v2 master, CRF 24 delivery encode)
- Size: 78,240,259 bytes (~78.2 MB)
- SHA256: `bb2da96f0b58fe7a7906adab71ca0a42c92a1da748684384759e00a09a15bf35`
- Video: H.264, 1280x1280, 24fps, 3600 frames, 150.000s
- Audio: AAC, 48kHz stereo, 150.000s — MD5 `fa41d23dab143bd288692efb277afa85`,
  BYTE-IDENTICAL to v1's audio (song "ROCKSTARSH!T" throughout + V2
  room-tone bed under 0:00–0:20 only, everything else muted, song ends
  ~2:17, last ~13s silent closing hold — as v1, verified by MD5 match).
- v1 is UNTOUCHED. v2 is a NEW file. NO MERGE (owner's call).
- Build: v2-work/build_v2.py (30 pieces, 3600f total, concat + mux).
  The CRF 18 archival master (422MB) was replaced by this CRF 24
  deliverable; it is regenerable from assembly/v2-pieces/ + build_v2.py.

## Safety — PASS (on the deliverable itself)
Checker: ~/workspace/_photosensitivity-safety-20261112/check_flash.py
(v2-work/gate/safety-v2-crf24.json)
- Frames: 3600, duration 150.0s
- General flashes: 21 total, max 2/s, longest run 0.0s
- Red flashes: 6 total, max 1/s, longest run 0.0s
- WCAG 2.3.1: PASS. Japan broadcast: PASS. Verdict: PASS.
- The CRF 18 master also passes (safety-v2-final.json): general 21 max 2/s
  run 0.0; red 10 max 2/s run 1.958s (M3); WCAG PASS; Japan PASS.

## Safety history (why the split screen was reworked twice)
1. First split (close band 3x, full grain): Japan FAIL — general run 2.583s
   (f3046–3108, beat 3). Fixed: close band 2x + lighter grain (alls=4).
2. CRF 24 of that master: Japan FAIL — red run 3.083s (f2816–2890,
   split section). CRF 24 recompression added red flashes that chained.
   Fixed: hue=s=0.88 (12% desaturation) on the split pieces — split red
   flashes 10 -> 2, red run 0.0 (tested in isolation, CRF 24, PASS).
3. CRF 24 of the hue master: Japan FAIL — general run 2.5s (f3048–3108,
   beat 3). The hue shifted luminance so a bridging flash appeared.
   Fixed: contrast 0.90 on the split pieces — split general run 0.0 AND
   red flashes 0 (tested in isolation, CRF 24, PASS).
4. Final split grade: close 2x, grain alls=4, contrast 0.90, hue s=0.88.
   Both the CRF 18 master and the CRF 24 deliverable PASS with runs at 0.0.
- Note: CRF 23 also failed (red run 3.292s) and was 102MB (over the
  100MB push cap) — deleted. The deliverable is CRF 24.

## Own-eyes gate — PASS (frames read from the master)
Composition/content gates were verified on the CRF 18 master (identical
content to the deliverable; the CRF 24 is a recompression of it). The
safety, specs, audio, and split frame were verified on the CRF 24
deliverable itself. All frames in v2-work/gate/ (extracted with -ss;
note: `select='eq(n\,N)'` returned a WRONG stale frame once under heavy
CPU load — use -ss for gate frames).
- Poster f660: trio (Quezada + Nigi + Ara) keyed clean onto flat cold
  blue, all likeness marks intact, watermark readable. PASS.
- Card 1 f738 + Card 2 f2298: black, "ROCKSTARSH!T", bold white,
  red/blue chromatic aberration. PASS. (Hook line per whisper-small.)
- Glitch 2 f1618 (Cvar1): RGB split + tear, "get a clue!" look, face
  readable. PASS. Glitch 1 f702 + Glitch 3 f2182 also extracted.
- Bridge f1900 (Cvar2): warm amber film grade, clearly its own grade,
  skin not lightened. PASS.
- Zoom f2320 (B2): crisp fast push-in, no ghosting. PASS.
- Split f2900 (beat 2) + split3_f3100 (beat 3): three bands, same moment,
  three zooms. PASS. Split f2900 re-verified on the CRF 24 deliverable
  (contrast 0.90 + hue 0.88 do NOT visibly dull the image — blues/reds
  still vivid). PASS.
- Watermark: wm_dark_f100 (readable on the black letterbox) +
  wm_void_f1300 (readable on the white void). Static, bottom-right,
  on all video pieces, never on the cards or the end black. PASS.
- End black f3588: pure black, hard cut, no fade. PASS.
- Boundaries: all 18 v1 section cuts stand + 2 card hard-cut pairs.
  The card replacements (ramp tail f720–755, B2 f79–114) are exact
  36f swaps — the 3600f timeline is preserved.
- Ramp subtitle "...you're early." (~0:20–0:22.5) stays (true line).
  Shot-1's wrong subtitle stays covered with the black bar.

## Disclosed defects / known issues
1. B2 white dread tips: the palest tip pixels are (255,254,255) /
   (255,255,252) / (253,255,255) — essentially the void (255,255,255).
   The white tips are IN THE DRAWING, not a grade issue. No edit-pass
   fix exists (ffmpeg `geq` is broken in this build; `curves` cannot
   separate 253–255 tips from the 255 void). Left as-is; the owner
   judges (he may order a re-generation). Visible in the zoom frame.
2. Poster placement: the flat-colour composite sits at 0:25–0:30
   (f600–719), NOT the brief's 0:45–1:15 — the hook douga is measured
   unkeyable (faces 249–255 = void 245–255). The poster uses the one
   keyable shot (ramp hero) at the hook entrance. See EDIT-MAP-AMV-V2.md.
3. Split-screen bands: in frames where the action fills the frame
   (e.g. beat 2's skeletal hand), the three bands read as the same image
   at slightly different scales — the "different zooms" are subtle there.
   The differentiation is clearest when Quezada's figure is smaller.
4. Safety margins: the CRF 18 master's red run is 1.958s (M3) vs the
   2.0s limit — tight, but the CRF 24 deliverable's runs are 0.0s.
   The deliverable has real margin.
5. The glitch frames show a magenta/cyan line at the frame edges
   (channel shift wrapping) — part of the glitch look, 5f only.
6. Hook line: "ROCKSTARSH!T" is the song's title/hook per whisper-small
   ("Rockstar show" ~15x; "show" is whisper sanitizing "shit"). If the
   owner says the line is wrong, the cards swap in one rebuild
   (build_v2.py rebuilds just the 2 card pieces).

## Carry-forward rules — all kept
V2 opens (0:00–0:20). NO V4 anywhere. No beat 1 anywhere. V2 at the end
NOT done. Ramp subtitle stays. Shot-1 subtitle stays barred. Song tail
silent ~13s as v1. v1 untouched.

## Tier
V2 (weakest phase: post-production assembly — the edit pass). Meets the
intro/non-canon tier as a music-video edit of the approved v1. No redo:
target tier met, owner verdict on v2 owed first.
