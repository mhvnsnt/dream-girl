#!/usr/bin/env python3
"""Build DG_QUEZADA_PUPPET_V001.fla - Quezada FRONT-view puppet rig as real XFL.
Follows the Gumball FLA production standard (gumball-dissection.md):
pose library + single-frame/firstFrame addressing, label tracks, pivots at joints,
one thing per piece, draw order explicit, dreads in front, in-file NOTES layers.
Stage 1920x1280 @ 24fps, white void background.
Pieces: front/ manifest (verified assembly IoU 0.9609 vs reassembly, no-FX).
HEAD_BASE: eye-anchored placement (scale 0.248 at (543,1)) - manifest entry was stale.
Output: rig/DG_QUEZADA_PUPPET_V001.fla (XFL zip).
"""
import json, os, shutil, uuid, zipfile, zlib
from PIL import Image

PIECES_DIR = '/home/hatch/workspace/_guys-rigs-recut-20261111/rebuild/pieces/front'
OUT = '/home/hatch/workspace/_adobe-animate-wirein-20261112/rig'
XFL_NS = 'http://ns.adobe.com/xfl/2008/'
STAGE_W, STAGE_H, FPS = 1920, 1280, 24
HB_SCALE, HB_X, HB_Y = 0.248, 543, 1

man = json.load(open(os.path.join(PIECES_DIR, 'manifest.json')))
man.pop('_meta', None)

def tw(px):
    return int(round(px * 20))

def item_id(name):
    return str(uuid.UUID(bytes=uuid.uuid5(uuid.NAMESPACE_URL, 'dg-queza-fla:' + name).bytes))

PIECES = {}
for name, e in man.items():
    if name == 'DG_QUEZADA_FRONT_EYES_BLINK_CYCLE':
        continue
    PIECES[name] = {'file': name + '.png', 'x': e['sheet_x'], 'y': e['sheet_y'], 'scale': 1.0}
PIECES['DG_QUEZADA_FRONT_HEAD_BASE'] = {'file': 'DG_QUEZADA_FRONT_HEAD_BASE.png',
                                          'x': HB_X, 'y': HB_Y, 'scale': HB_SCALE}

EYES_L = ['OPEN', 'HALF', 'CLOSED', 'HAPPY']
EYES_R = ['OPEN', 'HALF', 'CLOSED', 'HAPPY']
MOUTHS = [('REST', 'REST'), ('BMP', 'B/M/P'), ('NS', 'N/S'), ('FV', 'F/V'),
          ('O1', 'O'), ('O2', 'O'), ('UW', 'U/W'), ('L', 'L'), ('A', 'A'), ('SMILE', 'SMILE')]

PIVOTS = {
    'DG_QUEZADA_HEADCOMP': (678, 270),
    'DG_QUEZADA_FRONT_TORSO': (675, 562),
    'DG_QUEZADA_FRONT_ARM_UPPER_R': (520, 380),
    'DG_QUEZADA_FRONT_ARM_FORE_R': (525, 255),
    'DG_QUEZADA_FRONT_HAND_R': (500, 120),
    'DG_QUEZADA_FRONT_ARM_UPPER_L': (830, 380),
    'DG_QUEZADA_FRONT_ARM_FORE_L': (820, 562),
    'DG_QUEZADA_FRONT_HAND_L': (815, 715),
    'DG_QUEZADA_FRONT_LEG_THIGH_L': (580, 780),
    'DG_QUEZADA_FRONT_LEG_THIGH_R': (770, 780),
    'DG_QUEZADA_FRONT_LEG_SHIN_L': (575, 1000),
    'DG_QUEZADA_FRONT_LEG_SHIN_R': (790, 1000),
    'DG_QUEZADA_FRONT_BOOT_L': (550, 1120),
    'DG_QUEZADA_FRONT_BOOT_R': (810, 1120),
}

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def matrix(a=1.0, d=1.0, tx=0, ty=0, b=0.0, c=0.0):
    return ('<matrix><Matrix a="%s" b="%s" c="%s" d="%s" tx="%s" ty="%s"/></matrix>'
            % ('%g' % a, '%g' % b, '%g' % c, '%g' % d, '%g' % tx, '%g' % ty))

