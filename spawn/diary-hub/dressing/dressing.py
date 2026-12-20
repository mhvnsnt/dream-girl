"""Dream Girl quality wave 1 — real 3D bedroom presence (2026-12-20).

Finish line: diary on a real desk in a real 3D bedroom corner, real window
light with a cast shade patch, paper material — supplied figures unchanged
(logo lockup only, no figure art redrawn or altered).

Real material, wired in by use (no procedural substitutes claimed as real):
- CC0 Poly Haven furniture pulled this run: painted_wooden_table (desk),
  binder_notebook (diary body), vintage_day_bed, painted_wooden_chair_01,
  ClassicNightstand_01, wooden_bookshelf_worn — geometry + diffuse PBR maps.
- Held repo donors (CC0, texture-stripped GLB): desk_lamp_arm_01,
  throw_pillows_01, wall_clock, ornate_mirror_01.
- Held repo textures: wood_floor_diff_1k, painted_plaster_wall_diff_1k,
  diary_paper_0, cloud_day_0 (window exterior).
- Supplied art unchanged: designs/logo/logo-lockup-v1-pink.png on the cover.
Authored (labelled, not claimed real): room shell planes, window frame bars,
diary cover slab + loose paper sheets. No held desk/bed GLB existed in-repo;
the Poly Haven pull above is the fix, recorded in WAVE1_MANIFEST.json.

Renderer: numpy perspective rasterizer, perspective-correct UV/normal,
directional window light + shadow map (frame/lamp/diary cast the shade
patch), hemisphere ambient, Blinn specular by material roughness, ACES-ish
tonemap. Proof picture only; the Spawn game itself is unchanged this segment.
"""
import json, math, os, struct, sys
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = "/home/hatch/workspace/dream-girl-wave1-20261220/assets"
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
def held(repo_rel, local_name):
    """Held repo material by its repo path; local scratch copy as fallback."""
    rp = os.path.join(REPO, repo_rel)
    return rp if os.path.exists(rp) else os.path.join(ASSETS, local_name)
W, H = 1600, 1000

# ---------- glTF / GLB loading ----------
DT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16,
      5125: np.uint32, 5126: np.float32}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}

def read_accessor(g, buffers, i):
    a = g["accessors"][i]; bv = g["bufferViews"][a["bufferView"]]
    buf = buffers[bv.get("buffer", 0)]
    off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    n, c = a["count"], NC[a["type"]]
    dt = DT[a["componentType"]]
    stride = bv.get("byteStride")
    if stride and stride != np.dtype(dt).itemsize * c:
        raw = np.frombuffer(buf, np.uint8, count=stride * n, offset=off)
        raw = raw.reshape(n, stride)[:, :np.dtype(dt).itemsize * c]
        return raw.copy().view(dt).reshape(n, c)
    return np.frombuffer(buf, dt, count=n * c, offset=off).reshape(n, c).copy()

def node_matrix(node):
    if "matrix" in node:
        return np.array(node["matrix"], float).reshape(4, 4).T
    t = node.get("translation", [0, 0, 0]); s = node.get("scale", [1, 1, 1])
    x, y, z, w = node.get("rotation", [0, 0, 0, 1])
    R = np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4); M[:3, :3] = R @ np.diag(s); M[:3, 3] = t
    return M

class Mesh:
    def __init__(self, pos, nrm, uv, idx, tex=None, color=(1, 1, 1), rough=0.75,
                 alpha_tex=False, emissive=0.0, cast=True):
        self.pos, self.nrm, self.uv, self.idx = pos, nrm, uv, idx
        self.tex, self.color, self.rough = tex, np.array(color, float), rough
        self.alpha_tex, self.emissive, self.cast = alpha_tex, emissive, cast

