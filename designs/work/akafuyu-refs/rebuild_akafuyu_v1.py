#!/usr/bin/env python3
"""Rebuild Akafuyu v1 cutouts from her Facebook screenshots.

Reproduces, from the source screenshots in ~/workspace/user/files/:
  - designs/cutout-akafuyu-v1.png          (MAIN full body, 618x1055)
  - designs/cutout-akafuyu-face-v1.png     (HEAD STUDY, 750x710)
  - designs/cutout-akafuyu-pinkroom-v1.png (ALT HAIR PINK, 731x907)
  - designs/media-generation-akafuyu-character-sheet-v1.png (1920x1280)

Method: panel-crop first, rembg at full panel resolution, model picked
per figure by measurement (isnet for MAIN + face, u2net for pinkroom),
hand composite from the wide panel in a tight measured box, trim to
alpha bbox, pad 20px. Same proven method as the other v2 cutouts.
Run with the mocap venv python (rembg 2.0.87), OMP_NUM_THREADS=1.

    OMP_NUM_THREADS=1 ~/workspace/dream-girl-work-venv/bin/python rebuild_akafuyu_v1.py
"""
import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np

USER = os.path.expanduser('~/workspace/user/files')
HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.dirname(os.path.dirname(HERE))

from rembg import remove, new_session  # noqa: E402


def rembg_panel(panel, model):
    return remove(panel, session=new_session(model))


def trim_pad(img, pad=20):
    a = np.array(img)[:, :, 3]
    ys, xs = np.where(a > 10)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
    return img.crop((max(0, x0 - pad), max(0, y0 - pad),
                     min(img.width, x1 + pad + 1), min(img.height, y1 + pad + 1)))


def main():
    # --- MAIN: hallway night shot, narrow panel excludes the man ---
    full = Image.open(f'{USER}/1000184987_0_ps0k.jpg')
    panel = full.crop((0, 540, 650, 1750))
    panel.save(f'{HERE}/panel-fullbody.png')
    base = rembg_panel(panel, 'isnet-general-use').convert('RGBA')
    base.save(f'{HERE}/fullbody-isnet.png')
    # Hand recovery: wide panel, tight box (550,630,615,705) in PANEL coords.
    # The donor and the base share the panel origin, so the box is the
    # same in both. Applied BEFORE trimming; trim_pad then crops to the
    # alpha bbox exactly as in the live run (final 618x1055).
    wide = full.crop((0, 540, 942, 1750))
    wide.save(f'{HERE}/panel-fullbody-wide.png')
    donor = rembg_panel(wide, 'isnet-general-use').convert('RGBA')
    donor.save(f'{HERE}/wide-isnet.png')
    b = np.array(base).astype(np.float32)
    d = np.array(donor).astype(np.float32)
    patch = d[630:705, 550:615].copy()
    take = patch[:, :, 3] > 100
    patch[take, 3] = 255
    b[630:705, 550:615][take] = patch[take]
    main_img = trim_pad(Image.fromarray(b.astype(np.uint8), 'RGBA'))
    main_img.save(f'{HERE}/akafuyu-fullbody-v1.png')
    main_img.save(f'{DESIGNS}/cutout-akafuyu-v1.png')

    # --- HEAD STUDY: Sep 28 straight-on face ---
    face = Image.open(f'{USER}/1000184992_2_i805.png').crop((100, 620, 850, 1330))
    face.save(f'{HERE}/panel-face.png')
    face_img = trim_pad(rembg_panel(face, 'isnet-general-use').convert('RGBA'))
    face_img.save(f'{HERE}/akafuyu-face-v1.png')
    face_img.save(f'{DESIGNS}/cutout-akafuyu-face-v1.png')

    # --- ALT HAIR PINK: May 25 2023 plush-shelf shot ---
    pink = Image.open(f'{USER}/1000185009_11_4gyw.png').crop((0, 200, 921, 1700))
    pink.save(f'{HERE}/panel-pinkroom.png')
    pink_img = trim_pad(rembg_panel(pink, 'u2net').convert('RGBA'))
    pink_img.save(f'{HERE}/akafuyu-pinkroom-v1.png')
    pink_img.save(f'{DESIGNS}/cutout-akafuyu-pinkroom-v1.png')

    print('MAIN', main_img.size, 'FACE', face_img.size, 'PINK', pink_img.size)


if __name__ == '__main__':
    main()