def tpoint(x, y):
    return '<transformationPoint><Point x="%s" y="%s"/></transformationPoint>' % ('%g' % x, '%g' % y)

def bitmap_instance(media_name, scale=1.0):
    return ('<DOMBitmapInstance libraryItemName="media/%s" symbolType="graphic">%s%s</DOMBitmapInstance>'
            % (esc(media_name), matrix(a=scale, d=scale), tpoint(0, 0)))

def symbol_instance(lib_name, loop='loop', first_frame=None, tx=0, ty=0, tp=(0, 0)):
    ff = (' firstFrame="%d"' % first_frame) if first_frame is not None else ''
    return ('<DOMSymbolInstance libraryItemName="%s" symbolType="graphic" loop="%s"%s>%s%s</DOMSymbolInstance>'
            % (esc(lib_name), loop, ff, matrix(tx=tx, ty=ty), tpoint(tp[0], tp[1])))

def layer(name, frames_xml, color='#000000', locked=False, layer_type=None):
    attrs = ' name="%s" color="%s" autoNamed="false"' % (esc(name), color)
    if locked:
        attrs += ' locked="true"'
    if layer_type:
        attrs += ' layerType="%s"' % layer_type
    return '<DOMLayer%s><frames>%s</frames></DOMLayer>' % (attrs, frames_xml)

def frame(index, elements, duration=1, name=None, key_mode='9728'):
    nm = (' name="%s"' % esc(name)) if name else ''
    return ('<DOMFrame index="%d" duration="%d" keyMode="%s"%s><elements>%s</elements></DOMFrame>'
            % (index, duration, key_mode, nm, elements))

def symbol_doc(name, layers_xml, symbol_type='graphic'):
    return ('<DOMSymbolItem xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="%s" name="%s" '
            'itemID="%s" symbolType="%s" lastModified="1794528000"><timeline><DOMTimeline name="%s">'
            '<layers>%s</layers></DOMTimeline></timeline></DOMSymbolItem>'
            % (XFL_NS, esc(name), item_id(name), symbol_type, esc(name), layers_xml))

def notes_frame(text):
    lines = ''.join('<DOMStaticText>%s</DOMStaticText>' % esc(l) for l in text.split('\n'))
    return frame(0, lines, duration=1)

if os.path.exists(OUT):
    shutil.rmtree(OUT)
xfl = os.path.join(OUT, 'DG_QUEZADA_PUPPET_V001')
os.makedirs(os.path.join(xfl, 'LIBRARY'))
os.makedirs(os.path.join(xfl, 'media'))
os.makedirs(os.path.join(xfl, 'bin'))
os.makedirs(os.path.join(xfl, 'META-INF'))

media_items = []
bin_names = {}
for name in sorted(PIECES):
    src = os.path.join(PIECES_DIR, PIECES[name]['file'])
    im = Image.open(src)
    w, h = im.size
    dst = os.path.join(xfl, 'media', PIECES[name]['file'])
    shutil.copyfile(src, dst)
    crc = zlib.crc32(open(src, 'rb').read()) & 0xffffffff
    bin_name = 'M 1 %d.dat' % crc
    shutil.copyfile(src, os.path.join(xfl, 'bin', bin_name))
    bin_names[name] = bin_name
    media_items.append((name, PIECES[name]['file'], w, h))

MASTER = 'DG_QUEZADA_PUPPET_V001'
HEADCOMP = 'DG_QUEZADA_HEADCOMP'
EYES_L_SYM, EYES_R_SYM, MOUTH_SYM = 'DG_QUEZADA_EYES_L', 'DG_QUEZADA_EYES_R', 'DG_QUEZADA_MOUTH'
symbols = {}

for name in sorted(PIECES):
    p = PIECES[name]
    layers = layer('art', frame(0, bitmap_instance(p['file'], scale=p['scale']), duration=1), color='#999999')
    symbols[name] = symbol_doc(name, layers)

