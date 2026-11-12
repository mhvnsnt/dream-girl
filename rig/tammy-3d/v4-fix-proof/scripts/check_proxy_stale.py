#!/usr/bin/env python3
"""Is TAMMY_head_normal_proxy stale vs the fixed head?
Compares proxy verts to TAMMY_body head verts (nearest-position sampling,
same as the DATA_TRANSFER NEAREST mapping). Data-only.
"""
import bpy
from mathutils import Vector
from mathutils.kdtree import KDTree

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
body = bpy.data.objects.get("TAMMY_body")
proxy = bpy.data.objects.get("TAMMY_head_normal_proxy")
print("PROXY:", proxy is not None, "verts:", len(proxy.data.vertices) if proxy else 0)
print("PROXY modifiers:", [(m.type, m.name) for m in proxy.modifiers] if proxy else None)
print("PROXY hide_render:", proxy.hide_render if proxy else None)
print("PROXY location:", tuple(round(x, 3) for x in proxy.location) if proxy else None)
print("PROXY scale:", tuple(round(x, 3) for x in proxy.scale) if proxy else None)

# Build KDTree of proxy verts (world space, proxy transform applied)
pw = [proxy.matrix_world @ v.co for v in proxy.data.vertices]
kd = KDTree(len(pw))
for i, co in enumerate(pw):
    kd.insert(co, i)
kd.balance()

# Sample head verts of the body (z > 1.30) and measure distance to nearest proxy vert
import random
head = [v for v in body.data.vertices if v.co.z > 1.30]
bw = [body.matrix_world @ v.co for v in head]
random.seed(0)
sample = random.sample(bw, min(500, len(bw)))
dists = []
for co in sample:
    _, _, d = kd.find(co)
    dists.append(d)
dists.sort()
n = len(dists)
print("HEAD sample n=%d vs PROXY nearest-dist: min=%.4f p25=%.4f median=%.4f p75=%.4f max=%.4f" % (
    n, dists[0], dists[n//4], dists[n//2], dists[3*n//4], dists[-1]))
print("(median > 0.005 means the proxy shape no longer matches the head — STALE)")
# Nose tip specifically: body nose tip vs proxy nearest
tip = Vector((0.001, -0.162, 1.446))
co, idx, d = kd.find(body.matrix_world @ tip)
print("NOSE TIP nearest proxy vert dist=%.4f at %s" % (d, tuple(round(x, 3) for x in co)))
# Chin: body chin (-0.018,-0.104,1.312)
chin = Vector((-0.018, -0.104, 1.312))
co, idx, d = kd.find(body.matrix_world @ chin)
print("CHIN nearest proxy vert dist=%.4f at %s" % (d, tuple(round(x, 3) for x in co)))
print("PROXY CHECK DONE", flush=True)
