#!/usr/bin/env python3
"""Validate DG_QUEZADA_PUPPET_V001.fla (XFL) + render its frame 1 from the XFL itself.
Checks: well-formed XML everywhere; every Include/media/bin resolves; every
DOMBitmapInstance/DOMSymbolInstance libraryItemName resolves; symbol tree listing.
Render: walks Scene 1 -> master -> HEADCOMP + parts, applying the XFL matrices
(bitmap instances scaled/translated per the XML), compositing media PNGs.
Writes rig/validation.json + proof/fla_frame1.png + proof/fla_frame1_headcrop.png
"""
import json, os, zipfile, re
import xml.etree.ElementTree as ET
from PIL import Image

FLA = '/home/hatch/workspace/_adobe-animate-wirein-20261112/rig/DG_QUEZADA_PUPPET_V001.fla'
OUT = '/home/hatch/workspace/_adobe-animate-wirein-20261112'
NS = '{http://ns.adobe.com/xfl/2008/}'
z = zipfile.ZipFile(FLA)
names = z.namelist()
rep = {'fla': FLA, 'bytes': os.path.getsize(FLA), 'entries': len(names), 'errors': [], 'warnings': []}
print('entries:', len(names))

def parse(name):
    try:
        return ET.fromstring(z.read(name))
    except Exception as e:
        rep['errors'].append('XML parse FAIL %s: %s' % (name, e))
        return None

dom = parse('DOMDocument.xml')
print('stage:', dom.get('width'), 'x', dom.get('height'), '@', dom.get('frameRate'), 'fps, bg', dom.get('backgroundColor'), 'xfl', dom.get('xflVersion'))

# media
media = {}
for b in dom.find(NS + 'media'):
    media[b.get('name')] = b
    href = b.get('href'); binref = b.get('bitmapDataHRef')
    if href not in names:
        rep['errors'].append('media href missing: %s' % href)
    if ('bin/' + binref) not in names:
        rep['errors'].append('bin href missing: %s' % binref)
print('media items:', len(media))

# symbols
includes = [i.get('href') for i in dom.find(NS + 'symbols')]
syms = {}
for inc in includes:
    if inc not in names:
        rep['errors'].append('Include missing: %s' % inc); continue
    doc = parse(inc)
    if doc is not None:
        syms[doc.get('name')] = doc
print('symbols:', len(syms))