def swap_lib(sym_name, variants, media_prefix):
    art_frames = ''
    label_frames = ''
    for i, (label, suffix) in enumerate(variants):
        png = media_prefix + suffix + '.png'
        art_frames += frame(i, bitmap_instance(png), duration=1)
        label_frames += frame(i, '', duration=1, name=label)
    layers = (layer('LABELS', label_frames, color='#FF0000', locked=True)
              + layer('art', art_frames, color='#999999'))
    return symbol_doc(sym_name, layers)

symbols[EYES_L_SYM] = swap_lib(EYES_L_SYM, [(v, v) for v in EYES_L], 'DG_QUEZADA_FRONT_EYES_L_')
symbols[EYES_R_SYM] = swap_lib(EYES_R_SYM, [(v, v) for v in EYES_R], 'DG_QUEZADA_FRONT_EYES_R_')
mouth_art, mouth_cat, mouth_ph = '', '', ''
for i, (suffix, phon) in enumerate(MOUTHS):
    cat = 'REST' if suffix == 'REST' else ('HOLD' if suffix == 'SMILE' else 'PHONEME')
    mouth_art += frame(i, bitmap_instance('DG_QUEZADA_FRONT_MOUTH_%s.png' % suffix), duration=1)
    mouth_cat += frame(i, '', duration=1, name=cat)
    mouth_ph += frame(i, '', duration=1, name=phon)
symbols[MOUTH_SYM] = symbol_doc(MOUTH_SYM,
    layer('LABEL_01', mouth_cat, color='#FF0000', locked=True)
    + layer('LABEL_02', mouth_ph, color='#00FF00', locked=True)
    + layer('art', mouth_art, color='#999999'))

def headcomp_place(piece):
    p = PIECES[piece]
    return symbol_instance(piece, loop='loop', tx=tw(p['x']), ty=tw(p['y']), tp=(0, 0))

hc_layers = ''
hc_layers += layer('BROW_L', frame(0, headcomp_place('DG_QUEZADA_FRONT_BROW_L')), color='#FFCC00')
hc_layers += layer('BROW_R', frame(0, headcomp_place('DG_QUEZADA_FRONT_BROW_R')), color='#FFCC00')
hc_layers += layer('EYES_L', frame(0, symbol_instance(EYES_L_SYM, loop='single frame', first_frame=0,
    tx=tw(PIECES['DG_QUEZADA_FRONT_EYES_L_OPEN']['x']), ty=tw(PIECES['DG_QUEZADA_FRONT_EYES_L_OPEN']['y']))), color='#00CCFF')
hc_layers += layer('EYES_R', frame(0, symbol_instance(EYES_R_SYM, loop='single frame', first_frame=0,
    tx=tw(PIECES['DG_QUEZADA_FRONT_EYES_R_OPEN']['x']), ty=tw(PIECES['DG_QUEZADA_FRONT_EYES_R_OPEN']['y']))), color='#00CCFF')
hc_layers += layer('MOUTH', frame(0, symbol_instance(MOUTH_SYM, loop='single frame', first_frame=0,
    tx=tw(PIECES['DG_QUEZADA_FRONT_MOUTH_REST']['x']), ty=tw(PIECES['DG_QUEZADA_FRONT_MOUTH_REST']['y']))), color='#FF6600')
hc_layers += layer('EAR_L', frame(0, headcomp_place('DG_QUEZADA_FRONT_EAR_L')), color='#999999')
hc_layers += layer('EAR_R', frame(0, headcomp_place('DG_QUEZADA_FRONT_EAR_R')), color='#999999')
hc_layers += layer('NECK_TATTOO', frame(0, headcomp_place('DG_QUEZADA_FRONT_NECK_TATTOO')), color='#999999')
hc_layers += layer('HEAD_BASE', frame(0, symbol_instance('DG_QUEZADA_FRONT_HEAD_BASE', loop='loop',
    tx=tw(HB_X), ty=tw(HB_Y), tp=(tw(678), tw(270)))), color='#999999')
