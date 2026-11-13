
# DREAM GIRL — V4/V5/V6 GAP LIST

**Lane:** show-bible-v456. **Date:** 2026-11-12 (evening). **Rule:** every gap names the FREE top-level industry-standard equivalent and the route to wire it up. **Never a purchase list.** Every item comes from a real source studied (recorded below) or a real gap in the audit (AUDIT.md). Nothing here is invented.

**Priority order:** what unblocks V4 first, then what lifts V4 → V5, then what lifts V5 → V6, then what needs the owner's decision.

---

## PRIORITY 1 — UNBLOCK V4 (the floor for the show)

### G1. Wire in Tahoma2D 1.6.3 — the 2D animation app (BIGGEST MISSING TOOL)
- **What it is:** A free, open-source 2D animation program — a fork of OpenToonz, which descends from Toonz, the system Studio Ghibli used for ink & paint on *Spirited Away* and *Princess Mononoke*. Simplified timeline-first interface, Xsheet, effects, camera. Version 1.6.3 (September 2026), Windows/macOS/Linux, modified BSD licence, free for personal and commercial use.
- **What it does for the show:** The show has NO 2D animation app. Every cut is built by generating 12-drawing grids and assembling them with ffmpeg scripts — that is why likeness drifts, framing jumps, and heads don't anchor. Tahoma2D gives the show a real Xsheet, real timing, real camera, real compositing inside one app, and — critically — **automated lip sync with Rhubarb built in** (see G2). It is the tool the grid method is a substitute for.
- **Free route:** Download the Linux `.deb` from the project's GitHub releases page (`Tahoma2D-linux-gcc.deb`) or the Flatpak (`io.github.tahoma2d.Tahoma2D` on Flathub). ~328 MB tarball. Install, then prove it with a working demo: load the 000B v1 frames as an Xsheet, retime one beat, render.
- **Source:** Tahoma2D official site — https://tahoma2d.org/download/ ; releases — https://github.com/tahoma2d/tahoma2d/releases/latest ; comparison (checked Oct 2026) — https://www.femaleswitch.com/directories/tpost/open-source-krita-alternatives?amp=true ; install guide — https://funos.org/install-tahoma2d-funos/
- **Gap type:** close now (no owner decision needed — free, open source, no sign-in).

### G2. Wire in Rhubarb Lip Sync 1.14.0 — automatic lip sync
- **What it is:** A free, open-source command-line tool that analyzes a voice recording and automatically generates 2D mouth animation data (6–9 mouth positions, Preston Blair set). Reads the recording, recognizes what is being said, maps sounds to mouth shapes, exports TSV / XML / JSON / .dat. Plugs into OpenToonz, Moho, After Effects, Spine, Vegas Pro. English by speech recognition, other languages by sound alone. ~87 MB.
- **What it does for the show:** The show has NO lip sync. The talking clips have mouths that open and close by hand-drawn timing, and the only voice that exists is a baked-in generator voice the owner rejected. Once a real voice exists (G3), Rhubarb turns it into timed mouth shapes for the rig. Tahoma2D (G1) has Rhubarb built in — wiring Tahoma2D wires this too, but Rhubarb alone is worth wiring first because it is small and the mouth-shape output plugs straight into the existing grid/assemble pipeline.
- **Free route:** Download the latest release from https://github.com/DanielSWolf/rhubarb-lip-sync/releases — Linux binary, no install, no sign-in. Prove it on the talking-clip audio (the "you're early" line) and output the viseme JSON.
- **Source:** Project — https://github.com/DanielSWolf/rhubarb-lip-sync ; comparison — https://percify.io/blog/5-free-tools-for-perfect-character-lip-syncing-animation-in-2026
- **Gap type:** close now.

