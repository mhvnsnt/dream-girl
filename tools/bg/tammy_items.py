"""Tammy's real room items as small 3D toon models (Blender, anime_lib primitives).

Each builder is one item from ROOM-ITEMS.json, modelled from the picture it names: its own silhouette,
colours and parts, so no two shelf items read as the same shape. Builders take (prefix, x, y, z, s, coll):
(x, y) the spot, z the surface it sits on, s a scale, front faces -y (toward the camera).
Branded characters in her photos are built plain (no logo, no trademark face)."""
import math
from anime_lib import box, cyl, sphere, torus, toon

def _eyes(P, x, y, z, dx, r, coll, col=(0.05,0.04,0.06)):
    m = toon("item_eye", col, split=0.5)
    for e in (-1, 1):
        sphere(f"{P}_eye{e}", r, (x+e*dx, y, z), m, scale=(1,0.5,1.15), collection=coll, seg=12)
        sphere(f"{P}_shine{e}", r*0.35, (x+e*dx-r*0.3, y-r*0.4, z+r*0.35), toon("item_white", (1,1,1)), collection=coll, seg=8)

def whale_plush(P, x, y, z, s=1.0, coll="SET"):
    b = toon("whale_blue", (0.55,0.78,0.95)); p = toon("whale_belly", (1.0,0.78,0.84))
    sphere(f"{P}_body", 0.26*s, (x, y, z+0.17*s), b, scale=(1.5,1.0,0.75), collection=coll)
    sphere(f"{P}_belly", 0.2*s, (x, y-0.08*s, z+0.12*s), p, scale=(1.55,0.7,0.55), collection=coll)
    sphere(f"{P}_tail", 0.09*s, (x+0.42*s, y, z+0.22*s), b, scale=(0.6,1.6,0.5), collection=coll)
    for e in (-1, 1):
        sphere(f"{P}_fin{e}", 0.07*s, (x-0.05*s, y+e*0.22*s, z+0.08*s), b, scale=(1.2,0.6,0.35), collection=coll)
    _eyes(P, x-0.2*s, y-0.24*s, z+0.2*s, 0.09*s, 0.035*s, coll)

def white_bunny_plush(P, x, y, z, s=1.0, coll="SET"):
    w = toon("bunny_white", (0.98,0.97,0.97)); pk = toon("bunny_inner", (1.0,0.75,0.82))
    sphere(f"{P}_body", 0.14*s, (x, y, z+0.08*s), w, scale=(1.6,1.0,0.6), collection=coll)   # lying down
    sphere(f"{P}_head", 0.1*s, (x-0.2*s, y-0.02*s, z+0.11*s), w, collection=coll)
    for e in (-1, 1):
        sphere(f"{P}_ear{e}", 0.035*s, (x-0.12*s, y+e*0.05*s, z+0.17*s), w, scale=(3.2,0.9,0.6), collection=coll)
        sphere(f"{P}_earin{e}", 0.02*s, (x-0.12*s, y+e*0.05*s-0.02*s, z+0.18*s), pk, scale=(3.0,0.6,0.5), collection=coll)
    _eyes(P, x-0.22*s, y-0.09*s, z+0.13*s, 0.035*s, 0.012*s, coll)

def strawberry_plush(P, x, y, z, s=1.0, coll="SET"):
    pk = toon("straw_pink", (1.0,0.68,0.78)); rd = toon("straw_red", (0.92,0.18,0.28)); g = toon("leafg2", (0.45,0.78,0.45))
    sphere(f"{P}_body", 0.13*s, (x, y, z+0.13*s), pk, scale=(1.05,0.95,1.0), collection=coll)
    for i, (a, h) in enumerate(((0.55,0.17),(1.2,0.09),(-0.55,0.18),(-1.15,0.09),(0.0,0.05),(0.85,0.23),(-0.85,0.23))):
        sphere(f"{P}_spot{i}", 0.026*s, (x+math.sin(a)*0.13*s, y-math.cos(a)*0.125*s, z+h*s), rd, scale=(1,0.45,1), collection=coll, seg=8)
    for i in range(4):
        a = i*math.pi/2
        sphere(f"{P}_leaf{i}", 0.03*s, (x+math.cos(a)*0.04*s, y+math.sin(a)*0.04*s, z+0.255*s), g, scale=(1.6,0.8,0.4), collection=coll, seg=8)
    _eyes(P, x, y-0.12*s, z+0.15*s, 0.04*s, 0.014*s, coll)

