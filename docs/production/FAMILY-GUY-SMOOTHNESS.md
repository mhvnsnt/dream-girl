# Family Guy Smoothness = Immersion — Research (owner 10:58 CT Nov 12)

Owner's bar: "The shit that really makes it feel like a real show is the FPS / drawings per second that Family Guy does. Family Guy is really smooth, it is not choppy, it almost feels like a real world setting happening even though it is an animation. Just like some animes feel real and smooth — even though Family Guy is real flat and 2D, they do a good job at animating it to where it feels like a real world you can be immersed in."

## 1. Family Guy's numbers (verified from research, not guessed)

- **Delivery frame rate: 24 fps** (23.976 for broadcast). One source says "30 fps because it is made in America, NTSC" — that is the BROADCAST rate, not the animation rate. The animation is produced at the 24fps film standard. (Sources: qa.answers.com; torrentbay S17E16 stream data lists 23.976 fps.)
- **Drawings per second: NOT VERIFIED.** No source found states Family Guy's unique-drawings-per-second (ones vs twos). Do NOT quote a dps number for Family Guy — it is unestablished. What IS established is the timing discipline below.
- **Exposure-sheet timing (Seth MacFarlane, Pardon My Take, March 2026):** every movement is timed in FRAMES on an exposure sheet. MacFarlane's own words: the sheet "tells the animators how many frames from here to here. Is this 48 frames? Or is this 12 frames?" A 48-frame movement = 2 seconds at 24fps (slow, deliberate). A 12-frame movement = 0.5 seconds (quick). The smoothness comes from TIMING DECISIONS per movement, recorded on the sheet — not from a single frame rate.
- **Production time: 10 months to 1 year per 22-minute episode** (MacFarlane, same interview; repeated in an older AOL Television conversation). Multiple episodes run in parallel pipelines.
- **Cost: ~$2.2M per episode** (elderhsquill.org; low end of TV animation is ~$256K per 22-min episode).
- **Production method (verified):**
  - Seasons 1–5 (most of 6, some of 7; Digital eMation): traditionally animated, digital ink-and-paint.
  - Seasons 6–7 (Yearim Productions): Wacom Cintiqs, layouts still hand-drawn.
  - Seasons 8–9: fully digital with hand-drawn layouts.
  - Season 10+: vector-based — but kept the traditional animation look.
  - Software: Toon Boom Harmony (frame-by-frame AND puppet rig; built-in automated lip-syncing; deformation tools; 3D camera). Storyboards animated overseas (India for Family Guy).
  - MacFarlane on shortcuts: "there's just no shortcut. People have tried doing that with computers to make it faster, but it looks like a computer did it." The hand-drawn style is the point.

## 2. The two languages (owner's observation + production grounding)