### G3. Fit the first real voices — VOX-QUEZADA + VOX-DIARY (the show has no voices)
- **What it is:** The voice-weights system is on main (`production/agent-studio/voices/weights_registry.json`, `docs/production/VOICE-WEIGHTS-SYSTEM.md`), but NO voice is fitted and all 8 donor clips are MISSING. The talking clips' baked-in voice is NOT approved (a little British — too much British accent — not how Quezada sounds). The AI voice must NOT sound British.
- **What it does for the show:** A V4 show talks. The intro can be silent; the show cannot. VOX-QUEZADA (his line: "…you're early.") and VOX-DIARY (the diary narrator) are the two voices the show needs first.
- **Free route:** The prosody voice-weights system is already ours — no purchase. What is owed is (a) the donor clips (the owner's call — who records them, or which real voice is the reference), and (b) the fitting + the owner's ear ("a voice counts only when the owner HEARS it and says so"). Rhubarb (G2) turns the fitted voice into mouth shapes.
- **Gap type:** NEEDS HIS DECISION (donor clips + who records). The tool is ready; the material is not.

### G4. Make satsuei a REQUIRED stage in every cut (not a proof)
- **What it is:** Natron satsuei is PROVEN on 000B v1 (Montray pink wash gone, speed lines crisp) and is currently rendering the 000B v2 pass. But it is not a required stage — cuts are still being assembled and shown without compositing. A cut that is assembled but not composited caps at V2.
- **What it does for the show:** Compositing is the ufotable core and the biggest missing stage vs V5 (V5/V6 study). It is also where the photosensitivity fix lands (OLM's documented fix — dim the light, slow the flash — happens at EDIT/COMPOSITE = satsuei). The 000A v6 flash fix was a DIM at the edit; the next one should be a satsuei pass.
- **Free route:** Already wired (Natron 2.5.0, free, open source). The gap is PROCESS: add a satsuei stage to the cut checklist (assemble → satsuei → safety → gate → stage), and run the Montray v3 satsuei pass as the proof that it is standard.
- **Gap type:** close now (process, not a tool).

### G5. Merge the staged docs into main (the show's rules are not in the show's repo)
- **What it is:** The photosensitivity checker, the flow diagnosis, and the Harmony cutout method are all staged on branches, NONE on main. The scene-builder skills are on unmerged branches. A lane that doesn't know those branches exist will skip the flash check, repeat the flow defects, and build a rig without the method.
- **What it does for the show:** These are the show's own laws. A law that lives on a branch is not a law — it is a suggestion. Merging them makes the safety gate, the flow gates (head match ≥0.9, jump ≤3px, energy curves, holds), and the rig method part of the working stack every lane reads.
- **Free route:** Merge the branches (owner approval = merge — his call). No tool, no purchase.
- **Gap type:** NEEDS HIS WORD (merge approval). The work is done; the merge is his.

### G6. Write CONSOLIDATED-PIPELINE.md (it does not exist)
- **What it is:** The Uzumaki lessons doc names merging CONSOLIDATED-PIPELINE.md (PR #83) as next step #1 — but the file does NOT exist at `docs/production/` on the local industry-pullin ref nor on `origin/main`. The claim is unverified.
- **What it does for the show:** The consolidated pipeline is the single doc that says how the whole show is made, end to end. Without it, every lane re-derives the pipeline from fragments.
- **Free route:** Write it from the audit (AUDIT.md) + the studio stack doc + the movement research. No tool, no purchase.
- **Gap type:** close now.

---

## PRIORITY 2 — LIFT V4 → V5 (production grammar)

### G7. 3D previs → draw-over camera (the camera system)
- **What it is:** Real V5 shows previs the camera in 3D, then draw over it. Our camera is mostly flat — the flow diagnosis measured 50+ head-box size changes ≥24px between consecutive frames (framing jumps inside runs) and a background that never rests (43.18/frame vs 7.77 real). The room camera-map (2.5D, 000D plates projected via UV Project) is staged but its parallax test has not been proven.
- **What it does for the show:** A locked camera per beat, a previs that proves the framing before any drawing, and backgrounds that rest while the character moves. The 000D v2 orbit (pan → orbit into wigs → plushes → posters → art tablet, continuous, fisheye/Aeon Flux feel) is the first test.
- **Free route:** Blender 5.2.4 is already wired — the tool is free. The gap is the METHOD: previs the camera in Blender, render the previs, draw over it, then cut the douga to the previs. Prove the room camera-map parallax test first (96f @24fps).
- **Source:** The V5/V6 production study (`~/workspace/_v5v6-production-study-20261112/REPORT.md`) — satsuei is the ufotable core, 3D previs → draw-over is pull-in #2. The movement research (`~/workspace/_v4v5-movement-research-20261112/REPORT.md`) — camera previs → draw-over is method change #8.
- **Gap type:** close now (method, not a tool).

### G8. Mocap source — Mixamo (free) for the 3D previs → traced-2D method
- **What it is:** The Uzumaki lessons doc adopted the mocap→3D→traced-2D method (Uzumaki ep1: mocap → 3D → traced 2D, Nagahama, studio Fugaku) — but flagged the GAP: **no mocap source**. Mixamo is Adobe's free, browser-based animation service: upload a humanoid model, the Auto-Rigger builds a skeleton in about a minute, then apply thousands of motion-capture clips (2,000–2,500, locomotion/combat/dance/sport/action) and download as FBX for Blender. Free with an Adobe ID, no Creative Cloud subscription, royalty free for personal, commercial, and non-profit projects. Bipedal humanoids only.
- **What it does for the show:** Real motion as the base for the 3D previs, which the 2D drawings are then traced over. This is how Uzumaki ep1 got its quality — and how we close the gap without hand-tooling motion.
- **Free route:** Sign in at https://www.mixamo.com with a free Adobe ID (no subscription, no card). Upload a rigged character (or use Mixamo's auto-rigger on our base-body mesh), download the FBX clips, import into Blender 5.2.4, previs, trace. **Caveat:** the library has not grown much in years — specific or signature moves are not there; use Mixamo for common moves (walks, fights, gestures) and hand-draw the signature ones.
- **Source:** Mixamo — https://www.mixamo.com ; guide — https://www.animeplanet.co.uk/what-is-mixamo/ ; free mocap guide — https://mocaponline.com/blogs/mocap-news/free-motion-capture-animations-guide
- **Gap type:** NEEDS HIS DECISION (an Adobe ID sign-in — the standing sign-in approval covers Google + GitHub, not Adobe; and the owner is phone-only, so the sign-in is his tap or a lane's browser step with his approval).

### G9. Build the BANK system (the longevity system)
- **What it is:** Owner order 2026-11-12 16:37 CT: animate once in full detail, reuse infinitely, new preset ONLY when needed. Banks for powers/attacks/clothing. Tezuka's bank system: sequences reused 40–50×, up to 25% of an episode. No bank has been formally built yet — the AMV's 137.8s banked material is the closest thing.
- **What it does for the show:** V5 is not just quality — it is SUSTAINABILITY. A show that redraws everything every cut cannot reach V5 and stay there. The bank is how the show keeps its quality without burning out.
- **Free route:** No tool — it is a repo structure + a rule. Name the bank cuts explicitly, set the bank-vs-new ratio per cut, build the bank repo under `episodes/ep01/banks/`. The first bank cuts: the shugorei formations (Nigi forms, Ara forms, trio hold), the Quezada point, the Tammy turn/blink, the Janae buckle pop.
- **Source:** The longevity research (`~/workspace/_anime-longevity-research-20261112/REPORT.md`, 36 sources) — Tezuka bank system, limited animation as system.
- **Gap type:** close now (structure + rule).

### G10. Face-hold + expression range per personality (the acting system)
- **What it is:** The researched face-hold numbers are in (24fps, double for 48fps): one expression holds for the whole action beat — Yaiba wind-up 113f, stare-down 92f, Demon Slayer shout 38f, Luffy shouting hold 29f, Black Clover eye close-up 21f, Prism Nana reveal 65f, weapon+pose 87f. GATE MINIMUM: every expression run ≥42f at 48fps. But the expression RANGE per personality (what faces each character HAS) is not yet built — the first test was the v2-fixed gate (DONE), not a system.
- **What it does for the show:** V5 acting is not more drawings — it is the RIGHT face held for the RIGHT length. A character whose face changes every 6 frames is V2; a character whose face holds for the whole beat is V5.
- **Free route:** No tool. Build the expression library per character (the Quezada expression library is 21/21 complete — stage it as its PR), then the same for Tammy, Janae, Ozzie, Boochie, Terico, Valerie. Gate every cut's expression runs against the ≥42f minimum.
- **Gap type:** close now (the Quezada library is done; staging is the gap).

### G11. Leitmotif map + temp-score + cue sheet (the sound system)
- **What it is:** Tammy's leitmotif sketch is DONE and owner-saved (MuseScore, dramatic/suspenseful piano, building suspense). What is owed: the leitmotif MAP (which character gets which theme), the temp-score for 000A+000B, and the cue sheet. The SFX seed library (16 WAVs) is wired but has gaps (paper/pen/skate/cicada Foley + impacts/whooshes still owed).
- **What it does for the show:** V5 sound is not a track under the picture — it is a system (leitmotif as the core device, spotting, cue sheet). The music is for when the intro gets done (temp-score under the assembled cuts).
- **Free route:** MuseScore + LMMS + Audacity are already wired (all free). The gap is the WORK: write the leitmotif map, spot the temp-score, fill the SFX gaps from the free libraries (Freesound CC0, Sonniss GDC, 99Sounds).
- **Gap type:** close now (work, not a tool).

---

## PRIORITY 3 — LIFT V5 → V6 (beyond the ceiling)

### G12. Split-cour / seasonal blocks (the quality-preservation mechanism)
- **What it is:** The V5/V6 study's finding: split-cour (splitting a season into two blocks with a break between them) is THE quality-preservation mechanism real studios use. FMA = completeness, JoJo = reinvention, DBZ = expansion + events — and split-cour is how they hold the quality across a run.
- **What it does for the show:** V6 is not a single cut — it is a whole run that does not collapse (the Uzumaki lesson: ep1 V5 → eps 2–3 V3 collapse because the pipeline was abandoned and five chapters were crammed into one episode). Split-cour is the schedule that stops the collapse.
- **Free route:** No tool — it is a schedule. EP1 is already three parts (11:00 + 11:20 + ~10:00) — gate Part 1 fully before Part 2 starts (the split-cour gate, pull-in #3 in the V5/V6 study).
- **Source:** The V5/V6 production study (`~/workspace/_v5v6-production-study-20261112/REPORT.md`).
- **Gap type:** close now (schedule, not a tool).

### G13. Shugorei rule system WITH A COST (the canon gap)
- **What it is:** FMA = completeness: the shugorei need a closed rule system WITH A COST — write what calling Ara COSTS Quezada. Still owed in canon. A power with no cost is V2 writing; a power with a cost is V5 writing.
- **What it does for the show:** The show's internal logic. Without it, the shugorei are just effects; with it, they are story.
- **Free route:** No tool — it is a canon decision. Write it into the Bible.
- **Gap type:** NEEDS HIS DECISION (the cost is his call — it is Quezada's story).

### G14. Krita 6.0.4 — the drawing app (phone as art tablet, part 2)
- **What it is:** Krita is the free, open-source drawing app. Template layers are proven + merged; the binary is NOT installed. The phone-as-art-tablet is proven in Blender Grease Pencil via noVNC — Krita is the same route, unproven.
- **What it does for the show:** A real drawing app on the phone, for the owner to draw in directly (he draws — "more sketchy, a lot of lines… good draftsman"). Blender GP is the puppet tool; Krita is the drawing tool.
- **Free route:** Fresh AppImage ~350 MB from https://krita.org — free, open source, no sign-in. Install, prove it via the noVNC route (same as Blender GP).
- **Gap type:** close now.

---

## PRIORITY 4 — NEEDS THE OWNER (his decision, his tap, his send)

### G15. The live link (public URL for the live view)
- **What it is:** The live-view servers ARE running (Xvnc 4401, websockify 4402, ttyd 4403, verified 21:46 CT). What is missing is a PUBLIC URL his phone can reach. The VM has no public address. Tailscale is not connected (and this VM's Tailscale client accepts NO incoming connections). The Cloudflare dashboard sign-in is DEFINITIVELY DEAD (Turnstile persistently fails, Google OIDC rejected 5+ times, owner takeover failed — keyboard keeps closing) — do NOT retry it, do NOT ask for more codes.
- **What it does for the show:** The owner watches the work live and draws from his phone. Without the link, the live view is a server nobody can see.
- **Free route:** The untried fix is a local DNS stub on 127.0.0.1 that answers SRV queries by fetching them via DoH through the egress proxy, pointed at cloudflared via `--dns-resolver-addrs 127.0.0.1:53`, plus `--protocol http2`, against the EXISTING tunnel `attacks-retrieve-opponent-telecom.trycloudflare.com` (tunnel id 681e626e-8571-45e4-acc1-52b473a4e926, credentials at `~/.cloudflared/`, mode 600). If the stub route fails, say so plainly with what was tried. The trycloudflare quick-link tradeoff (instant random URL, NO login protection, URL changes on restart) was named to him; he has NOT explicitly accepted an unprotected link.
- **Gap type:** NEEDS HIS DECISION (accept an unprotected quick link, or wait for a protected route). Do NOT ask him to sign in, type codes, or take over the browser again.

### G16. One real Prisma 3D export (GLB) from his phone
- **What it is:** The Prisma 3D wire-in is proven at the import end (all Blender import operators verified headless, GLB recommended first) but end-to-end is UNPROVEN — 0 `.prisma` files on disk, no Prisma-origin file exists. It needs ONE real export from his phone into `incoming/`.
- **What it does for the show:** The mobile 3D path — he models on his phone, it lands in Blender.
- **Free route:** Prisma 3D is a free Android app. He exports a GLB from his phone.
- **Gap type:** NEEDS HIS ACTION (one export from his phone).

### G17. Bare-body unblock (the base-body route)
- **What it is:** Wave 1 proved bare-body generation refuses (`integrity_check_failed`) everywhere tried. The ONE proven bare-body route: owner-sanitized sheet → Horde img2img. Horde img2img CANNOT hold likeness/pose/outfit for NEW sheets. Route B (Gemini) blocked HTTP 403. The open owner decisions: owner-supplied base-body art, owner-run Argon/Gemini, or a Gemini credential reconnect.
- **What it does for the show:** The base bodies are the foundation of every rig (2D and 3D). Without them, the puppets are built from clothed sheets and the bodies underneath are guessed.
- **Gap type:** NEEDS HIS DECISION (asked 16:42 CT, unanswered).

### G18. Spitfire sign-in + 14-day wait (BBCSO Discover + LABS)
- **What it is:** BBCSO Discover + Spitfire LABS are the free orchestral libraries the sound stack wants — but they need (1) the owner's sign-in, (2) the free Discover link arrives exactly 14 days after application, AND (3) both are Windows/macOS-only — NO Linux build, cannot run on this VM even after sign-in.
- **What it does for the show:** Real orchestral sound for the score. MuseScore's built-in sounds are the placeholder.
- **Free route:** Free, but blocked twice (sign-in + platform). The Linux-native follow-up (VSCO2 / Sonatina / VPO SFZ + sfizz) is named, not built.
- **Gap type:** NEEDS HIS DECISION (sign-in + a Windows/Mac machine, or the Linux-native follow-up instead).

---

## GAP SUMMARY (counted)

| Priority | Gaps | Close now | Needs his decision/action |
|---|---|---|---|
| 1 — Unblock V4 | G1–G6 (6) | G1, G2, G4, G6 (4) | G3 (donor clips), G5 (merges) |
| 2 — V4 → V5 | G7–G11 (5) | G7, G9, G10, G11 (4) | G8 (Adobe ID) |
| 3 — V5 → V6 | G12–G14 (3) | G12, G14 (2) | G13 (shugorei cost) |
| 4 — Owner | G15–G18 (4) | — | G15, G16, G17, G18 (4) |
| **Total** | **18** | **10** | **8** |

**The 10 that close now (no owner decision needed):** G1 Tahoma2D, G2 Rhubarb, G4 satsuei as a required stage, G6 CONSOLIDATED-PIPELINE.md, G7 3D previs → draw-over, G9 bank system, G10 expression range per personality, G11 leitmotif map + temp-score + cue sheet, G12 split-cour gate, G14 Krita.

**The 8 that need him:** G3 donor clips + who records, G5 merge approvals, G8 Adobe ID for Mixamo, G13 what calling Ara costs, G15 accept an unprotected quick link or wait, G16 one Prisma export from his phone, G17 bare-body route, G18 Spitfire sign-in + Windows/Mac machine.
