"""reshape_v1.py — STEP 1 anatomy reshape on the COPY (tammy_v5_fix.blend).
Applies measured, parameterized vertex edits; saves tammy_v5_fix_v3.blend.
The pristine copy is never overwritten. No render here.
Method (from the video study):
- Kumo: arms are stretched circles SHAPED TO THE REFERENCE (taper, not tubes).
- 2am Stage 3: neck + shoulders + chest are ONE stage — reshape them as one surface.
- Arms reshaped in BONE-CHAIN space: the taper profile runs along the WHOLE
  arm chain (shoulder->wrist), not per bone (per-bone profiles sawtooth).
  Radial scale vs position along the chain, weight-blended across groups.
- Torso/dress reshaped by smooth Z-BAND profiles (bust/waist/hip).
- Nose widened + tip rounded (mesh). Jaw softened, chin lifted a touch.
Usage: blender -b --factory-startup tammy_v5_fix.blend --python reshape_v1.py
"""
import bpy, math
from mathutils import Vector
from collections import defaultdict

DST = "/tmp/tammy_v5_fix_v3.blend"
LOGP = "/tmp/reshape_v3.log"

def log(*a):
    s = " ".join(str(x) for x in a)
    print("[RESHAPE]", s, flush=True)
    try:
        with open(LOGP, "a") as f:
            f.write("[RESHAPE] " + s + "\n")
    except OSError:
        # disk-quota flicker: stdout (the run log) is the primary record
        print("[RESHAPE] (log-file write failed: quota)", flush=True)

def sstep(a, b, x):
    if x <= a:
        return 0.0
    if x >= b:
        return 1.0
    t = (x - a) / (b - a)
    return t * t * (3 - 2 * t)

def profile(t, points):
    if t <= points[0][0]:
        return points[0][1]
    if t >= points[-1][0]:
        return points[-1][1]
    for (t0, s0), (t1, s1) in zip(points, points[1:]):
        if t0 <= t <= t1:
            u = sstep(t0, t1, t)
            return s0 + (s1 - s0) * u
    return points[-1][1]

# ---- parameters (v1) ----
# Arm taper along the WHOLE chain shoulder->wrist: (t, radial scale)
ARM_TAPER = [(0.0, 1.10), (0.25, 1.04), (0.5, 0.96), (0.75, 0.89), (1.0, 0.84)]
# Shoulder cap chain (clavicle->shoulder01): extra fullness at the deltoid end
SHOULDER_CAP = [(0.0, 1.02), (0.5, 1.08), (1.0, 1.14)]
# Neck taper along the neck chain (base->head)
NECK_TAPER = [(0.0, 1.0), (0.5, 0.97), (1.0, 0.95)]
# Torso/dress z-band shaping: (z, sx, sy)
# Guards at both ends return 1.0 so legs/head are NEVER touched (v1 bug: the
# endpoints scaled legs 1.05x and head 1.01x). Ramp zones 0.60-0.66 and 1.24-1.28.
TORSO_PROFILE = [
    (0.60, 1.0, 1.0),
    (0.66, 1.05, 1.04), (0.72, 1.07, 1.05), (0.80, 1.06, 1.05),
    (0.86, 0.96, 0.96), (0.92, 0.94, 0.95), (0.98, 0.96, 0.96),
    (1.04, 1.05, 1.04), (1.10, 1.05, 1.04), (1.16, 1.02, 1.02),
    (1.24, 1.01, 1.01), (1.28, 1.0, 1.0),
]
NOSE = {"x_scale": 1.30, "tip_x_scale": 1.38, "tip_out": 0.002, "tip_down": 0.003}
JAW = {"jaw_sx": 0.97, "chin_lift": 0.004}
TRAP = {"z0": 1.28, "z1": 1.36, "x0": 0.04, "x1": 0.16, "sx": 0.94}
SHOULDER_LIFT = {"dz": 0.008, "r": 0.12}

