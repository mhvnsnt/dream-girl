"""Draw an eye with its upper lid at any position t (0 = open, 1 = closed), from the cut's own
pixels only (no generated art):
  - the open eye's own upper lash band travels down, column by column, from where it sits open
    (T..U) to the closed-lid line (L), so the lid comes down from above the top lashes;
  - the space the band leaves behind becomes lid skin, made from her own skin in the
    closed-eye frame ('inpaint': filled in from the skin all round the eye; 'mirror': her own lid
    skin mirrored up, for an eye with hair right on top of it, where inpainting drags hair in);
  - the band thins a little as it closes and tapers off at the eye corners;
  - marks near the eye (piercings, tattoos) in "keep" are never painted over.
This is the method that fixed CUT 001R's blink (v4, Dec 14 2026)."""
import cv2, numpy as np
from spec import curve

def smooth01(v):
    v = np.clip(v, 0, 1); return v * v * (3 - 2 * v)

def taper(e, xs):
    x0, x1 = e['x']; c0, c1 = e['corners']
    return smooth01((xs - x0) / max(c0 - x0, 1)) * smooth01((x1 - xs) / max(x1 - c1, 1))

def skin_plate(closed, eyes):
    """Lid skin covering each eye opening, made from the closed frame's own skin."""
    plate = closed.astype(np.float32).copy()
    lum = cv2.cvtColor(closed, cv2.COLOR_BGR2GRAY).astype(np.float32)
    hsv = cv2.cvtColor(closed, cv2.COLOR_BGR2HSV).astype(np.float32)
    skinlike = (lum > 95) & (lum < 175) & (hsv[..., 1] > 60)
    for e in eyes.values():
        x0, x1 = e['x']
        if e.get('plate', 'inpaint') == 'inpaint':
            xs = np.arange(x0, x1 + 1); T = curve(e['T'], xs); L = curve(e['L'], xs)
            M = np.zeros(closed.shape[:2], np.uint8)
            for i, x in enumerate(xs):
                M[int(T[i]) - 3:int(L[i]) + 12, x] = 255
            near = cv2.dilate(M, np.ones((15, 15), np.uint8))
            M[(near > 0) & (~skinlike)] = 255      # dark lash / hair just above is part of the hole
            M = cv2.dilate(M, np.ones((3, 3), np.uint8))
            inp = cv2.inpaint(closed, M, 9, cv2.INPAINT_TELEA).astype(np.float32)
            plate[:, x0 - 8:x1 + 9] = inp[:, x0 - 8:x1 + 9]
        else:  # mirror
            xs = np.arange(x0 - 2, x1 + 3); T = curve(e['T'], xs); L = curve(e['L'], xs)
            M2 = np.zeros(closed.shape[:2], np.uint8)
            for i, x in enumerate(xs):
                M2[int(L[i]) - 3:int(L[i]) + 11, x] = 255
            inp2 = cv2.inpaint(closed, M2, 5, cv2.INPAINT_TELEA).astype(np.float32)
            fill = np.zeros(closed.shape[:2], np.uint8)
            for i, x in enumerate(xs):
                t0 = int(T[i]) - 3; l = int(L[i]); ct = t0
                for y in range(t0, l - 5):
                    if not skinlike[y, x]:
                        ct = y + 1
                ct = min(ct + 1, l - 6)
                for y in range(t0, ct):
                    plate[y, x] = closed[min(ct + (ct - y), l - 5), x]
                plate[l - 3:l + 11, x] = inp2[l - 3:l + 11, x]
                fill[t0:ct + 2, x] = 1
            bl = cv2.GaussianBlur(plate, (0, 0), sigmaX=1.2, sigmaY=1.2)
            plate[fill > 0] = bl[fill > 0]
    return plate

def draw(t, open_, plate, eyes, keep):
    out = open_.astype(np.float32).copy()
    H = open_.shape[0]
    ys = np.arange(H, dtype=np.float32)
    for e in eyes.values():
        x0, x1 = e['x']; xs = np.arange(x0, x1 + 1)
        T = curve(e['T'], xs); U = curve(e['U'], xs); L = curve(e['L'], xs); k = taper(e, xs)
        mapx = np.zeros((H, len(xs)), np.float32); mapy = np.full((H, len(xs)), -10, np.float32)
        for i, x in enumerate(xs):
            h = U[i] - T[i]; hn = h * (1 - e.get('thin', 0.2) * t * k[i])
            B = U[i] + t * (L[i] - U[i]) * k[i]; top = B - hn
            rel = ys - top; inb = (rel >= 0) & (rel < hn)
            mapx[:, i] = x; mapy[inb, i] = (T[i] + rel * (h / hn))[inb]
            y_a = int(np.floor(T[i])); y_b = int(np.ceil(B))
            if t >= 1:
                y_b = int(np.ceil(L[i])) + 12      # closed: the whole eye box is lid/cheek skin
            out[y_a:y_b, x] = plate[y_a:y_b, x]
        band = cv2.remap(open_, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT,
                         borderValue=(255, 255, 255)).astype(np.float32)
        bl = cv2.cvtColor(np.clip(band, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
        a = np.clip((140 - bl) / 60, 0, 1); a[mapy < -5] = 0; a = a[..., None]
        out[:, x0:x1 + 1] = out[:, x0:x1 + 1] * (1 - a) + band * a
    R = (np.abs(out - open_.astype(np.float32)).max(2) > 0.5).astype(np.float32)
    A = cv2.GaussianBlur(R, (0, 0), 1.3)
    A = np.where(cv2.erode(R, np.ones((3, 3), np.uint8)) > 0, 1.0, A)[..., None]
    out = open_.astype(np.float32) * (1 - A) + out * A
    for (a0, b0, a1, b1) in keep:
        out[b0:b1, a0:a1] = open_[b0:b1, a0:a1]
    return np.clip(out, 0, 255).astype(np.uint8)

def eye_box_mask(shape, eyes):
    box = np.zeros(shape[:2], np.float32)
    for e in eyes.values():
        x0, x1 = e['x']; xs = np.arange(x0, x1 + 1); T = curve(e['T'], xs); L = curve(e['L'], xs)
        for i, x in enumerate(xs):
            box[int(T[i]) - 4:int(L[i]) + 14, x] = 1
    return cv2.GaussianBlur(box, (0, 0), 1.5)
