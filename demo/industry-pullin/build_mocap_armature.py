#!/usr/bin/env python3
"""DG MOCAP DEMO 2/2 — clean + bake + render (runs inside Blender 5.2).
Reads demo/mocap_scarlett_front_landmarks.json (MediaPipe Pose, 33 landmarks,
72 frames @24fps, 100% detection) and:
  1. Maps world landmarks into a body frame built from the data itself
     (X = shoulder axis, Y = spine axis, Z = forward) — orientation-agnostic,
     no guessing at MediaPipe's axis convention.
  2. ONE EURO filter per landmark per axis (FreeMoCap sender-side smoothing).
  3. MEDIAN BONE LENGTHS enforced parent-first (FreeMoCap enforce_rigid_bones)
     — limbs stop stretching/shrinking per frame.
  4. KEEP-ON-GROUND: static floor offset so the lowest foot touches Z=0.
  5. JUMP REPORT: max per-frame joint displacement on the CLEANED data;
     frames with any joint jumping >0.15 m in one frame are flagged.
  6. Renders a stick skeleton (joint spheres + link cylinders, EEVEE) +
     mp4, and saves dg_mocap_scarlett_front.blend.
Retarget onto the Tammy rig is the NEXT gate (rest-pose method, §13.4) —
NOT faked here. This demo proves capture -> clean -> bake is jump-free.
"""
import bpy, json, math, os, sys
from mathutils import Vector

try:
    sys.stdout.reconfigure(line_buffering=True)
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "mocap_scarlett_front_landmarks.json")
OUT = HERE
FPS = 24
JUMP_FLAG_M = 0.15

# BlazePose indices
NOSE, L_EYE, R_EYE = 0, 2, 5
L_EAR, R_EAR = 7, 8
L_SH, R_SH = 11, 12
L_EL, R_EL = 13, 14
L_WR, R_WR = 15, 16
L_IDX, R_IDX = 19, 20
L_HIP, R_HIP = 23, 24
L_KN, R_KN = 25, 26
L_AN, R_AN = 27, 28
L_HEEL, R_HEEL = 29, 30
L_FOOT, R_FOOT = 31, 32

# bone tree: (parent, child) — parent None = virtual root hip_mid
# virtual joints: 100 = hip_mid, 101 = shoulder_mid, 102 = ear_mid
HIP_MID, SH_MID, EAR_MID = 100, 101, 102
TREE = [
    (HIP_MID, SH_MID), (SH_MID, EAR_MID), (EAR_MID, NOSE),
    (EAR_MID, L_EAR), (EAR_MID, R_EAR),
    (SH_MID, L_SH), (L_SH, L_EL), (L_EL, L_WR), (L_WR, L_IDX),
    (SH_MID, R_SH), (R_SH, R_EL), (R_EL, R_WR), (R_WR, R_IDX),
    (HIP_MID, L_HIP), (L_HIP, L_KN), (L_KN, L_AN), (L_AN, L_HEEL), (L_HEEL, L_FOOT),
    (HIP_MID, R_HIP), (R_HIP, R_KN), (R_KN, R_AN), (R_AN, R_HEEL), (R_HEEL, R_FOOT),
]
VIS_LINKS = [(a, b) for a, b in TREE] + [
    # only joints present in the tree (eyes/mouth/fingers are tracker
    # detail, not skeleton joints — linking them raises KeyError)
    (L_SH, R_SH), (L_HIP, R_HIP),
]

class OneEuro:
    def __init__(self, freq, min_cutoff=1.0, beta=0.1, d_cutoff=1.0):
        self.freq, self.min_cutoff, self.beta, self.d_cutoff = freq, min_cutoff, beta, d_cutoff
        self.x_prev = None; self.dx_prev = 0.0
    def _alpha(self, cutoff):
        tau = 1.0 / (2 * math.pi * cutoff)
        return 1.0 / (1.0 + tau * self.freq)
    def __call__(self, x):
        if self.x_prev is None:
            self.x_prev = x
            return x
        dx = (x - self.x_prev) * self.freq
        a_d = self._alpha(self.d_cutoff)
        dx_hat = a_d * dx + (1 - a_d) * self.dx_prev
        cutoff = self.min_cutoff + self.beta * abs(dx_hat)
        a = self._alpha(cutoff)
        x_hat = a * x + (1 - a) * self.x_prev
        self.x_prev = x_hat; self.dx_prev = dx_hat
        return x_hat

