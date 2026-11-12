# Photosensitivity Safety

**Plain words first:** the Boochie sword clip the owner flagged is NOT over the
line. It passes both the world rule (WCAG) and the Japan broadcast rule.
One other clip IS over the line on the Japan rule: cut000a-v5, the diary-hands
cut he loved. It needs a fix before it ships. Everything else passes. This
doc is the record, the fixes, and the standing gate that stops this from
ever shipping unmeasured again.

## 1. The headline, in plain words

- **Boochie sword v2-fixed (the clip he flagged): PASSES.** At most 1 flash
  per second. Zero red flashes. The biggest brightness swing in the whole
  clip is 0.208 — small. It is not a seizure risk by either standard.
- **cut000a-v5 (diary hands, 12 seconds): FAILS the Japan rule.** It has 8
  flashes that chain together into a flashing passage 2.25 seconds long.
  Japan says no flashing passage may run longer than 2 seconds. It passes
  the world rule (WCAG) because it never goes over 3 flashes in one second,
  but the Japan rule is stricter about how LONG flashing goes on, and this
  clip goes on too long. It also has the biggest single brightness swing in
  the whole set: 0.637 at 9.5 seconds, where a full pink twinkle field cuts
  straight to the full black-and-white room. That cut needs fixing.
- **cut000b-v1 (cast as manga): PASSES, but only just.** Its worst second
  (11.75–12.75 seconds, the pink speed-lines panel) has exactly 3 flashes —
  right on the WCAG limit. One more flash in that second and it would fail.
  The speed-lines panel is the thing to watch.
- **Everything else passes both rules**, including the shugorei douga, the
  SFX demos, cut000c-v3, cut000d-v1, and CUT 101 v3.
- **The sword clip's jumpiness is real, but it is a different problem.**
  Measured from the files: the sword clips change 0.20–0.27 of the picture
  every frame, while every other clip changes 0.01–0.10. That is the
  old-drawings wobble — the face is redrawn every frame and jumps. It
  feels fast and jumpy because it IS fast and jumpy. But jumpiness is not
  flashing. Flashing is brightness going up and down, up and down. The
  sword clip's brightness barely moves. So: the seizure worry is answered
  (it is safe), and the smoothness worry stays open as a rebuild question
  (see section 6).

## 2. What gives people seizures, visually

Photosensitive epilepsy is epilepsy triggered by visual stimuli. About 1
person in 4,000 has it. About 5% of people with epilepsy are photosensitive.
It is 5 times more common in ages 7–19 than in adults, and about twice as
common in females. Most people who have it do not know they have it until
it happens — that is why a warning card is not enough, and why the rules
are about the pictures themselves, not about warning people.

### Flash frequency — the danger band

The danger band is 3 to 30 flashes per second, with peak sensitivity
around 15 to 20 flashes per second. Below 3 per second, flashing is
generally safe. Above 30 per second, the eye and brain start to blur it
together. The worst place is in the middle. That is why every rule in this
doc is written in flashes per second.

- **WCAG 2.3.1 (the world web rule):** no more than 3 flashes in any
  one-second period. A flash is a pair of opposing brightness changes:
  the picture gets brighter then darker (or darker then brighter), where
  each change is at least 10% of the maximum brightness, and the darker
  side is below 0.80 brightness. A clip also passes if the flashing area
  is small — 0.006 steradians or less, about 25% of any 10-degree field
  of vision. Source: https://w3c.github.io/wcag21/understanding/three-flashes-or-below-threshold.html
- **Japan broadcast rules (after Porygon, see section 3):** flashing with
  red may not go faster than 3 times per second; flashing without red may
  not go faster than 5 times per second; no flashing passage may run
  longer than 2 seconds total; stripes, whirls and concentric circles
  must not be the dominant element of a shot. Source:
  https://www.animenewsnetwork.com/answerman/2016-06-08/.102956 and
  https://en.wikipedia.org/wiki/Pok%C3%A9mon_Shock

### Brightness and contrast — how big a change counts

A brightness change only counts as a flash if it is big enough: at least
10% of the maximum brightness, with the darker side below 0.80. Small
brightness wobbles do not count. But a full-screen cut from a bright
picture to a dark picture — or from white to black — is a big change, and
if it goes back and forth, it is flashing. How much of the screen flashes
matters too: a small flashing corner is less dangerous than the whole
screen flashing. That is why the area rule exists, and why full-screen
transitions are the most dangerous thing we make.