def matrix_of(el):
    m = el.find('.//' + NS + 'Matrix')
    if m is None:
        return (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    return (float(m.get('a', 1)), float(m.get('b', 0)), float(m.get('c', 0)),
            float(m.get('d', 1)), float(m.get('tx', 0)), float(m.get('ty', 0)))

def layers_of(doc):
    return doc.findall('.//' + NS + 'DOMLayer')

def frames_of(layer_el):
    return layer_el.findall('.//' + NS + 'DOMFrame')

# resolve all instances
def walk_instances(doc, path):
    for layer_el in layers_of(doc):
        for fr in frames_of(layer_el):
            for el in fr.findall('.//' + NS + 'DOMBitmapInstance'):
                ln = el.get('libraryItemName')
                if ln not in media:
                    rep['errors'].append('bitmap instance unresolved %s in %s' % (ln, path))
            for el in fr.findall('.//' + NS + 'DOMSymbolInstance'):
                ln = el.get('libraryItemName')
                if ln not in syms:
                    rep['errors'].append('symbol instance unresolved %s in %s' % (ln, path))

for nm, doc in syms.items():
    walk_instances(doc, nm)
walk_instances(dom, 'Scene 1')
print('errors:', len(rep['errors']))
for e in rep['errors'][:20]:
    print('  ERR', e)

# symbol tree (master)
def tree(doc, indent=0, seen=None):
    seen = seen or set()
    out = []
    for layer_el in layers_of(doc):
        lname = layer_el.get('name')
        for fr in frames_of(layer_el):
            for el in fr.findall('.//' + NS + 'DOMSymbolInstance'):
                ln = el.get('libraryItemName')
                loop = el.get('loop'); ff = el.get('firstFrame')
                a, b, c, d, tx, ty = matrix_of(el)
                tag = '%s%s (loop=%s%s, at %g,%g px)' % ('  ' * indent, ln, loop, (', firstFrame=' + ff) if ff else '', tx / 20, ty / 20)
                out.append(tag)
                if ln in syms and ln not in seen and indent < 3:
                    seen.add(ln)
                    out += tree(syms[ln], indent + 1, seen)
            for el in fr.findall('.//' + NS + 'DOMBitmapInstance'):
                ln = el.get('libraryItemName')
                a, b, c, d, tx, ty = matrix_of(el)
                out.append('%s[bitmap] %s (scale %g, at %g,%g px)' % ('  ' * indent, ln, a, tx / 20, ty / 20))
    return out

tree_lines = ['MASTER: DG_QUEZADA_PUPPET_V001'] + tree(syms['DG_QUEZADA_PUPPET_V001'])
rep['symbol_tree'] = tree_lines
print('\n'.join(tree_lines[:60]))
print('... total tree lines:', len(tree_lines))

# ---- render frame 1 from the XFL ----
media_png = {}
for nm, b in media.items():
    media_png[nm] = Image.open(__import__('io').BytesIO(z.read(b.get('href')))).convert('RGBA')

canvas = Image.new('RGBA', (1920, 1280), (255, 255, 255, 255))

def place_bitmap(canvas, media_name, a, d, tx, ty):
    im = media_png['media/' + media_name]
    w, h = im.size
    if a != 1.0 or d != 1.0:
        im = im.resize((max(1, int(round(w * a))), max(1, int(round(h * d)))), Image.LANCZOS)
    canvas.alpha_composite(im, (int(round(tx / 20)), int(round(ty / 20))))

def render_symbol(canvas, sym_name, ox, oy, first_frame_overrides=None):
    """Render one frame of a symbol at offset (ox,oy) px. Layers are listed top->bottom in XFL;
    composite in reverse (bottom first). first_frame_overrides: {layer_name: frame_index}"""
    doc = syms[sym_name]
    layers = layers_of(doc)
    for layer_el in reversed(layers):
        lname = layer_el.get('name')
        frames = frames_of(layer_el)
        if not frames:
            continue
        idx = 0
        if first_frame_overrides and lname in first_frame_overrides:
            idx = first_frame_overrides[lname]
        # pick the frame covering idx (frames are sequential keyframes)
        fr = None
        for f in frames:
            if int(f.get('index')) <= idx:
                fr = f
        if fr is None:
            fr = frames[0]
        for el in fr.findall('.//' + NS + 'DOMBitmapInstance'):
            ln = el.get('libraryItemName')
            a, b, c, d, tx, ty = matrix_of(el)
            place_bitmap(canvas, ln.split('media/')[-1], a, d, tx + ox * 20, ty + oy * 20)
        for el in fr.findall('.//' + NS + 'DOMSymbolInstance'):
            ln = el.get('libraryItemName')
            a, b, c, d, tx, ty = matrix_of(el)
            ff = el.get('firstFrame')
            overrides = {}
            if el.get('loop') == 'single frame' and ff is not None:
                # inside the child, the single-frame instance shows frame ff of the child's
                # art layer; approximate by rendering the child with its art layer pinned to ff
                overrides = {'art': int(ff), 'LABELS': int(ff), 'LABEL_01': int(ff), 'LABEL_02': int(ff)}
            render_symbol(canvas, ln, ox + tx / 20, oy + ty / 20, overrides)

render_symbol(canvas, 'DG_QUEZADA_PUPPET_V001', 0, 0)
canvas.convert('RGB').save(os.path.join(OUT, 'proof', 'fla_frame1.png'))
canvas.crop((450, 0, 900, 550)).save(os.path.join(OUT, 'proof', 'fla_frame1_headcrop.png'))
print('rendered proof/fla_frame1.png')

# compare vs reassembly (no-FX reference)
ref = Image.open('/home/hatch/workspace/_guys-rigs-recut-20261111/rebuild/pieces/front/reassembly.png').convert('RGBA')
import numpy as np
a = np.array(canvas); b = np.array(ref)
ma = a[:, :, 3] > 10; mb = b[:, :, 3] > 10
# canvas was composited on white -> alpha all 255; recompute from RGB: figure = non-white pixels
rgb = np.array(canvas.convert('RGB')).astype(int)
fig = (np.abs(rgb - 255).sum(axis=2) > 30)
inter = (fig & mb).sum(); union = (fig | mb).sum()
rep['render_iou_vs_reassembly'] = float(inter / union)
print('render IoU vs reassembly (non-white figure): %.4f' % (inter / union))
with open(os.path.join(OUT, 'rig', 'validation.json'), 'w') as f:
    json.dump(rep, f, indent=2)
print('validation.json written; errors:', len(rep['errors']))