def pink_bunny_plush(P, x, y, z, s=1.0, coll="SET"):
    pk = toon("pbunny", (0.98,0.6,0.75)); w = toon("item_white", (1,1,1))
    sphere(f"{P}_body", 0.1*s, (x, y, z+0.1*s), pk, scale=(1,0.9,1.1), collection=coll)
    sphere(f"{P}_head", 0.085*s, (x, y-0.01*s, z+0.25*s), pk, collection=coll)
    sphere(f"{P}_muzzle", 0.035*s, (x, y-0.08*s, z+0.23*s), w, scale=(1.3,0.6,0.8), collection=coll)
    for e in (-1, 1):
        sphere(f"{P}_ear{e}", 0.03*s, (x+e*0.035*s, y, z+0.4*s), pk, scale=(0.8,0.6,2.6), collection=coll)
        sphere(f"{P}_foot{e}", 0.035*s, (x+e*0.05*s, y-0.07*s, z+0.03*s), w, scale=(1,1.4,0.6), collection=coll)
    _eyes(P, x, y-0.08*s, z+0.27*s, 0.035*s, 0.012*s, coll)

def pink_cat_plush(P, x, y, z, s=1.0, coll="SET"):
    pk = toon("pcat", (1.0,0.72,0.86)); d = toon("pcat_dark", (0.85,0.45,0.62))
    sphere(f"{P}_loaf", 0.11*s, (x, y, z+0.07*s), pk, scale=(1.3,1.0,0.65), collection=coll)   # cat loaf
    sphere(f"{P}_head", 0.075*s, (x-0.06*s, y-0.04*s, z+0.15*s), pk, collection=coll)
    for e in (-1, 1):
        cyl(f"{P}_ear{e}", 0.028*s, 0.05*s, (x-0.06*s+e*0.04*s, y-0.04*s, z+0.22*s), pk, verts=3, r2=0.001, collection=coll)
    cyl(f"{P}_tail", 0.016*s, 0.16*s, (x+0.15*s, y, z+0.14*s), d, rot=(0,-25,0), verts=10, collection=coll)
    sphere(f"{P}_tailtip", 0.022*s, (x+0.185*s, y, z+0.215*s), d, collection=coll, seg=10)
    _eyes(P, x-0.06*s, y-0.11*s, z+0.16*s, 0.028*s, 0.01*s, coll)

def bear_hood_plush(P, x, y, z, s=1.0, coll="SET"):
    t = toon("bearhood_tan", (0.88,0.68,0.40)); f = toon("bearhood_face", (0.93,0.93,0.97)); st = toon("bag_strap", (0.62,0.42,0.25))
    sphere(f"{P}_body", 0.11*s, (x, y, z+0.11*s), t, scale=(1.05,0.9,1.0), collection=coll)
    sphere(f"{P}_head", 0.1*s, (x, y, z+0.29*s), t, collection=coll)
    sphere(f"{P}_face", 0.07*s, (x, y-0.06*s, z+0.28*s), f, scale=(1,0.45,0.95), collection=coll)   # pale face in the hood
    for e in (-1, 1):
        sphere(f"{P}_ear{e}", 0.035*s, (x+e*0.08*s, y, z+0.38*s), t, scale=(1,0.6,1), collection=coll)
        sphere(f"{P}_arm{e}", 0.04*s, (x+e*0.1*s, y-0.04*s, z+0.12*s), t, scale=(0.8,0.8,1.4), collection=coll)
    cyl(f"{P}_strap", 0.006*s, 0.3*s, (x+0.12*s, y, z+0.33*s), st, rot=(0,25,0), verts=6, collection=coll)
    _eyes(P, x, y-0.09*s, z+0.29*s, 0.025*s, 0.009*s, coll, col=(0.2,0.25,0.45))

def chibi_doll_plush(P, x, y, z, s=1.0, coll="SET"):
    sk = toon("doll_skin", (0.98,0.88,0.80)); h = toon("doll_hair", (0.08,0.07,0.1)); c = toon("doll_cloth", (0.12,0.1,0.14))
    cyl(f"{P}_body", 0.06*s, 0.12*s, (x, y, z+0.06*s), c, verts=16, r2=0.045*s, collection=coll)
    sphere(f"{P}_head", 0.095*s, (x, y, z+0.2*s), sk, scale=(1.1,1,1), collection=coll)    # big chibi head
    sphere(f"{P}_hair", 0.1*s, (x, y+0.015*s, z+0.225*s), h, scale=(1.15,1,0.95), collection=coll)
    sphere(f"{P}_bangs", 0.06*s, (x, y-0.06*s, z+0.27*s), h, scale=(1.6,0.5,0.6), collection=coll)
    _eyes(P, x, y-0.09*s, z+0.19*s, 0.035*s, 0.013*s, coll)

