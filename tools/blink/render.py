"""Redraw a cut's blink from its blink.json: every frame in "schedule" gets the lid drawn at
that position (0 open .. 1 closed), lined up to that frame's camera move, and written to OUT_DIR.
Usage: render.py BLINK_JSON OUT_DIR   (OUT_DIR relative to the blink.json's folder, or a path inside it)"""
import os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import load_spec, frame_loader, schedule
from align import align
from lid import skin_plate, draw, eye_box_mask

def main():
    s = load_spec(sys.argv[1]); o = sys.argv[2]
    # OUT_DIR may be given relative to the blink.json's folder ("blink_v4") or as a repo/abs path that
    # already points inside that folder ("episodes/.../blink_v4"); never nest the cut folder in itself.
    here = os.path.abspath(s['_dir'])
    out_dir = os.path.abspath(o) if os.path.abspath(o).startswith(here + os.sep) else os.path.join(here, o)
    os.makedirs(out_dir, exist_ok=True)
    load = frame_loader(s, s['source_dirs']); eyes = s['eyes']; keep = s.get('keep', [])
    o = load(s['open_frame'])
    def to_ref(f):
        img = load(f)
        if f == s['open_frame']:
            return img, np.eye(2, 3, dtype=np.float32)
        W = align(o, img, eyes)
        return cv2.warpAffine(img, W, (o.shape[1], o.shape[0]), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP), W
    c, _ = to_ref(s['closed_frame'])
    plate = skin_plate(c, eyes)
    H, Wd = o.shape[:2]
    box = eye_box_mask(o.shape, eyes)
    cache = {}
    for f, t in sorted(schedule(s).items()):
        if t not in cache:
            cache[t] = draw(t, o, plate, eyes, keep)
        img = load(f); _, W = to_ref(f)
        dw = cv2.warpAffine(cache[t], W, (Wd, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        mw = cv2.warpAffine(box, W, (Wd, H), flags=cv2.INTER_LINEAR)[..., None]
        new = np.clip(img * (1 - mw) + dw * mw, 0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(out_dir, s.get('frame_pattern', 'comp_%04d.png') % f), new)
        print(f, t, flush=True)

if __name__ == '__main__':
    main()