### Colour — why saturated red is the worst

Saturated red flashing is the most provocative colour. The WCAG red-flash
rule is separate and stricter in practice: a red flash is a pair of
opposing transitions involving saturated red, where red is at least 80%
of the total colour (R / (R+G+B) >= 0.8) and the red-ness change is more
than 20 on the (R-G-B) x 320 scale, for both transitions. Red-blue
alternation is the worst combination — that is exactly what the Porygon
episode did. Our show uses a lot of red (Ara, the red light-bodies) and a
lot of pink, so red flashing is the thing we have to watch hardest. Pink
is not saturated red, but deep red is, and we measure both.

### Patterns — stripes, checkerboards, circles

High-contrast regular patterns can trigger seizures even without flashing:
stripes, checkerboards, concentric circles, swirls, and fine alternating
black-and-white lines. The lines in a speed-lines panel, if they flicker
or move fast, read to the brain like flashing. The Japan rules name
stripes, whirls and concentric circles directly. Our speed-lines panels
(Montray skate, 000B) are the pattern risk in our show.

### What a warning card does and does not do

A warning card at the start of a show tells people who KNOW they are
photosensitive to look away. It does nothing for the people who do not
know — and most people who have a first seizure from a screen did not
know. A warning card never makes over-threshold flashing safe. The rules
above are the safety; the card is only a courtesy on top.

## 3. The Porygon incident — why these rules exist

On December 16, 1997, episode 38 of Pokemon, "Electric Soldier Porygon"
(Denno Senshi Porygon), aired once on TV Tokyo. In it, Pikachu's electric
attack blows up virtual missiles, and the animators drew the explosion as
a red-blue strobe: the colours alternated every frame at 24 frames per
second, so each colour flickered at about 12 flashes per second — right in
the peak danger band. The strobe ran for about 4 seconds.

- 685 children were taken to hospital by ambulance (310 boys, 375 girls).
- More than 150 were admitted. 2 stayed in hospital more than 2 weeks.
- About 80 to 100 had genuine photosensitive seizures. The rest had
  psychogenic symptoms (real distress, not seizures).
- The series was suspended for 4 months. The episode was never rebroadcast
  anywhere, and never released on home video.
- Porygon, the character the episode was named after, never appeared in
  an action role in the anime again — even though Pikachu's attack, not
  Porygon, caused the flashing.

What changed after: Japanese broadcasters and medical officials met and
wrote the guidelines in section 2 (red 3/second, any colour 5/second, no
flashing passage longer than 2 seconds, no dominant stripes/whirls/
circles). TV Tokyo came back in April 1998 with a disclaimer before each
episode: watch in a lit room, sit far from the screen, stop if you feel
unwell. Broadcasters added the same warnings to shows for young children.
The studio OLM went back and edited every rapid flashing scene in the
first 37 episodes — dimming the light, slowing the flashes, redoing the
opening so four Pokemon shared a spotlight screen instead of one. 4Kids,
the US dub company, slowed the flashing and altered the lighting for the
American release. The Harding test (section 4) is now run on Japanese TV
and streaming anime: no more than one flashing light every 10 frames at
29.97 frames per second — about 3 per second. Footage can clear, fail, or
"pass with a warning", in which case the video's brightness is
automatically turned down.

Sources: https://en.wikipedia.org/wiki/Pok%C3%A9mon_Shock,
https://pokemon.fandom.com/wiki/TB038:_Denn%C5%8D_Senshi_Porygon,
https://www.animenewsnetwork.com/answerman/2016-06-08/.102956,
https://www.mentalfloss.com/entertainment/tv/when-pokemon-sent-hundreds-viewers-hospital

## 4. What real studios actually do

The rules in section 2 are the paper. This section is what production
actually does with them. Every claim here has a source. Where a studio's
internal practice is not public, that is said plainly.

### The check happens at delivery, on the finished master