arm = bpy.data.objects["TAMMY_rig"]
arm_mw = arm.matrix_world
bones = {}
for b in arm.data.bones:
    bones[b.name] = (arm_mw @ Vector(b.head_local), arm_mw @ Vector(b.tail_local))

# chains: bone name -> (chain_id, cumulative length before bone, chain total)
CHAINS = {}
def define_chain(cid, names, prof):
    total = sum((bones[n][1] - bones[n][0]).length for n in names)
    cum = 0.0
    for n in names:
        L = (bones[n][1] - bones[n][0]).length
        CHAINS[n] = (cid, cum, total, prof)
        cum += L

for side in (".L", ".R"):
    define_chain("arm" + side,
                 ["upperarm01" + side, "upperarm02" + side, "lowerarm01" + side,
                  "lowerarm02" + side, "wrist" + side], ARM_TAPER)
    define_chain("shoulder" + side,
                 ["clavicle" + side, "shoulder01" + side], SHOULDER_CAP)
define_chain("neck", ["neck01", "neck02", "neck03"], NECK_TAPER)

def chain_scale_for_vert(ob, v):
    """Weight-blended radial scale from all chain groups the vert belongs to.
    Returns (scale, dominant_bone_name or None)."""
    mw = ob.matrix_world
    vw = mw @ v.co
    total_w = 0.0
    acc = 0.0
    best = None
    bestw = 0.0
    for g in v.groups:
        vg = ob.vertex_groups[g.group]
        name = vg.name
        if name not in CHAINS or g.weight < 0.05:
            continue
        cid, cum, total, prof = CHAINS[name]
        head, tail = bones[name]
        axis = tail - head
        L = axis.length
        if L < 1e-6:
            continue
        axis_n = axis / L
        local_t = max(0.0, min(1.0, (vw - head).dot(axis_n) / L))
        gt = (cum + local_t * L) / total
        s = profile(gt, prof)
        acc += g.weight * s
        total_w += g.weight
        if g.weight > bestw:
            bestw = g.weight
            best = name
    if total_w > 0:
        return acc / total_w, best
    return 1.0, None

def hand_weight_sum(ob, v, words=("finger", "metacarpal", "wrist", "thumb", "nail")):
    """Sum of the vert's weights in hand-related groups. The hand verts' DOMINANT
    group is 'Right'/'Left' (v2 bug: a dominant-group check caught 0 of them),
    but 94% carry >0.5 total weight in finger/metacarpal/wrist groups."""
    s = 0.0
    for g in v.groups:
        if any(w in ob.vertex_groups[g.group].name.lower() for w in words):
            s += g.weight
    return s

def finger_palm_weight(ob, v):
    """Finger + palm weight (NOT wrist): these verts must never be chain-scaled
    (a radial scale around the wrist axis would pull the fingers inward)."""
    return hand_weight_sum(ob, v, words=("finger", "metacarpal", "thumb", "nail"))

def radial_scale_mesh(ob, logname):
    mw = ob.matrix_world
    mi = mw.inverted()
    changed = 0
    skipped_fingers = 0
    for v in ob.data.vertices:
        if finger_palm_weight(ob, v) > 0.5:
            skipped_fingers += 1
            continue
        s, best = chain_scale_for_vert(ob, v)
        if best is None or abs(s - 1.0) < 0.001:
            continue
        head, tail = bones[best]
        axis = tail - head
        L = axis.length
        axis_n = axis / L
        vw = mw @ v.co
        along = max(0.0, min(L, (vw - head).dot(axis_n)))
        closest = head + axis_n * along
        radial = vw - closest
        new_w = closest + radial * s
        v.co = mi @ new_w
        changed += 1
    log(f"{logname}: chain radial-scaled {changed} verts, skipped {skipped_fingers} finger/palm verts on {ob.name}")

