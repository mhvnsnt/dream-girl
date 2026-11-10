#!/usr/bin/env python3
"""Face/body crops from Tammy's real photos for img2img. MediaPipe detection,
tries rotations, expands bbox to include hair + shoulders, saves 832x1152 canvas."""
import os, sys
import cv2
import numpy as np

SRC = os.path.expanduser('~/workspace/dream-girl/cast-refs')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'crops')
os.makedirs(OUT, exist_ok=True)

FACE_SOURCES = [
    'tammy-face-source-closeup.png',   # hero
    'tammy-fudo-ref-blue-closeup.jpg',
    'tammy-fudo-blue-1.png',
    'tammy-fudo-pink-bunny-2024.png',
    'tammy-fudo-pink-bunny-2023.png',
    'tammy-fudo-pink-catears-2022.png',
    'tammy-fudo-blonde-2023.png',
    'tammy-fudo-black-goth-2022.png',
    'tammy-fudo-lead-1.jpg',           # rare red hair
    'tammy-fudo-ref-pink.jpg',         # Sukuna tee, 3/4
]
BODY_SOURCES = [
    'tammy-fudo-black-2.jpg',              # clean full body
    'tammy-fudo-ref-blue-birthday.jpg',    # Outfit A full body
]

_det = cv2.FaceDetectorYN.create(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yunet.onnx'), '', (320, 320), 0.6, 0.3, 5000)

def detect(img):
    h, w = img.shape[:2]
    _det.setInputSize((w, h))
    _, faces = _det.detect(img)
    if faces is None or len(faces) == 0:
        return None
    f = max(faces, key=lambda f: f[2] * f[3])
    return (float(f[0]), float(f[1]), float(f[2]), float(f[3]))

def best_rotation(img):
    for k in range(4):
        r = np.rot90(img, k) if k else img
        box = detect(r)
        if box:
            return r, box, k * 90
    return None, None, 0

def crop_face(path, name):
    img = cv2.imread(path)
    if img is None:
        print(name, 'UNREADABLE'); return
    img, box, rot = best_rotation(img)
    if box is None:
        print(name, 'NO FACE DETECTED'); return
    x, y, bw, bh = box
    h, w = img.shape[:2]
    # expand: hair above, shoulders below, width for hair volume
    x0 = max(0, int(x - bw * 0.85)); x1 = min(w, int(x + bw * 1.85))
    y0 = max(0, int(y - bh * 1.15)); y1 = min(h, int(y + bh * 2.6))
    crop = img[y0:y1, x0:x1]
    canvas = fit_canvas(crop, 832, 1152)
    out = os.path.join(OUT, name + '.png')
    cv2.imwrite(out, canvas)
    print(name, 'rot', rot, 'face', [int(v) for v in box], '-> crop', crop.shape, 'saved')

def fit_canvas(img, W, H):
    h, w = img.shape[:2]
    scale = max(W / w, H / h)
    img = cv2.resize(img, (int(w * scale) + 1, int(h * scale) + 1))
    h, w = img.shape[:2]
    x = (w - W) // 2; y = max(0, (h - H) // 3)  # bias toward top (face)
    return img[y:y + H, x:x + W]

def crop_body(path, name):
    img = cv2.imread(path)
    if img is None:
        print(name, 'UNREADABLE'); return
    # strip FB UI if screenshot (portrait phone shot): keep middle 78%
    h, w = img.shape[:2]
    canvas = fit_canvas(img, 832, 1152)
    cv2.imwrite(os.path.join(OUT, name + '.png'), canvas)
    print(name, 'body canvas saved from', img.shape)

for f in FACE_SOURCES:
    crop_face(os.path.join(SRC, f), 'crop-' + os.path.splitext(f)[0].replace('tammy-fudo-', '').replace('tammy-', ''))
for f in BODY_SOURCES:
    crop_body(os.path.join(SRC, f), 'body-' + os.path.splitext(f)[0].replace('tammy-fudo-', ''))
print('done ->', OUT)
