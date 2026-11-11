# Wiggle 2 (vendored)

Spring-bone physics for Blender bones: stiffness, damping, gravity, mesh/collection colliders,
wind force fields, bake to keys. Used by the Tammy v2 rig hair (`tools/rig/v2/hair_chains.py`,
`tools/rig/v2/bake_hair.py`).

| | |
|---|---|
| Upstream | https://github.com/shteeve3d/blender-wiggle-2 |
| Author | Steve Miller |
| Version | 2.2.4 (bl_info) |
| Pinned commit | `02c4f0f1175cff5a6798229e0a5383dfe00f1221` (main, 2024-04-18) |
| Upstream sha256 of wiggle_2.py | `7333687ae3b6fd20feae8afda649faed1d99bc7b98e92622a8993c09061deac1` |
| License | GPL-3.0 (LICENSE in this folder). Pipeline tool; it does not ship inside rendered frames. |
| Local patch | `dream_girl_blender5.patch`: Blender 5.x refuses to store the embedded scene master collection in an IDProperty pointer (`RNA_property_pointer_set: cannot assign an embedded ID`); upstream only uses that pointer as a "checked" flag, so the patch wraps it in try/except. No physics change. |

Load headless: `hair_chains.load_wiggle(repo)` (importlib + `register()`).
