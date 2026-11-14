#!/usr/bin/env python3
"""G2 loose-photo rebuild (follow-up to the completed 001R->002R lane).
Stage 1: reconstruct the clean background (inpaint the old photo out of G2)
         + rebuild G2 (TR-013) with the photo placed DELIBERATE on the left page.
Stage 2: T1 flip/slide frames TR-002-012 (cover lift + photo flip/float/settle),
         re-derive G3 / TR-014-030 / G6 / TR-053-054 from the new G2,
         regenerate contact-T1.
Replacements only — the drawing count stays 132. No other drawings touched.
Usage: rebuild_g2.py --stage 1 | --stage 2
"""
import os, sys, argparse
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

SRC = "/home/hatch/workspace/_cut001r-002r-production-20261114/work"
FINAL = os.path.join(SRC, "final")
REPO = "/home/hatch/workspace/_cut001r-002r-production-20261114/repo-worktree/episodes/ep01/cut001r-002r/prod/transition"
WORK = "/home/hatch/workspace/_cut001r-002r-g2-rebuild-20261114/work"
W, H = 896, 512

# ---- measured geometry (see CHECKPOINT.md) ----
OLD_PHOTO_QUAD = [(85, 175), (292, 132), (318, 442), (92, 458)]
NEW_PHOTO_QUAD = [(78, 172), (305, 143), (312, 486), (83, 470)]  # all edges parallel to the page
LEFT_PAGE_QUAD = [(92, 148), (322, 118), (328, 468), (98, 452)]
RIGHT_PAGE_QUAD = [(322, 118), (638, 58), (662, 442), (328, 468)]
G1_COVER_QUAD = [(308, 68), (525, 140), (565, 428), (145, 325)]  # top edge inset 10px (no fingers)
COVER_FOOTPRINT = [(75, 130), (640, 55), (665, 455), (70, 480)]  # closed cover over the spread
SPINE_TOP, SPINE_BOT = (325, 118), (328, 468)
BACK_QUAD = [(355, 165), (595, 120), (615, 415), (370, 445)]  # photo face-down, right page
LIFT_BACK_QUAD = [(330, 140), (570, 95), (590, 390), (345, 420)]  # back, lifted
SLIVER_QUAD = [(428, 130), (452, 128), (455, 430), (430, 432)]  # edge-on mid-flip
FLOAT_QUAD = [(105, 150), (315, 128), (320, 455), (110, 465)]  # face-up, floating, ~70% to settle


def load(name):
    return Image.open(os.path.join(FINAL, name)).convert("RGB")


def find_coeffs(target, source):
    matrix = []
    for p1, p2 in zip(target, source):
        matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.array(matrix, dtype=float)
    b = np.array(source, dtype=float).reshape(8)
    return np.array(np.linalg.solve(A, b)).reshape(8)


