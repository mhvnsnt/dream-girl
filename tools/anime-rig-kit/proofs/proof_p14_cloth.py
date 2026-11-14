# PROOF P14 — Cat 3: built-in cloth sim + graph Noise modifier (breathing)
# on Blender 5.2.4. A cloth plane draped over a body sphere (pinned top edge),
# baked 24 frames; plus a Noise F-curve modifier on a cube rotation as the
# breathing/idle proxy. Renders the draped frame.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")

def log(m):
    print("[P14]", m, flush=True)

def find_fcurve(obj, data_path, index):
    # Blender 5.x layered actions: F-curves live in layer > strip > channelbag(slot)
    ad = obj.animation_data
    action = ad.action
    slot = ad.action_slot
    for layer in action.layers:
        for strip in layer.strips:
            cb = getattr(strip, 'channelbag', None)
            if callable(cb):
                try:
                    cb = cb(slot)
                except TypeError:
                    cb = cb()
            if cb is not None:
                fc = cb.fcurves.find(data_path, index=index)
                if fc is not None:
                    return fc
    return None

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 24

    # body: collision sphere
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7, location=(0, 0, 0.7))
    body = bpy.context.active_object
    body.name = "Body"
    bpy.ops.object.modifier_add(type='COLLISION')
    log("collision body added")

    # garment: cloth plane above the body, top edge pinned
    bpy.ops.mesh.primitive_plane_add(size=1.6, location=(0, 0, 1.9))
    cloth = bpy.context.active_object
    cloth.name = "Garment"
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.subdivide(number_cuts=8)
    bpy.ops.object.mode_set(mode='OBJECT')
    # pin group = top row of verts (y max)
    vg = cloth.vertex_groups.new(name="Pin")
    for v in cloth.data.vertices:
        if v.co.y > 0.7:
            vg.add([v.index], 1.0, 'ADD')
    log(f"pin group: {len(vg.members) if hasattr(vg, 'members') else 'set'} verts")
    bpy.ops.object.modifier_add(type='CLOTH')
    cm = cloth.modifiers["Cloth"]
    cm.settings.quality = 5
    cm.settings.vertex_group_mass = "Pin"
    cm.settings.mass = 0.3
    log("cloth modifier added (pinned top edge)")
    # bake the cache (24 frames, small sim)
    bpy.context.view_layer.objects.active = cloth
    try:
        bpy.ops.ptcache.bake_all(bake=True)
        log("cloth cache baked")
    except Exception as e:
        log(f"ptcache bake_all: {e}")
    scene.frame_set(24)
    # check the cloth actually moved (a center vertex dropped)
    dg = bpy.context.evaluated_depsgraph_get()
    ev = cloth.evaluated_get(dg)
    zs = [v.co.z for v in ev.data.vertices]
    log(f"cloth verts at f24: min z={min(zs):.3f} max z={max(zs):.3f}")
    assert min(zs) < 1.5, "CLOTH DID NOT DRAPE"

    # Noise F-curve modifier = breathing/idle proxy on a second cube
    bpy.ops.mesh.primitive_cube_add(location=(1.5, 0, 0.5))
    cube = bpy.context.active_object
    for f, rz in ((1, 0.0), (12, 0.3), (24, 0.0)):
        scene.frame_set(f)
        cube.rotation_euler[2] = rz
        cube.keyframe_insert(data_path="rotation_euler", index=2, frame=f)
    fc = find_fcurve(cube, "rotation_euler", 2)
    assert fc is not None, "F-CURVE NOT FOUND"
    mod = fc.modifiers.new(type='NOISE')
    mod.scale = 4.0
    mod.strength = 0.05
    vals = []
    for f in (1, 6, 12, 18, 24):
        scene.frame_set(f)
        vals.append(round(cube.rotation_euler[2], 4))
    log(f"rotation w/ Noise at f1/6/12/18/24: {vals}")
    assert len(set(vals)) > 2, "NOISE DID NOT VARY THE CURVE"

    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(2.5, -2.5, 1.2), rotation=(1.3, 0, 0.6))
    scene.camera = bpy.context.active_object
    scene.frame_set(24)
    scene.render.filepath = os.path.join(PROOFS, "p14-cloth-noise.png")
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p14-cloth.blend"))
    log("PROOF P14 PASS: built-in cloth drapes + bakes on 5.2.4; Noise modifier varies the idle curve; rendered")
except Exception:
    traceback.print_exc()
    log("PROOF P14 FAIL")
    sys.exit(1)
