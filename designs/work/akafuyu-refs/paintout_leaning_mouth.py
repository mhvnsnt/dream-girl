#!/usr/bin/env python3
"""Mouth paint-out for the Akafuyu NAKED leaning pin-up (prep v5).

Round 2 fixed the invented accessories (no choker/wings/cuff) but the
model STILL drew the big open grin with teeth — the source prep's
toothy grin is too strong for the prompt + negative to override.
Fix: erase the teeth from the SOURCE prep so the model has no teeth
to copy. Paint the white teeth + the dark mouth interior with lip
pink, so the mouth reads as closed pink lips; the model then draws a
closed-lip smile per prompt.

Mouth box (measured): x 580-810, y 375-490. White teeth bbox
x690-796, y380-427. Lip pink sampled (236,109,135). The hair does not
reach into this central box.
"""
import os, json
from PIL import Image

REFS = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs"
OUT = os.path.join(REFS, "pinups-naked")
PATH = os.path.join(OUT, "leaning-prep.png")
LIP = (236, 109, 135)
BOX = (580, 340, 810, 490)


def main():
    img = Image.open(PATH).convert("RGB")
    data = img.load()
    counts = {"teeth": 0, "dark": 0}
    x0, y0, x1, y1 = BOX
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b = data[x, y][:3]
            if r > 220 and g > 220 and b > 220:
                data[x, y] = LIP
                counts["teeth"] += 1
            elif r < 100 and g < 100 and b < 100:
                data[x, y] = LIP
                counts["dark"] += 1
    img.save(PATH)
    print("mouth paint-out: teeth=%d dark=%d -> %s" % (counts["teeth"], counts["dark"], PATH))
    json.dump({"mouth_box": list(BOX), "lip": list(LIP), "paintout": counts},
              open(os.path.join(OUT, "leaning-mouth-report.json"), "w"), indent=2)
    print("MOUTH PAINT-OUT DONE. Run Horde round 3 from the fixed prep.")


if __name__ == "__main__":
    main()
