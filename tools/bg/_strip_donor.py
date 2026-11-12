# Blender-side: import a glTF, bake each material's diffuse texture to its average colour,
# drop all images, join into one object, normalise origin to base-centre, export GLB.
import bpy, sys
src, out = sys.argv[sys.argv.index("--")+1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
for m in bpy.data.materials:
    if not m.node_tree: continue
    bsdf = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not bsdf: continue
    col = list(bsdf.inputs["Base Color"].default_value)
    for l in list(bsdf.inputs["Base Color"].links):
        img_node = l.from_node
        while img_node and img_node.type != "TEX_IMAGE" and img_node.inputs:
            ins = [i for i in img_node.inputs if i.is_linked]
            img_node = ins[0].links[0].from_node if ins else None
        if img_node is not None and img_node.type == "TEX_IMAGE" and img_node.image:
            try:
                px = img_node.image.pixels[:]
            except Exception:
                px = []
            n = len(px)//4; step = max(1, n//20000)
            r=g=b=0.0; c=0
            for i in range(0, n, step):
                r+=px[i*4]; g+=px[i*4+1]; b+=px[i*4+2]; c+=1
            if c: col = [r/c, g/c, b/c, 1.0]
        m.node_tree.links.remove(l)
    bsdf.inputs["Base Color"].default_value = col
    for nd in list(m.node_tree.nodes):
        if nd.type == "TEX_IMAGE" or nd.type == "NORMAL_MAP": m.node_tree.nodes.remove(nd)
for im in list(bpy.data.images): bpy.data.images.remove(im)
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
for o in bpy.context.scene.objects: o.select_set(False)
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
if len(meshes) > 1: bpy.ops.object.join()
o = bpy.context.view_layer.objects.active
for x in list(bpy.context.scene.objects):
    if x != o: bpy.data.objects.remove(x)
import mathutils
bb = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
cx = sum(v.x for v in bb)/8; cy = sum(v.y for v in bb)/8; mz = min(v.z for v in bb)
o.data.transform(mathutils.Matrix.Translation((-cx, -cy, -mz)))
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", export_image_format="NONE",
                          export_normals=True, use_selection=False)