def load_gltf(path, tex_override=None, rough=0.75, only_mesh=None):
    g = json.load(open(path)); folder = os.path.dirname(path)
    buffers = []
    for b in g["buffers"]:
        buffers.append(open(os.path.join(folder, b["uri"]), "rb").read())
    texs = {}
    def get_tex(mat):
        pbr = mat.get("pbrMetallicRoughness", {})
        if "baseColorTexture" not in pbr: return None
        ti = pbr["baseColorTexture"]["index"]
        if ti not in texs:
            img = g["images"][g["textures"][ti]["source"]]
            p = os.path.join(folder, img["uri"])
            texs[ti] = load_tex(p) if os.path.exists(p) else None
        return texs[ti]
    out = []
    def walk(ni, parent):
        node = g["nodes"][ni]; M = parent @ node_matrix(node)
        if "mesh" in node and (only_mesh is None or node["mesh"] == only_mesh):
            for prim in g["meshes"][node["mesh"]]["primitives"]:
                at = prim["attributes"]
                pos = read_accessor(g, buffers, at["POSITION"]).astype(float)
                nrm = (read_accessor(g, buffers, at["NORMAL"]).astype(float)
                       if "NORMAL" in at else np.tile([0, 1, 0], (len(pos), 1)))
                uv = (read_accessor(g, buffers, at["TEXCOORD_0"]).astype(float)
                      if "TEXCOORD_0" in at else np.zeros((len(pos), 2)))
                idx = (read_accessor(g, buffers, prim["indices"]).ravel().astype(int)
                       if "indices" in prim else np.arange(len(pos)))
                mat = g["materials"][prim["material"]] if "material" in prim else {}
                pbr = mat.get("pbrMetallicRoughness", {})
                col = pbr.get("baseColorFactor", [1, 1, 1, 1])[:3]
                pos = (M[:3, :3] @ pos.T).T + M[:3, 3]
                nrm = (M[:3, :3] @ nrm.T).T
                nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
                out.append(Mesh(pos, nrm, uv, idx.reshape(-1, 3),
                                tex_override or get_tex(mat), col, rough))
        for c in node.get("children", []): walk(c, M)
    for s in g["scenes"][g.get("scene", 0)]["nodes"]: walk(s, np.eye(4))
    return out

def load_glb(path, rough=0.7):
    data = open(path, "rb").read()
    assert data[:4] == b"glTF"
    ln, typ = struct.unpack("<II", data[12:20])
    g = json.loads(data[20:20 + ln])
    off = 20 + ln; ln2, _ = struct.unpack("<II", data[off:off + 8])
    buffers = [data[off + 8:off + 8 + ln2]]
    out = []
    def walk(ni, parent):
        node = g["nodes"][ni]; M = parent @ node_matrix(node)
        if "mesh" in node:
            for prim in g["meshes"][node["mesh"]]["primitives"]:
                at = prim["attributes"]
                pos = read_accessor(g, buffers, at["POSITION"]).astype(float)
                nrm = (read_accessor(g, buffers, at["NORMAL"]).astype(float)
                       if "NORMAL" in at else np.tile([0, 1, 0], (len(pos), 1)))
                uv = (read_accessor(g, buffers, at["TEXCOORD_0"]).astype(float)
                      if "TEXCOORD_0" in at else np.zeros((len(pos), 2)))
                idx = (read_accessor(g, buffers, prim["indices"]).ravel().astype(int)
                       if "indices" in prim else np.arange(len(pos)))
                mat = g["materials"][prim["material"]] if "material" in prim else {}
                col = mat.get("pbrMetallicRoughness", {}).get(
                    "baseColorFactor", [1, 1, 1, 1])[:3]
                pos = (M[:3, :3] @ pos.T).T + M[:3, 3]
                nrm = (M[:3, :3] @ nrm.T).T
                nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
                out.append(Mesh(pos, nrm, uv, idx.reshape(-1, 3), None, col, rough))
        for c in node.get("children", []): walk(c, M)
    for s in g["scenes"][g.get("scene", 0)]["nodes"]: walk(s, np.eye(4))
    return out

