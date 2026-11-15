"""Build the Tammy v3 puppet rig skeleton in Blender:
- Reference image: confirmed art (tammy-figure-fullbody-v1.png) as a plane.
- Grease Pencil overlay: strokes traced on the art from LANDMARKS.md (px coords).
- Armature: bones placed EXACTLY on the overlay landmarks (arm lengths fixed:
  hanging arm 750px shoulder->fingertips, NOT the v2 300px stub).
- Saves cut001r_v3.blend. Run headless ONLY behind the RAM gap (see wait_overlay.sh).
  NEVER run into a pressured machine (OOM killer takes running lanes' Blenders).
Blender 5.2: `xvfb-run -a env -u PYTHONPATH <blender> -b --python build_overlay.py`
Canvas: 940x2282 px -> 9.4 x 22.82 units (1 unit = 100px).
px -> world: x = (px-470)/100, y = (1141-py)/100, z = 0.02 (GP), z = -0.01 (ref plane).
"""
import bpy, math

SRC = "/home/hatch/workspace/dream-girl/designs/tammy-figure-fullbody-v1.png"
OUT = "/home/hatch/workspace/_tammy-puppet-rebuild-gp-20261114/work/cut001r_v3.blend"

def W(px, py, z=0.02):
    return ((px - 470) / 100.0, (1141 - py) / 100.0, z)

# ---- clean scene ----
bpy.ops.wm.read_factory_settings(use_empty=True)

# ---- reference image plane (confirmed art) ----
bpy.ops.import_image.to_plane(files=[{"name": SRC}], directory="/home/hatch/workspace/dream-girl/designs/")
ref = bpy.context.active_object
ref.name = "REF_Tammy_Fullbody_v1"
ref.scale = (9.4 / ref.dimensions.x, 22.82 / ref.dimensions.y, 1.0)
# image plane is XY; move to z=-0.01 so GP sits above it
ref.location = (0, 0, -0.01)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

# ---- Grease Pencil overlay ----
gp_data = bpy.data.grease_pencils.new("GP_Overlay")
gp_obj = bpy.data.objects.new("GP_Overlay", gp_data)
bpy.context.collection.objects.link(gp_obj)
layer = gp_data.layers.new("landmarks")
layer.color = (1.0, 0.0, 0.0)
frame = layer.frames.new(1)

def stroke(points, color=(1.0, 0.0, 0.0)):
    s = frame.strokes.new()
    s.points.add(len(points))
    for i, p in enumerate(points):
        s.points[i].co = p
    return s

def ellipse(cx, cy, rx, ry, n=48, z=0.02):
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        pts.append(W(cx + rx * math.cos(a), cy + ry * math.sin(a), z))
    return pts

# HEAD (red): face oval, eye line, neck
stroke(ellipse(400, 237, 110, 107))
stroke([W(290, 235), W(510, 235)])
stroke([W(350, 340), W(350, 395)])
stroke([W(440, 340), W(440, 395)])
stroke([W(170, 405), W(585, 405)])
# ARMS (red) — the fix: hanging arm is 750px, shoulder y410
stroke([W(180, 410), W(115, 700), W(80, 1000), W(60, 1150)])
stroke([W(565, 410), W(600, 520), W(645, 640), W(810, 565), W(850, 560)])
# TORSO bounds + hem
for a, b in [((150, 500), (640, 500)), ((640, 500), (640, 1050)),
             ((640, 1050), (150, 1050)), ((150, 1050), (150, 500))]:
    stroke([W(*a), W(*b)])
stroke([W(57, 1050), W(667, 1050)])
# LEGS (red)
stroke([W(250, 1050), W(270, 1400), W(280, 1900)])
stroke([W(480, 1050), W(520, 1400), W(530, 1900)])
# BOOTS (cyan layer)
layer2 = gp_data.layers.new("bounds")
layer2.color = (0.0, 1.0, 1.0)
frame2 = layer2.frames.new(1)
def stroke2(points):
    s = frame2.strokes.new()
    s.points.add(len(points))
    for i, p in enumerate(points):
        s.points[i].co = p
    return s