hc_layers += layer('NOTES', notes_frame(
    'DG QUEZADA HEADCOMP v001 - FRONT view.\n'
    'LIKENESS LOCK: septum ring, cheek crack mark under left eye, full neck tattoo w/ eye symbol at throat,\n'
    'thick dreads w/ metal rings, beaded bracelet locked, black tee w/ pink occult eye print.\n'
    'Eyes/mouth are swap libraries: single frame + firstFrame. Brows are single pieces in v1\n'
    '(5-variant expression brow swap set OWED - expression brows are normalized-frame pieces, not sheet-placed).\n'
    'HEAD_BASE placement is eye-anchored (scale 0.248 at 543,1) - manifest entry was stale (old 87x207 strip).\n'
    'Verified: figure assembly IoU 0.9609 vs front reassembly (no-FX).'), color='#6D0101', locked=True, layer_type='guide')
symbols[HEADCOMP] = symbol_doc(HEADCOMP, hc_layers)

def master_place(piece):
    p = PIECES[piece]
    tp = PIVOTS.get(piece, (0, 0))
    return symbol_instance(piece, loop='loop', tx=tw(p['x']), ty=tw(p['y']), tp=(tw(tp[0]), tw(tp[1])))

m_layers = ''
m_layers += layer('POSES_LABELS', frame(0, '', duration=1, name='DG_QUEZADA_FRONT_POINT'), color='#FF0000', locked=True)
m_layers += layer('HAIR_FRONT', frame(0, master_place('DG_QUEZADA_FRONT_HAIR_FRONT')), color='#000000')
m_layers += layer('HAIR_SIDE_L', frame(0, master_place('DG_QUEZADA_FRONT_HAIR_SIDE_L')), color='#000000')
m_layers += layer('HAIR_SIDE_R', frame(0, master_place('DG_QUEZADA_FRONT_HAIR_SIDE_R')), color='#000000')
m_layers += layer('HEADCOMP', frame(0, symbol_instance(HEADCOMP, loop='loop', tx=0, ty=0,
    tp=(tw(678), tw(270)))), color='#000000')
m_layers += layer('ARM_FORE_R', frame(0, master_place('DG_QUEZADA_FRONT_ARM_FORE_R')), color='#000000')
m_layers += layer('HAND_R', frame(0, master_place('DG_QUEZADA_FRONT_HAND_R')), color='#000000')
m_layers += layer('ARM_UPPER_R', frame(0, master_place('DG_QUEZADA_FRONT_ARM_UPPER_R')), color='#000000')
m_layers += layer('TORSO', frame(0, master_place('DG_QUEZADA_FRONT_TORSO')), color='#000000')
m_layers += layer('ARM_UPPER_L', frame(0, master_place('DG_QUEZADA_FRONT_ARM_UPPER_L')), color='#000000')
m_layers += layer('ARM_FORE_L', frame(0, master_place('DG_QUEZADA_FRONT_ARM_FORE_L')), color='#000000')
m_layers += layer('HAND_L', frame(0, master_place('DG_QUEZADA_FRONT_HAND_L')), color='#000000')
m_layers += layer('LEG_THIGH_L', frame(0, master_place('DG_QUEZADA_FRONT_LEG_THIGH_L')), color='#000000')
m_layers += layer('LEG_THIGH_R', frame(0, master_place('DG_QUEZADA_FRONT_LEG_THIGH_R')), color='#000000')
m_layers += layer('LEG_SHIN_L', frame(0, master_place('DG_QUEZADA_FRONT_LEG_SHIN_L')), color='#000000')
m_layers += layer('LEG_SHIN_R', frame(0, master_place('DG_QUEZADA_FRONT_LEG_SHIN_R')), color='#000000')
m_layers += layer('BOOT_L', frame(0, master_place('DG_QUEZADA_FRONT_BOOT_L')), color='#000000')
m_layers += layer('BOOT_R', frame(0, master_place('DG_QUEZADA_FRONT_BOOT_R')), color='#000000')
m_layers += layer('FX_STAND_BLUE', frame(0, master_place('DG_QUEZADA_FX_STAND_BLUE')), color='#0000FF')
m_layers += layer('FX_STAND_RED', frame(0, master_place('DG_QUEZADA_FX_STAND_RED')), color='#FF0000')
m_layers += layer('NOTES', notes_frame(
    'DG QUEZADA PUPPET V001 - FRONT view rig, XFL 2.1.\n'
    'Pose: FRONT_POINT (right arm raised, index finger up). One thing per piece; nothing baked in.\n'
    'Draw order: dreads > headcomp > arms > torso > legs > boots > guardians (behind).\n'
    'Pivots (transformationPoint) at joints, measured from the front manifest overlap points.\n'
    'Swap sets: EYES_L/R (OPEN/HALF/CLOSED/HAPPY), MOUTH (REST + 9 phoneme/hold variants).\n'
    'OWED: brow swap set (5 expression brows), TQ + BACK view rigs (v11 lane owns TQ),\n'
    'POUCH piece (no source anywhere), HIDE_NECK shape (neck covered by tattoo piece in v1).\n'
    'Built from front/ pieces (IoU 0.9609 vs reassembly).\n'
    'Animate-open verification needs Adobe Animate (blocked: no Linux build) - see tools/fla/README.md.'), color='#6D0101', locked=True, layer_type='guide')