The Harding Flash and Pattern Analyser (FPA) is the industry-standard
test. It is proprietary software from Cambridge Research Systems, built on
the research of Professor Graham Harding (Aston University), and it
implements the Ofcom guidelines. It watches the finished video frame by
frame, logs luminance flashes, red flashes and spatial patterns that go
over the limits, and either passes the programme (and generates a pass
certificate) or fails it. It exists in file-based and tape-based versions,
up to 8K. The first PSE test was developed by Cambridge Research Systems.
Since the Digital Production Partnership (DPP) technical requirements
(UK, updated November 2018), the test is properly called a PSE test, and
the DPP PSE Devices document lists the approved test devices.
Source: https://en.wikipedia.org/wiki/Harding_test

If a programme fails, the fix is a re-edit: cut down the number of
flashes in the scene, and/or turn down the intensity of the colours (most
of all saturated red). After the re-edit, the WHOLE programme must be
re-tested to get the certificate. A pass on an early cut does not carry
over to a later cut. Source: same.

UK television ads go through the same test before they can air: the
Broadcast Code of Advertising Practice requires TV ads to pass a PSE
test, and Clearcast (the company that clears ads for UK commercial
broadcasters) PSE-checks every ad before clearance. Remote testing exists
(HardingTest.com / Onelineflashtest.com, launched 2010). The test is also
used in Japan, particularly for anime on broadcast TV and streaming.
Source: same.

Post-production houses buy the test box as delivery equipment. Finalize
Media (Bristol, 2008) bought a Harding FPA "to assist in post production
delivery"; its operator called it "an essential piece of equipment for any
post production company working with major broadcasters". Offending areas
are corrected and a test certificate issued. Source:
https://www.4rfv.co.uk/industrynews/82674/photosensitive_epilepsy_tackled_by_finalize

The UK rules predate Porygon: after a 1993 Pot Noodles advert caused
seizures in three people, the ITC (the regulator before Ofcom) introduced
guidelines for flashing images and regular patterns. Source: same.

### Netflix — the clearest public streaming pipeline

Netflix publishes its photosensitivity rules, so this is the best public
picture of how a big streamer runs the check:

- PSE compliance testing (Harding, or any algorithm that complies with
  ITU-R BT.1702) must be done for ALL animated content.
- Only Netflix original animated and anime productions REQUIRE testing
  right now. Some live-action titles are flagged by Netflix on risk
  factors. QC partners test only when a Netflix PT&O Specialist asks.
- Thresholds must match ITU BT.1702. The final test runs on an HDR
  master OR an SDR trim. Spatial pattern checking must be turned on
  (older ITU 1702 versions do not define spatial pattern parameters).
- Accepted tools: Cambridge Research Systems FPA Desktop, FPA Server,
  HardingFPA FX plug-in, Telestream Aurora, Interra Baton, Venera Pulsar
  Professional with Harding PSE option, LWKS QScan. Tools that need the
  content uploaded to third-party cloud storage or compute must NOT be
  used.
- The finishing/QC facility runs the test software, tests the master, and
  supplies the report. An early check gives the editor, VFX team and
  colourist time to fix a problem — but a later edit or grade can change
  the result, so an early pass does NOT replace testing the finished
  delivery version.

Sources: https://partnerhelp.netflixstudios.com/hc/en-us/articles/360048850953-Photosensitive-Epilepsy-Test-Results-Submission-Instructions
and Netflix Originals Delivery Specifications OC-3-0 (June 2017) / OC-3-3
(July 2019), and https://divfx.tashitrieu.com/wiki/distribution-deliverables/

ITU-R BT.1702-1 (from January 1, 2019): all TV programmes must be tested
with PSE algorithms. The producer AND the broadcaster can be liable for a
breach. Source: https://www.veneratech.com/blogs/automated-file-qc-system-for-photosensitive-epilepsy-pse

### Japan — how the rules land inside anime production

The post-Porygon guidelines were NEVER legally enforced. Anime News
Network (2016): "These provisions were never legally enforced... they were
adopted industry-wide, and continue to guide how anime is created to this
day." The industry polices itself, and the broadcasters run the test.
Source: https://www.animenewsnetwork.com/answerman/2016-06-08/.102956

