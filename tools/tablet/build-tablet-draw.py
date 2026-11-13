"""Build tablet-draw.blend headless: factory startup + a blank Grease
Pencil object, active, in Draw Mode, with a WHITE, THICK draw brush and
View-plane stroke placement, saved in the tablet workdir. The headed
Blender on :10 will open this file; the noVNC client then draws by drag.
Prints everything it set so the result is verifiable without the GUI."""
import bpy, os

OUT = "/home/hatch/workspace/_anime-studio-stack-20261112/tablet/tablet-draw.blend"

bpy.ops.wm.read_factory_settings(use_empty=False)
print("factory settings loaded; objects:", [o.name for o in bpy.data.objects])

# Add a blank Grease Pencil object at the origin.
try:
    bpy.ops.object.grease_pencil_add(type='EMPTY')
    print("grease_pencil_add EMPTY ok")
except Exception as e:
    print("grease_pencil_add BLANK failed:", e)
    bpy.ops.object.gpencil_add(type='BLANK')
    print("gpencil_add BLANK ok (legacy)")

gp = bpy.context.active_object
print("active object:", gp.name, "type:", gp.type)

# White material for the strokes + make it active.
mat = bpy.data.materials.new("WhiteStroke")
mat.use_nodes = True
try:
    # Grease Pencil material: Principled BSDF base color white
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (1, 1, 1, 1)
    print("material base color set white")
except Exception as e:
    print("material color set failed:", e)
gp.data.materials.append(mat)
print("materials on GP:", [m.name if m else None for m in gp.data.materials])
try:
    gp.active_material_index = len(gp.data.materials) - 1  # WhiteStroke
    print("active material index:", gp.active_material_index,
          "->", gp.data.materials[gp.active_material_index].name)
except Exception as e:
    print("active material set failed:", e)

# Draw Mode.
bpy.ops.object.mode_set(mode='PAINT_GREASE_PENCIL')
print("mode now:", bpy.context.object.mode)

# Brush: white + thick, View-plane placement.
ts = bpy.context.scene.tool_settings
print("tool_settings gpencil props:",
      [p for p in dir(ts) if 'gpencil' in p.lower() or 'placement' in p.lower()])
for prop, val in [("gpencil_stroke_placement_view3d", 'VIEW')]:
    try:
        setattr(ts, prop, val)
        print("set", prop, "=", val)
    except Exception as e:
        print("cannot set", prop, ":", e)
br = None
try:
    br = ts.gpencil_paint.brush
except Exception as e:
    print("gpencil_paint.brush lookup failed:", e)
print("brush:", br.name if br else None)
if br:
    for prop, val in [("color", (1, 1, 1)), ("size", 30)]:
        try:
            setattr(br, prop, val)
            print("brush", prop, "=", getattr(br, prop))
        except Exception as e:
            print("cannot set brush", prop, ":", e)
    # also try the GPencil-specific strength/size attrs if present
    for prop in dir(br):
        if 'strength' in prop.lower() or 'size' in prop.lower():
            print("brush attr:", prop, "=", getattr(br, prop))

# Make sure the Layout workspace is the active one and the 3D view shows the GP.
print("workspaces:", [w.name for w in bpy.data.workspaces])
print("active workspace:", bpy.context.workspace.name)

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("saved:", OUT, os.path.getsize(OUT), "bytes")
