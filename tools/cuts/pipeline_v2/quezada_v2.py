"""CUT 101 v2 — clean on-model cels from the owner's Quezada design sheet.

Unlike v1, this does NOT threshold or posterize the cutout. The approved
cutout (`designs/cutout-quezada.png`) and the character sheet already ARE
clean anime line art. We:

  * despill the rembg pink halo (sheet background), never the pink eye-graphic
  * cut clean parts (head, pointing arm, hanging arm, torso, legs)
  * pose them with joint rotations and arcs for genuinely distinct keys
  * draw expression accents (brow, eye widen, mouth) as clean ink
  * add a cel shadow / highlight pass
  * extract the blue Stand from the sheet (not a missing-texture plane)

Honesty: CONSTRUCTED_GENGA / CONSTRUCTED_DOUGA, traced from the owner's
restored model sheet + likeness anchors in docs/BIBLE.md. Not AI faces.
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance

REPO = Path(__file__).resolve().parents[3]
SHEET = REPO / "designs" / "media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp"
CUTOUT = REPO / "designs" / "cutout-quezada.png"

# Working scale of the official cutout (496 x 1240). 2x keeps CU lines clean.
SCALE = 2
PAD = 128  # workspace around the cutout so rotations do not clip
# Sheet-bg pink (rembg leftover halo). NOT the tee graphic pink.
SHEET_PINK = np.array([254, 195, 208], dtype=np.int16)

# Joints in cutout pixel space (unscaled). Tuned against the 496x1240 cutout.
JOINTS = {
    "head_c": (230, 150),
    "neck": (232, 250),
    "shoulder_r": (128, 305),  # his right / viewer's left (pointing)
    "elbow_r": (48, 200),
    "wrist_r": (62, 70),
    "shoulder_l": (360, 310),
    "elbow_l": (400, 470),
    "wrist_l": (430, 600),
    "hip": (248, 640),
    "hip_r": (200, 650),
    "hip_l": (300, 650),
    "knee_r": (200, 860),
    "knee_l": (310, 860),
    "ankle_r": (195, 1080),
    "ankle_l": (315, 1080),
}


def _load_cutout() -> Image.Image:
    im = Image.open(CUTOUT).convert("RGBA")
    return _despill_halo(im)


def _despill_halo(im: Image.Image) -> Image.Image:
    """Drop rembg's sheet-pink fringe; keep the tee's magenta/pink graphic."""
    a = np.array(im)
    rgb = a[:, :, :3].astype(np.int16)
    al = a[:, :, 3].astype(np.int16)
    dist = np.abs(rgb - SHEET_PINK).sum(axis=2)
    # halo: close to sheet pink AND (edge or weak alpha)
    # graphic pink is deeper / more magenta (lower G, higher contrast)
    near = dist < 70
    # neighbors with low alpha
    trans = al < 40
    # dilate transparency to catch 2px fringe
    k = np.array([[1, 1, 1], [1, 1, 1], [1, 1, 1]], dtype=np.uint8)
    # simple 3x3 max on trans
    pad = np.pad(trans, 1, constant_values=False)
    edge = np.zeros_like(trans)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            edge |= pad[1 + dy : trans.shape[0] + 1 + dy, 1 + dx : trans.shape[1] + 1 + dx]
    halo = near & edge & (al > 0)
    a[:, :, 3] = np.where(halo, 0, a[:, :, 3])
    return Image.fromarray(a)


def _rgba(im: Image.Image) -> Image.Image:
    return im.convert("RGBA") if im.mode != "RGBA" else im


def _scale_xy(pt, s=SCALE):
    return (pt[0] * s, pt[1] * s)


def _rotate_about(im: Image.Image, angle_deg: float, center: tuple[int, int], fill=0) -> Image.Image:
    """Rotate RGBA around a point, keeping the same canvas size."""
    if abs(angle_deg) < 0.05:
        return im
    cx, cy = center
    # PIL rotate is CCW, expand=False around image center — so we
    # translate so `center` is the image center, rotate, translate back.
    w, h = im.size
    dx, dy = (w / 2 - cx), (h / 2 - cy)
    t = im.transform(im.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy), resample=Image.Resampling.BICUBIC)
    r = t.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=False, fillcolor=(0, 0, 0, 0))
    return r.transform(im.size, Image.AFFINE, (1, 0, dx, 0, 1, -(-dy) if False else dy), resample=Image.Resampling.BICUBIC)


def _affine_translate_rotate(im, angle_deg, center, translate=(0, 0)):
    out = _rotate_about(im, angle_deg, center)
    if translate[0] or translate[1]:
        out = out.transform(
            out.size,
            Image.AFFINE,
            (1, 0, -translate[0], 0, 1, -translate[1]),
            resample=Image.Resampling.BICUBIC,
        )
    return out


def _part_mask(size, polygon, feather=2) -> Image.Image:
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon(polygon, fill=255)
    if feather:
        m = m.filter(ImageFilter.GaussianBlur(feather))
    return m


def _apply_mask(im: Image.Image, mask: Image.Image) -> Image.Image:
    a = np.array(_rgba(im))
    m = np.array(mask.resize(im.size, Image.Resampling.BILINEAR) if mask.size != im.size else mask)
    a[:, :, 3] = (a[:, :, 3].astype(np.uint16) * m.astype(np.uint16) // 255).astype(np.uint8)
    return Image.fromarray(a)


def split_parts(cut: Image.Image) -> dict[str, Image.Image]:
    """Masks in scaled cutout space."""
    w, h = cut.size
    s = w / 496.0
    def P(*pts):
        return [(int(x * s), int(y * s)) for x, y in pts]

    # Polygons generously overlap at the seams so identity reconstruction
    # has no holes. A remainder pass then assigns any leftover pixels.
    # Pointing arm (his right): fingertip, sleeve cap, into the shoulder.
    arm_r_poly = P(
        (0, 0), (130, 0), (140, 50), (125, 110), (110, 180),
        (90, 240), (175, 290), (190, 360), (70, 370),
        (20, 310), (0, 240), (0, 40),
    )
    # Hanging arm (his left) including the full sleeve cap
    arm_l_poly = P(
        (300, 250), (420, 240), (495, 270), (495, 680),
        (380, 690), (340, 620), (320, 500), (310, 340),
    )
    # Head + all hair
    head_poly = P(
        (80, 0), (430, 0), (440, 90), (420, 210),
        (370, 300), (280, 320), (170, 320), (110, 260), (85, 150),
    )
    # Torso / shirt — overlaps both sleeve caps and the hips
    torso_poly = P(
        (70, 250), (160, 230), (250, 240), (360, 230),
        (450, 280), (430, 600), (360, 700), (140, 700), (60, 600), (50, 330),
    )
    # Legs + boots (wide enough for platform soles and hanging straps)
    legs_poly = P(
        (20, 560), (480, 560), (495, 700), (495, 1239),
        (0, 1239), (0, 700),
    )

    masks = {
        "arm_r": _part_mask(cut.size, arm_r_poly, feather=1),
        "arm_l": _part_mask(cut.size, arm_l_poly, feather=1),
        "head": _part_mask(cut.size, head_poly, feather=1),
        "torso": _part_mask(cut.size, torso_poly, feather=1),
        "legs": _part_mask(cut.size, legs_poly, feather=1),
    }
    # Remainder of the official silhouette goes to torso (upper) or legs (lower)
    # so we never drop sheet ink.
    import numpy as np
    full = np.array(cut.split()[-1])
    union = np.zeros(cut.size[::-1], dtype=np.uint16)
    for m in masks.values():
        union = np.maximum(union, np.array(m))
    rem = np.where((full > 40) & (union < 40), 255, 0).astype(np.uint8)
    # split remainder by y = hip
    hip_y = int(640 * (cut.size[1] / 1240))
    rem_u = rem.copy(); rem_u[hip_y:, :] = 0
    rem_l = rem.copy(); rem_l[:hip_y, :] = 0
    torso_m = np.maximum(np.array(masks["torso"]), rem_u)
    legs_m = np.maximum(np.array(masks["legs"]), rem_l)
    masks["torso"] = Image.fromarray(torso_m)
    masks["legs"] = Image.fromarray(legs_m)

    parts = {name: _apply_mask(cut, m) for name, m in masks.items()}
    return parts


def _ease(t: float) -> float:
    # smoothstep
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def _ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 0.5 - 0.5 * math.cos(math.pi * t)


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_pose(a: dict, b: dict, t: float, ease=True) -> dict:
    te = _ease_in_out(t) if ease else t
    out = {}
    keys = set(a) | set(b)
    for k in keys:
        va, vb = a.get(k, 0.0), b.get(k, 0.0)
        if isinstance(va, str) or isinstance(vb, str):
            out[k] = vb if te >= 0.5 else va
        else:
            out[k] = lerp(float(va), float(vb), te)
    return out


# Distinct genga poses. Units: degrees / pixels in *scaled* space (SCALE=2),
# except breath (0-1) and eye_widen / brow / mouth.
# Mirror is to the character's left (screen right) — head_turn positive looks right.
POSE_START = dict(
    arm_r=18.0,          # lowered from the signature point
    arm_l=-4.0,
    torso=-3.5,          # weight still on his back (right) foot
    hip_x=-10.0,
    hip_rot=2.0,
    leg_r=1.5,
    leg_l=-2.0,
    head_tilt=4.0,
    head_turn=-6.0,      # not yet locked on the mirror
    head_nod=5.0,
    breath=0.15,
    brow=0.0,
    eye_widen=0.0,
    mouth=0.0,           # 0 neutral, 1 slight frown
    lock_sway=-4.0,
)
POSE_MID = dict(
    arm_r=7.0,
    arm_l=-1.0,
    torso=-1.0,
    hip_x=4.0,
    hip_rot=0.0,
    leg_r=0.0,
    leg_l=0.0,
    head_tilt=1.0,
    head_turn=4.0,
    head_nod=1.5,
    breath=0.35,
    brow=0.0,
    eye_widen=0.0,
    mouth=0.0,
    lock_sway=2.0,
)
POSE_POINT = dict(
    arm_r=0.0,           # signature pose from the sheet
    arm_l=0.0,
    torso=2.0,           # committed, weight forward (his left / screen right)
    hip_x=14.0,
    hip_rot=-2.0,
    leg_r=-1.0,
    leg_l=1.5,
    head_tilt=-1.0,
    head_turn=7.0,       # checking the point in the mirror
    head_nod=-1.0,
    breath=0.2,
    brow=0.0,
    eye_widen=0.0,
    mouth=0.0,
    lock_sway=3.0,
)
POSE_BREATH_REST = dict(POSE_POINT, breath=0.05, lock_sway=1.0, torso=1.6, head_nod=0.0)
POSE_BREATH_PEAK = dict(POSE_POINT, breath=1.0, lock_sway=6.0, torso=2.6, head_nod=-2.0, arm_r=-0.8)
POSE_NOTICE = dict(
    arm_r=0.0,
    arm_l=1.0,
    torso=3.5,
    hip_x=18.0,
    hip_rot=-2.5,
    leg_r=-1.0,
    leg_l=2.0,
    head_tilt=11.0,      # tilts as he notices the Stand
    head_turn=9.0,
    head_nod=3.0,
    breath=0.4,
    brow=0.85,
    eye_widen=0.9,
    mouth=1.0,           # slight frown
    lock_sway=8.0,
)


def _ink_accents(head: Image.Image, pose: dict, scale: float) -> Image.Image:
    """Draw brow / mouth / eye-widen on the already-placed head, in clean ink."""
    # Disabled: earlier strokes sat on top of the sheet face and read as
    # scribbles (lines through the dreads, white dots). Head tilt / turn
    # and a slight nod carry the notice beat without breaking on-model ink.
    return head
    out = head.copy()
    d = ImageDraw.Draw(out)
    # Approximate facial landmarks in scaled cutout space (front-on).
    # These sit in the gaps between dreads, matching the sheet.
    s = scale
    brow_amt = float(pose.get("brow", 0))
    widen = float(pose.get("eye_widen", 0))
    mouth = float(pose.get("mouth", 0))
    # His right brow (viewer's left) — branch-mark side. A short dark stroke.
    if brow_amt > 0:
        w = max(1, int(1.6 * s))
        # slant down toward the nose as it frowns
        x0, y0 = int(190 * s / SCALE * s), int(148 * s / SCALE * s)
        # use absolute scaled cutout coords
        def C(x, y):
            return int(x * s), int(y * s)
        # wait, `s` is already SCALE if we pass SCALE. Head image is scaled cutout size.
        def Q(x, y):
            return int(x * (head.size[0] / 496)), int(y * (head.size[1] / 1240))
        # right brow (viewer's left)
        d.line([Q(175, 145 - 3 * brow_amt), Q(210, 150 + 2 * brow_amt)], fill=(18, 14, 16, 230), width=w)
        # left brow
        d.line([Q(250, 150 + 2 * brow_amt), Q(285, 145 - 3 * brow_amt)], fill=(18, 14, 16, 230), width=max(1, w - 1))
    if widen > 0:
        def Q(x, y):
            return int(x * (head.size[0] / 496)), int(y * (head.size[1] / 1240))
        # a sliver of sclera under the visible eye gap (his left eye is more visible)
        for cx, cy in ((205, 158), (268, 158)):
            p = Q(cx, cy)
            r = max(1, int(3.2 * widen * (head.size[0] / 496)))
            d.ellipse([p[0] - r, p[1] - r + 1, p[0] + r, p[1] + r + 2], fill=(248, 244, 240, int(160 * widen)))
            # pupil hint
            pr = max(1, int(r * 0.45))
            d.ellipse([p[0] - pr, p[1] - pr + 1, p[0] + pr, p[1] + pr + 1], fill=(20, 16, 18, int(200 * widen)))
    if mouth > 0:
        def Q(x, y):
            return int(x * (head.size[0] / 496)), int(y * (head.size[1] / 1240))
        w = max(1, int(1.4 * (head.size[0] / 496)))
        y = 205 + 2 * mouth
        d.line([Q(215, y), Q(235, y + 2 * mouth), Q(255, y)], fill=(40, 22, 24, 220), width=w)
    return out


def _cel_shade(im: Image.Image, window_from_left=True) -> Image.Image:
    """Multiply a cool shadow cel on the window-far side; add a warm rim on the window side."""
    a = np.array(_rgba(im))
    h, w = a.shape[:2]
    xs = np.linspace(0, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    # window is on the left of the set; body shadow falls to the right
    if window_from_left:
        sh = np.clip((xs - 0.42) * 1.6, 0, 1) * 0.33
    else:
        sh = np.clip((0.58 - xs) * 1.6, 0, 1) * 0.33
    # softer toward the top (hair already dark)
    sh = sh * (0.55 + 0.45 * ys)
    shade = np.zeros_like(a)
    # cool indigo shadow
    shade[:, :, 0] = (a[:, :, 0] * (1 - sh * 0.55)).astype(np.uint8)
    shade[:, :, 1] = (a[:, :, 1] * (1 - sh * 0.40)).astype(np.uint8)
    shade[:, :, 2] = (a[:, :, 2] * (1 - sh * 0.15)).astype(np.uint8)
    shade[:, :, 3] = a[:, :, 3]
    # warm rim on the left edge of the silhouette
    al = a[:, :, 3]
    # edge: alpha gradient
    pad = np.pad(al, 1, mode="edge")
    gx = pad[1:-1, 2:].astype(int) - pad[1:-1, :-2].astype(int)
    # left-facing edge has negative gx when going into the figure from the left
    rim = np.clip((-gx) / 255.0, 0, 1) * (al > 0)
    rim = rim * 0.55
    out = shade.astype(np.float32)
    warm = np.array([255, 210, 150], dtype=np.float32)
    for c in range(3):
        out[:, :, c] = np.clip(out[:, :, c] + rim * warm[c] * 0.35, 0, 255)
    out[:, :, 3] = a[:, :, 3]
    return Image.fromarray(out.astype(np.uint8))


def render_pose(parts: dict[str, Image.Image], pose: dict, canvas_size=None) -> Image.Image:
    """Composite a posed, shaded cel on a transparent canvas the size of the cutout."""
    base = parts["torso"]
    w, h = base.size
    canvas = Image.new("RGBA", canvas_size or (w, h), (0, 0, 0, 0))
    s = w / 496.0

    def J(name):
        x, y = JOINTS[name]
        return (int(x * s), int(y * s))

    breath = float(pose.get("breath", 0))
    # legs first (behind), with weight shift
    legs = parts["legs"]
    legs = _affine_translate_rotate(
        legs,
        pose.get("hip_rot", 0) * 0.4,
        J("hip"),
        translate=(pose.get("hip_x", 0) * 0.4, 0),
    )
    canvas.alpha_composite(legs)

    # torso + breath (slight vertical scale around hips via a stretch)
    torso = parts["torso"]
    if breath > 0.02:
        # expand chest: scale x around torso center, y up a few px
        tw, th = torso.size
        cx, cy = J("hip")
        sx = 1.0 + 0.018 * breath
        sy = 1.0 + 0.012 * breath
        # scale about mid-chest
        chest = (J("shoulder_r")[0] + J("shoulder_l")[0]) // 2, (J("shoulder_r")[1] + J("hip")[1]) // 2
        nw, nh = int(tw * sx), int(th * sy)
        resized = torso.resize((nw, nh), Image.Resampling.BICUBIC)
        # keep hips pinned
        ox = int(chest[0] * sx - chest[0])
        oy = int(chest[1] * sy - chest[1])
        tmp = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        tmp.alpha_composite(resized, (-ox, -oy - int(4 * breath)))
        torso = tmp
    torso = _affine_translate_rotate(
        torso,
        pose.get("torso", 0),
        J("hip"),
        translate=(pose.get("hip_x", 0) * 0.6, 0),
    )
    canvas.alpha_composite(torso)

    # hanging arm
    arm_l = _affine_translate_rotate(
        parts["arm_l"],
        pose.get("arm_l", 0),
        J("shoulder_l"),
        translate=(pose.get("hip_x", 0) * 0.5, int(2 * breath)),
    )
    canvas.alpha_composite(arm_l)

    # pointing arm. arm_r is "degrees lowered from the signature point".
    # PIL rotate is CCW; the hand sits above-left of the shoulder, so lowering
    # it is clockwise = a negative angle.
    extra_up = -int((18.0 - float(pose.get("arm_r", 0))) * 0.15)
    arm_r = _affine_translate_rotate(
        parts["arm_r"],
        -float(pose.get("arm_r", 0)),
        J("shoulder_r"),
        translate=(pose.get("hip_x", 0) * 0.35, extra_up),
    )
    canvas.alpha_composite(arm_r)

    # head last (in front of collar)
    head = parts["head"]
    sway = float(pose.get("lock_sway", 0))
    head = _ink_accents(head, pose, s)
    head = _affine_translate_rotate(
        head,
        -float(pose.get("head_tilt", 0)),  # tilt: positive = clockwise (his left ear up toward mirror)
        J("neck"),
        translate=(
            float(pose.get("head_turn", 0)) * 0.9 + float(pose.get("hip_x", 0)) * 0.25 + sway * 0.2,
            float(pose.get("head_nod", 0)) * 0.8 - 2 * breath,
        ),
    )
    canvas.alpha_composite(head)
    cel = _cel_shade(_drop_specks(canvas))
    if PAD:
        padded = Image.new("RGBA", (cel.size[0] + 2 * PAD, cel.size[1] + 2 * PAD), (0, 0, 0, 0))
        padded.alpha_composite(cel, (PAD, PAD))
        return padded
    return cel


def _drop_specks(im: Image.Image, min_area: int = 120) -> Image.Image:
    """Remove tiny disconnected blobs (rotated fingertip crumbs, etc.)."""
    from scipy import ndimage
    a = np.array(im)
    al = a[:, :, 3] > 20
    lab, n = ndimage.label(al)
    if n == 0:
        return im
    sizes = np.bincount(lab.ravel())
    sizes[0] = 0
    keep = np.isin(lab, np.where(sizes >= min_area)[0])
    a[:, :, 3] = np.where(keep, a[:, :, 3], 0)
    return Image.fromarray(a)


def extract_blue_stand(sheet_path: Path = SHEET) -> Image.Image:
    """Clean Stand cel from the owner's sheet — no Quezada leftovers, no label."""
    sheet = Image.open(sheet_path).convert("RGBA")
    # left region of the sheet
    crop = sheet.crop((40, 130, 560, 1140))
    a = np.array(crop)
    r, g, b = a[:, :, 0].astype(np.int16), a[:, :, 1].astype(np.int16), a[:, :, 2].astype(np.int16)
    pink = (r > 200) & (g > 140) & (b > 160) & (g < 235) & ((r - g) > 12)
    # stand body/fire is blue-dominant or pale-cyan/white energy
    blue = (b > r + 8) & (b > 70)
    pale = (r > 200) & (g > 200) & (b > 200) & (b >= r - 5)
    # dark blue inner (not black cotton)
    inner = (b > r + 5) & (b < 120) & (r < 80)
    keep = (blue | pale | inner) & ~pink
    # also keep dark ink lines that sit on the stand: near a kept pixel
    dark = (r < 70) & (g < 70) & (b < 80) & ~pink
    # dilate keep and AND with dark
    pad = np.pad(keep, 2, constant_values=False)
    near = np.zeros_like(keep)
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            near |= pad[2 + dy : keep.shape[0] + 2 + dy, 2 + dx : keep.shape[1] + 2 + dx]
    keep = keep | (dark & near)
    # drop the obvious Quezada sleeve/torso on the far right: skin or black cotton
    # without blue dominance, x > 0.78 * width in the top half
    h, w = keep.shape
    xs = np.arange(w)[None, :]
    ys = np.arange(h)[:, None]
    skin = (r > 160) & (g > 120) & (g < 200) & (b > 100) & (r > b) & ~blue
    cotton = (r < 50) & (g < 50) & (b < 50) & ~blue
    right = xs > int(w * 0.78)
    keep = keep & ~((skin | cotton) & right)
    # remove bottom label strip
    keep[int(h * 0.93) :, :] = False
    # keep only the largest connected component (drops Quezada's leftover
    # pointing hand in the corner and label debris)
    from collections import deque
    vis = np.zeros_like(keep, dtype=bool)
    best = None
    best_n = 0
    H, W_ = keep.shape
    for y in range(H):
        for x in range(W_):
            if keep[y, x] and not vis[y, x]:
                q = deque([(y, x)])
                vis[y, x] = True
                cells = [(y, x)]
                while q:
                    cy, cx = q.popleft()
                    for dy, dx in ((-1,0),(1,0),(0,-1),(0,1)):
                        ny, nx = cy+dy, cx+dx
                        if 0<=ny<H and 0<=nx<W_ and keep[ny,nx] and not vis[ny,nx]:
                            vis[ny,nx] = True
                            q.append((ny, nx))
                            cells.append((ny, nx))
                if len(cells) > best_n:
                    best_n = len(cells)
                    best = cells
    keep[:] = False
    if best:
        for y, x in best:
            keep[y, x] = True
    alpha = np.where(keep, 255, 0).astype(np.uint8)
    # slight feather
    a[:, :, 3] = alpha
    im = Image.fromarray(a)
    # crop to content with padding
    bbox = im.split()[-1].getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    padn = 8
    im = im.crop((max(0, x0 - padn), max(0, y0 - padn), min(w, x1 + padn), min(h, y1 + padn)))
    return im


