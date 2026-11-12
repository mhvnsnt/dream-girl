"""Orthographic reference planes from the cut sheet parts (rig/parts/<char>/<view>/parts.json).

Called by build_tammy_rig.py (exec'd with arm, COLL, REPO, log in scope), or standalone:
  blender -b rig/tammy-3d/tammy_rig_v1.blend -P tools/rig/ortho_refs.py
Adds collection TAMMY_refs_ortho (child of TAMMY_RIG, hidden in viewport + render by default):
  REF_FR_full / REF_SD_full / REF_BK_full : whole-view cutouts on the front / side / back planes,
      scaled so the sheet figure (hair top -> sole) matches the rig's height.
  REF_FR_<part>  : every cut FR part on its own plane, placed at its sheet position and PARENTED
      TO ITS 3D BONE, so the 2D part rides along with the 3D part it models (silhouette check per
      part in any pose, texture/projection source).
"""
import json
import os

import bpy
from mathutils import Matrix, Vector

CHAR = "tammy"
PART_BONE = {"head": "head", "hair_front": "head", "hair_back": "head", "neck": "neck01", "torso": "spine03",
             "pelvis": "spine05", "upperarm_R": "upperarm01.R", "lowerarm_R": "lowerarm01.R", "hand_R": "wrist.R",
             "upperarm_L": "upperarm01.L", "lowerarm_L": "lowerarm01.L", "hand_L": "wrist.L",
             "thigh_R": "upperleg01.R", "shin_R": "lowerleg01.R", "foot_R": "foot.R",
             "thigh_L": "upperleg01.L", "shin_L": "lowerleg01.L", "foot_L": "foot.L"}


def _ref_mat(name, image):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = image
    tex.interpolation = "Closest"
    em = nt.nodes.new("ShaderNodeEmission")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    nt.links.new(tex.outputs["Alpha"], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    m.surface_render_method = "BLENDED"
    return m


def _plane(name, image, w, h, centre, axis, coll):
    """axis 'FR' -> XZ plane read from -Y, 'BK' -> XZ read from +Y, 'SD' -> YZ read from -X"""
    me = bpy.data.meshes.new(name)
    hw, hh = w / 2, h / 2
    if axis == "FR":
        vs = [(-hw, 0, -hh), (hw, 0, -hh), (hw, 0, hh), (-hw, 0, hh)]
    elif axis == "BK":
        vs = [(hw, 0, -hh), (-hw, 0, -hh), (-hw, 0, hh), (hw, 0, hh)]
    else:
        vs = [(0, hw, -hh), (0, -hw, -hh), (0, -hw, hh), (0, hw, hh)]   # seen from -X (her right profile, faces screen-right like the sheet)
    me.from_pydata(vs, [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    me.materials.append(_ref_mat("MAT_" + name, image))
    o = bpy.data.objects.new(name, me)
    o.location = centre
    coll.objects.link(o)
    o.hide_render = True
    o.hide_viewport = True     # off in linked shots too; tick it on (or REF_* in the outliner) to check silhouettes
    o.display_type = "TEXTURED"
    return o


def build(arm, COLL, REPO, log=print):
    pdir = os.path.join(REPO, "rig", "parts", CHAR)
    if not os.path.isdir(pdir):
        log("ortho refs: no rig/parts/%s yet - run tools/rig/cut_sheet_parts.py first; skipped" % CHAR)
        return None
    refc = bpy.data.collections.new("TAMMY_refs_ortho")
    COLL.children.link(refc)
    hair = bpy.data.objects.get("TAMMY_hair")
    ztop = max((hair.matrix_world @ Vector(c)).z for c in hair.bound_box) if hair else 1.70
    info = {}
    for view in ("FR", "SD", "BK"):
        mp = os.path.join(pdir, view, "parts.json")
        if not os.path.exists(mp):
            continue
        man = json.load(open(mp))
        fb = man["full"]["bbox_sheet_px"]
        s = ztop / float(fb[3] - fb[1])                # metres per sheet px (hair top -> sole)
        cx_sheet = (fb[0] + fb[2]) / 2.0
        img = bpy.data.images.load(os.path.join(pdir, view, man["full"]["file"]), check_existing=True)
        w, h = (fb[2] - fb[0]) * s, (fb[3] - fb[1]) * s
        if view == "FR":
            ctr = (0, -0.45, h / 2)
        elif view == "BK":
            ctr = (0, 0.45, h / 2)
        else:
            ctr = (-0.55, 0, h / 2)
        _plane("REF_%s_full" % view, img, w, h, ctr, view, refc)
        info[view] = {"m_per_px": s}
        if view == "SD":
            # align the profile by the ANKLE (lower-leg centroid), not the bbox: hair + bust make the bbox asymmetric
            import numpy as _np
            al = _np.array(img.pixels[:], dtype=_np.float32).reshape(img.size[1], img.size[0], 4)[::-1, :, 3]
            hpx = al.shape[0]
            band = al[int(hpx * 0.80):int(hpx * 0.90)] > 0.5
            ank_px = float(_np.nonzero(band)[1].mean()) + fb[0]
            ank_y = float((arm.matrix_world @ arm.data.bones["foot.R"].head_local).y)
            o_sd = bpy.data.objects["REF_SD_full"]
            o_sd.location.y = ank_y + (ank_px - cx_sheet) * s
            info[view]["ankle_align"] = round(o_sd.location.y, 4)
        if view != "FR":
            continue
        for p in man["parts"]:
            b = p["bbox_sheet_px"]
            pim = bpy.data.images.load(os.path.join(pdir, view, p["file"]), check_existing=True)
            pw, ph = (b[2] - b[0]) * s, (b[3] - b[1]) * s
            # character faces -Y; screen-left of the front sheet = character's right = -X
            cx = ((b[0] + b[2]) / 2.0 - cx_sheet) * s
            cz = (fb[3] - (b[1] + b[3]) / 2.0) * s
            o = _plane("REF_FR_" + p["name"], pim, pw, ph, (cx, -0.30 - 0.002 * p["z"], cz), "FR", refc)
            bone = PART_BONE.get(p["name"])
            if bone and bone in arm.data.bones:
                bb = arm.data.bones[bone]
                # BONE parenting hangs off the bone TAIL: keep the plane where it is at rest
                rest = arm.matrix_world @ bb.matrix_local @ Matrix.Translation((0, bb.length, 0))
                o.parent = arm
                o.parent_type = "BONE"
                o.parent_bone = bone
                o.matrix_parent_inverse = rest.inverted()
            o["dg_part"] = p["name"]
            o["dg_pivot_sheet_px"] = p["pivot_sheet_px"]
    refc.hide_render = True
    for lc in bpy.context.view_layer.layer_collection.children:
        for c in lc.children:
            if c.name == "TAMMY_refs_ortho":
                c.hide_viewport = True
    log("ortho refs: TAMMY_refs_ortho with %d planes (%s)" % (len(refc.objects), ", ".join("%s %.5f m/px" % (k, v["m_per_px"]) for k, v in info.items())))
    return refc


if __name__ == "__main__" and "TAMMY_rig" in bpy.data.objects and "TAMMY_refs_ortho" not in bpy.data.collections:
    _repo = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    build(bpy.data.objects["TAMMY_rig"], bpy.data.collections["TAMMY_RIG"], _repo)