The one documented in-studio fix is OLM's, after Porygon (section 3):
OLM edited every rapid flashing scene in the first 37 episodes, dimmed
the lighting, reduced flashing visuals including in the opening theme, and
used those changes as the base for future episodes. The opening was
redone so four Pokemon shared a spotlight screen instead of one. Scenes
were dimmed down, slowed down, or both. Source:
https://pokemon.fandom.com/wiki/TB038:_Denn%C5%8D_Senshi_Porygon

That tells us where the fix lands in a studio: at the EDIT / COMPOSITE
stage. Dim the light, slow the flash. In anime production that stage is
satsuei (photography / compositing) — the marriage of everything the other
departments made into the finished picture, including filtering to make it
harmonious. The satsuei director owns the finished picture. (Example:
ufotable's photography director Yuichi Terao, who runs their in-house
digital department.) So the satsuei director is the role whose hands are
on the dimming and slowing fix. NOTE: no studio publishes "our satsuei
director runs the PSE check" as a named procedure. The ownership is
inferred from the role's definition plus OLM's documented fix, not from a
published procedure. Source for the role definition:
https://blog.sakugabooru.com/2018/05/10/fate-stay-night-heavens-feel-i-presage-flower-production-notes/

Other facts from the Japan side: 4Kids slowed the flashing lights and
altered lighting and speed for earlier episodes of the US release. An
Italian study (2000) backed the rules: photosensitive people show an
extreme brain response to flickering at high contrast, especially 4–10
flashes per second. Dragon Ball Kai/Super, as new versions of old
animation, had to be retooled to fit the guidelines; old animation that
predates the rules is allowed to air as it is. Sources: ANN Answerman
(same link as above).

### Who checks, and at what stage — the public record

- **Design stage:** the guidelines themselves are the design constraint.
  Red flashing is avoided in design; stripes, whirls and concentric
  circles are not made the dominant element of a shot. No studio
  publishes a "design review for PSE" role; the constraint lives in the
  shared industry rules.
- **Composite / satsuei stage:** the fix lands here (OLM: dim, slow).
  The satsuei director owns the finished picture.
- **Final master QC:** the Harding FPA / PSE test is run by the
  broadcaster, the finishing/QC facility, or a clearance house (Clearcast
  for UK ads; Netflix PT&O plus branded QC partners for Netflix
  originals). The test produces a pass certificate.
- **Broadcast clearance:** the broadcaster is responsible no matter where
  the material came from. Ofcom on the BBC 2012 Olympics logo breach
  (a 45-frame, about 2-second sequence with too many flashes): "Irrespective
  of the source, it is the responsibility of the broadcaster to ensure that
  material it transmits complies." Source:
  https://www.pinsentmasons.com/out-law/news/bbc-broke-epilepsy-rule-with-flashing-olympics-logo-rules-ofcom

### What is NOT public — said plainly

No public source was found describing the internal PSE practice of any
individual major studio — Toei, MAPPA, ufotable, Production I.G, Trigger,
or others. Searches for each studio name plus photosensitive / flash check
/ satsuei returned studio histories and compositing explainers, but no PSE
procedure, no named checker role, and no stage gate. What IS public is:
the industry-wide guidelines, the broadcaster/QC test at delivery, OLM's
documented fix, and the Netflix delivery requirements. This doc does not
invent a studio internal procedure. Our own gate (section 7) is OUR
procedure, modelled on the public pipeline above — the check runs on the
finished clip, at the gate, before it is shown or shipped — not a claim
about how a named studio works.

## 5. Our measurements

Measured from the files with `tools/photosensitivity/check_flash.py`
(section 7). The script reads every frame, takes the mean relative
luminance and the saturated-red fraction per frame, finds brightness
reversals (a flash = one full on-off cycle: a pair of opposing changes),
and counts flashes in every rolling 1-second window. It also measures the
longest flashing passage (a run of 3 or more flashes with less than 1
second between them) and the biggest brightness swing in any 1 second.

Two counting mistakes were found and fixed before these numbers were
reported, and they are recorded here so nobody repeats them:
1. The first version counted overlapping pairs of transitions, which
   double-counts sustained flashing (a 2-flash-per-second strobe read as
   3–4). A flash is one full on-off cycle, so pairs are now grouped
   without overlap. That correction moved cut000a-v5 from 4 flashes/sec
   to 2, and cut000b-v1 from 5 to 3.