symbols[MASTER] = symbol_doc(MASTER, m_layers)

for name, xml in symbols.items():
    with open(os.path.join(xfl, 'LIBRARY', name + '.xml'), 'w') as f:
        f.write(xml)

media_xml = ''.join(
    '<DOMBitmapItem name="media/%s" itemID="%s" useImportedJPEGData="false" compressionType="lossless" '
    'originalCompressionType="lossless" quality="50" href="media/%s" bitmapDataHRef="%s" '
    'frameRight="%d" frameBottom="%d"/>' % (esc(fn), item_id('media:' + fn), esc(fn), esc(bin_names[nm]), tw(w), tw(h))
    for (nm, fn, w, h) in media_items)
includes_xml = ''.join(
    '<Include href="LIBRARY/%s.xml" itemIcon="1" loadImmediate="false" itemID="%s" lastModified="1794528000"/>'
    % (esc(nm), item_id(nm)) for nm in sorted(symbols))
dom = ('<DOMDocument xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="%s" '
       'backgroundColor="#FFFFFF" width="%d" height="%d" frameRate="%d" currentTimeline="1" '
       'xflVersion="2.1" creatorInfo="Adobe Animate" majorVersion="22">'
       '<media>%s</media><symbols>%s</symbols>'
       '<timelines><DOMTimeline name="Scene 1" layerDepthEnabled="true"><layers>%s</layers></DOMTimeline></timelines>'
       '</DOMDocument>' % (XFL_NS, STAGE_W, STAGE_H, FPS, media_xml, includes_xml,
       layer('rig', frame(0, symbol_instance(MASTER, loop='loop', tx=0, ty=0, tp=(0, 0)), duration=1), color='#00FFFF')))
with open(os.path.join(xfl, 'DOMDocument.xml'), 'w') as f:
    f.write(dom)

with open(os.path.join(xfl, 'DG_QUEZADA_PUPPET_V001.xfl'), 'w') as f:
    f.write('PROXY-CS5')
with open(os.path.join(xfl, 'mimetype'), 'w') as f:
    f.write('application/vnd.adobe.flash.video')
with open(os.path.join(xfl, 'META-INF', 'metadata.xml'), 'w') as f:
    f.write('<metadata xmlns="http://ns.adobe.com/xfl/2008/"><DocumentMetadata/></metadata>')
with open(os.path.join(xfl, 'PublishSettings.xml'), 'w') as f:
    f.write('<PublishSettings/>')
with open(os.path.join(xfl, 'MobileSettings.xml'), 'w') as f:
    f.write('<MobileSettings/>')

fla_path = os.path.join(OUT, 'DG_QUEZADA_PUPPET_V001.fla')
with zipfile.ZipFile(fla_path, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(xfl):
        for fn in sorted(files):
            full = os.path.join(root, fn)
            arc = os.path.relpath(full, xfl)
            z.write(full, arc)
print('symbols:', len(symbols), 'media:', len(media_items))
print('fla:', fla_path, os.path.getsize(fla_path), 'bytes')
print('xfl dir:', xfl)