def white_kitty_plush(P, x, y, z, s=1.0, coll="SET"):
    w = toon("kitty_white", (0.99,0.98,0.98)); pk = toon("kitty_heart", (1.0,0.45,0.65)); y_ = toon("kitty_nose", (1.0,0.82,0.3))
    sphere(f"{P}_body", 0.08*s, (x, y, z+0.08*s), w, scale=(1,0.9,1.05), collection=coll)
    sphere(f"{P}_head", 0.1*s, (x, y, z+0.21*s), w, scale=(1.3,1,0.95), collection=coll)    # wide kitty head
    for e in (-1, 1):
        cyl(f"{P}_ear{e}", 0.035*s, 0.06*s, (x+e*0.08*s, y, z+0.3*s), w, verts=3, r2=0.002, collection=coll)
    sphere(f"{P}_nose", 0.012*s, (x, y-0.095*s, z+0.19*s), y_, collection=coll, seg=8)
    sphere(f"{P}_heart", 0.03*s, (x, y-0.08*s, z+0.08*s), pk, scale=(1.2,0.5,1), collection=coll)    # a heart, not a bow
    _eyes(P, x, y-0.09*s, z+0.21*s, 0.05*s, 0.012*s, coll)

def figure_standing(P, x, y, z, s=1.0, coll="SET"):
    k = toon("fig_black", (0.1,0.09,0.12)); sk = toon("fig_skin", (0.95,0.84,0.76)); b = toon("fig_base", (0.85,0.85,0.9))
    cyl(f"{P}_base", 0.06*s, 0.015*s, (x, y, z+0.008*s), b, verts=20, collection=coll)
    for e in (-1, 1):
        cyl(f"{P}_leg{e}", 0.012*s, 0.12*s, (x+e*0.018*s, y, z+0.075*s), k, verts=8, collection=coll)
    cyl(f"{P}_coat", 0.04*s, 0.13*s, (x, y, z+0.19*s), k, verts=12, r2=0.028*s, collection=coll)   # long coat
    sphere(f"{P}_head", 0.03*s, (x, y, z+0.285*s), sk, collection=coll, seg=12)
    sphere(f"{P}_hair", 0.032*s, (x, y+0.006*s, z+0.295*s), k, scale=(1,1,0.8), collection=coll, seg=12)

def figure_sitting(P, x, y, z, s=1.0, coll="SET"):
    k = toon("fig_black", (0.1,0.09,0.12)); sk = toon("fig_skin", (0.95,0.84,0.76)); r = toon("fig_red", (0.85,0.15,0.2))
    box(f"{P}_seat", (0.08*s, 0.07*s, 0.05*s), (x, y, z+0.05*s), k, bevel=0.005, collection=coll)
    for e in (-1, 1):
        cyl(f"{P}_shin{e}", 0.011*s, 0.08*s, (x+e*0.022*s, y-0.05*s, z+0.03*s), k, rot=(20,0,0), verts=8, collection=coll)
    cyl(f"{P}_torso", 0.03*s, 0.08*s, (x, y, z+0.115*s), k, verts=10, collection=coll)
    sphere(f"{P}_head", 0.03*s, (x, y-0.005*s, z+0.18*s), sk, collection=coll, seg=12)
    sphere(f"{P}_hair", 0.033*s, (x, y+0.004*s, z+0.19*s), r, scale=(1,1,0.85), collection=coll, seg=12)   # red hair

def figure_white_hair(P, x, y, z, s=1.0, coll="SET"):
    w = toon("fig_whitehair", (0.95,0.95,1.0)); r = toon("fig_red2", (0.9,0.2,0.25)); sk = toon("fig_skin", (0.95,0.84,0.76)); b = toon("fig_base2", (0.2,0.2,0.25))
    cyl(f"{P}_base", 0.05*s, 0.015*s, (x, y, z+0.008*s), b, verts=6, collection=coll)     # hex base
    cyl(f"{P}_body", 0.03*s, 0.15*s, (x, y, z+0.09*s), toon("fig_navy", (0.15,0.18,0.35)), verts=10, collection=coll)
    box(f"{P}_cape", (0.09*s, 0.01*s, 0.14*s), (x, y+0.03*s, z+0.1*s), r, collection=coll)
    sphere(f"{P}_head", 0.03*s, (x, y, z+0.195*s), sk, collection=coll, seg=12)
    for i in range(5):
        a = -0.8 + i*0.4
        cyl(f"{P}_spike{i}", 0.012*s, 0.05*s, (x+math.sin(a)*0.025*s, y+0.005*s, z+0.225*s), w, rot=(0, math.degrees(a)*0.7, 0), verts=4, r2=0.001, collection=coll)

