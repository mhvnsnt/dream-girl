# Dream Girl anime material library (`dg_materials.py`)

Reusable Blender 5.2 EEVEE node materials for anime cel looks. **Ready-made parts underneath, Dream
Girl presets on top** (owner rule: no from-zero shaders). Used by `tools/rig/build_tammy_rig_v2.py`.

```python
import importlib.util
spec = importlib.util.spec_from_file_location("dg_materials", "production/materials/dg_materials.py")
DGM = importlib.util.module_from_spec(spec); spec.loader.exec_module(DGM)
mat = DGM.make("TAMMY_choker_metal", "chrome", light=rig_obj)   # light: None | (az, el) | armature with CTRL_master
```

`light=rig_obj` adds drivers to `CTRL_master["light_az"]` / `["light_el"]`, so one art-directed key
light drives every material in the shot (the 2D way: light is drawn, not simulated).

## Presets

| Preset | Kind | Look |
|---|---|---|
| `chrome` | metal | HDRI reflection → banded (posterised) luminance + toon N·H spec band + rim glint |
| `silver` | metal | as chrome, cooler/softer bands (earrings, bat-wing ribs) |
| `gold` | metal | warm tint, 3 bands |
| `leather_black` | toon | UTS-style 3-colour (base / 1st shade / 2nd shade, step + feather) + hard spec |
| `knit_black` | toon | 3-colour, low spec, for the sweater (knit cable pattern added by the rig) |
| `skin_tammy` | toon | warm 2-tone skin, soft feather, rim |
| `hair_cobalt` | toon | 3-colour cobalt + angel-ring band (highlight cards in the rig) |
| `eye_white` | toon | flat lit/shadow |
| `gem_pink` | gem | facing ramp + spec star + rim (bat-wing heart) |

Status: metal, leather, gem and tattoo ink are wired into the v2 rig. Knit, skin, hair and eye presets
exist but the rig still uses its v1-derived `toon_extra` materials for those (next pass).

## Where the techniques come from (cited; technique only, no assets copied)

- **Metal reflection**: Poly Haven CC0 HDRIs (see `hdri/ATTRIBUTION.md`), sampled with Reflection
  coords and posterised: the standard "matcap/env + ramp" anime metal (lilToon MatCap, MToon rim/matcap).
- **3-colour toon (base/1st/2nd shade, step/feather)**: Unity-Chan Toon Shader 2 (UTS2/UTS3) docs,
  https://docs.unity3d.com/Packages/com.unity.toonshader@0.9/manual/ (Apache-2.0 / Unity-Chan license).
- **Shade toony / shade shift, rim, outline width**: MToon (VRM), https://github.com/vrm-c/UniVRM (MIT);
  the VRM Add-on for Blender (MIT) v4.10.5 is downloaded at `/workspace/dcc/addons/` (not vendored yet).
- **lilToon** (MIT) https://github.com/lilxyzw/lilToon : matcap, rim, SDF face-shadow reference.
- **Guilty Gear Xrd** (Junya C. Motomura, GDC 2015 "GuiltyGearXrd's Art Style: The X Factor Between
  2D and 3D"): hand-tuned normals, vertex-colour shadow threshold, inverted-hull outlines with
  per-vertex width, "Motomura lines".
- **Grading references** (not wired, cited for the comp stage): owner repo `mhvnsnt/Bannon`
  `assets/reference/shaders/*.metal` (LUTTetra, GradeCurves, HueCurves, Levels, Wheels, Vignette,
  Grain, Clarity, Glow, ChromaKey).
- **Colour language**: `docs/production/COLOR-AND-BACKGROUND-STANDARDS.md` ("B&W manga over pink
  diary — color is secondary language only"); materials keep flat, few-band values for that reason.
