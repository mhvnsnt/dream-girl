# Shared helpers for Worker A (free-equivalents lane) proof scripts, Blender 5.2.4.
# Import: sys.path.insert(0, <workdir>); import wa_common as W
import bpy, os, sys, addon_utils

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(PULLIN, "proofs")
BLENDER_VRM_ZIP = os.path.join(PULLIN, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip")
FEMALE_VRM = os.path.join(PULLIN, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(tag, msg):
    print(f"[{tag}]", msg, flush=True)

def clean_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

def install_vrm(tag="WA"):
    """Enable the VRM add-on. The extension copy (bl_ext.user_default.vrm)
    is already installed on disk — use it ONLY. Never re-run addon_install
    on the zip: it reinstalls the legacy copy alongside the extension and
    the two copies' depsgraph handlers throw TypeErrors (double-install).
    Only install from the zip if no vrm module exists at all."""
    mods = [m.__name__ for m in addon_utils.modules() if 'vrm' in m.__name__.lower()]
    log(tag, f"vrm modules found: {mods}")
    if not mods:
        bpy.ops.preferences.addon_install(filepath=BLENDER_VRM_ZIP)
        mods = [m.__name__ for m in addon_utils.modules() if 'vrm' in m.__name__.lower()]
        log(tag, f"vrm modules after install: {mods}")
    # Prefer the extension copy; enable it alone.
    ordered = [m for m in mods if m == 'bl_ext.user_default.vrm'] + \
              [m for m in mods if m != 'bl_ext.user_default.vrm']
    enabled = []
    for mod in ordered:
        try:
            bpy.ops.preferences.addon_enable(module=mod)
            enabled.append(mod)
        except Exception as e:
            log(tag, f"enable {mod} failed: {e}")
        if 'bl_ext.user_default.vrm' in enabled:
            break
    log(tag, f"VRM enabled: {enabled}")
    return bool(enabled)

def import_vrm(tag, path=FEMALE_VRM, offset_x=0.0):
    """Import a VRM file; returns (armature, meshes)."""
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.vrm(filepath=path)
    new_objs = [o for o in bpy.context.scene.objects if o not in before]
    arm = [o for o in new_objs if o.type == 'ARMATURE']
    meshes = [o for o in new_objs if o.type == 'MESH']
    log(tag, f"VRM import: {len(new_objs)} new objects, armatures={len(arm)}, meshes={len(meshes)}")
    if arm:
        log(tag, f"bones: {len(arm[0].data.bones)}; meshes: {[m.name for m in meshes]}")
        if offset_x:
            arm[0].location.x = offset_x
    # Free the importer's temp/orphan mesh datablocks before the next import
    # (A1 run 1 OOM-killed during the SECOND import — peak memory matters).
    try:
        bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
        log(tag, "orphans purged after import")
    except Exception as e:
        log(tag, f"orphan purge note: {e}")
    return (arm[0] if arm else None, meshes)

def setup_render(tag, filepath, res=256, cam_loc=(0, -3.2, 1.0), cam_rot=(1.35, 0, 0),
                 sun_loc=(2, -2, 4), frame=None):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    try:
        scene.eevee.taa_render_samples = 16
    except Exception:
        pass
    scene.render.resolution_x = res
    scene.render.resolution_y = res
    scene.render.filepath = filepath
    bpy.ops.object.light_add(type='SUN', location=sun_loc)
    bpy.ops.object.camera_add(location=cam_loc, rotation=cam_rot)
    scene.camera = bpy.context.active_object
    if frame is not None:
        scene.frame_set(frame)
    bpy.ops.render.render(write_still=True)
    log(tag, f"render written: {filepath} ({res}px)")

def action_fcurve_ranges(action):
    """Return {data_path[array_index]: (min, max)} + total key count for a
    Blender 5.2 layered action. Keyed by (data_path, array_index): run 9
    of A1 showed that keying by data_path alone collapses the 4 quaternion
    channels into one entry (the last index wins), hiding real motion —
    a correct bake of a rotX=1.0 arm swing reads (-0.0,-0.0) on the last
    quaternion index while index 1 ranges 0..0.479."""
    ranges, nkeys = {}, 0
    if action is None:
        return ranges, nkeys
    try:
        for layer in action.layers:
            for strip in layer.strips:
                for slot in action.slots:
                    try:
                        cb = strip.channelbag(slot)
                    except Exception:
                        continue
                    for fc in cb.fcurves:
                        vs = [kp.co[1] for kp in fc.keyframe_points]
                        nkeys += len(vs)
                        if vs:
                            ranges[f"{fc.data_path}[{fc.array_index}]"] = (round(min(vs), 4), round(max(vs), 4))
    except Exception as e:
        log("WA", f"action_fcurve_ranges fallback ({e})")
    return ranges, nkeys