def warp_quad(src_img, src_quad, dst_quad, out_size=(W, H)):
    """Warp the region inside src_quad of src_img onto dst_quad in a new
    out_size frame (transparent outside the quad). Returns (image, mask)."""
    coeffs = find_coeffs(dst_quad, src_quad)
    warped = src_img.transform(out_size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    m = Image.new("L", src_img.size, 0)
    ImageDraw.Draw(m).polygon(src_quad, fill=255)
    mask = m.transform(out_size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    return warped, mask


def blend(a, b, t):
    return Image.blend(a, b, t)


def zoom_crop(img, cx, cy, s):
    cw, ch = W / s, H / s
    x0 = int(max(0, min(W - cw, cx - cw / 2)))
    y0 = int(max(0, min(H - ch, cy - ch / 2)))
    return img.crop((x0, y0, int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)


def lerp_quad(a, b, t):
    return [(ax + (bx - ax) * t, ay + (by - ay) * t)
            for (ax, ay), (bx, by) in zip(a, b)]


def framed_photo():
    """Tammy photo (375x460) + 14px white border, as the original lane built it."""
    ph = Image.open(os.path.join(SRC, "refs/tammy-photo.png")).convert("RGB")
    bw = 14
    framed = Image.new("RGB", (375 + 2 * bw, 460 + 2 * bw), (250, 250, 246))
    framed.paste(ph, (bw, bw))
    return framed


def place_photo(base, photo_img, quad, shadow_offset=(5, 6), shadow_blur=5,
                shadow_alpha=130, shadow_color=(96, 66, 40)):
    """Paste photo_img warped onto quad, with a soft contact shadow under it.
    Returns the composited image."""
    out = base.copy()
    # shadow: the quad offset down-right, blurred, on its own layer
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    sq = [(x + shadow_offset[0], y + shadow_offset[1]) for (x, y) in quad]
    d.polygon(sq, fill=shadow_color + (shadow_alpha,))
    sh = sh.filter(ImageFilter.GaussianBlur(shadow_blur))
    out = Image.alpha_composite(out.convert("RGBA"), sh).convert("RGB")
    # photo
    w, h = photo_img.size
    warped, mask = warp_quad(photo_img, [(0, 0), (w, 0), (w, h), (0, h)], quad)
    out.paste(warped, (0, 0), mask)
    return out


def photo_back_img():
    """The back of a photo print: plain paper white with a thin grey edge."""
    bw = 14
    back = Image.new("RGB", (375 + 2 * bw, 460 + 2 * bw), (250, 248, 245))
    d = ImageDraw.Draw(back)
    d.rectangle([1, 1, 375 + 2 * bw - 2, 460 + 2 * bw - 2], outline=(222, 222, 222), width=2)
    return back


# ---------------------------------------------------------------- stage 1
def stage1():
    G2 = load("tr13_g2.png")
    # 1. reconstruct the clean background: inpaint the old photo out of G2
    arr = np.asarray(G2)
    mask = np.zeros((H, W), dtype=np.uint8)
    cv2.fillPoly(mask, [np.array(OLD_PHOTO_QUAD, dtype=np.int32)], 255)
    mask = cv2.dilate(mask, np.ones((9, 9), np.uint8))  # cover border + 4px
    clean = cv2.inpaint(arr, mask, 12, cv2.INPAINT_TELEA)
    t_img = Image.fromarray(clean)
    # Telea leaves faint diagonal streaks (the photo's tonal structure) on a
    # blank page — smooth them out inside the mask (v2, gated clean 2026-11-14).
    # NS inpaint was tried and REJECTED (sharp X + grey triangle artifact).
    blurred = t_img.filter(ImageFilter.GaussianBlur(25))
    m = Image.fromarray(mask).filter(ImageFilter.GaussianBlur(6))
    bg = Image.composite(blurred, t_img, m)
    bg.save(os.path.join(WORK, "background_clean.png"))
    # debug: the inpaint mask + the new quad drawn on the background
    dbg = bg.copy()
    dd = ImageDraw.Draw(dbg)
    dd.polygon(NEW_PHOTO_QUAD, outline=(255, 0, 0), width=3)
    dd.polygon(LEFT_PAGE_QUAD, outline=(0, 200, 0), width=2)
    dbg.save(os.path.join(WORK, "debug_new_quad.png"))
    # 2. new G2: background + contact shadow + photo at the new quad
    new_g2 = place_photo(bg, framed_photo(), NEW_PHOTO_QUAD,
                         shadow_offset=(5, 6), shadow_blur=5, shadow_alpha=130)
    new_g2.save(os.path.join(WORK, "tr13_g2_rebuilt.png"))
    print("stage 1 done: background_clean.png, debug_new_quad.png, tr13_g2_rebuilt.png")


# ---------------------------------------------------------------- stage 2
def stage2():
    bg = Image.open(os.path.join(WORK, "background_clean.png")).convert("RGB")
    G1 = load("tr01_g1_tinted.png")
    G2new = Image.open(os.path.join(WORK, "tr13_g2_rebuilt.png")).convert("RGB")
    A4 = load("tr16_a4.png")
    G5 = load("tr36_g5_fin.png")
    V1 = load("tr55_v1.png")
    PHOTO = framed_photo()
    BACK = photo_back_img()

    frames = {}

    def put(n, img, layer, origin):
        frames[n] = (img, layer, origin)

    # ---- TR-001: G1, unchanged ----
    put(1, G1, "T-HANDS", "ai-drawn")

    # ---- cover lift TR-002-004 (G2 framing: the plate = bg) ----
    # RIGID rotation around the spine (x~325): the cover foreshortens
    # SYMMETRICALLY around the spine (both edges move toward it by cos t).
    # The v1 lift was wrong: it narrowed the cover into a band on the RIGHT
    # of the spine, which read as a standing card. The cover stays centred
    # on the spine as it foreshortens. No hand paste (the v1 hand was a
    # broken rectangular desk patch) — the diary opens itself; hands return
    # in TR-014-016 (A4). Light from the top-left: the face brightens
    # slightly toward the fore-edge as it turns toward the light.
    # Closed footprint: [(75,130),(640,55),(665,455),(70,480)].
    # TR-002 t=35deg (cos .82): fore/left edges move toward the spine.
    lift2 = [(120, 130), (583, 55), (604, 455), (116, 480)]
    # TR-003 t=80deg (cos .17): nearly edge-on, a thin band at the spine.
    lift3 = [(282, 130), (379, 55), (383, 455), (282, 480)]

    def cover_frame(lift_quad):
        """bg + lifting pink cover (warped from G1) + soft shadow + tilt light."""
        out = bg.copy()
        # soft shadow under the lifting cover (on the pages, down-right)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(sh)
        sq = [(x + 8, y + 10) for (x, y) in lift_quad]
        d.polygon(sq, fill=(96, 66, 40, 60))
        sh = sh.filter(ImageFilter.GaussianBlur(12))
        out = Image.alpha_composite(out.convert("RGBA"), sh).convert("RGB")
        # the cover itself (G1 cover face warped onto the lift quad)
        warped, mask = warp_quad(G1, G1_COVER_QUAD, lift_quad)
        # tilt light: brighter toward the fore-edge (turning to the window)
        xs = [p[0] for p in lift_quad]
        x0, x1 = min(xs), max(xs)
        grad = Image.new("L", (W, H), 0)
        gd = ImageDraw.Draw(grad)
        for x in range(x0, x1 + 1):
            t = (x - x0) / max(1, (x1 - x0))
            v = int(242 + 18 * t)  # 242 at spine -> 260 at fore-edge
            gd.line([(x, 0), (x, H)], fill=min(255, v))
        warp_arr = np.asarray(warped).astype(np.float32)
        g = (np.asarray(grad).astype(np.float32) / 255.0)[..., None]
        shaded = np.clip(warp_arr * (0.92 + 0.16 * g), 0, 255).astype(np.uint8)
        shaded_img = Image.fromarray(shaded)
        out.paste(shaded_img, (0, 0), mask)
        return out

    put(2, cover_frame(lift2), "T-HANDS", "ai-drawn")
    put(3, cover_frame(lift3), "T-HANDS", "ai-drawn")
    put(4, bg.copy(), "T-HANDS", "ai-drawn")  # cover gone (flopped flat) = plate

    # ---- photo face-down TR-005-006 ----
    put(5, place_photo(bg, BACK, BACK_QUAD, (4, 5), 4, 100), "T-HANDS", "ai-drawn")
    put(6, place_photo(bg, BACK, BACK_QUAD, (4, 5), 4, 100), "T-HANDS", "ai-drawn")

    # ---- flip TR-007-009 ----
    put(7, place_photo(bg, BACK, LIFT_BACK_QUAD, (8, 10), 10, 70), "T-HANDS", "ai-drawn")
    put(8, place_photo(bg, PHOTO, SLIVER_QUAD, (10, 14), 10, 60), "T-HANDS", "ai-drawn")
    put(9, place_photo(bg, PHOTO, FLOAT_QUAD, (10, 14), 10, 80), "T-HANDS", "ai-drawn")

    # ---- float down TR-010-012 (lerp float -> settle) ----
    for k, t in ((10, 0.4), (11, 0.7), (12, 0.9)):
        q = lerp_quad(FLOAT_QUAD, NEW_PHOTO_QUAD, t)
        put(k, place_photo(bg, PHOTO, q, (8, 11), 8, 100), "T-HANDS", "ai-drawn")

    # ---- TR-013: new G2 ----
    put(13, G2new, "T-PHOTO", "ai-drawn")

    # ---- TR-014-024: re-run dissolves with new G2 / new G3 ----
    G3new = zoom_crop(G2new, 450, 265, 1.25)
    G3new.save(os.path.join(WORK, "tr24_g3_rebuilt.png"))
    put(14, blend(G2new, A4, 0.5), "T-PHOTO", "ai-drawn")
    put(15, blend(G2new, A4, 0.85), "T-PHOTO", "ai-drawn")
    put(16, A4, "T-PHOTO", "ai")
    for k in range(17, 24):
        put(k, blend(A4, G3new, (k - 16) / 7.0), "T-PHOTO", "ai-drawn")
    put(24, G3new, "T-PHOTO", "ai-drawn")

    # ---- TR-025-030: T2 zooms from new G3, centre = photo centre in new G3 ----
    # photo centre in new G2 -> map through the G3 crop (cx=450, cy=265, s=1.25)
    pcx = sum(p[0] for p in NEW_PHOTO_QUAD) / 4
    pcy = sum(p[1] for p in NEW_PHOTO_QUAD) / 4
    gx = (pcx - (450 - 448 / 1.25)) * 1.25
    gy = (pcy - (265 - 256 / 1.25)) * 1.25
    print(f"photo centre new G2=({pcx:.0f},{pcy:.0f}) -> new G3=({gx:.0f},{gy:.0f})")
    for k in range(25, 31):
        s = 1.0 + (k - 24) * 0.16
        put(k, zoom_crop(G3new, gx, gy, s), "T-PHOTO", "ai-drawn")

    # ---- TR-052: G6 re-run with new G2 + new photo quad ----
    def build_g6_new():
        base = G2new.copy()
        # 1. swap the photo to G5 (same slot + perspective as NEW G2's photo)
        bw = 14
        ph = G5.resize((375, 460), Image.LANCZOS)
        framed = Image.new("RGB", (375 + 2 * bw, 460 + 2 * bw), (250, 250, 246))
        framed.paste(ph, (bw, bw))
        quad = NEW_PHOTO_QUAD
        w, h = framed.size
        coeffs = find_coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)])
        placed = framed.transform(base.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        msrc = Image.new("L", (w, h), 255)
        mask = msrc.transform(base.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        base.paste(placed, (0, 0), mask)
        # 2. lift the right page (unchanged warp from the original build)
        src_q = [(322, 118), (638, 58), (662, 442), (328, 468)]
        tgt_q = [(322, 118), (638, 58), (585, 335), (330, 442)]
        sh = Image.new("L", base.size, 0)
        d = ImageDraw.Draw(sh)
        d.polygon([(330, 468), (662, 442), (585, 335), (330, 442)], fill=150)
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        shadow = Image.new("RGB", base.size, (96, 66, 40))
        base.paste(shadow, (0, 0), sh)
        x0, y0, x1, y1 = 310, 45, 675, 480
        region = base.crop((x0, y0, x1, y1))
        rq = [(x - x0, y - y0) for (x, y) in src_q]
        tq = [(x - x0, y - y0) for (x, y) in tgt_q]
        c2 = find_coeffs(tq, rq)
        warped = region.transform(region.size, Image.PERSPECTIVE, c2, Image.BICUBIC)
        m2 = Image.new("L", region.size, 0)
        ImageDraw.Draw(m2).polygon(tq, fill=255)
        base.paste(warped, (x0, y0), m2)
        return base

    G6new = build_g6_new()
    G6new.save(os.path.join(WORK, "tr52_g6_rebuilt.png"))
    FV1 = load("tr55_v1.png")
    # FV1 is a portrait frame; rebuild it the same way build_douga did
    def portrait_frame(img, cy_frac=0.30, scale=1.0):
        w0, h0 = img.size
        nw = int(896 * scale)
        nh = int(h0 * nw / w0)
        big = img.resize((nw, nh), Image.LANCZOS)
        cy = int(nh * cy_frac)
        y0 = int(max(0, min(nh - H, cy - H // 2)))
        return big.crop((int((nw - W) / 2), y0, int((nw - W) / 2) + W, y0 + H))
    FV1f = portrait_frame(V1)
    put(52, G6new, "T-PAGE", "ai-drawn")
    put(53, blend(G6new, FV1f, 0.55), "T-CHAR", "ai-drawn")
    put(54, blend(G6new, FV1f, 0.85), "T-CHAR", "ai-drawn")

    # ---- write the frames into the repo worktree (same names, replacements) ----
    for n, (img, layer, origin) in sorted(frames.items()):
        name = f"TR-{n:03d}_{layer}_{origin}.png"
        img.save(os.path.join(REPO, layer, name))
    print(f"stage 2 done: {len(frames)} frames written: "
          f"TR-002-012 (flip/slide), TR-013 (new G2), TR-014-024, TR-025-030, TR-052-054")

    # ---- regenerate contact-T1 (TR-001-024, 4x6 grid, same layout as the original) ----
    thumbs = []
    for n in range(1, 25):
        img, layer, origin = frames[n]
        thumbs.append((f"TR-{n:03d}_{layer}_{origin}.png", img))
    sheet = Image.new("RGB", (4 * 224, 6 * 128), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    try:
        from PIL import ImageFont
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 11)
    except Exception:
        fnt = ImageFont.load_default()
    for i, (label, img) in enumerate(thumbs):
        x, y = (i % 4) * 224, (i // 4) * 128
        sheet.paste(img.resize((224, 128), Image.LANCZOS), (x, y))
        d.text((x + 2, y + 2), label, fill=(255, 0, 0), font=fnt)
    sheet.save(os.path.join(WORK, "contact-T1-new.jpg"), quality=88)
    print("contact-T1-new.jpg written")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, required=True, choices=[1, 2])
    args = ap.parse_args()
    if args.stage == 1:
        stage1()
    else:
        stage2()