2. The first run-length measure used overlapping 1-second windows, which
   inflated every passage by about 2 seconds. A passage is now measured
   from the first flash to the last flash in the run, and a passage needs
   at least 3 flashes — one or two slow brightness swells are not a
   strobe. That correction moved cut000b-v1's passage from 3.46s to 1.58s
   (pass) and cut101-v3's single slow swell from 2.67s to no passage
   (pass). cut000a-v5's passage went from 3.54s to 2.25s — still over
   the 2-second limit, so its fail stands on the corrected measure.

The "area %" column is the fraction of pixels whose brightness changes by
at least 10% between consecutive frames, at the worst frame. It is a
conservative upper bound on the WCAG flash area, not the WCAG area
itself: in hand-drawn animation almost every pixel is redrawn every
frame, so this number is high (59–98%) in every clip. It does not by
itself mean the frame is flashing. The verdicts rest on the flash counts
and passage lengths, not on this column.

| Clip | Max flashes/sec | Max red/sec | Longest passage | Biggest 1-sec swing | WCAG | Japan |
|---|---|---|---|---|---|---|
| sword v2-fixed (flagged) | 1 | 0 | — | 0.176 at 1.52s | PASS | PASS |
| sword v3 | 0 | 0 | — | 0.130 at 3.85s | PASS | PASS |
| sword v2 | 1 | 0 | — | 0.172 at 1.63s | PASS | PASS |
| sword v1 | 1 | 0 | — | 0.133 at 2.29s | PASS | PASS |
| cut000a-v5 | 2 | 0 | **2.25s** | **0.637 at 9.5s** | PASS | **FAIL** |
| cut000b-v1 | 3 | 0 | 1.58s | 0.455 at 6.92s | PASS | PASS |
| cut000c-v3 | 1 | 0 | — | 0.196 at 4.88s | PASS | PASS |
| cut000d-v1 | 0 | 0 | — | 0.162 at 17.0s | PASS | PASS |
| SFX demo: stand-awakening | 0 | 0 | — | 0.034 at 0.67s | PASS | PASS |
| SFX demo: stand-blender | 0 | 0 | — | 0.245 at 0.54s | PASS | PASS |
| shugorei douga v1 | 1 | 1 | — | 0.250 at 1.90s | PASS | PASS |
| CUT 101 v3 | 1 | 0 | — | 0.141 at 12.04s | PASS | PASS |

Full detail (flash totals, worst windows, peak red fractions) is in
`tools/photosensitivity/results.json` alongside the script.

### The flagged sword clip, second by second

- 2 general flashes in the whole 9.62-second clip. Max 1 per second.
  Worst window 1.48–2.48 seconds.
- 0 red flashes. Peak saturated red 0.1% of the frame (at 0.52s).
- Biggest brightness swing over the whole clip: 0.208. Biggest single
  second: 0.176 at 1.52s.
- The clip is safe by both rules. There are no seconds over the line to
  name, because no second is over the line.

### cut000a-v5, second by second (the fail)

- 8 general flashes in 12 seconds. Max 2 per second (worst window
  0.83–1.83 seconds) — that passes the rate rules. The fail is the
  passage: the flashes chain together for 2.25 seconds, over Japan's
  2-second limit.
- Biggest single-second brightness swing in the whole set: 0.637 at 9.5
  seconds. Checked own-eyes: at 9.5s the frame is a full pink twinkle
  field; at 10.0s it is the full black-and-white room (Tammy at her
  desk). The cut from the pink field to the room is a near full-range
  brightness swing across the whole screen. That is the single most
  dangerous second in any of our clips.
- 0 red flashes. Peak saturated red 1.2%.

### cut000b-v1, second by second (the borderline pass)

- 7 general flashes in 13.33 seconds. Max 3 per second — exactly on the
  WCAG limit — in the window 11.75–12.75 seconds. Checked own-eyes: that
  window is the pink speed-lines panel (Montray skate), diagonal black
  speed lines on pink with white star sparkles. Fine alternating lines
  plus sparkles is the pattern-flicker risk from section 2.
- Longest passage 1.58 seconds — passes the Japan 2-second rule, but not
  by much.
- Biggest single-second brightness swing: 0.455 at 6.92 seconds.
  Checked own-eyes: that is the cut into panel 6, Ozzie's face close-up
  (dark face panel after a light panel).