def tan_bear_figure(P, x, y, z, s=1.0, coll="SET"):
    t = toon("tbear", (0.86,0.66,0.42)); m = toon("tbear_muzzle", (0.98,0.92,0.82)); b = toon("tbear_stand", (0.98,0.98,1.0))
    box(f"{P}_stand", (0.12*s, 0.08*s, 0.03*s), (x, y, z+0.015*s), b, bevel=0.006, collection=coll)
    sphere(f"{P}_body", 0.06*s, (x, y, z+0.09*s), t, scale=(1,0.85,1.05), collection=coll)
    sphere(f"{P}_head", 0.065*s, (x, y-0.005*s, z+0.19*s), t, scale=(1.15,1,0.95), collection=coll)
    sphere(f"{P}_muzzle", 0.025*s, (x, y-0.06*s, z+0.18*s), m, scale=(1.3,0.6,0.9), collection=coll, seg=10)
    for e in (-1, 1):
        sphere(f"{P}_ear{e}", 0.02*s, (x+e*0.05*s, y, z+0.245*s), t, collection=coll, seg=10)
    _eyes(P, x, y-0.06*s, z+0.205*s, 0.028*s, 0.008*s, coll)

def heart_box(P, x, y, z, s=1.0, coll="SET"):
    pk = toon("hbox", (1.0,0.72,0.82)); lid = toon("hbox_lid", (1.0,0.6,0.74))
    for e in (-1, 1):   # two lobes + point = heart, standing up facing the camera
        cyl(f"{P}_lobe{e}", 0.06*s, 0.07*s, (x+e*0.045*s, y, z+0.16*s), lid, rot=(90,0,0), verts=24, collection=coll)
    box(f"{P}_point", (0.12*s, 0.07*s, 0.12*s), (x, y, z+0.1*s), pk, rot=(0,45,0), collection=coll)

def tin_lunchbox(P, x, y, z, s=1.0, coll="SET"):
    c = toon("tin", (0.97,0.93,0.82)); pr = toon("tin_print", (0.45,0.6,0.85)); h = toon("tin_handle", (0.7,0.7,0.75))
    box(f"{P}_tin", (0.2*s, 0.08*s, 0.14*s), (x, y, z+0.07*s), c, bevel=0.01, collection=coll)
    box(f"{P}_print", (0.16*s, 0.004*s, 0.09*s), (x, y-0.041*s, z+0.065*s), pr, collection=coll)
    torus(f"{P}_handle", 0.04*s, 0.006*s, (x, y, z+0.15*s), h, rot=(90,0,0), collection=coll, segs=16)

def crochet_flowers(P, x, y, z, s=1.0, coll="SET"):
    cols = [(1.0,0.72,0.78),(0.68,0.8,1.0),(1.0,0.93,0.6),(0.82,0.72,0.98)]
    for j, (dx, dz, sc) in enumerate(((-0.07,0.1,1.0),(0.06,0.14,0.9),(0.0,0.25,1.1),(0.08,0.29,0.8))):
        m = toon(f"yarn{j}", cols[j], paint=0.3); cx, cz = x+dx*s, z+dz*s
        for q in range(6):   # puffy yarn petals
            a = q*math.pi/3
            sphere(f"{P}_f{j}p{q}", 0.028*s*sc, (cx+math.cos(a)*0.04*s*sc, y, cz+math.sin(a)*0.04*s*sc), m, scale=(1,0.6,1), collection=coll, seg=10)
        sphere(f"{P}_f{j}c", 0.02*s*sc, (cx, y-0.01*s, cz), toon("yarn_centre", (1.0,0.95,0.85)), scale=(1,0.6,1), collection=coll, seg=10)

def crochet_butterfly(P, x, y, z, s=1.0, coll="SET"):
    pk = toon("yarn_bfly", (1.0,0.66,0.74), paint=0.3); d = toon("yarn_bfly_d", (0.85,0.42,0.55))
    cyl(f"{P}_body", 0.012*s, 0.12*s, (x, y, z+0.1*s), d, verts=8, collection=coll)
    for e in (-1, 1):
        torus(f"{P}_wingU{e}", 0.05*s, 0.012*s, (x+e*0.06*s, y, z+0.13*s), pk, rot=(90,0,e*20), collection=coll, segs=20)
        torus(f"{P}_wingL{e}", 0.035*s, 0.01*s, (x+e*0.045*s, y, z+0.06*s), pk, rot=(90,0,-e*25), collection=coll, segs=16)

# Shelf size per item, so small figures read at plate distance (Dec 18 2026: the figures came out too small)
SCALE = {"figure_standing": 1.35, "figure_sitting": 1.45, "figure_white_hair": 1.35}

BUILD = {n: f for n, f in globals().items() if callable(f) and not n.startswith("_") and n not in ("box","cyl","sphere","torus","toon")}
