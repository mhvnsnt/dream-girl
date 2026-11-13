#!/usr/bin/env python3
"""FLA CUTOUT lane — alpha audit over every candidate cut piece.

For each PNG/WEBP: mode, size, alpha histogram (n==0, n==255, n intermediate),
binary_alpha yes/no, opaque_fraction. Prints one JSON object per file to stdout.
Usage: python3 audit_alpha.py <root...>  (roots are files or dirs, recursive)
"""
import json
import os
import sys

from PIL import Image


def audit(path):
    try:
        im = Image.open(path)
    except Exception as e:
        return {"file": path, "error": "open-failed: %s" % e}
    mode, size = im.mode, im.size
    if im.mode in ("RGBA", "LA"):
        a = im.convert("RGBA").split()[3]
    elif im.mode == "P":
        try:
            a = im.convert("RGBA").split()[3]
        except Exception as e:
            return {"file": path, "mode": mode, "size": size, "error": "palette-alpha-failed: %s" % e}
    else:
        return {"file": path, "mode": mode, "size": list(size),
                "alpha": "NONE", "binary_alpha": False, "opaque_frac": 1.0}
    hist = a.histogram()
    n0 = hist[0]
    n255 = hist[255]
    n_mid = sum(hist[1:255])
    total = size[0] * size[1]
    return {"file": path, "mode": mode, "size": list(size),
            "alpha": {"zero": n0, "full": n255, "intermediate": n_mid},
            "binary_alpha": (n_mid == 0 and n0 > 0 and n255 > 0),
            "opaque_frac": round(n255 / total, 4) if total else 0,
            "has_transparency": n0 > 0}


def main():
    roots = sys.argv[1:]
    files = []
    for r in roots:
        if os.path.isfile(r):
            files.append(r)
        elif os.path.isdir(r):
            for dp, _, fns in os.walk(r):
                for fn in sorted(fns):
                    if fn.lower().endswith((".png", ".webp")):
                        files.append(os.path.join(dp, fn))
    for f in sorted(files):
        print(json.dumps(audit(f)))


if __name__ == "__main__":
    main()