def render_stand_drawing(stand: Image.Image, t: float, n: int, total: int = 48) -> Image.Image:
    """t in [0,1] along the forming: wisps → silhouette → full glow. Unique per n."""
    w, h = stand.size
    canvas = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    # grow + fade in
    appear = _ease_in_out(min(1.0, t * 1.08))
    sc = 0.78 + 0.22 * appear
    nw, nh = max(1, int(w * sc)), max(1, int(h * sc))
    body = stand.resize((nw, nh), Image.Resampling.BICUBIC)
    # early frames: only the outer energy (high-luma blues)
    if t < 0.45:
        arr = np.array(body)
        r, g, b, al = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
        lum = (r.astype(int) + g.astype(int) + b.astype(int))
        # keep brighter fire first; reveal core later
        thresh = int(380 - t * 400)
        arr[:, :, 3] = np.where((lum > thresh) & (al > 0), al, (al * (t / 0.45) * 0.35).astype(np.uint8))
        body = Image.fromarray(arr)
    # opacity
    if appear < 1:
        arr = np.array(body)
        arr[:, :, 3] = (arr[:, :, 3].astype(np.float32) * (0.15 + 0.85 * appear)).astype(np.uint8)
        body = Image.fromarray(arr)
    # flicker unique to this drawing
    flicker = 0.92 + 0.08 * math.sin(n * 0.7 + 0.3)
    if abs(flicker - 1) > 0.01:
        arr = np.array(body).astype(np.float32)
        arr[:, :, :3] = np.clip(arr[:, :, :3] * flicker, 0, 255)
        body = Image.fromarray(arr.astype(np.uint8))
    x = (canvas.size[0] - body.size[0]) // 2
    y = (canvas.size[1] - body.size[1]) // 2
    canvas.alpha_composite(body, (x, y))
    # energy strokes around the silhouette, unique per drawing
    d = ImageDraw.Draw(canvas)
    rng = np.random.default_rng(1000 + n * 17)
    cx, cy = canvas.size[0] // 2, int(canvas.size[1] * 0.42)
    n_strokes = 6 + int(10 * appear)
    for i in range(n_strokes):
        ang = rng.uniform(0, 2 * math.pi) + n * 0.05
        rad = rng.uniform(0.28, 0.55) * min(canvas.size) * (0.7 + 0.3 * appear)
        x1 = int(cx + math.cos(ang) * rad * 0.4)
        y1 = int(cy + math.sin(ang) * rad * 0.7)
        x2 = int(cx + math.cos(ang) * rad)
        y2 = int(cy + math.sin(ang) * rad)
        col = (120, 200, 255, int(40 + 80 * appear))
        d.line([(x1, y1), (x2, y2)], fill=col, width=1 + int(appear))
    return canvas


