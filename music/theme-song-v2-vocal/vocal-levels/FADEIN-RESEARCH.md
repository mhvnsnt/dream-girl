# RESEARCH — Industry-standard vocal fade-in (3x EN entrance)
Date: 2026-11-13. Task: the 3x EN vocal "comes in with a real strong loud note
right at the start" — owner wants it to fade in smooth, like an anime song /
official song. His suggestion: count 1-2-3-4, then on 5 hit 100%.

## Sources consulted
1. swellai.com — "How to fade in Audacity"
   https://www.swellai.com/blog/how-to-fade-in-audacity
2. mixmasterai.co — "Audio Fade In / Fade Out"
   https://www.mixmasterai.co/tools/fade-tool
3. which-50.com — "How To Add Fade In And Fade Out Effects To Music"
   https://which-50.com/how-to-add-fade-in-and-fade-out-effects-to-music/
4. sageaudio.com — "How to Create Fades During Mastering"
   https://www.sageaudio.com/articles/how-to-create-fades-during-mastering
5. filmdaft.com — "Constant Gain vs Constant Power | Which Crossfade to Use"
   https://filmdaft.com/crossfades-in-premiere-pro-explained/
6. music.arts.uci.edu — "Amplitude and decibels" (Max Cookbook)
   http://music.arts.uci.edu/dobrian/maxcookbook/amplitude-and-decibels
7. W3C public-audio list — "Fading sound in and out" (2014)
   https://lists.w3.org/Archives/Public/public-audio/2014JulSep/0126.html

## Findings

### (a) LENGTH — the owner's 1-2-3-4-then-5 IS the standard
- "For song intros, match your fade-in duration to musical phrases — typically
  4, 8, or 16 beats depending on tempo and style. This alignment creates a
  natural entrance that respects the music's inherent structure." (swellai)
- Music intros: 1–3 seconds is the natural range (toolgrid); fade-ins 0.5–1.5s
  for background music, 1–3s for a standalone track (which-50); pop/rock
  intros 3–5s (swellai); "a 3-second fade-in usually feels the most
  professional" for intro music (manualdobruxo).
- At 150 BPM: 1 beat = 0.4s, 1 bar (4 beats) = 1.6s.
- **The owner's count — 4 beats then full on beat 5 — is exactly 1 bar =
  1.6s at 150 BPM.** That is the textbook phrase-matched fade-in: one bar,
  landing on the downbeat of bar 2. His instinct matches the standard.
- CHOSEN: **1.6s (1 bar, 4 beats), full level reached at beat 5 (t = 1.6s).**

### (b) CURVE — logarithmic / equal-power, NOT linear
- "Log curves track human loudness perception and sound natural; linear curves
  are more abrupt at the tail." (mixmasterai)
- "Logarithmic fades are the most commonly used fades when mastering and are a
  good go-to... Logarithmic fades are the most natural sounding fades...
  Logarithmic fades closely mimic how we hear." (sageaudio)
- "Human perception of loudness is logarithmic in nature, so exponential
  decays of loudness feel 'smoother' to us than linear decays." (W3C)
- "A linear fade subjectively seems to have too drastic an effect with low
  slider positions, and too slight an effect at higher slider positions."
  (UCI Max Cookbook)
- "Constant Power [equal-power]... uses curves that keep the perceived
  loudness steady, so the transition sounds smooth with no dip. Use Constant
  Power for smooth blends, especially dialogue." (filmdaft)
- CHOSEN: **equal-power (quarter-sine) curve — ffmpeg afade curve=qsin.**
  For a fade-IN this rises quickly at first then tapers gently into full
  level, which is the logarithmic shape the ear reads as smooth. Linear
  (tri) was rejected: it sounds like a volume cut at the start and drags at
  the end.

### (c) START LEVEL — from silence to full
- "A fade-in represents the gradual increase of volume from silence (or a
  lower level) to the normal volume of your audio track." (swellai)
- "When you fade in sound... you're starting at 0% and climbing to 100%."
  (manualdobruxo)
- CHOSEN: **from silence (-inf) to full (0 dB relative) over 1.6s.** The
  first note emerges from nothing instead of hitting at full level.

### (d) WHAT GETS FADED — vocal bus only, not the whole mix
- The song's beat is already playing at full level; only the VOCAL is
  entering. Fading the whole mix would duck the beat for no reason.
- CHOSEN: **afade on the vocal bus only, after parallel compression +
  presence lift (so the compressor doesn't fight the fade), before the
  sidechain split (so the duck follows the faded vocal).** The instrumental
  is untouched.

## APPLIED
- ffmpeg: `[voc0]afade=t=in:st=0:d=1.6:curve=qsin[voc]` in mix_v21fi_en.txt
- Output: dream-girl-theme-vocal-3x-en-fadein.mp3/.wav (3x EN mix + 1-bar
  equal-power fade-in on the vocal only). The unfaded 3x EN is preserved
  as dream-girl-theme-vocal-3x-en.mp3/.wav.
- Video: re-muxed from the verified 2391f intro source, NO -shortest flag
  (that flag was the bug that cut 4 frames in the earlier muxes).
