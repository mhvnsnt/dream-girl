#!/usr/bin/env python3
"""Generate the satsuei preset JSONs (tools/studio/satsuei/presets/).

Every preset is a STARTING POINT, not gospel: numbers are INFERRED from the
look each studio is documented to have (see SATSUEI-STUDY.md), calibrated to
the v2 corrected proof chain (glow radius 8 / amount 0.25, saturation 1.06,
brightness 1.02, warm lift R*1.02+3 / B*0.99, low grain). Tune per shot at
sensatsu; if the grade is the first thing you notice, the composite failed.

Schema per preset:
  grade: saturation / brightness / contrast multipliers + lift_rgb (added
    after scaling, 0-255) + temperature ("warm"|"neutral"|"cool").
  glow: type (fog_glow|bloom|hard_glow|halation|none), threshold (0-255
    bright-pass floor), radius (px blur), amount (0-1 screen mix).
  grain: amount (0-1, stddev of added noise / 255) + size ("fine"|"medium").
  light: direction_rule + shadow ("flat"|"soft"|"hard") + shadow_color.
  depth: dof ("none"|"light"|"strong") + multiplane notes.
  camera: allowed moves + notes.
  fx_stack: ordered effect layers, bottom -> top ("Godzilla effects").
  frame_rate: default timing + notes.
  blender_nodes: Compositor node values for build_satsuei_template.py.
  pil_chain: values apply_preset.py uses (same numbers, PIL form).
  provenance: what is PROVEN vs INFERRED + sources.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "presets")
os.makedirs(OUT, exist_ok=True)

BASE_STACK = ["BG", "A-CHAR", "B hair/face", "C second character", "FG",
              "FX", "camera moves", "glow", "grade", "grain"]

STATUS = ("starting point — tune per shot at sensatsu. Numbers are INFERRED "
          "from the studio's documented look, calibrated to the v2 PIL "
          "chain (see SATSUEI-STUDY.md).")

def preset(pid, studio, look, fits, do_not, grade, glow, grain, light,
           depth, camera, fx_stack, frame_rate, blender_nodes, pil_chain,
           proven, inferred, sources):
    return {
        "id": pid, "studio": studio, "look": look,
        "fits_shots": fits, "do_not_use_for": do_not,
        "stack_order": BASE_STACK,
        "grade": grade, "glow": glow, "grain": grain, "light": light,
        "depth": depth, "camera": camera, "fx_stack": fx_stack,
        "frame_rate": frame_rate, "blender_nodes": blender_nodes,
        "pil_chain": pil_chain, "status": STATUS,
        "provenance": {"proven": proven, "inferred": inferred,
                       "sources": sources},
    }

P = {}

P["orange"] = preset(
    "orange", "Studio Orange",
    "CG that reads as 2D: flat cel shadow shapes, stepped motion, restrained finish.",
    ["Any cut where a built element must read as a drawing", "3D-underlay cuts"],
    ["Quiet diary cuts where the CG must disappear entirely — use dreamgirl-house instead"],
    {"saturation": 1.00, "brightness": 1.00, "contrast": 1.00,
     "lift_rgb": [2, 0, 0], "temperature": "warm"},
    {"type": "fog_glow", "threshold": 200, "radius": 6, "amount": 0.15},
    {"amount": 0.02, "size": "fine"},
    {"direction_rule": "One key light per shot; shadows are ONE clean flat shape per face/body — never a soft gradient",
     "shadow": "flat", "shadow_color": "cool grey, never black"},
    {"dof": "light", "multiplane": "Real 3D camera; depth from the camera, not from blur"},
    {"moves": ["truck-in (T.U.)", "truck-back (T.B.)", "pan", "follow",
               "3D rotational moves where the layout allows"],
     "notes": "Stepped motion is the look: render/move on twos or threes."},
    ["gem light / eye shine (local, never a frame wash)", "2D guide correction pass (face/expression, per shot per angle)"],
    {"default": "twos", "notes": "12 drawings/sec default; threes for slow moments; ones only for pans/cloth/ramp."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.8, "size": 6},
     "color_balance": {"lift": [1.02, 1.0, 1.0], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.0, 1.0, 1.0]},
     "lens_distortion": {"use_jitter": True, "dispersion": 0.0},
     "defocus": {"use_zbuffer": True, "fstop": 8.0}},
    {"glow_radius": 6, "glow_amount": 0.15, "glow_threshold": 200,
     "saturation": 1.00, "brightness": 1.00, "contrast": 1.00,
     "warm_lift": [2, 0, 0], "grain_amount": 0.02},
    ["Flat cel shadow shapes via pushed normals (Class Creatives / Hobbes Sakuga breakdown)",
     "2D guide animation + per-shot face correction (SlashFilm Trigun piece)",
     "Variable/stepped frame rate (deep-dive §2.6)"],
    ["Grade warmth, glow radius/amount, grain amount — set to keep the CG reading as drawn"],
    ["https://www.gianlucascattarella.it/blog/studio-orange-3d-anime-2d-look/",
     "https://www.slashfilm.com/1184803/how-3d-anime-specialists-studio-orange-created-the-world-of-trigun-stampede/"])

P["mappa"] = preset(
    "mappa", "MAPPA",
    "Cinematic hybrid: high contrast, expressive bloom, handheld camera, light baked in 3D.",
    ["Action cuts", "Domain/energy-effect cuts", "Any cut that needs a handheld, physical camera"],
    ["Quiet diary cuts — the contrast will shout over the acting"],
    {"saturation": 1.08, "brightness": 1.00, "contrast": 1.12,
     "lift_rgb": [0, 0, 0], "temperature": "neutral"},
    {"type": "bloom", "threshold": 170, "radius": 10, "amount": 0.40},
    {"amount": 0.02, "size": "fine"},
    {"direction_rule": "Light is baked in 3D first, then painted over in 2D — the composite follows the bake, never invents a new light",
     "shadow": "soft", "shadow_color": "graded ambient shadows, warm in light / cool in shade"},
    {"dof": "light", "multiplane": "3D geometry embedded in the layout; hand-refined frames keep the 2D read"},
    {"moves": ["handheld shake", "dynamic rotational layouts", "wide-angle distortion moves",
               "continuous tracking (no speed-line cheats)"],
     "notes": "The virtual camera is a physical lens. If the move would make a viewer dizzy, it is too much."},
    ["3D layout pass", "hand-painted texture overlay (removes clinical CG feel)",
     "effect light pass (domain/energy gets its own lighting)", "bloom"],
    {"default": "twos", "notes": "Ones for the fastest hand-to-hand beats; twos hold the weight."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.65, "size": 8},
     "color_balance": {"lift": [1.0, 1.0, 1.02], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.05, 1.05, 1.05]},
     "lens_distortion": {"use_jitter": True, "dispersion": 0.01},
     "defocus": {"use_zbuffer": True, "fstop": 5.6}},
    {"glow_radius": 10, "glow_amount": 0.40, "glow_threshold": 170,
     "saturation": 1.08, "brightness": 1.00, "contrast": 1.12,
     "warm_lift": [0, 0, 0], "grain_amount": 0.02},
    ["High-contrast post-processing, graded ambient shadows, expressive bloom (fiheroe.com Inside MAPPA)",
     "Hybrid 2D/3D pipeline, 3D in layouts, handheld virtual camera (same)",
     "Light/shadow baked in 3D to inform cel painting (vanas.ca)"],
    ["Exact grade numbers; grain amount; bloom threshold"],
    ["https://www.fiheroe.com/blogs/anime-drawing-all-things-animation/inside-mappa-the-studio-rewriting-the-rules-of-anime-production",
     "https://www.vanas.ca/en/blog/inside-mappa-madhouse-animation"])

P["ufotable"] = preset(
    "ufotable", "Ufotable",
    "Satsuei as cinematography: deep saturated grade, heavy deliberate bloom, volumetric light, particle FX choreographed with the movement.",
    ["Spectacle/action cuts", "Effect-heavy cuts (fire, water, energy, glow techniques)", "Title-card / climax shots"],
    ["Quiet diary cuts, dialogue cuts, anything where the lineart must stay clean — heavy bloom drowns drawings"],
    {"saturation": 1.12, "brightness": 1.01, "contrast": 1.08,
     "lift_rgb": [0, 0, 4], "temperature": "cool shadows, warm bounce"},
    {"type": "bloom", "threshold": 150, "radius": 12, "amount": 0.55},
    {"amount": 0.015, "size": "fine"},
    {"direction_rule": "Volumetric light with real falloff; every effect casts colour bounce onto skin/hair/clothes — an effect with no bounce is unfinished",
     "shadow": "soft", "shadow_color": "deep blue (Type-Moon Blue family) in shade, warm bounce in light"},
    {"dof": "strong", "multiplane": "Full 3D environments with hand-painted textures; atmospheric haze layers between planes"},
    {"moves": ["sweeping 3D rotational camera", "spiralling tracks", "dynamic 3D paths"],
     "notes": "The camera is a character. Long, unbroken moves through dimensional space."},
    ["atmospheric haze", "particle physics (sparks, embers, fluid)", "volumetric light shafts",
     "colour bounce pass (effect light onto characters)", "bloom", "depth of field"],
    {"default": "twos", "notes": "Ones for the fastest effect beats; the composite carries the smoothness, not the frame rate."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.6, "size": 9},
     "color_balance": {"lift": [1.0, 1.0, 1.04], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.04, 1.04, 1.02]},
     "lens_distortion": {"use_jitter": True, "dispersion": 0.02},
     "defocus": {"use_zbuffer": True, "fstop": 2.8}},
    {"glow_radius": 12, "glow_amount": 0.55, "glow_threshold": 150,
     "saturation": 1.12, "brightness": 1.01, "contrast": 1.08,
     "warm_lift": [0, 0, 4], "grain_amount": 0.015},
    ["In-house Digital Department, Yuichi Terao (fiheroe.com; brandefy.com)",
     "Heavy bloom + 3D + after-effects as a visible style choice (Gizmodo Powerhouse interview)",
     "Effects designed as integral parts of the movement, not post-additions (Ufotable workflow summaries)",
     "Type-Moon Blue sky pulled out in compositing (omonomono.com Fate/Zero)"],
    ["Exact grade/glow numbers; grain amount"],
    ["https://brandefy.com/ufotable-anime-video-production-demon-slayer/",
     "https://gizmodo.com/netflix-animation-anime-interview-power-house-sam-deats-adam-deats-david-how-2000517324",
     "https://omonomono.com/2012/05/30/digital-composition-fatezero/",
     "https://www.fiheroe.com/blogs/anime-drawing-all-things-animation/ufotable-in-2026-the-studio-that-turned-tv-anime-into-cinema"])

P["ghibli"] = preset(
    "ghibli", "Studio Ghibli",
    "The invisible composite: naturalistic grade, painted light, paper grain preserved, slow camera. The grade must never fight the paint.",
    ["Quiet diary cuts", "Landscape / place cuts", "Any cut where the BG is a painting that must breathe"],
    ["Action/spectacle cuts — this preset refuses to shout"],
    {"saturation": 0.98, "brightness": 1.00, "contrast": 0.98,
     "lift_rgb": [3, 2, 0], "temperature": "warm"},
    {"type": "none", "threshold": 240, "radius": 4, "amount": 0.05},
    {"amount": 0.02, "size": "fine"},
    {"direction_rule": "Light is PAINTED in the BG — the composite adds no light of its own. Shadows are colour, not black; distant planes soften in contrast and hue (atmospheric falloff)",
     "shadow": "soft", "shadow_color": "warm colour shadows; never pure black"},
    {"dof": "light", "multiplane": "Classic multiplane feel, digital: layers sliding at different rates; sweeping pans across painted BGs"},
    {"moves": ["slow pan across a painted BG", "long hold", "gentle truck-in"],
     "notes": "The camera rarely shows off. Holds let the BG breathe."},
    ["painted light (in the BG, not added)", "atmospheric haze (painted falloff)", "paper grain (preserved, not added)"],
    {"default": "twos", "notes": "Holds are the language — a held drawing over a slow pan is a complete shot."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.95, "size": 6},
     "color_balance": {"lift": [1.02, 1.01, 1.0], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.0, 1.0, 1.0]},
     "lens_distortion": {"use_jitter": False, "dispersion": 0.0},
     "defocus": {"use_zbuffer": True, "fstop": 8.0}},
    {"glow_radius": 4, "glow_amount": 0.05, "glow_threshold": 240,
     "saturation": 0.98, "brightness": 1.00, "contrast": 0.98,
     "warm_lift": [3, 2, 0], "grain_amount": 0.02},
    ["Poster colour / opaque gouache BGs, atmospheric falloff (fiheroe.com Ghibli Art Techniques)",
     "Paper + OpenToonz, GTS scanning preserves pencil/paper texture; FX nodes incl. GlareFx developed for The Boy and the Heron (hackernoon.com)",
     "Palette-swap per lighting condition (day/night/sunset) in Toonz (vectree.io)"],
    ["Grade numbers; the 'no glow' call is a read of the films' visible look"],
    ["https://www.fiheroe.com/blogs/anime-drawing-all-things-animation/studio-ghiblis-art-techniques-the-craft-behind-the-magic",
     "https://hackernoon.com/opentoonz-does-what-adobe-animate-cant-power-a-studio-ghibli-film",
     "https://vectree.io/pdf/c/toonz"])

P["trigger"] = preset(
    "trigger", "Studio Trigger",
    "The graphic composite: posterised flat colour, hard-edged glow, colour as a weapon. 2D and 3D unified by flattening both.",
    ["Spectacle / transformation cuts", "Poster-style cuts", "Any cut mixing 2D keys with a built element that must not float"],
    ["Quiet intimate cuts — the palette will shout over the acting", "Naturalistic light cuts"],
    {"saturation": 1.25, "brightness": 1.00, "contrast": 1.18,
     "lift_rgb": [0, 0, 0], "temperature": "neutral"},
    {"type": "hard_glow", "threshold": 180, "radius": 4, "amount": 0.50},
    {"amount": 0.0, "size": "fine"},
    {"direction_rule": "Blocky cel shading, simplified and exaggerated; speculars are shapes, not gradients. Black is a cutting tool, not a background",
     "shadow": "hard", "shadow_color": "flat graphic shadow shapes; coloured outlines (outline in the colour of what it outlines)"},
    {"dof": "none", "multiplane": "Geometric deconstruction — BG/character split into angular shards, speedlines, hard-edge polygons; depth declared graphically"},
    {"moves": ["long-take action (a minute or longer without a cut where CG allows)",
               "extreme dramatic compositions on cheap scenes", "lens-flare punctuation"],
     "notes": "Breakneck pace; cheap scenes pushed extreme, sakuga dropped where it counts."},
    ["flat-colour unification pass (2D and 3D to the same flat language)",
     "brush-stroke / ink-splatter texture over CG", "hard-edged glow shapes",
     "speedlines / shard breaks"],
    {"default": "twos", "notes": "Limited animation used creatively (sabishii) — slides, afterimages, held poses are the language, not a failure."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.7, "size": 5},
     "color_balance": {"lift": [1.0, 1.0, 1.0], "gamma": [0.95, 0.95, 0.95],
                       "gain": [1.08, 1.08, 1.08]},
     "lens_distortion": {"use_jitter": False, "dispersion": 0.0},
     "defocus": {"use_zbuffer": False, "fstop": 8.0}},
    {"glow_radius": 4, "glow_amount": 0.50, "glow_threshold": 180,
     "saturation": 1.25, "brightness": 1.00, "contrast": 1.18,
     "warm_lift": [0, 0, 0], "grain_amount": 0.0},
    ["Posterization / flat tinting, midtones eliminated; Promare cyan-magenta-yellow triangle (animepapa.com)",
     "Impasto brush strokes over cell-shaded CG; ink-splatter afterimages (same)",
     "Flat colours unify 2D and 3D — deliberate since Panty & Stocking (anigamers.com Promare interview)",
     "Long action takes, 3D by Sanzigen, previz (same)"],
    ["Exact grade/glow numbers"],
    ["https://animepapa.com/article/the-unique-animation-techniques-of-trigger-studio-in-promare-and-kill-la-kill/",
     "https://anigamers.com/interviews/promare-creating-kaleidoscopic-visual-style-trigger-hiroyuki-imaishi-shigeto-koyama-hiromi-wakabayashi/"])

P["kyoani"] = preset(
    "kyoani", "Kyoto Animation",
    "The photographic composite: shadows-first grade, soft restrained bloom, clean smooth finish. The grade must not harm the art.",
    ["Dialogue / acting cuts", "Dark / night / candlelit cuts", "Any cut where the shadows carry the feeling"],
    ["Spectacle cuts that need visible effects — this preset will underplay them"],
    {"saturation": 1.03, "brightness": 1.00, "contrast": 1.02,
     "lift_rgb": [1, 1, 1], "temperature": "neutral"},
    {"type": "fog_glow", "threshold": 200, "radius": 10, "amount": 0.20},
    {"amount": 0.0, "size": "fine"},
    {"direction_rule": "Shadows FIRST — build the grade around how the shadows look; highlights tweaked slightly (city lights, sun on water). Candlelight/natural light logic",
     "shadow": "soft", "shadow_color": "detailed shadows, crisp blacks, smooth dark gradations — never crushed"},
    {"dof": "light", "multiplane": "Photographic depth of field; BGs painted in-house to the same house standard as the keys"},
    {"moves": ["restrained, motivated moves only", "slow push on acting beats"],
     "notes": "The camera serves the acting. One house standard, one pair of eyes."},
    ["special effects (credited department, sparing)", "soft highlight bloom (light sources only)"],
    {"default": "twos", "notes": "Twos hold the acting; ones only where the acting needs them."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.8, "size": 8},
     "color_balance": {"lift": [1.01, 1.01, 1.01], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.0, 1.0, 1.0]},
     "lens_distortion": {"use_jitter": False, "dispersion": 0.0},
     "defocus": {"use_zbuffer": True, "fstop": 5.6}},
    {"glow_radius": 10, "glow_amount": 0.20, "glow_threshold": 200,
     "saturation": 1.03, "brightness": 1.00, "contrast": 1.02,
     "warm_lift": [1, 1, 1], "grain_amount": 0.0},
    ["Shadows-first HDR grade, DaVinci Resolve, 'avoid harming the art / avoid the 4K look' (EIZO/Q-TEC, Ishidate + Imazuka interview Dec 2020)",
     "Coloured outlines; BGs painted in-house (Sakuga Blog Violet Evergarden Production Notes 3)",
     "Salaried staff + training school = one house standard (deep-dive §4.5)"],
    ["Grade/glow numbers; camera restraint is a read of the work"],
    ["https://www.eizoglobal.com/solutions/casestudies/creative-work/qtec-kyoto-animation/index.html",
     "https://blog.sakugabooru.com/2018/01/28/violet-evergarden-production-notes-3/"])

P["wit"] = preset(
    "wit", "Wit Studio",
    "The detail-spike composite: long-take 3D camera, 2D rough guides the build, makeup detail on FEW cuts only.",
    ["Action cuts with 3D camera", "The ONE detail-spike cut per sequence", "Cuts where a character must feel organic inside a 3D space"],
    ["Every cut — the makeup pass is FEW cuts only by definition; spreading it evenly is how every cut ends up V3"],
    {"saturation": 1.05, "brightness": 1.00, "contrast": 1.08,
     "lift_rgb": [0, 0, 0], "temperature": "neutral"},
    {"type": "fog_glow", "threshold": 190, "radius": 8, "amount": 0.20},
    {"amount": 0.02, "size": "fine"},
    {"direction_rule": "Light follows the 3D environment the characters move through; the 2D rough drawing defines the light before the 3D is built",
     "shadow": "soft", "shadow_color": "directional, dramatic; follows the environment"},
    {"dof": "light", "multiplane": "3D camera + 3D backgrounds the 2D characters interact with; 2D rough keys guide the 3D animators"},
    {"moves": ["long-take action with complicated rotational camera", "high-speed tracking",
               "3D manoeuvre-style moves"],
     "notes": "Long takes are the house move. The 2D rough is drawn FIRST and guides the 3D."},
    ["makeup / detail pass (FEW cuts only — flag the cut, do not blanket it)",
     "3D environment interaction pass"],
    {"default": "twos", "notes": "Ones for the fastest rotational beats."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.75, "size": 7},
     "color_balance": {"lift": [1.0, 1.0, 1.0], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.03, 1.03, 1.03]},
     "lens_distortion": {"use_jitter": True, "dispersion": 0.01},
     "defocus": {"use_zbuffer": True, "fstop": 4.0}},
    {"glow_radius": 8, "glow_amount": 0.20, "glow_threshold": 190,
     "saturation": 1.05, "brightness": 1.00, "contrast": 1.08,
     "warm_lift": [0, 0, 0], "grain_amount": 0.02},
    ["Makeup animation: digital detail added AT in-betweening, few cuts only (Sakuga Blog AoT S2 Production Notes 1-2)",
     "'Special Effects for Living Beings', Chie Yamazaki (same)",
     "3D camera/backgrounds guided by 2D rough keys (ANN Behind the Action Animation, 2018)",
     "Long-take complicated camera work (NamuWiki WIT STUDIO)"],
    ["Grade/glow numbers; grain amount"],
    ["https://blog.sakugabooru.com/2017/04/13/attack-on-titan-season-2-production-notes-1-2/",
     "https://www.animenewsnetwork.com/interest/2018-03-06/behind-the-action-animation-of-kabaneri-of-the-iron-fortress-and-attack-on-titan/.128546"])

P["bones"] = preset(
    "bones", "Bones",
    "The ordered-stack composite: one house standard, explicit layer order, digital glow on impact, simulated lens.",
    ["Action cuts", "Quirk/power-effect cuts", "Any cut where the stack order itself must be visible and checkable"],
    ["Quiet cuts — the punch will overpower them"],
    {"saturation": 1.08, "brightness": 1.00, "contrast": 1.10,
     "lift_rgb": [2, 1, 0], "temperature": "warm"},
    {"type": "bloom", "threshold": 175, "radius": 9, "amount": 0.35},
    {"amount": 0.02, "size": "fine"},
    {"direction_rule": "Lighting and shadows added at the merge — BG merged with characters first, then light/shadow passes, then particles",
     "shadow": "soft", "shadow_color": "warm light / cool shade, punchy"},
    {"dof": "light", "multiplane": "Simulated lens characteristics — depth of field adjusted so the digital camera reads as a real lens; 3D BG may rotate around combatants"},
    {"moves": ["dynamic digital camera swoops", "3D BG rotation around combatants", "impact-frame punctuation"],
     "notes": "Smear frames + impact bursts carry the motion; the camera carries the space."},
    ["light/shadow pass", "particle effects (sparks, energy auras, debris)",
     "digital glow on impact/debris", "depth-of-field pass", "final flourishes"],
    {"default": "twos", "notes": "Impact frames on ones; the rest holds twos."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.7, "size": 8},
     "color_balance": {"lift": [1.02, 1.01, 1.0], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.04, 1.04, 1.04]},
     "lens_distortion": {"use_jitter": True, "dispersion": 0.01},
     "defocus": {"use_zbuffer": True, "fstop": 4.0}},
    {"glow_radius": 9, "glow_amount": 0.35, "glow_threshold": 175,
     "saturation": 1.08, "brightness": 1.00, "contrast": 1.10,
     "warm_lift": [2, 1, 0], "grain_amount": 0.02},
    ["After Effects composite standard across sub-studios A–F (deep-dive §4.7)",
     "Ordered stack: colour → BG merge → light/shadow → particles → grade → DOF (animepapa.com Bones)",
     "Nakamura debris + speed lines enhanced with digital glow (same)"],
    ["Exact grade/glow numbers; grain amount"],
    ["https://animepapa.com/article/how-bones-blends-traditional-and-digital-animation-for-modern-hits/",
     "https://screenrant.com/studio-bones-secret-explained-anime-my-hero-academia-look-so-different/"])

P["toei"] = preset(
    "toei", "Toei (classic pipeline)",
    "The baseline: bright broadcast-stable grade, drawn effects, layout-is-match. Every other preset is a variation on this pipeline.",
    ["Any cut — this is the default when no other preset is chosen", "Long-running TV-style cuts", "Cuts where the layout must carry the match"],
    ["Nothing — but it is plain by design; reach for a studio preset when a cut needs a specific feeling"],
    {"saturation": 1.05, "brightness": 1.01, "contrast": 1.02,
     "lift_rgb": [2, 1, 0], "temperature": "warm"},
    {"type": "fog_glow", "threshold": 210, "radius": 6, "amount": 0.10},
    {"amount": 0.0, "size": "fine"},
    {"direction_rule": "Light is decided at layout and BG paint — the photography step adds almost no light of its own",
     "shadow": "flat", "shadow_color": "painted cel shadows; two-tone (base + shadow), no gradient"},
    {"dof": "none", "multiplane": "Rostrum/multiplane heritage: foreground out-of-focus planes and deep perspective where the layout calls for them"},
    {"moves": ["FIX", "PAN", "Follow", "truck-in (T.U.)", "truck-back (T.B.)"],
     "notes": "The whole camera vocabulary comes from the rostrum stand. The timesheet drives the move."},
    ["drawn effects (speed lines, impact stars, drawn glow)", "multiplane foreground pass where laid out"],
    {"default": "twos", "notes": "The 6-second timesheet is the sync document; cels served frame by frame."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.85, "size": 6},
     "color_balance": {"lift": [1.02, 1.01, 1.0], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.0, 1.0, 1.0]},
     "lens_distortion": {"use_jitter": False, "dispersion": 0.0},
     "defocus": {"use_zbuffer": False, "fstop": 8.0}},
    {"glow_radius": 6, "glow_amount": 0.10, "glow_threshold": 210,
     "saturation": 1.05, "brightness": 1.01, "contrast": 1.02,
     "warm_lift": [2, 1, 0], "grain_amount": 0.0},
    ["Cel-era stack: layout → key → douga → shiage → BG paint → satsuei (kanzenshuu.com Toei guide; somon.neocities.org)",
     "Rostrum stand, T.U./T.B., multiplane + gondola photography, 45° table lighting (Yamada memoir)",
     "Layout is the match contract — BG painted from the layout, shot framed from the layout (kanzenshuu.com)"],
    ["Grade/glow numbers — set for broadcast-stable brightness, not measured from a Toei frame"],
    ["https://www.kanzenshuu.com/animation-production/process/",
     "https://somon.neocities.org/anime_guide/general_process",
     "http://antifantasy2.blog01.linkclub.jp/index.php?blogid=1214&archive=2025-05-31"])

P["madhouse"] = preset(
    "madhouse", "Madhouse",
    "The painterly composite: colour-theory-led grade, layered painting, the BG leads. Time, memory, and emotion carried by the grade.",
    ["Memory / flashback cuts", "Landscape / place-first cuts", "Emotional quiet cuts where colour must lead"],
    ["Fast action cuts — the painting will not keep up, and should not have to"],
    {"saturation": 1.00, "brightness": 1.00, "contrast": 1.00,
     "lift_rgb": [1, 1, 2], "temperature": "cool"},
    {"type": "fog_glow", "threshold": 200, "radius": 10, "amount": 0.20},
    {"amount": 0.03, "size": "medium"},
    {"direction_rule": "Light is placed like a painter places it — to lead the eye. Time of day and memory are carried by the grade, not by added effects",
     "shadow": "soft", "shadow_color": "painterly colour shadows; subtle texture variation in the shade"},
    {"dof": "light", "multiplane": "Deep layered backgrounds with atmospheric perspective; depth from the painting, not the camera"},
    {"moves": ["restrained, composed moves", "slow drift across a painted landscape"],
     "notes": "The frame is a painting first, the camera second."},
    ["layered painting passes (texture variation per layer)", "soft motivated glow (light sources in the painting only)"],
    {"default": "twos", "notes": "Holds let the painting read."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.8, "size": 8},
     "color_balance": {"lift": [1.0, 1.0, 1.02], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.0, 1.0, 1.0]},
     "lens_distortion": {"use_jitter": False, "dispersion": 0.0},
     "defocus": {"use_zbuffer": True, "fstop": 5.6}},
    {"glow_radius": 10, "glow_amount": 0.20, "glow_threshold": 200,
     "saturation": 1.00, "brightness": 1.00, "contrast": 1.00,
     "warm_lift": [1, 1, 2], "grain_amount": 0.03},
    ["Layered painting techniques, subtle texture variation, colour theory guiding the eye (vanas.ca)",
     "Frieren BG art reads like living concept paintings (same)"],
    ["Grade/glow/grain numbers; the painterly layering mechanics are a read of the visible look, not a documented recipe"],
    ["https://www.vanas.ca/en/blog/inside-mappa-madhouse-animation"])

P["dreamgirl-house"] = preset(
    "dreamgirl-house", "Dream Girl (house)",
    "Our house look, derived from the v2 CORRECTED proof: warm diary-pink lift, fog glow on the key's light, low grain. The book sits ON the desk.",
    ["Diary / pink-world cuts (default for Dream Girl)", "Tammy's room, diary, and intimate cuts", "Any cut where the feeling is warm, soft, and pink"],
    ["Dark-pole cuts (Tokyo Ghoul / Psycho-Pass darkness) — use kyoani or madhouse for those", "Spectacle cuts — use ufotable/trigger"],
    {"saturation": 1.06, "brightness": 1.02, "contrast": 1.00,
     "lift_rgb": [3, 0, 0], "temperature": "warm"},
    {"type": "fog_glow", "threshold": 180, "radius": 8, "amount": 0.25},
    {"amount": 0.02, "size": "fine"},
    {"direction_rule": "One warm key light per shot (top-left in the v2 proof); contact shadows darkest at contact, softening away; the key defines the shot",
     "shadow": "soft", "shadow_color": "warm brown-pink contact shadow; never black, never a floating drop shadow"},
    {"dof": "light", "multiplane": "BG drawn for the key's own angle; foreground elements only where the layout puts them"},
    {"moves": ["slow push on acting beats", "gentle pan across a drawn BG", "hold (a held drawing over a slow move is a complete shot)"],
     "notes": "ONE-CAMERA RULE: every layer of one shot shares one camera/angle/light. The BG is drawn FOR the key's angle — never the reverse."},
    ["contact shadows", "fog glow on the key's light", "warm grade", "grain"],
    {"default": "twos", "notes": "12 drawings/sec; twos default per the Dream Girl standard."},
    {"glare": {"glare_type": "FOG_GLOW", "threshold": 0.8, "size": 6},
     "color_balance": {"lift": [1.02, 1.0, 1.0], "gamma": [1.0, 1.0, 1.0],
                       "gain": [1.0, 1.0, 1.0]},
     "lens_distortion": {"use_jitter": True, "dispersion": 0.0},
     "defocus": {"use_zbuffer": True, "fstop": 8.0}},
    {"glow_radius": 8, "glow_amount": 0.25, "glow_threshold": 180,
     "saturation": 1.06, "brightness": 1.02, "contrast": 1.00,
     "warm_lift": [3, 0, 0], "grain_amount": 0.02},
    ["v2 corrected proof chain (satsuei_stack_proof_v2.py): drawn BG → contact shadows → key 1:1 → glow → grade → grain; own-eyes gated PASS 2026-11-14",
     "ONE-CAMERA RULE + BUILD-≠-USE gate (STUDIO-DEEP-DIVE.md §7.4/§7.8)"],
    ["This preset's numbers ARE the v2 proof numbers — the only preset whose values are measured, not inferred"],
    ["tools/studio/satsuei/satsuei_stack_proof_v2.py",
     "docs/production/STUDIO-DEEP-DIVE.md §7.4"])

for pid, data in P.items():
    path = os.path.join(OUT, f"{pid}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    print("wrote", path)

print(f"{len(P)} presets")