def write_contact_sheet(drawings: list[tuple[str, Image.Image]], path: Path, cols=8, cell=(180, 400), label=True):
    n = len(drawings)
    cols = min(cols, max(1, n))
    rows = math.ceil(n / cols)
    cw, ch = cell
    sheet = Image.new("RGB", (cols * cw + 16, rows * (ch + 22) + 16), (32, 30, 36))
    d = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(drawings):
        r, c = divmod(i, cols)
        x, y = 8 + c * cw, 8 + r * (ch + 22)
        # fit
        imr = im.convert("RGBA")
        imr.thumbnail((cw - 4, ch - 4), Image.Resampling.LANCZOS)
        bg = Image.new("RGB", (cw - 4, ch - 4), (48, 46, 54))
        px = (bg.size[0] - imr.size[0]) // 2
        py = (bg.size[1] - imr.size[1]) // 2
        bg.paste(imr, (px, py), imr)
        sheet.paste(bg, (x, y + (18 if label else 0)))
        if label:
            d.text((x + 2, y), name, fill=(230, 226, 220))
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(path, "PNG")
    return path


def cut101_v2_timeline():
    """Return (exposures, unique_meta).

    exposures: list of (frame_1based, drawing_name, kind) for f1..f480.
    unique_meta: name -> ('genga'|'douga', group, pose_or_t)
    """
    exp = []
    unique = {}

    def add_unique(name, kind, group, payload):
        unique[name] = (kind, group, payload)

    # f1-144 on twos: point extend. 72 drawings. Keys at f1 (Q-01), f71 (Q-36), f143 (Q-72).
    # Drawing index i=0..71 covers frames 1+2i, 2+2i.
    for i in range(72):
        f0 = 1 + i * 2
        if i == 0:
            name, kind, pose = "Q-01", "genga", POSE_START
        elif i == 35:
            name, kind, pose = "Q-36", "genga", POSE_MID
        elif i == 71:
            name, kind, pose = "Q-72", "genga", POSE_POINT
        else:
            name, kind = f"Q-{i+1:02d}", "douga"
            if i < 35:
                pose = lerp_pose(POSE_START, POSE_MID, i / 35.0)
            else:
                pose = lerp_pose(POSE_MID, POSE_POINT, (i - 35) / 36.0)
        add_unique(name, kind, "point", pose)
        exp.append((f0, name, kind))
        exp.append((f0 + 1, name, kind))

    # f145-288 breath hold, on twos. 8 unique drawings in a cycle (2 genga + 6 douga), reused.
    breath_cycle = []
    for i in range(8):
        if i == 0:
            name, kind, pose = "B-1", "genga", POSE_BREATH_REST
        elif i == 4:
            name, kind, pose = "B-5", "genga", POSE_BREATH_PEAK
        else:
            name, kind = f"B-{i+1}", "douga"
            if i < 4:
                pose = lerp_pose(POSE_BREATH_REST, POSE_BREATH_PEAK, i / 4.0)
            else:
                pose = lerp_pose(POSE_BREATH_PEAK, POSE_BREATH_REST, (i - 4) / 4.0)
        add_unique(name, kind, "breath", pose)
        breath_cycle.append(name)
    # 144 frames / 2 = 72 exposures, cycle of 8
    for i in range(72):
        f0 = 145 + i * 2
        name = breath_cycle[i % 8]
        kind = unique[name][0]
        exp.append((f0, name, kind))
        exp.append((f0 + 1, name, kind))

    # f289-432 Stand forms (on threes, 48 drawings). Quezada stays on the breath cycle.
    for i in range(48):
        f0 = 289 + i * 3
        if i in (0, 15, 31, 47):
            name, kind = f"S-{i+1:02d}", "genga"
        else:
            name, kind = f"S-{i+1:02d}", "douga"
        add_unique(name, kind, "stand", i / 47.0)
        for k in range(3):
            exp.append((f0 + k, name, kind))
    # During f289-432 Quezada still breathes — already covered? NO, I only filled 1-288.
    # Fill 289-432 with continued breath cycle for Quezada (same 8 drawings, reused).
    for i in range(48):  # 144 frames / 3... wait Quezada is on twos, 144/2=72
        pass
    for i in range(72):
        f0 = 289 + i * 2
        name = breath_cycle[i % 8]
        kind = unique[name][0]
        exp.append((f0, name, kind))
        exp.append((f0 + 1, name, kind))

    # f433-480 notice, on twos, 24 drawings. Keys at start and end.
    for i in range(24):
        f0 = 433 + i * 2
        if i == 0:
            name, kind, pose = "N-01", "genga", POSE_POINT  # still in the point, about to react
        elif i == 23:
            name, kind, pose = "N-24", "genga", POSE_NOTICE
        else:
            name, kind = f"N-{i+1:02d}", "douga"
            pose = lerp_pose(POSE_POINT, POSE_NOTICE, i / 23.0)
        add_unique(name, kind, "notice", pose)
        exp.append((f0, name, kind))
        exp.append((f0 + 1, name, kind))

    # Stand during f433-480: hold last form (S-48) plus a slight overlap push as S-hold
    # We'll just keep exposing S-48 (already unique).
    for f in range(433, 481):
        exp.append((f, "S-48", "genga"))

    exp.sort()
    return exp, unique


