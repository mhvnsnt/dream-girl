# CUT 000B v2 SATSUEI — GATE REPORT (2026-11-13 ~09:45 CT / 15:45 UTC)
## Clips
- v2a (blue-flame KEPT, owner direction 20:56 CT): proof/cut000b-v2-satsuei-a.mp4 — 380f / 15.833s / 1280x1280 / 24fps, 13,369,973 B, sha256 37d3f3ed25a195b661508047051d574c96a6e117315142c90a1e905c961036a2
- v2b (zombie-overlay NEW, same 0.4 mix/moment): proof/cut000b-v2-satsuei-b.mp4 — 380f / 15.833s / 1280x1280 / 24fps, 13,331,994 B, sha256 32701042c698c5d612e231c422f4899cdf62d5af53c0b72033d2dd1f14b4a087
- Base: v2.1 assembly proof/cut000b-v2.mp4 (380f, sha bd039a7907f407bb04babe0c8b8ec0c5f2d585a9034ba059f86f3a4ca84ad873), 84 drawings.
## DPS (measured from files)
- Both: 84 drawings / 15.833s = 5.31 dps (drawings unchanged from v2.1; satsuei adds FX, not drawings). ffprobe: 380f, 24.00fps.
## Safety (check_flash.py, both rules)
- v2a: 10 general flashes, max 2/s, longest run 1.75s, 0 red — WCAG PASS, Japan PASS. Full JSON: proof/cut000b-v2-satsuei-a-safety.json
- v2b: 10 general flashes, max 2/s, longest run 1.75s, 0 red — WCAG PASS, Japan PASS. Full JSON: proof/cut000b-v2-satsuei-b-safety.json
- FIX APPLIED: first assembly FAILED Japan (longest run 3.792s, f259-350) — the SL speed lines at 0.75 added bridge flash f301-309 (mag 0.104). Surgical SL mix dip to 0.3 over f300-309 (keyframes (292,0.75),(300,0.3),(309,0.3),(312,0.75)) killed the bridge flash; run split into 1.75s + 1.71s. 42 frames re-rendered (f292-312 both versions), graphs rebuilt (diff verified: only the SL mix keyframes changed; backups graphs/*.ntp.bak-20261113-sldip).
## Own-eyes gate (full-size 1280x1280 reads, satsuei/gate/)
- f75 (SH-10): PASS — blue Nigi + red Ara flank Quezada, face reads (dreads, bracelet, hand lettering). Faint white-rectangle edge at SH matte RoD boundary (disclosed, ~1-2 luminance units).
- f180 v2a (blue flame): PASS AS KEPT — flame covers LEFT HALF of Ozzie's face, left eye washed blue (the v1 defect, ACCEPTED per owner direction; he likes this version).
- f180 v2b (zombie): PASS — zombie overlay FAINT (grey-on-grey at 0.4, as ordered) but centered (eyes over eyes, stitches on cheek, purple hair left, chains on neck); Ozzie's laughing face FULLY legible (both eyes, mouth, drip). NO white veil.
- f290 (SL): PASS — Montray handplant reads, body NOT slimmed, SL speed lines subtle thin curves.
- f305 (SL dip): PASS — SL lines visibly fainter than f290 (dip works), trick reads cleanly, dip barely noticeable.
- f340 (pink wash tail): PASS — clean pink wash, diagonal lines + sparkles, no artifacts.
## Tier
- V2 honest (intro/transition only; DPS 5.31 structural per konte budget; composited via Natron satsuei). NOT show work.
## Defects disclosed (carried)
- (a) Faint white rectangle ~1-2 units at SH matte RoD edge (both versions, Quezada/Ozzie beats) — keyLift 0.15 did NOT fix it; Transform-filter edge artifact, not the key.
- (b) SL speed lines subtle over busy M-07 base (fainter still in the f300-309 dip by design).
- (c) v2b zombie overlay FAINT at 0.4 (grey-on-grey, as ordered by owner).
- (d) v2a blue flame covers Ozzie's left face/eye (kept version, known character).
- (e) Satsuei PNGs 1281 wide, cropped to 1280 at assembly.
- (f) v1 carried defects still in v2 clip (number boxes in Q/O cells, M-07 scribble, plain black Quickie Mart cap in M-03/M-12, 15.83s vs konte 15s).
## Render history (this lane)
- v2a was already 380/380 when this lane started (parent brief's "f265" was stale — relaunch-0029 finished it); v2b was 235/380 (missing 235-289, 291-380).
- Relaunched render-full-v2.sh 07:41 CT (pid 97291); paused via SIGSTOP 13:57 UTC so the guardian's frame-101 force-render (13:59:57 UTC) ran solo — guardian frame 101 landed exit 0, NO OOM; resumed 14:15 UTC after guardian frames 102-103 landed; runtime restart killed the driver at f347 (v2b) — f348 was a corrupt partial (deleted), driver relaunched, ALL-V2-DONE 15:05:54 UTC.
- Two more corrupt PNGs found at assembly by chunk-walk (v2a f266 truncated at exactly 1MiB, v2b f234 at exactly 24KiB — seam frames from the dead relaunch-0029 driver); deleted + re-rendered + verified (chunk-walk + full PIL load).
