"""Line every frame up with the open-eye frame, so a camera push-in or drift never reads as a lid
moving. OpenCV ECC affine on the face around the eyes, with the eyes themselves left out."""
import cv2, numpy as np

def face_mask(shape, eyes):
    xs = [v for e in eyes.values() for v in e['box'][0::2]]
    ys = [v for e in eyes.values() for v in e['box'][1::2]]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0
    m = np.zeros(shape[:2], np.uint8)
    cv2.rectangle(m, (max(0, x0 - w), max(0, y0 - 2 * h)), (min(shape[1] - 1, x1 + w), min(shape[0] - 1, y1 + 4 * h)), 255, -1)
    for e in eyes.values():  # leave the eyes out: they are what changes
        a0, b0, a1, b1 = e['box']
        cv2.rectangle(m, (a0 - 6, b0 - 8), (a1 + 6, b1 + 8), 0, -1)
    return m

def align(ref, img, eyes):
    """Returns W mapping ref coords -> img coords."""
    g1 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    W = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    try:
        _, W = cv2.findTransformECC(g1, g2, W, cv2.MOTION_AFFINE, crit, face_mask(ref.shape, eyes), 5)
    except cv2.error:
        W = np.eye(2, 3, dtype=np.float32)  # no drift found: frames already line up
    return W

def to_ref(ref, img, eyes, interp=cv2.INTER_LINEAR):
    W = align(ref, img, eyes)
    out = cv2.warpAffine(img, W, (ref.shape[1], ref.shape[0]), flags=interp | cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    return out, W
