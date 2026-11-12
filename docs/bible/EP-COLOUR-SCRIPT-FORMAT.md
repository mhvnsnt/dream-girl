# EPISODE COLOUR-SCRIPT FORMAT — Dream Girl

**Status:** v1, staged 2026-11-12 (Production pull-in, Batch C). Format adapted from
Mochiichao Diamond `show/bible/EP-COLOUR-SCRIPT-FORMAT.md` (Pixar colour-script method:
header block, beat table, fill rules, gate additions) — the format only. All Dream Girl
content below is Dream Girl's: diary/pink, B&W manga intro, selective-colour scenes,
sketch transitions, belt-buckle pops.

Read with: `docs/bible/COLOR-SYSTEM.md` (Part 2 system + colour gate) and
`docs/bible/LIGHTING-SYSTEM.md` (keys, shift protocol, per-scene sheet).

No new colour decisions are made here. This is a **format**: fields, rules for filling
them, and the checks that tie an episode script to the systems that already govern
colour and light.

---

## 1. What a colour script is

The colour script (Pixar method) is a one-glance map of an episode's colour *over time*:
one panel or line per beat giving dominant colour, value, and saturation, so the
emotional arc is visible as a colour arc before a single scene is graded. Its production
functions: (i) the arc is *decided* once, up front; (ii) every scene grade is checked
against its line; (iii) deviations are deliberate (a scripted spike/shift) or errors —
never accidents.

Dream Girl's arc is fixed by the bible: B&W manga over pink, pulling into full colour,
with selective-colour scenes through the intro, always back to pastel pink + B&W manga,
ending on the DREAM GIRL title card (CUT 000F, P-012). The colour script is where each
episode's walk through that arc is written down, beat by beat.

## 2. Native format — `EP##-COLOUR-SCRIPT.md` (one per episode)

### 2.1 Header block (mandatory)

```
episode:        EP## — "<title>" (EP01 Part 1 / Part 2 noted where it applies)
arc_statement:  one sentence: what the colour does across the episode
                (e.g. EP01 intro: "B&W manga over pink, pulling into full colour,
                selective-colour flips through the cast beats, back to pink + B&W,
                ends on the title card")
drain_axis:     which channel carries the arc — saturation | value | temperature
                (exactly one primary; Dream Girl intro = saturation: the B&W-to-colour
                pull IS a saturation arc, value held on the diary grade)
shift_licence:  which scenes may run selective-colour / non-canon colour changes
                this episode (default: intro cast beats + sketch transitions only,
                per COLOR-SYSTEM §(c); any addition is OWNER call)
spark_budget:   count + placement of saturated "spark" beats (default ≤1 action
                spike per part + the scripted selective-colour flips + the title
                card; belt-buckle pops and logo sparkles are named sparks, not
                free extras)
```

### 2.2 Beat table (the script itself)

| Beat | Scene | Location grade ref | Dominant | Value | Saturation | The spark |
|---|---|---|---|---|---|---|

- **Location grade ref** points at COLOR-SYSTEM §(d)'s per-location script (dominant
  family + policy) — the episode script *instantiates* grades, never redefines them.
- **The spark** names the single saturated accent the beat is allowed:
  - `SELECTIVE-FLIP (character in colour / background pink-or-B&W)` — or the reverse,
    `SELECTIVE-FLIP (character B&W / background full colour or pink)`. The flip direction
    is part of the entry; a beat that does not name its direction has no flip.
  - `BUCKLE-POP` — a full-color item/prop (e.g. belt-buckle image) popping onto white
    in a sketch transition.
  - `LOGO-SPARKLE` — logo/emblem appearing with sparkles and swirl.
  - `NON-CANON-CHANGE` — a mid-intro non-canon colour change (a flourish; always
    returns to pastel pink + B&W manga).
  - `none` — a beat with no spark writes `none`. "No spark is the spark" is a legal,
    powerful entry.
- Beats follow the episode's locked cut/beat numbering (Dream Girl: CUT-### / frame-map
  numbering — cite the frame map, do not replace it); the colour script is re-issued
  (new version, never overwritten — currency law) when the script version changes.

### 2.3 Per-scene lighting link (mandatory per scene, not per beat)

Each scene row in the episode's lighting plot (LIGHTING-SYSTEM §8.1 sheet) cites:
colour-script beat(s) it serves + location×time key (LIGHTING §3) + any shift-protocol
invocation (LIGHTING §4, named and justified in one line). A scene whose grade cannot
cite a beat line fails the lighting gate (§8.2) — this format is what makes that check
mechanical.

### 2.4 Selective-colour flips (canon device)

Dream Girl canon device (owner, 2026-11-11 22:09 CT): the SELECTIVE-COLOUR FLIP —
background + everything ALL PINK or ALL B&W with the CHARACTER in full canon colorway,
or the CHARACTER all B&W with the BACKGROUND full canon colors or pink. In this format
it is entered as a beat-level spark variant: `spark: SELECTIVE-FLIP (<direction>)`, and
the lighting sheet records the in/out frame addresses. A flip does not consume the
episode's action-spike budget, but every flip is named — none is implied.

## 3. Fill rules

- **F1 — One colour change per cut:** a beat line may move location *or* temperature,
  not both, across a cut boundary; the script's job is to make violations visible.
- **F2 — Value discipline under saturation play:** when saturation is the drain axis,
  value keys stay on the location grade's policy (hue chaos survives on a value leash).
- **F3 — Protected anchors never move:** skin tones, Dion black blood, Quezada marks,
  Valerie fangs/teeth/lips/nose, logo/mark (COLOR-SYSTEM §b) hold under every grade;
  the episode script never re-specifies them.
- **F4 — Variant behaviour is inherited:** likeness-tier reads under each grade follow
  COLOR-SYSTEM §(e); the episode script never re-specifies tiers.
- **F5 — Subtitle/UI colour is not a spark:** subtitle cards use COLOR-SYSTEM §(g)'s
  discipline (TBD — see open items) and are noted in the beat line's spark cell as
  `(+card)` when a card appears.

## 4. Gate additions (join the COLOUR GATE, COLOR-SYSTEM end)

- ☐ Header complete; drain axis single (saturation for the intro arc); shift licence
  within COLOR-SYSTEM §(c)/(d).
- ☐ Every beat line's grade ref resolves to a §(d) location script.
- ☐ Spark budget respected; every spark is named, none implied; every flip names its
  direction.
- ☐ Every scene lighting sheet cites its beat line(s) (§2.3).
- ☐ The script returns to pastel pink + B&W manga and ends on the title card
  (CUT 000F, P-012).

## 5. Wiring points

- Lands in each episode package beside BEAT-SHEET.md / CUE-SHEET.md as
  `EP##-COLOUR-SCRIPT.md` (EP01 Part 1 / Part 2 as separate scripts when the episode is
  split).
- Frame map stays the cut tracker of record: colour-script beats cite CUT-### / frame-map
  entries; the frame map is never rewritten by a colour script.

## 6. Coverage notes

The colour-script method is published production practice (Pixar colour scripts are
extensively documented); the *format* here is adapted from Diamond's native format, and
the *content* is Dream Girl's own bible arc. Open by design: EP01 Part 1 / Part 2 arc
statements and beat tables don't exist yet and are episode work, not format work.