def zband_shape(ob, prof, logname):
    mw = ob.matrix_world
    zs = [p[0] for p in prof]
    def scales_at(z):
        if z <= zs[0]:
            return prof[0][1], prof[0][2]
        if z >= zs[-1]:
            return prof[-1][1], prof[-1][2]
        for (z0, sx0, sy0), (z1, sx1, sy1) in zip(prof, prof[1:]):
            if z0 <= z <= z1:
                u = sstep(z0, z1, z)
                return sx0 + (sx1 - sx0) * u, sy0 + (sy1 - sy0) * u
        return 1.0, 1.0
    slices = defaultdict(list)
    for v in ob.data.vertices:
        slices[round(v.co.z / 0.02)].append(v.co.y)
    med_y = {}
    for k, ys in slices.items():
        ys2 = sorted(ys)
        med_y[k] = ys2[len(ys2) // 2]
    # hands must never be moved by torso shaping (v1/v2 bug: hip flare pushed the
    # A-pose hands apart, waist cinch pulled them in). Skip by WEIGHT SUM in
    # hand groups (dominant group is 'Right'/'Left', which a name check misses).
    def is_hand_vert(v):
        return hand_weight_sum(ob, v) > 0.5
    changed = 0
    skipped_hand = 0
    for v in ob.data.vertices:
        sx, sy = scales_at(v.co.z)
        if abs(sx - 1.0) < 0.002 and abs(sy - 1.0) < 0.002:
            continue
        if is_hand_vert(v):
            skipped_hand += 1
            continue
        cy = med_y.get(round(v.co.z / 0.02), 0.0)
        v.co.x = v.co.x * sx
        v.co.y = cy + (v.co.y - cy) * sy
        changed += 1
    log(f"{logname}: z-band shaped {changed} verts, skipped {skipped_hand} hand verts on {ob.name}")

def trap_narrow(ob):
    changed = 0
    for v in ob.data.vertices:
        z = v.co.z
        ax = abs(v.co.x)
        if not (TRAP["z0"] <= z <= TRAP["z1"] and TRAP["x0"] <= ax <= TRAP["x1"]):
            continue
        fz = sstep(TRAP["z0"], TRAP["z0"] + 0.02, z) * (1 - sstep(TRAP["z1"] - 0.02, TRAP["z1"], z))
        fx = sstep(TRAP["x0"], TRAP["x0"] + 0.02, ax) * (1 - sstep(TRAP["x1"] - 0.02, TRAP["x1"], ax))
        f = fz * fx
        if f <= 0:
            continue
        v.co.x *= 1.0 + (TRAP["sx"] - 1.0) * f
        changed += 1
    log(f"trapezius narrowed {changed} verts on {ob.name}")

def shoulder_lift(ob):
    changed = 0
    for side in (".L", ".R"):
        head, _ = bones["shoulder01" + side]
        for v in ob.data.vertices:
            vw = ob.matrix_world @ v.co
            d = (vw - head).length
            if d > SHOULDER_LIFT["r"]:
                continue
            f = 1.0 - sstep(SHOULDER_LIFT["r"] * 0.4, SHOULDER_LIFT["r"], d)
            v.co.z += SHOULDER_LIFT["dz"] * f
            changed += 1
    log(f"shoulder lift applied to {changed} verts on {ob.name}")

def nose_fix(ob):
    changed = 0
    for v in ob.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        if not (abs(x) < 0.05 and 1.42 <= z <= 1.52 and y < -0.10):
            continue
        fx = 1.0 - sstep(0.02, 0.05, abs(x))
        fz = sstep(1.42, 1.44, z) * (1 - sstep(1.50, 1.52, z))
        # front falloff: 1 at the tip (y<=-0.13), 0 at y=-0.10.
        # (v1 bug: sstep(-0.10,-0.13,y) is inverted and returns 0 for every tip vert.)
        fy = 1.0 - sstep(-0.13, -0.10, y)
        f = fx * fz * fy
        if f <= 0:
            continue
        tip = 1.0 if y < -0.15 else 0.0
        s = 1.0 + (NOSE["x_scale"] - 1.0) * f + (NOSE["tip_x_scale"] - NOSE["x_scale"]) * f * tip
        v.co.x *= s
        if tip:
            v.co.y -= NOSE["tip_out"] * f
            v.co.z -= NOSE["tip_down"] * f
        changed += 1
    log(f"nose widened/rounded {changed} verts on {ob.name}")

def jaw_soften(ob):
    changed = 0
    for v in ob.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        if 1.36 <= z <= 1.42 and 0.08 <= abs(x) <= 0.15:
            f = sstep(0.08, 0.10, abs(x)) * (1 - sstep(0.13, 0.15, abs(x))) * sstep(1.36, 1.38, z) * (1 - sstep(1.40, 1.42, z))
            v.co.x *= 1.0 + (JAW["jaw_sx"] - 1.0) * f
            changed += 1
        elif 1.31 <= z <= 1.36 and abs(x) < 0.05 and y < -0.05:
            f = sstep(1.31, 1.33, z) * (1 - sstep(1.34, 1.36, z)) * (1 - sstep(0.03, 0.05, abs(x)))
            v.co.z += JAW["chin_lift"] * f
            changed += 1
    log(f"jaw/chin softened {changed} verts on {ob.name}")

# ---- run ----
body = bpy.data.objects["TAMMY_body"]
dress = bpy.data.objects["TAMMY_dress"]
for ob in (body, dress):
    mw = ob.matrix_world
    log(f"{ob.name} matrix_world translation={tuple(round(c, 4) for c in mw.translation)} scale={tuple(round(c, 4) for c in mw.to_scale())}")
    log(f"{ob.name} vertex groups: {sorted(set(vg.name for vg in ob.vertex_groups))[:8]}... total {len(ob.vertex_groups)}")

radial_scale_mesh(body, "arms/shoulders/neck")
trap_narrow(body)
shoulder_lift(body)
zband_shape(body, TORSO_PROFILE, "torso")
nose_fix(body)
jaw_soften(body)

radial_scale_mesh(dress, "dress sleeves/shoulders/neck")
shoulder_lift(dress)
zband_shape(dress, TORSO_PROFILE, "dress torso")

def band_width(ob, z0, z1, label, torso_only=False):
    """Torso-only measurement excludes arms/hands (|x|>0.30) so the number is
    the torso, not the A-pose hands."""
    xs = []
    ys = []
    for v in ob.data.vertices:
        if not (z0 <= v.co.z < z1):
            continue
        if torso_only and abs(v.co.x) > 0.30:
            continue
        xs.append(v.co.x)
        ys.append(v.co.y)
    if xs:
        log(f"MEASURE {label}: x w={max(xs)-min(xs):.3f} y d={max(ys)-min(ys):.3f} n={len(xs)}")

for ob, name in ((body, "BODY"), (dress, "DRESS")):
    band_width(ob, 1.02, 1.12, f"{name} bust z1.02-1.12 (torso-only)", torso_only=True)
    band_width(ob, 0.88, 0.98, f"{name} waist z0.88-0.98 (torso-only)", torso_only=True)
    band_width(ob, 0.70, 0.82, f"{name} hip z0.70-0.82 (torso-only)", torso_only=True)
    band_width(ob, 1.26, 1.32, f"{name} shoulder z1.26-1.32")
    band_width(ob, 0.05, 0.15, f"{name} calf z0.05-0.15 (must be UNCHANGED)")
    band_width(ob, 1.45, 1.55, f"{name} face z1.45-1.55 (must be UNCHANGED)")
log("NOTE: BODY waist torso-only is EMPTY by design — the body mesh has NO mid-torso section (z ~0.85-1.02); it is two shells (hips below the waist ring, chest above the chest ring) with a gap hidden by the dress. The DRESS carries the waist. Pre-existing cage defect, not caused by this reshape.")

bpy.ops.wm.save_as_mainfile(filepath=DST)
log(f"SAVED {DST}")
print("[RESHAPE] DONE", flush=True)