**Anime = storytelling through BODY LANGUAGE + FULL BODY movements.** The whole body acts: posture, weight shift, full-body follow-through, the character moves THROUGH space. (Dream Girl's standing direction: smooth, realistic, high-dps movement.)

**Family Guy = hand motions + mouth motions + action sequences.** The body mostly stays put in dialogue scenes; the ACTING lives in the hands (gestures drawn frame by frame) and the mouth (lip sync — Harmony has built-in automated lip-syncing; mouth swaps per phoneme). When action comes, Family Guy DOES do action sequences like anime — full-body movement, chases, fights.

**Sanji's video mixes both:** his scenes are dialogue-driven (mouth + hand acting, Family Guy language) with action beats (full-body movement, anime language). That mix is part of why his stuff reads like a real show.

**Mapping for Dream Girl — when each language serves which moment:**

| Moment | Language | Why |
|---|---|---|
| Dialogue / drama / diary moments (Tammy at the desk, Quezada's mirror point) | Family Guy: hand + mouth motion | The acting is in the hands (writing, pointing, holding things close) and the mouth (lip sync). Body mostly still. Smooth hand/mouth motion carries the scene. |
| Storytelling / character moments (Tammy walking across holding her stuff, Terico's shrug, Ozzie's laugh) | Anime: full-body language | Posture, weight, whole-body movement tells the story. The shrug IS the body. |
| Action beats (Boochie sword, Montray trick, Quezada Stand) | Anime: full-body + action | Full-body movement, smear frames, impact frames, broken rhythm. Ones (24 dps). |
| Realization / shock (sketchbook-to-real transition) | Anime: full-body + fps ramp | The world goes sketchbook (12fps) while the camera orbits, then ramps to full color real anime (24 → 40/48+ fps). FPS = character arc. |

## 3. Smoothness = immersion — the mechanism

Why does smooth animation feel like a real world you can be immersed in, even when it is flat 2D? The research gives four mechanisms:

1. **The perception threshold (10–12 images/sec).** The human visual system processes roughly 10–12 individual images per second as separate pictures. Beyond that threshold, the brain perceives MOTION, not a slideshow. 24fps clears it comfortably. Below 24fps, motion reads stuttering or jumpy. (Source: journalism.university, "The Magic of Moving Images.")
2. **Persistence of vision (retinal retention ~1/10th–1/16th of a second).** The retina retains an image briefly after it disappears; a new image arriving before the old one fades merges with it, and the brain reads continuous movement. (Sources: garagefarm.net; studyguides.com.)
3. **Beta movement.** Two similar objects shown briefly in different positions are perceived as a SINGLE object moving between them. This is the illusion film/animation runs on — the brain invents the in-between. (Source: journalism.university, Max Wertheimer 1912.)
4. **Consistent timing + squash-and-stretch.** The 12 Principles (Disney, Johnston & Thomas): squash-and-stretch gives the illusion of weight and flexibility; without it, movement appears stiff and lifeless. Family Guy's exposure sheets give every movement a deliberate frame count (48f vs 12f) — consistent, intentional timing. Choppy holds break the illusion because the brain notices the object STOP being a moving object and become a still picture again.

**The synthesis for Dream Girl:** smoothness is not one number. It is (a) enough drawings per second that the brain never drops back to seeing stills (12 dps floor, 24 dps for action — our V2/V3/V4 standard), (b) deliberate timing per movement (exposure-sheet discipline — every movement gets a frame count, never a guess), (c) squash-and-stretch + follow-through so motion has weight, and (d) the right language per moment (hand/mouth for dialogue, full-body for storytelling and action). A flat 2D drawing feels like a real world when NOTHING in the motion reminds the brain it is looking at stills.

**Tie to our V3/V4 standard:** V3 = action on ones (24 dps). V4 = full standard: action on ones, drama on twos, effects/sound/post polished. The Family Guy research CONFIRMS the direction (owner 08:53 CT): smooth/high-dps is the immersion engine. The new piece is the LANGUAGE MAP above — hand/mouth motion for dialogue scenes is a deliberate technique, not a fallback, and it needs its own drawing budget (mouth swaps + hand gestures drawn per frame, like Family Guy's lip-sync + gesture work).

## 4. Demo spec — choppy vs smooth, same beat, Dream Girl character

**Demo: "Smoothness = Immersion" (spec, not yet built).**
- Same beat, twice, side by side: Terico's comedic shrug (or Tammy's hand writing on the tablet — a hand/mouth dialogue beat, the Family Guy language).
- LEFT: choppy version — 6 dps, long holds, no squash-and-stretch, hands/mouth barely move.
- RIGHT: smooth version — 12 dps on twos for the body, hand gestures + mouth drawn per frame (ones for the hand/mouth motion), squash-and-stretch on the shrug, follow-through.
- Both 4 seconds, 24fps playback. The owner judges which one feels like a real world.
- Build: Blender (Tammy/Quezada/Terico rig) or grid-method drawings; gate own-eyes; stage in the repo with the research doc.
- Status: SPEC LOGGED, not yet built (VM is contested — mocap render + sfx-powers render + Arc run 5 queued).

## Sources

- Seth MacFarlane on Pardon My Take (March 2026): 10 months–1 year per 22-min episode; exposure sheets (48 frames vs 12 frames). Via amkstation.com + fandomwire.com + Instagram reels (Barstool Sports, Pardon My Take).
- Family Guy production method: TV Tropes (Toon Boom / Media Notes), Simple Wikipedia (Toon Boom), earthii.fandom.com.
- Motion perception: garagefarm.net (persistence of vision), journalism.university (phi phenomenon, beta movement, 10–12 images/sec threshold), studyguides.com (flicker fusion 10–16 Hz, 24fps standard), remnote.com (12 Principles, squash-and-stretch).
- Honest gap: Family Guy's exact unique-drawings-per-second is NOT established by any source found. Do not quote it.