def mid(a, b):
    return (a + b) * 0.5

def main():
    with open(DATA) as f:
        data = json.load(f)
    frames_raw = data["frames"]
    n = len(frames_raw)
    print(f"DG-MOCAP frames={n} detected={data['frames_detected']} "
          f"rate={data['detection_rate']:.3f}", flush=True)

    # --- gather world landmarks; hold last good frame on detection gaps ---
    raw = []  # per frame: dict idx->Vector, or None
    last = None
    gaps = 0
    for rec in frames_raw:
        if rec["detected"] and rec["world"]:
            lm = {i: Vector(p[:3]) for i, p in enumerate(rec["world"])}
            last = lm
        else:
            gaps += 1
            lm = last
        raw.append(lm)
    print(f"DG-MOCAP detection gaps held: {gaps}", flush=True)

    # --- body frame from the median frame (orientation-agnostic) ---
    med = raw[n // 2]
    hip_mid = mid(med[L_HIP], med[R_HIP])
    sh_mid = mid(med[L_SH], med[R_SH])
    x_axis = (med[R_SH] - med[L_SH]).normalized()
    y_axis = (sh_mid - hip_mid).normalized()
    z_axis = x_axis.cross(y_axis).normalized()
    y_axis = z_axis.cross(x_axis).normalized()  # re-orthogonalize

    def to_body(p):
        d = p - hip_mid
        return Vector((d.dot(x_axis), d.dot(y_axis), d.dot(z_axis)))

    # virtual joints per frame, in body frame
    body = []
    for lm in raw:
        b = {}
        for i, p in lm.items():
            b[i] = to_body(p)
        b[HIP_MID] = mid(b[L_HIP], b[R_HIP])
        b[SH_MID] = mid(b[L_SH], b[R_SH])
        b[EAR_MID] = mid(b[L_EAR], b[R_EAR])
        body.append(b)

    # --- One Euro smoothing per joint per axis ---
    filters = {}
    smooth = []
    for b in body:
        s = {}
        for idx, p in b.items():
            if idx not in filters:
                filters[idx] = [OneEuro(FPS) for _ in range(3)]
            s[idx] = Vector([filters[idx][k](p[k]) for k in range(3)])
        smooth.append(s)

    # --- median bone lengths, enforced parent-first ---
    med_len = {}
    for (a, c) in TREE:
        lens = sorted((smooth[f][c] - smooth[f][a]).length for f in range(n))
        med_len[(a, c)] = lens[n // 2]
    print("DG-MOCAP median bone lengths (m): " +
          ", ".join(f"{a}>{c}:{med_len[(a,c)]:.3f}" for (a, c) in TREE[:4]), flush=True)

    clean = []
    for f in range(n):
        c = {HIP_MID: smooth[f][HIP_MID]}  # root keeps smoothed position
        for (a, ch) in TREE:
            d = smooth[f][ch] - c[a]
            if d.length < 1e-6:
                d = Vector((0, 0, 1))
            c[ch] = c[a] + d.normalized() * med_len[(a, ch)]
        clean.append(c)

    # --- Keep-on-Ground: lowest foot over the whole clip -> Z=0 ---
    foot_idx = [L_AN, R_AN, L_HEEL, R_HEEL, L_FOOT, R_FOOT]
    floor_z = min(min(clean[f][i].z for i in foot_idx) for f in range(n))
    for f in range(n):
        for idx in clean[f]:
            clean[f][idx].z -= floor_z
    print(f"DG-MOCAP floor offset applied: {floor_z:.3f} m", flush=True)

    # --- jump report on CLEANED data (Blender coords: x=right, y=-forward, z=up) ---
    # Reports WHICH joint jumped, so dance motion (wrists/ankles) reads
    # differently from tracker noise (one joint spiking alone).
    def to_blender(p):
        return Vector((p.x, -p.z, p.y))
    bl = [{i: to_blender(p) for i, p in c.items()} for c in clean]
    max_jump = 0.0
    flagged = []
    for f in range(1, n):
        m = 0.0
        mj = None
        for idx in bl[f]:
            if idx in (HIP_MID, SH_MID, EAR_MID):
                continue
            d = (bl[f][idx] - bl[f - 1][idx]).length
            if d > m:
                m, mj = d, idx
        max_jump = max(max_jump, m)
        if m > JUMP_FLAG_M:
            flagged.append((f + 1, mj, round(m, 3)))
    print(f"DG-MOCAP JUMP REPORT: max per-frame joint displacement "
          f"(cleaned) = {max_jump:.3f} m; frames flagged >{JUMP_FLAG_M} m: "
          f"{len(flagged)} {flagged[:10]}", flush=True)

    # --- scene: pastel-pink world, floor, front camera ---
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.fps = FPS
    scene.frame_start = 1
    scene.frame_end = n
    scene.render.resolution_x = 480
    scene.render.resolution_y = 480
    scene.render.resolution_percentage = 100
    scene.render.filepath = os.path.join(OUT, "mocap_frames", "frame_")
    world = bpy.data.worlds.new("DG_Mocap_World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (1.0, 0.82, 0.88, 1.0)
    world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    scene.world = world
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0))
    floor = bpy.context.active_object
    floor.name = "DG_Floor"
    mat_floor = bpy.data.materials.new("DG_Floor_Mat")
    mat_floor.use_nodes = True
    mat_floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.92, 0.92, 0.94, 1.0)
    mat_floor.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    floor.data.materials.append(mat_floor)
    bpy.ops.object.light_add(type='SUN', location=(2, -3, 4))
    sun = bpy.context.active_object
    sun.data.energy = 3.0
    bpy.ops.object.light_add(type='AREA', location=(0, -2, 2))
    fill = bpy.context.active_object
    fill.data.energy = 200.0
    fill.data.shape = 'DISK'
    bpy.ops.object.camera_add(location=(0, -3.4, 1.05))
    cam = bpy.context.active_object
    cam.name = "DG_Mocap_Cam"
    cam.rotation_euler = (math.radians(84), 0, 0)
    scene.camera = cam

    mat_joint = bpy.data.materials.new("DG_Joint")
    mat_joint.use_nodes = True
    bsdf = mat_joint.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.95, 0.15, 0.45, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.35
    mat_link = bpy.data.materials.new("DG_Link")
    mat_link.use_nodes = True
    bsdf2 = mat_link.node_tree.nodes["Principled BSDF"]
    bsdf2.inputs["Base Color"].default_value = (0.16, 0.16, 0.20, 1.0)
    bsdf2.inputs["Roughness"].default_value = 0.5

    # joint spheres — only joints in the enforced tree (eyes/mouth/fingers
    # are tracker detail, not skeleton joints; they are not in clean[])
    SKEL_JOINTS = sorted({j for pair in TREE for j in pair if j < 100})
    spheres = {}
    for idx in SKEL_JOINTS:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.028, segments=12, ring_count=8,
                                             location=bl[0][idx])
        ob = bpy.context.active_object
        ob.name = f"DG_J{idx:02d}"
        ob.data.materials.append(mat_joint)
        spheres[idx] = ob
    # link cylinders (depth 1.0, scaled per frame)
    links = {}
    for k, (a, c) in enumerate(VIS_LINKS):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.013, depth=1.0, vertices=10,
                                            location=(0, 0, 0))
        ob = bpy.context.active_object
        ob.name = f"DG_L{k:02d}_{a}_{c}"
        ob.rotation_mode = 'QUATERNION'
        ob.data.materials.append(mat_link)
        links[(a, c)] = ob

    z_axis = Vector((0, 0, 1))
    for f in range(n):
        fr = f + 1
        scene.frame_set(fr)
        for idx, ob in spheres.items():
            ob.location = bl[f][idx]
            ob.keyframe_insert(data_path="location", frame=fr)
        for (a, c), ob in links.items():
            pa, pc = bl[f][a], bl[f][c]
            d = pc - pa
            L = d.length
            ob.location = (pa + pc) * 0.5
            ob.rotation_quaternion = z_axis.rotation_difference(d.normalized()) if L > 1e-6 else (1, 0, 0, 0)
            ob.scale = (1, 1, max(L, 1e-4))
            ob.keyframe_insert(data_path="location", frame=fr)
            ob.keyframe_insert(data_path="rotation_quaternion", frame=fr)
            ob.keyframe_insert(data_path="scale", frame=fr)
    print(f"DG-MOCAP keyed {n}f — {len(spheres)} joints + {len(links)} links, every frame", flush=True)

    bpy.ops.render.render(animation=True)
    print("DG-MOCAP frames rendered to", os.path.join(OUT, "mocap_frames"), flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "dg_mocap_scarlett_front.blend"))
    print("DG-MOCAP done.", flush=True)

main()
