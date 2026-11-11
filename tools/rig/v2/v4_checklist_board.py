"""V4 detail checklist board: side-by-side crops (V4 sheet of record | v2 rig) cut from proofs-v2/compare_v4_sheet.jpg.
python3 tools/rig/v2/v4_checklist_board.py  -> rig/tammy-3d/proofs-v2/v4_checklist_crops.jpg"""
import os
from PIL import Image, ImageDraw
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
P = os.path.join(REPO, "rig/tammy-3d/proofs-v2")
im = Image.open(os.path.join(P, "compare_v4_sheet.jpg")).convert("RGB")
k = im.width / 1024.0
def c(b): return im.crop(tuple(int(v * k) for v in b))
ROWS = [  # (label, V4 box, rig box) in 1024-wide board coords
    ("face / eyes / brows / lips", (30, 120, 120, 205), (825, 20, 1024, 245)),
    ("choker + bat-wing heart + chain + cross tattoos", (40, 165, 120, 225), (420, 115, 530, 185)),
    ("hair: cobalt, long, front locks over chest", (15, 95, 160, 330), (395, 25, 560, 300)),
    ("sweater: off-shoulder cable knit, long sleeves", (15, 160, 175, 330), (355, 130, 570, 330)),
    ("hem high on the thigh", (15, 280, 170, 360), (380, 270, 570, 380)),
    ("hands / coffin nails (rig: 3/4 hand)", (115, 220, 190, 290), (705, 225, 765, 305)),
]
H = 260
tiles = []
for lab, a, b in ROWS:
    A, B = c(a), c(b)
    A = A.resize((int(A.width * H / A.height), H)); B = B.resize((int(B.width * H / B.height), H))
    t = Image.new("RGB", (A.width + B.width + 30, H + 28), "white")
    t.paste(A, (0, 28)); t.paste(B, (A.width + 30, 28))
    ImageDraw.Draw(t).text((4, 6), lab + "   (V4 | rig v2)", fill="black")
    tiles.append(t)
W = max(t.width for t in tiles)
cols = 2; rows = (len(tiles) + 1) // 2
cw = W + 20
out = Image.new("RGB", (cw * cols, rows * (H + 40)), (245, 240, 242))
for i, t in enumerate(tiles):
    out.paste(t, ((i % cols) * cw + 10, (i // cols) * (H + 40) + 6))
out.save(os.path.join(P, "v4_checklist_crops.jpg"), quality=88)
print("wrote", os.path.join(P, "v4_checklist_crops.jpg"))