- 0 red flashes. Peak saturated red 1.4%.

### The jumpiness, measured (separate from safety)

Mean frame-to-frame change (how much of the picture is different from the
frame before, averaged over the clip):

- sword v2: 0.266. sword v2-fixed: 0.196. sword v3: 0.095.
- Every other clip: 0.009–0.102. CUT 101 v3: 0.012. cut000b-v1: 0.037.

The sword clips redraw nearly the whole frame every frame (a new drawing
on ones at 48fps, with the face redrawn every frame). That is why they
feel fast and jumpy. It is a real, measured defect — but it is a
smoothness defect, not a flashing defect. The fix for it is a rebuild
with pixel-locked faces, not a safety fix. Do not conflate the two.

### Red notes

- shugorei douga v1: 2 red flashes total, max 1 per second, peak
  saturated red 16.4% of the frame at 4.25 seconds (Ara's red field in
  the hero shot). Passes both rules. The red wash in the hero (Quezada
  reading red instead of black-and-pink) is a likeness defect, not a
  safety fail — it is already flagged separately.
- No other clip goes above 1.4% saturated red.

## 6. The fixes

### The sword v2-fixed clip — no safety fix needed

It passes both rules. Nothing about it needs to change for safety. The
owner's question was whether it could give people seizures: measured from
the files, the answer is no.

What DOES need work, separately, is the smoothness: the face wobble
inside each expression run (the old drawings redraw the face every frame
and the head jumps). That is a rebuild question — pixel-locked faces,
drawn once per hold — not a safety fix, and not something a contrast or
timing tweak would cure. The two small gate notes (one framing jump from
close-up to medium; the first fierce frame of the second half opening
with a slight smile for one frame) are also not safety issues.

### cut000a-v5 — the fix (Japan fail)

Target: no flashing passage longer than 2 seconds, and the 9.5-second
swing brought down.

1. **Break the passage.** The 8 flashes chain across 2.25 seconds. Insert
   a hold — one steady drawing held for at least 12 frames (0.5s at
   24fps) — in the middle of the passage, or split the twinkle beat with
   a fade. Either one breaks the chain below 2 seconds.
2. **Fix the 9.5-second cut.** Do not cut straight from the full pink
   twinkle field to the full black-and-white room. Fade through a
   mid-tone (a grey-pink, about 0.5 brightness) over at least 6 frames
   (0.25s), or dim the twinkle field's white star to half brightness
   before the cut. Target: the single-second swing at that cut under
   0.30 (it is 0.637 now).
3. **Re-test the whole clip after the fix.** A pass on the old cut does
   not carry over — the same rule the studios use (section 4).

### cut000b-v1 — the watch item (borderline pass)

It passes, but its worst second is exactly on the WCAG limit (3/sec) and
its passage is 1.58s against a 2s limit. When it is next revised:

1. **Slow the speed-lines panel (11.75–12.75s).** Hold each speed-lines
   drawing 2 frames instead of 1, or fade the white sparkles in over 3
   frames instead of popping them. That drops the worst second below 3.
2. **Soften the panel-6 cut (6.92s).** Fade into Ozzie's face panel over
   3–4 frames instead of a hard cut from the light panel. Target: the
   single-second swing under 0.30 (it is 0.455 now).

### General fixes, for any clip that fails

These are the fixes the studios use (section 4), with amounts:

- **Flash-rate cap:** no more than 3 flashes in any second (red: 3;
  non-red: 5 under Japan). If a second is over, hold a drawing or cut a
  flash out of that second.
- **Contrast reduction:** turn down the brightness swing. A full white to
  full black cut is a 1.0 swing; keep single-second swings under 0.30.
  Dim the bright side, lift the dark side, or fade through a mid-tone.
- **Red desaturation:** if a red flash fails, desaturate the red (pull it
  toward pink or grey) or shrink the red area. Saturated red is the most
  provocative colour; pink is not the same risk.
- **Fade transitions:** replace hard cuts between a bright picture and a
  dark picture with a fade of at least 6 frames (0.25s at 24fps, 12
  frames at 48fps) through a mid-tone.