for a, b in [((210, 1900), (380, 1900)), ((380, 1900), (380, 2270)),
             ((380, 2270), (210, 2270)), ((210, 2270), (210, 1900)),
             ((460, 1900), (600, 1900)), ((600, 1900), (600, 2270)),
             ((600, 2270), (460, 2270)), ((460, 2270), (460, 1900)),
             ((640, 450), (920, 450)), ((920, 450), (920, 750)),
             ((920, 750), (640, 750)), ((640, 750), (640, 450))]:
    stroke2([W(*a), W(*b)])
# HAIR falls (cyan)
stroke2([W(400, 15), W(300, 60), W(240, 200), W(120, 450), W(40, 700), W(15, 900)])
stroke2([W(400, 15), W(500, 60), W(570, 200), W(640, 450), W(680, 700), W(690, 900)])

# ---- Armature: bones EXACTLY on landmarks ----
arm = bpy.data.armatures.new("TAMMY_v3_rig")
rig = bpy.data.objects.new("TAMMY_v3_rig", arm)
bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')

def bone(name, head_px, tail_px, parent=None):
    b = arm.edit_bones.new(name)
    b.head = W(*head_px, z=0.0)
    b.tail = W(*tail_px, z=0.0)
    if parent:
        b.parent = arm.edit_bones[parent]
    return b

bone("root", (400, 1050), (400, 1000))
bone("spine", (400, 1050), (400, 500), "root")
bone("neck", (395, 395), (395, 340), "spine")
bone("head", (395, 340), (400, 130), "neck")
# RIGHT arm (her right, viewer left, hanging) — 750px total
bone("shoulder.R", (180, 410), (170, 430), "spine")
bone("upperarm.R", (180, 410), (115, 700), "shoulder.R")
bone("forearm.R", (115, 700), (80, 1000), "upperarm.R")
bone("hand.R", (80, 1000), (60, 1150), "forearm.R")
for i in range(1, 6):
    bone(f"finger{i}.R", (60, 1150), (55, 1200), "hand.R")
# LEFT arm (her left, viewer right, tablet)
bone("shoulder.L", (565, 410), (575, 430), "spine")
bone("upperarm.L", (565, 410), (645, 640), "shoulder.L")
bone("forearm.L", (645, 640), (810, 565), "upperarm.L")
bone("hand.L", (810, 565), (850, 560), "forearm.L")
for i in range(1, 6):
    bone(f"finger{i}.L", (850, 560), (855, 600), "hand.L")
# LEGS
bone("thigh.L", (250, 1050), (270, 1400), "root")
bone("shin.L", (270, 1400), (280, 1900), "thigh.L")
bone("foot.L", (280, 1900), (280, 2100), "shin.L")
bone("thigh.R", (480, 1050), (520, 1400), "root")
bone("shin.R", (520, 1400), (530, 1900), "thigh.R")
bone("foot.R", (530, 1900), (530, 2100), "shin.R")

bpy.ops.object.mode_set(mode='OBJECT')

# ---- camera (ortho, frames the canvas) ----
cam_data = bpy.data.cameras.new("CAM_Overlay")
cam_data.type = 'ORTHO'
cam_data.ortho_scale = 22.82
cam = bpy.data.objects.new("CAM_Overlay", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (0, 0, 10)
cam.rotation_euler = (0, 0, 0)
bpy.context.scene.camera = cam
bpy.context.scene.render.resolution_x = 940
bpy.context.scene.render.resolution_y = 2282
bpy.context.scene.render.engine = 'BLENDER_EEVEE'

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SAVED", OUT)
print("GP strokes:", sum(len(f.strokes) for l in gp_data.layers for f in l.frames))
print("Bones:", len(arm.bones))
