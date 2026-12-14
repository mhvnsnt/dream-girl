"""Blink spec: one JSON file per cut (blink.json) that says where the frames are, which frame is
the open eye and which is closed, the lid schedule, and the measured eye lines. Paths in it are
relative to the folder that holds the blink.json."""
import json, os
import numpy as np
import cv2

def load_spec(path):
    with open(path) as f:
        s = json.load(f)
    s['_dir'] = os.path.dirname(os.path.abspath(path))
    s['_path'] = os.path.abspath(path)
    return s

def save_spec(s, path=None):
    path = path or s['_path']
    out = {k: v for k, v in s.items() if not k.startswith('_')}
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
        f.write('\n')

def frame_loader(s, dirs):
    """dirs: list of folders (relative to the spec), searched in order for each frame."""
    pat = s.get('frame_pattern', 'comp_%04d.png')
    full = [os.path.join(s['_dir'], d) for d in dirs]
    def load(f):
        for d in full:
            p = os.path.join(d, pat % f)
            if os.path.exists(p):
                img = cv2.imread(p, cv2.IMREAD_COLOR)
                if img is None:
                    raise IOError(f'cannot read {p}')
                return img
        raise FileNotFoundError(f'frame {f} not found in {dirs}')
    return load

def curve(pts, xs):
    p = np.array(pts, float)
    return np.interp(xs, p[:, 0], p[:, 1])

def schedule(s):
    """{frame: t}, t = 0 open .. 1 closed."""
    return {int(k): float(v) for k, v in s['schedule'].items()}