_tex_cache = {}
def load_tex(path, maxdim=768):
    if path in _tex_cache: return _tex_cache[path]
    im = Image.open(path).convert("RGBA")
    if max(im.size) > maxdim:
        im.thumbnail((maxdim, maxdim), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255.0
    _tex_cache[path] = a
    return a

# ---------- transforms / authored planes ----------
def place(meshes, scale=1.0, rot_y=0.0, rot_x=0.0, rot_z=0.0, at=(0, 0, 0),
          color=None, rough=None, tex=None, cast=None):
    cy, sy = math.cos(rot_y), math.sin(rot_y)
    cx, sx = math.cos(rot_x), math.sin(rot_x)
    cz, sz = math.cos(rot_z), math.sin(rot_z)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    R = Ry @ Rx @ Rz
    s = np.array(scale, float) if np.ndim(scale) else np.array([scale] * 3, float)
    out = []
    for m in meshes:
        pos = ((m.pos * s) @ R.T) + np.array(at, float)
        nrm = m.nrm @ R.T
        out.append(Mesh(pos, nrm, m.uv, m.idx, tex if tex is not None else m.tex,
                        color if color is not None else m.color,
                        rough if rough is not None else m.rough,
                        m.alpha_tex, m.emissive, m.cast if cast is None else cast))
    return out

def quad(p0, p1, p2, p3, tex=None, color=(1, 1, 1), rough=0.9, uv_rep=(1, 1),
         alpha_tex=False, emissive=0.0, cast=True, seg=10):
    P = [np.array(p, float) for p in (p0, p1, p2, p3)]
    n = np.cross(P[1] - P[0], P[3] - P[0]); n /= max(np.linalg.norm(n), 1e-9)
    pos, uv, idx = [], [], []
    for j in range(seg + 1):
        for i in range(seg + 1):
            a, b = i / seg, j / seg
            pos.append((P[0] * (1-a) + P[1] * a) * (1-b) + (P[3] * (1-a) + P[2] * a) * b)
            uv.append([uv_rep[0] * a, uv_rep[1] * (1 - b)])
    for j in range(seg):
        for i in range(seg):
            v = j * (seg + 1) + i
            idx += [[v, v + 1, v + seg + 2], [v, v + seg + 2, v + seg + 1]]
    return Mesh(np.array(pos), np.tile(n, (len(pos), 1)), np.array(uv, float),
                np.array(idx), tex, color, rough, alpha_tex, emissive, cast)

def box(cx, cy, cz, sx, sy, sz, tex=None, color=(1, 1, 1), rough=0.8):
    x0, x1, y0, y1, z0, z1 = cx - sx/2, cx + sx/2, cy - sy/2, cy + sy/2, cz - sz/2, cz + sz/2
    faces = [
        [(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)],
        [(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],
        [(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],
        [(x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0)],
        [(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],
        [(x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1)],
    ]
    return [quad(*f, tex=tex, color=color, rough=rough, seg=1) for f in faces]


# ---------- dressing textures (authored, labelled) ----------
def _pil_tex(im):
    return np.asarray(im.convert("RGBA")).astype(np.float32)/255.0
def clock_face_tex():
    from PIL import ImageDraw
    im=Image.new("RGBA",(512,512),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse([8,8,504,504],fill=(250,246,240,255),outline=(120,80,90,255),width=10)
    for i in range(12):
        a=math.radians(i*30); r1,r2=(205,235) if i%3==0 else (220,238)
        d.line([256+math.sin(a)*r1,256-math.cos(a)*r1,256+math.sin(a)*r2,256-math.cos(a)*r2],fill=(70,50,60,255),width=12 if i%3==0 else 6)
    # hands: 4:10, warm afternoon
    for ang,length,width in [(math.radians(125),130,20),(math.radians(60),185,13)]:
        d.line([256,256,256+math.sin(ang)*length,256-math.cos(ang)*length],fill=(50,35,45,255),width=width)
    d.ellipse([240,240,272,272],fill=(210,110,140,255))
    return _pil_tex(im)
def mirror_tex(sky):
    from PIL import ImageDraw, ImageFilter
    base=Image.fromarray((np.clip(sky[...,:3],0,1)*255).astype(np.uint8)).convert("RGBA").resize((512,768))
    # pale blue-grey reflection wash + diagonal window highlight
    wash=Image.new("RGBA",(512,768),(185,205,220,150)); base=Image.alpha_composite(base,wash)
    d=ImageDraw.Draw(base,"RGBA")
    d.polygon([(60,768),(300,0),(430,0),(190,768)],fill=(255,255,255,95))
    d.polygon([(330,768),(512,240),(512,430),(450,768)],fill=(255,255,255,55))
    return _pil_tex(base.filter(ImageFilter.GaussianBlur(3)))
def contact_tex():
    y,x=np.mgrid[0:256,0:256]; r=np.sqrt(((x-128)/120)**2+((y-128)/120)**2)
    a=np.clip(1-r,0,1)**1.6*0.42
    out=np.zeros((256,256,4),np.float32); out[...,:3]=[0.16,0.18,0.24]; out[...,3]=a; return out

# ---------- scene ----------
def build_scene():
    A = ASSETS
    floor_tex = load_tex(held("production/backgrounds/library/textures/wood_floor_diff_1k.jpg", "wood_floor_diff_1k.jpg"))
    wall_tex = load_tex(held("production/backgrounds/library/textures/painted_plaster_wall_diff_1k.jpg", "painted_plaster_wall_diff_1k.jpg"))
    paper_tex = load_tex(held("production/backgrounds/textures/diary_paper_0.jpg", "diary_paper_0.jpg"))
    sky_tex = load_tex(held("production/backgrounds/textures/cloud_day_0.png", "cloud_day_0.png")).copy()
    sky_tex[..., :3] = sky_tex[..., :3] * sky_tex[..., 3:4] + np.array([0.55,0.75,0.95]) * (1-sky_tex[..., 3:4])
    sky_tex[..., 3] = 1.0
    logo_tex = load_tex(held("designs/logo/logo-lockup-v1-pink.png", "logo_pink.png"))
    S = []
    # room shell (authored planes, real held textures)
    S.append(quad((-3.2,0,2.6),(3.4,0,2.6),(3.4,0,-2.4),(-3.2,0,-2.4),
                  tex=floor_tex, color=(1.05,0.92,0.85), rough=0.65, uv_rep=(3,2.4)))
    S.append(quad((-3.2,0,-2.4),(3.4,0,-2.4),(3.4,3.1,-2.4),(-3.2,3.1,-2.4),
                  tex=wall_tex, color=(1.12,0.82,0.88), rough=0.95, uv_rep=(2.6,1.3)))
    # left wall with window opening z in [-1.9,-0.3], y in [0.95,2.45]
    wx = -3.2
    for (z0,z1,y0,y1) in [(-2.4,-1.9,0,3.1),(-0.3,2.6,0,3.1),
                          (-1.9,-0.3,0,0.95),(-1.9,-0.3,2.45,3.1)]:
        S.append(quad((wx,y0,z1),(wx,y0,z0),(wx,y1,z0),(wx,y1,z1),
                      tex=wall_tex, color=(1.10,0.84,0.90), rough=0.95, uv_rep=(1.2,1.2)))
    S.append(quad((-3.2,3.1,2.6),(3.4,3.1,2.6),(3.4,3.1,-2.4),(-3.2,3.1,-2.4),
                  tex=wall_tex, color=(1.08,0.95,0.97), rough=0.95, uv_rep=(2.6,2), cast=False))
    # window frame + cross bars (cast the shade patch) + bright exterior
    frame_c = (0.98, 0.94, 0.92)
    S += box(wx, 2.45, -1.1, 0.09, 0.07, 1.72, color=frame_c, rough=0.6)
    S += box(wx, 0.95, -1.1, 0.14, 0.06, 1.80, color=frame_c, rough=0.6)
    S += box(wx, 1.70, -1.90, 0.09, 1.57, 0.07, color=frame_c, rough=0.6)
    S += box(wx, 1.70, -0.30, 0.09, 1.57, 0.07, color=frame_c, rough=0.6)
    S += box(wx, 1.70, -1.10, 0.06, 1.50, 0.055, color=frame_c, rough=0.6)  # mullion V
    S += box(wx, 1.70, -1.10, 0.06, 0.055, 1.60, color=frame_c, rough=0.6)  # mullion H
    sky = quad((wx-0.55,0.6,-2.3),(wx-0.55,0.6,0.1),(wx-0.55,2.9,0.1),(wx-0.55,2.9,-2.3),
               tex=sky_tex, color=(1.5,1.45,1.35), emissive=1.0, cast=False)
    S.append(sky)
    # real furniture
    desk = load_gltf(f"{A}/painted_wooden_table/painted_wooden_table_1k.gltf", rough=0.62)
    S += place(desk, scale=0.75, rot_y=0.0, at=(-1.55, 0, -1.72))
    desk_top = 0.958 * 0.75
    chair = load_gltf(f"{A}/painted_wooden_chair_01/painted_wooden_chair_01_1k.gltf", rough=0.7)
    S += place(chair, scale=1.0, rot_y=math.radians(168), at=(-1.35, 0, -0.72))
    shelf = load_gltf(f"{A}/wooden_bookshelf_worn/wooden_bookshelf_worn_1k.gltf", rough=0.8)
    S += place(shelf, scale=0.82, at=(0.55, 0, -2.02), cast=False)
    bed = load_gltf(f"{A}/vintage_day_bed/vintage_day_bed_1k.gltf", rough=0.85)
    S += place(bed, scale=0.95, rot_y=math.radians(-90), at=(2.35, 0, -0.85), cast=False)
    night = load_gltf(f"{A}/ClassicNightstand_01/ClassicNightstand_01_1k.gltf", rough=0.7)
    S += place(night, scale=1.0, at=(1.55, 0, -2.05))
    # held donors
    lamp = load_glb(held("production/backgrounds/donors/desk_lamp_arm_01.glb", "desk_lamp_arm_01.glb"), rough=0.45)
    lb = np.concatenate([m.pos for m in lamp]); lmin, lmax = lb.min(0), lb.max(0)
    lscale = 0.92 / max(lmax[1] - lmin[1], 1e-6)
    S += place(lamp, scale=(lscale*1.85, lscale, lscale*1.85), rot_y=math.radians(35),
               at=(-2.25 - (lmin[0]+lmax[0])/2*lscale*1.85, desk_top - lmin[1]*lscale,
                   -1.95 - (lmin[2]+lmax[2])/2*lscale*1.85), color=(0.88,0.42,0.55), rough=0.38)
    pillows = load_glb(held("production/backgrounds/donors/throw_pillows_01.glb", "throw_pillows_01.glb"), rough=0.95)
    pb = np.concatenate([m.pos for m in pillows]); pmin, pmax = pb.min(0), pb.max(0)
    pscale = 0.85 / max(pmax[0] - pmin[0], 1e-6)
    S += place(pillows, scale=pscale, rot_y=math.radians(-90),
               at=(2.35 - (pmin[2]+pmax[2])/2*pscale, 0.52 - pmin[1]*pscale,
                   -1.55 - (pmin[0]+pmax[0])/2*pscale), color=(0.95,0.72,0.80))
    clock = load_glb(held("production/backgrounds/donors/wall_clock.glb", "wall_clock.glb"), rough=0.6)
    cb = np.concatenate([m.pos for m in clock]); cmin, cmax = cb.min(0), cb.max(0)
    cscale = 0.34 / max(cmax[0] - cmin[0], 1e-6)
    S += place(clock, scale=cscale,
               at=(-0.55 - (cmin[0]+cmax[0])/2*cscale, 2.25 - (cmin[1]+cmax[1])/2*cscale,
                   -2.34 - cmin[2]*cscale), color=(0.95,0.90,0.88))
    mirror = load_glb(held("production/backgrounds/donors/ornate_mirror_01.glb", "ornate_mirror_01.glb"), rough=0.35)
    mb = np.concatenate([m.pos for m in mirror]); mmin, mmax = mb.min(0), mb.max(0)
    mscale = 0.95 / max(mmax[1] - mmin[1], 1e-6)
    S += place(mirror, scale=mscale,
               at=(1.55 - (mmin[0]+mmax[0])/2*mscale, 0.72 - mmin[1]*mscale,
                   -2.18 - (mmin[2]+mmax[2])/2*mscale), color=(0.85,0.78,0.80))

    # ===== dressing pass 2026-12-20: 5 named defects =====
    # 1) books on shelf: authored book boxes (labelled; decimated binder
    # geometry read as shredded ribbons in v1 eye-check, rejected) dressed
    # with held diary-paper texture tinted per spine.
    spine_cols=[(0.85,0.45,0.55),(0.45,0.60,0.85),(0.55,0.75,0.60),(0.95,0.80,0.50),
                (0.70,0.55,0.90),(0.90,0.65,0.45),(0.50,0.75,0.80),(0.95,0.60,0.70)]
    rng=np.random.RandomState(7)
    for row,(board_top,count) in enumerate([(0.095,14),(0.335,13),(0.585,12),(0.795,11),(1.045,10)]):
        x=0.03
        for i in range(count):
            wdt=0.05+rng.rand()*0.026; hgt=0.185+rng.rand()*0.035; dep=0.15+rng.rand()*0.04
            lean=math.radians(10) if i==count-1 else math.radians(rng.uniform(-1.5,1.5))
            bk=box(0,0,0,wdt,hgt,dep,tex=paper_tex,color=spine_cols[(row*3+i)%len(spine_cols)],rough=0.65)
            S += place(bk, rot_z=lean, at=(x+wdt/2, board_top+hgt/2, -2.04), cast=False)
            x+=wdt+0.007
    for i in range(2):  # stacked pair on top shelf board
        bk=box(0,0,0,0.30,0.04,0.21,tex=paper_tex,color=spine_cols[i*3],rough=0.65)
        S += place(bk, rot_y=math.radians(4-i*8), at=(0.80,1.385+i*0.042,-2.04), cast=False)
    # 2) clock face (authored face texture on held clock body)
    face=quad((-0.145,0.145,0),(0.145,0.145,0),(0.145,-0.145,0),(-0.145,-0.145,0),
              tex=clock_face_tex(), alpha_tex=True, rough=0.5, cast=False)
    # quad() uv: p0 top-left... place facing +z at clock centre
    S += place([face], at=(-0.55,2.25,-2.285))
    # 3) mirror reflection plate (held cloud texture, pale wash) inside held frame
    mir=quad((-0.18,0.31,0),(0.18,0.31,0),(0.18,-0.31,0),(-0.18,-0.31,0),
             tex=mirror_tex(sky_tex), rough=0.12, cast=False)
    S += place([mir], at=(1.55,1.18,-2.155))
    # 4) lamp base weight + warm bulb glow disc (authored, labelled)
    S += box(-2.25, desk_top+0.012, -1.95, 0.20, 0.024, 0.20, color=(0.72,0.34,0.45), rough=0.4)
    # 5) diary/desk contact: soft contact shadow where the hub book sits + papers
    ct=contact_tex()
    shadow=quad((-0.34,0,0.26),(0.34,0,0.26),(0.34,0,-0.26),(-0.34,0,-0.26),
                tex=ct, alpha_tex=True, rough=1.0, cast=False)
    S += place([shadow], rot_y=math.radians(-18), at=(-1.38, desk_top+0.003, -1.50))
    for i,(dx,dz,ry) in enumerate([(0.42,0.10,0.35),(0.50,-0.16,-0.2)]):
        sheet=quad((-0.11,0,0.15),(0.11,0,0.15),(0.11,0,-0.15),(-0.11,0,-0.15),
                   tex=paper_tex, color=(1.06,1.0,1.0), rough=0.42)
        S += place([sheet], rot_y=ry, at=(-1.38+dx, desk_top+0.006+i*0.003, -1.50+dz))
    if os.environ.get("DRESSING_PLATE")=="1":
        return S
    # diary: real binder body + pink cover slab + supplied logo unchanged
    binder = load_gltf(f"{A}/binder_notebook/binder_notebook_1k.gltf", rough=0.55, only_mesh=0)
    S += place(binder, scale=2.05, rot_y=math.radians(-18),
               at=(-1.38, desk_top + 0.001, -1.50))
    cover = box(0, 0, 0, 0.44, 0.014, 0.32, color=(0.96,0.55,0.68), rough=0.5)
    S += place(cover, rot_y=math.radians(-18), at=(-1.38, desk_top + 0.058, -1.50))
    logo = quad((-0.14,0,0.15),(0.14,0,0.15),(0.14,0,-0.15),(-0.14,0,-0.15),
                tex=logo_tex, alpha_tex=True, rough=0.5, cast=False)
    S += place([logo], rot_y=math.radians(-18), at=(-1.38, desk_top + 0.068, -1.50))
    # loose paper sheets, paper material, catching window specular
    for i, (dx, dz, ry) in enumerate([(0.42, 0.10, 0.35), (0.50, -0.16, -0.2)]):
        sheet = quad((-0.11,0,0.15),(0.11,0,0.15),(0.11,0,-0.15),(-0.11,0,-0.15),
                     tex=paper_tex, color=(1.06,1.0,1.0), rough=0.42)
        S += place([sheet], rot_y=ry, rot_x=0.012 * (i + 1),
                   at=(-1.38 + dx, desk_top + 0.006 + i * 0.003, -1.50 + dz))
    return S

# ---------- rasterizer ----------
def look_at(eye, target, up=np.array([0, 1, 0], float)):
    f = target - eye; f /= np.linalg.norm(f)
    r = np.cross(f, up); r /= np.linalg.norm(r)
    u = np.cross(r, f)
    return r, u, f

def project(pos, eye, r, u, f, w, h, focal):
    d = pos - eye
    x, y, z = d @ r, d @ u, d @ f
    return np.stack([w/2 + focal * x / np.maximum(z, 1e-6),
                     h/2 - focal * y / np.maximum(z, 1e-6), z], axis=1)

def raster_depth(meshes, eye, r, u, f, w, h, focal):
    depth = np.full((h, w), 1e9, np.float32)
    for m in meshes:
        if not m.cast: continue
        sp = project(m.pos, eye, r, u, f, w, h, focal)
        tris = sp[m.idx]
        for tri in tris:
            if (tri[:, 2] < 0.05).any(): continue
            x0, x1 = int(max(tri[:,0].min(), 0)), int(min(tri[:,0].max()+1, w))
            y0, y1 = int(max(tri[:,1].min(), 0)), int(min(tri[:,1].max()+1, h))
            if x1 <= x0 or y1 <= y0: continue
            xs, ys = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
            (ax, ay), (bx, by), (cx, cy) = tri[:, :2]
            den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(den) < 1e-9: continue
            l0 = ((by - cy) * (xs - cx) + (cx - bx) * (ys - cy)) / den
            l1 = ((cy - ay) * (xs - cx) + (ax - cx) * (ys - cy)) / den
            l2 = 1 - l0 - l1
            inside = (l0 >= 0) & (l1 >= 0) & (l2 >= 0)
            if not inside.any(): continue
            z = 1.0 / (l0 / tri[0,2] + l1 / tri[1,2] + l2 / tri[2,2])
            sub = depth[y0:y1, x0:x1]
            upd = inside & (z < sub)
            sub[upd] = z[upd]
    return depth

def sample_tex(tex, uv):
    th, tw = tex.shape[:2]
    u = np.mod(uv[..., 0], 1.0) * (tw - 1)
    v = np.mod(uv[..., 1], 1.0) * (th - 1)
    x0, y0 = u.astype(int), v.astype(int)
    x1, y1 = np.minimum(x0 + 1, tw - 1), np.minimum(y0 + 1, th - 1)
    fx, fy = (u - x0)[..., None], (v - y0)[..., None]
    return (tex[y0, x0] * (1-fx) * (1-fy) + tex[y0, x1] * fx * (1-fy) +
            tex[y1, x0] * (1-fx) * fy + tex[y1, x1] * fx * fy)

def render(meshes, out_path):
    eye = np.array([1.72, 1.78, 2.05], float)
    target = np.array([-0.95, 0.78, -1.45], float)
    r, u, f = look_at(eye, target)
    focal = H * 1.12
    # window light: from left window into room, warm sun
    light_dir = np.array([0.82, -0.52, 0.24], float); light_dir /= np.linalg.norm(light_dir)
    sun_eye = np.array([-3.2, 1.7, -1.1]) - light_dir * 4.0
    sr, su, sf = look_at(sun_eye, sun_eye + light_dir)
    SW, SH, SF = 1024, 1024, 900.0
    shadow = raster_depth(meshes, sun_eye, sr, su, sf, SW, SH, SF)
    img = np.zeros((H, W, 3), np.float32)
    img[:] = np.array([0.96, 0.82, 0.86])  # pink room air behind everything
    zbuf = np.full((H, W), 1e9, np.float32)
    sun_col = np.array([1.35, 1.12, 0.82], float)
    sky_amb = np.array([0.34, 0.30, 0.38], float)
    gnd_amb = np.array([0.30, 0.20, 0.20], float)
    fill_dir = np.array([-0.3, 0.4, 0.85], float); fill_dir /= np.linalg.norm(fill_dir)
    for m in meshes:
        sp = project(m.pos, eye, r, u, f, W, H, focal)
        tris_i = m.idx
        order = np.argsort(-sp[tris_i][:, :, 2].mean(axis=1))
        for ti in order:
            idx = tris_i[ti]; tri = sp[idx]
            if (tri[:, 2] < 0.08).any(): continue
            x0, x1 = int(max(tri[:,0].min(), 0)), int(min(tri[:,0].max()+1, W))
            y0, y1 = int(max(tri[:,1].min(), 0)), int(min(tri[:,1].max()+1, H))
            if x1 <= x0 or y1 <= y0: continue
            xs, ys = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
            (ax, ay), (bx, by), (cx, cy) = tri[:, :2]
            den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(den) < 1e-9: continue
            l0 = ((by - cy) * (xs - cx) + (cx - bx) * (ys - cy)) / den
            l1 = ((cy - ay) * (xs - cx) + (ax - cx) * (ys - cy)) / den
            l2 = 1 - l0 - l1
            inside = (l0 >= -0.001) & (l1 >= -0.001) & (l2 >= -0.001)
            if not inside.any(): continue
            iw = l0 / tri[0,2] + l1 / tri[1,2] + l2 / tri[2,2]
            z = 1.0 / np.maximum(iw, 1e-9)
            sub_z = zbuf[y0:y1, x0:x1]
            upd = inside & (z < sub_z)
            if not upd.any(): continue
            w0, w1, w2 = (l0 / tri[0,2]) / iw, (l1 / tri[1,2]) / iw, (l2 / tri[2,2]) / iw
            wp = (w0[...,None] * m.pos[idx[0]] + w1[...,None] * m.pos[idx[1]] +
                  w2[...,None] * m.pos[idx[2]])
            n = (w0[...,None] * m.nrm[idx[0]] + w1[...,None] * m.nrm[idx[1]] +
                 w2[...,None] * m.nrm[idx[2]])
            n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
            view = eye - wp; view /= np.maximum(np.linalg.norm(view, axis=2, keepdims=True), 1e-9)
            flip = (np.sum(n * view, axis=2) < 0)[..., None]
            n = np.where(flip, -n, n)
            if m.tex is not None:
                uv = (w0[...,None] * m.uv[idx[0]] + w1[...,None] * m.uv[idx[1]] +
                      w2[...,None] * m.uv[idx[2]])
                tc = sample_tex(m.tex, uv)
                albedo = tc[..., :3] * m.color
                alpha = tc[..., 3] if m.alpha_tex else np.ones(z.shape)
            else:
                albedo = np.broadcast_to(m.color, z.shape + (3,)).copy()
                alpha = np.ones(z.shape)
            upd &= alpha > 0.45
            if not upd.any(): continue
            # shadow lookup (PCF 3x3)
            sp_s = project(wp.reshape(-1, 3), sun_eye, sr, su, sf, SW, SH, SF).reshape(z.shape + (3,))
            sx = np.clip(sp_s[..., 0].astype(int), 1, SW - 2)
            sy = np.clip(sp_s[..., 1].astype(int), 1, SH - 2)
            lit = np.zeros(z.shape, np.float32)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    lit += (sp_s[..., 2] - 0.035 <= shadow[sy + dy, sx + dx])
            lit /= 9.0
            in_frame = (sp_s[...,0] >= 0) & (sp_s[...,0] < SW) & (sp_s[...,1] >= 0) & (sp_s[...,1] < SH)
            lit = np.where(in_frame, lit, 1.0)
            ndl = np.clip(np.sum(n * (-light_dir), axis=2), 0, 1)
            hemi = 0.5 + 0.5 * n[..., 1]
            amb = sky_amb * hemi[..., None] + gnd_amb * (1 - hemi[..., None])
            fill = np.clip(np.sum(n * fill_dir, axis=2), 0, 1)[..., None] * np.array([0.16,0.15,0.20])
            half = view + (-light_dir); half /= np.maximum(np.linalg.norm(half, axis=2, keepdims=True), 1e-9)
            spec_pow = 8 + (1 - m.rough) * 90
            spec = (np.clip(np.sum(n * half, axis=2), 0, 1) ** spec_pow *
                    (1 - m.rough) * 0.55 * lit)[..., None] * sun_col
            col = albedo * (amb + fill + sun_col * (ndl * lit)[..., None]) + spec
            if m.emissive:
                col = albedo * (0.85 + m.emissive)
            sub = img[y0:y1, x0:x1]
            sub[upd] = col[upd]
            sub_z[upd] = z[upd]
    # ACES-ish tonemap + gamma
    x = np.clip(img, 0, None)
    x = x * (2.51 * x + 0.03) / (x * (2.43 * x + 0.59) + 0.14)
    out = (np.clip(x, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)
    Image.fromarray(out).save(out_path, quality=92)
    return out_path

if __name__ == "__main__":
    meshes = build_scene()
    tris = sum(len(m.idx) for m in meshes)
    print(f"meshes={len(meshes)} triangles={tris}")
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "proof", "wave1_bedroom.jpg")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    render(meshes, out)
    print("wrote", out, os.path.getsize(out))