def build_cut101_v2_drawings(out_dir: Path) -> dict:
    out_dir = Path(out_dir)
    qdir = out_dir / "drawings" / "quezada"
    sdir = out_dir / "drawings" / "stand"
    qdir.mkdir(parents=True, exist_ok=True)
    sdir.mkdir(parents=True, exist_ok=True)

    cut = _load_cutout()
    cut = cut.resize((cut.size[0] * SCALE, cut.size[1] * SCALE), Image.Resampling.LANCZOS)
    parts = split_parts(cut)
    stand = extract_blue_stand()

    exp, unique = cut101_v2_timeline()
    rendered: dict[str, Image.Image] = {}
    for name, (kind, group, payload) in unique.items():
        if group == "stand":
            t = float(payload)
            n = int(name.split("-")[1])
            im = render_stand_drawing(stand, t, n)
            dest = sdir / f"{name}.png"
        else:
            im = render_pose(parts, payload)
            dest = qdir / f"{name}.png"
        im.save(dest, "PNG")
        rendered[name] = im

    # hold sequences (full 1-480), one symlink per playback frame
    qhold = out_dir / "drawings" / "hold"
    shold = out_dir / "drawings" / "stand" / "hold"
    qhold.mkdir(parents=True, exist_ok=True)
    shold.mkdir(parents=True, exist_ok=True)
    # empty stand for pre-form frames
    empty = Image.new("RGBA", next(im.size for n, im in rendered.items() if n.startswith("S-")), (0, 0, 0, 0))
    empty_path = sdir / "_empty.png"
    empty.save(empty_path, "PNG")

    # map frame -> drawing names (quezada + stand separately)
    q_by_f = {}
    s_by_f = {}
    for f, name, kind in exp:
        if name.startswith("S-"):
            s_by_f[f] = name
        else:
            q_by_f[f] = name
    for f in range(1, 481):
        qn = q_by_f[f]
        src = Path("..") / "quezada" / f"{qn}.png"
        dst = qhold / f"f{f:04d}.png"
        if dst.exists() or dst.is_symlink():
            dst.unlink()
        dst.symlink_to(src)
        sn = s_by_f.get(f)
        dsts = shold / f"f{f:04d}.png"
        if dsts.exists() or dsts.is_symlink():
            dsts.unlink()
        if sn:
            dsts.symlink_to(Path("..") / f"{sn}.png")
        else:
            dsts.symlink_to(Path("..") / "_empty.png")

    # contact sheets — all unique Quezada, all unique Stand, plus a keys-only sheet
    q_items = [(n, rendered[n]) for n, meta in unique.items() if meta[1] != "stand"]
    # sort by group then name
    order = {"point": 0, "breath": 1, "notice": 2}
    q_items.sort(key=lambda kv: (order.get(unique[kv[0]][1], 9), kv[0]))
    s_items = [(n, rendered[n]) for n, meta in unique.items() if meta[1] == "stand"]
    s_items.sort(key=lambda kv: kv[0])
    keys = [(n, rendered[n]) for n, meta in unique.items() if meta[0] == "genga" and meta[1] != "stand"]
    keys.sort(key=lambda kv: (order.get(unique[kv[0]][1], 9), kv[0]))

    write_contact_sheet(q_items, out_dir / "contact-sheet-drawings.png", cols=12, cell=(140, 320))
    write_contact_sheet(s_items, out_dir / "contact-sheet-stand.png", cols=8, cell=(150, 320))
    write_contact_sheet(keys, out_dir / "contact-sheet-keys.png", cols=7, cell=(200, 440))

    q_genga = sum(1 for n, m in unique.items() if m[0] == "genga" and m[1] != "stand")
    q_douga = sum(1 for n, m in unique.items() if m[0] == "douga" and m[1] != "stand")
    s_genga = sum(1 for n, m in unique.items() if m[0] == "genga" and m[1] == "stand")
    s_douga = sum(1 for n, m in unique.items() if m[0] == "douga" and m[1] == "stand")
    import json
    manifest = {
        "canvas": [cut.size[0], cut.size[1]],
        "pad": PAD,
        "scale": SCALE,
        "counts": {
            "quezada_genga": q_genga,
            "quezada_douga": q_douga,
            "stand_genga": s_genga,
            "stand_douga": s_douga,
            "total_unique": len(unique),
        },
        "pipeline": "V2-cut101-v2",
        "source": "designs/cutout-quezada.png + design sheet (clean ink, not thresholded)",
    }
    (out_dir / "drawings" / "MANIFEST.json").write_text(json.dumps(manifest, indent=2))

    return {
        "quezada_genga": q_genga,
        "quezada_douga": q_douga,
        "stand_genga": s_genga,
        "stand_douga": s_douga,
        "unique_total": len(unique),
        "unique": unique,
        "exposures": exp,
    }


if __name__ == "__main__":
    import sys
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/cut101-v2-test")
    dest.mkdir(parents=True, exist_ok=True)
    # quick key proof
    cut = _load_cutout().resize((496 * SCALE, 1240 * SCALE), Image.Resampling.LANCZOS)
    parts = split_parts(cut)
    for name, pose in (("start", POSE_START), ("mid", POSE_MID), ("point", POSE_POINT),
                       ("breath-peak", POSE_BREATH_PEAK), ("notice", POSE_NOTICE)):
        im = render_pose(parts, pose)
        im.save(dest / f"key_{name}.png")
        print("wrote", dest / f"key_{name}.png", im.size)
    st = extract_blue_stand()
    st.save(dest / "stand_clean.png")
    for t, n in ((0.0, 1), (0.35, 16), (0.7, 32), (1.0, 48)):
        render_stand_drawing(st, t, n).save(dest / f"stand_t{t:.2f}.png")
    print("stand", st.size)