- **Limit the full-screen flash area:** if flashing must happen, keep it
  to part of the frame (under 25% of the field of vision). A flashing
  corner is far less dangerous than a flashing full screen.
- **Warning card:** a card at the start of an episode is a courtesy for
  people who know they are photosensitive. It never makes over-threshold
  flashing safe, and it never replaces the fixes above.

## 7. The standing gate

**Every clip gets the flash check before it is shown to the owner or
staged for merge. No exceptions.** This is the rule from now on, modelled
on the public pipeline in section 4 (the check runs on the finished clip,
at the gate, before it ships — the same place the studios and the
broadcasters run it).

The check script lives at `tools/photosensitivity/check_flash.py`. It is
our own implementation of WCAG 2.3.1 plus the Japan broadcast thresholds.
It is not the Harding FPA (that is proprietary software) and it does not
check spatial patterns (stripes, checkerboards, circles) — a human still
has to look at the frames for those. What it does check, from the files,
frame by frame:

- general flashes per second (WCAG limit 3; Japan limit 5 non-red)
- red flashes per second (WCAG limit 3; Japan limit 3)
- longest flashing passage (Japan limit 2 seconds)
- biggest brightness swing in any 1 second (flag if over 0.30)
- peak saturated-red fraction of the frame

Run it:

```
python3 tools/photosensitivity/check_flash.py --batch --json results.json <clip1.mp4> <clip2.mp4> ...
```

Exit code 0 means every clip passed both rules. Exit code 1 means at
least one clip failed — read the table and `results.json` for which clip
and which second. A failed clip is fixed and the WHOLE clip is re-tested
after the fix. A pass on an old version never carries over to a new
version.

The gate order is: **check first, then show.** The sword clip was shown
to the owner before it was checked. That is the order this gate reverses.
Nothing ships — to the owner, to a branch, to a post — until the check
has run and passed.

## 8. Sources

- WCAG 2.3.1 Three Flashes or Below Threshold:
  https://w3c.github.io/wcag21/understanding/three-flashes-or-below-threshold.html
- Harding test / PSE testing: https://en.wikipedia.org/wiki/Harding_test
- Pokemon Shock: https://en.wikipedia.org/wiki/Pok%C3%A9mon_Shock
- Dennō Senshi Porygon: https://pokemon.fandom.com/wiki/TB038:_Denn%C5%8D_Senshi_Porygon
- Anime News Network, Answerman — why animation techniques were banned:
  https://www.animenewsnetwork.com/answerman/2016-06-08/.102956
- When Pokemon sent hundreds of viewers to hospital (Mental Floss):
  https://www.mentalfloss.com/entertainment/tv/when-pokemon-sent-hundreds-viewers-hospital
- The Pokemon seizure incident (Bosnan):
  https://www.bosnan.net/controversies/pokemon-epilepsy-1997
- Ofcom Broadcasting Code, rule 2.12/2.13 (BBC Olympics logo breach):
  https://www.pinsentmasons.com/out-law/news/bbc-broke-epilepsy-rule-with-flashing-olympics-logo-rules-ofcom
- Netflix PSE test submission instructions:
  https://partnerhelp.netflixstudios.com/hc/en-us/articles/360048850953-Photosensitive-Epilepsy-Test-Results-Submission-Instructions
- Netflix Originals Delivery Specifications OC-3-0 / OC-3-3 (PSE testing
  required for all animated content)
- Distribution deliverables / Harding testing in the finishing pipeline:
  https://divfx.tashitrieu.com/wiki/distribution-deliverables/
- Finalize Media Harding FPA acquisition:
  https://www.4rfv.co.uk/industrynews/82674/photosensitive_epilepsy_tackled_by_finalize
- Automated file QC for PSE / ITU-R BT.1702-1:
  https://www.veneratech.com/blogs/automated-file-qc-system-for-photosensitive-epilepsy-pse
- Satsuei (photography) role definition, ufotable Heaven's Feel notes:
  https://blog.sakugabooru.com/2018/05/10/fate-stay-night-heavens-feel-i-presage-flower-production-notes/
- Measurements: `tools/photosensitivity/results.json` (this repo) and
  `tools/photosensitivity/check_flash.py` (the script that made them).
  Research notes: workdir `~/workspace/_photosensitivity-safety-20261112/RESEARCH.md`.
