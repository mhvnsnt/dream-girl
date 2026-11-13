# Build the CUT 000B v1 satsuei graph in Natron 2.5.0 and save it as .ntp.
# Run: ./run-natron.sh -b -t build-graph.py < /dev/null
# (Natron segfaults on interpreter exit AFTER the script finishes; the saved
# .ntp is complete before that. Render separately with run-renderer.sh.)
#
# LESSONS BAKED IN (proven by diag1/diag2 renders 2026-11-12):
# - 2D params (Double2D/Int2D) are set PER DIMENSION: setValue(v, dim).
#   setValue(x, y) does NOT set x,y -- it sets dim y to x. V() handles this.
# - Natron Merge: input 0 = B (background), input 1 = A (foreground).
# - Transform "center" defaults to the input RoD center -- do NOT set it;
#   small inputs (444px FX) must ALSO be translated so their center lands
#   on the canvas center (640,640) after scaling, or they sit bottom-left.
# - app.addFormat() is a NO-OP in background mode: no custom project format.
#   Project stays HD; the WRITE node carries formatType='fixed' 1280x1280.
# - Plate must scale 1.25x (not 1.1111x) or its top 64px stay empty after Crop.
#
# Graph (72f @ 24fps, 1280x1280, 3 x 24f hero shots):
#   f1-24  Quezada Q-08 FULL POINT HERO  + SH-10 shimmer
#   f25-48 Ozzie   O-06 WILD LAUGH PEAK  + SH-11 shimmer
#   f49-72 Montray M-07 EGGPLANT         + SL-01..12 speed lines (loop, ones)
# Layers (spec recipe: BG plate -> character -> FX -> light grade -> grain):
#   BG: pinkwash plate, Transform cover 1.25x + Crop, Saturation 0.45
#       (B&W-manga pull, pink kept), Grade gamma 1.05
#   PANEL: white Constant border (scale 0.95) -> character key panel (push-in
#       0.88 -> 0.92 per shot), both over BG
#   FX: SH/SL stills -> Keyer (pale pink-white screen out) -> Transform
#       (scale + translate to canvas center) -> Switch per shot
#       -> Merge-over (animated mix, fade in/out per shot)
#   GLOW: blurred copy of the keyed FX (CImgBlur 25) -> MergeScreen mix 0.4
#   FINISH: final Grade (mix 1.0 shots 1-2, mix 0.0 shot 3 -- the pink
#       speed-lines panel is the borderline-safety window: NOT re-graded)
#       + SeGrain 0.06 + Crop 1280x1280 -> Write PNG sequence (fixed 1280)
import NatronEngine

W = '/home/hatch/workspace/_anime-studio-stack-20261112/satsuei'
IN = W + '/inputs'
LOG = open(W + '/build-log.txt', 'w')

def log(msg):
    LOG.write(msg + '\n')
    print(msg, flush=True)

def node(app, pid, label):
    n = app.createNode(pid)
    try:
        n.setLabel(label)
    except Exception:
        pass
    log('created %s [%s]' % (label, pid))
    return n

def V(n, name, *vals):
    """Set a value param. 2D params are set PER DIMENSION (Natron API quirk:
    setValue(value, dim) -- setValue(x, y) would set dim y to x)."""
    try:
        p = n.getParam(name)
        if p is None:
            log('  MISSING param %s' % name)
            return
        cls = type(p).__name__
        if cls in ('Double2DParam', 'Int2DParam'):
            assert len(vals) == 2, '2D param %s needs 2 values' % name
            p.setValue(vals[0], 0)
            p.setValue(vals[1], 1)
        elif cls == 'ColorParam':
            log('  V() called on ColorParam %s -- use VC()' % name)
            return
        else:
            p.setValue(*vals)
    except Exception as e:
        log('  SET-FAIL %s=%r: %r' % (name, vals, e))

def VC(n, name, *vals):
    """Set a ColorParam per-dimension: setValue(value, dim)."""
    try:
        p = n.getParam(name)
        if p is None:
            log('  MISSING color param %s' % name)
            return
        for i, v in enumerate(vals):
            p.setValue(v, i)
        log('  color %s = %s (readback dim0=%r)' % (name, vals, p.getValue()))
    except Exception as e:
        log('  COLOR-FAIL %s=%r: %r' % (name, vals, e))

def C(n, name, val):
    """Set a choice/string param."""
    try:
        p = n.getParam(name)
        if p is None:
            log('  MISSING choice %s' % name)
            return
        try:
            p.set(val)
        except Exception:
            p.setValue(val)
        log('  choice %s = %s' % (name, val))
    except Exception as e:
        log('  CHOICE-FAIL %s=%r: %r' % (name, val, e))

def K(n, name, keys):
    """Animate a param. keys = [(frame, v)] or [(frame, x, y)]."""
    try:
        p = n.getParam(name)
        if p is None:
            log('  MISSING anim param %s' % name)
            return
        for k in keys:
            f = k[0]
            if len(k) == 2:
                p.setValueAtTime(k[1], f)
            elif len(k) == 3:
                p.setValueAtTime(k[1], f, 0)
                p.setValueAtTime(k[2], f, 1)
        log('  keyed %s: %s' % (name, keys))
    except Exception as e:
        log('  KEY-FAIL %s: %r' % (name, e))

app = NatronEngine.natron.getInstance(0)

# --- project: frames 1-72 @ 24fps (format stays HD; Write node fixes 1280) --
try:
    fr = app.getProjectParam('frameRange')
    fr.setValue(1, 0)
    fr.setValue(72, 1)
    log('frameRange 1-72')
except Exception as e:
    log('frameRange failed: %r' % e)

# --- BG plate ---------------------------------------------------------------
readBG = app.createReader(IN + '/plates/pinkwash.png')
tBG = node(app, 'net.sf.openfx.TransformPlugin', 'BG_cover')
V(tBG, 'scale', 1.25, 1.25)   # 2048x1152 -> 2560x1440, covers 1280x1280
tBG.connectInput(0, readBG)
cropBG = node(app, 'net.sf.openfx.CropPlugin', 'BG_crop1280')
V(cropBG, 'bottomLeft', 0, 0)
V(cropBG, 'size', 1280, 1280)
V(cropBG, 'reformat', True)
cropBG.connectInput(0, tBG)
satBG = node(app, 'net.sf.openfx.SaturationPlugin', 'BG_desat_manga')
V(satBG, 'saturation', 0.45)
satBG.connectInput(0, cropBG)
gradeBG = node(app, 'net.sf.openfx.GradePlugin', 'BG_grade')
VC(gradeBG, 'gamma', 1.05, 1.05, 1.05)
gradeBG.connectInput(0, satBG)

# --- manga panel border (white Constant, 0.95x) ------------------------------
constB = node(app, 'net.sf.openfx.ConstantPlugin', 'PanelBorder_white')
VC(constB, 'color', 1, 1, 1, 1)
V(constB, 'size', 1280, 1280)
V(constB, 'bottomLeft', 0, 0)
tBord = node(app, 'net.sf.openfx.TransformPlugin', 'Border_scale095')
V(tBord, 'scale', 0.95, 0.95)
tBord.connectInput(0, constB)
# Merge: input 0 = B (background), input 1 = A (foreground)
mergeBord = node(app, 'net.sf.openfx.MergePlugin', 'Merge_BG_Border')
C(mergeBord, 'operation', 'over')
mergeBord.connectInput(0, gradeBG)   # B = plate
mergeBord.connectInput(1, tBord)     # A = border

# --- character panel (3 keys, switched per shot, slow push-in) -------------
readK1 = app.createReader(IN + '/char/key-01.png')
readK2 = app.createReader(IN + '/char/key-02.png')
readK3 = app.createReader(IN + '/char/key-03.png')
swChar = node(app, 'net.sf.openfx.switchPlugin', 'Switch_Char')
swChar.connectInput(0, readK1)
swChar.connectInput(1, readK2)
swChar.connectInput(2, readK3)
K(swChar, 'which', [(1, 0), (24, 0), (25, 1), (48, 1), (49, 2), (72, 2)])
tPanel = node(app, 'net.sf.openfx.TransformPlugin', 'Panel_pushin')
K(tPanel, 'scale', [(1, 0.88, 0.88), (24, 0.92, 0.92),
                    (25, 0.88, 0.88), (48, 0.92, 0.92),
                    (49, 0.88, 0.88), (72, 0.92, 0.92)])
tPanel.connectInput(0, swChar)
mergePanel = node(app, 'net.sf.openfx.MergePlugin', 'Merge_Panel')
C(mergePanel, 'operation', 'over')
mergePanel.connectInput(0, mergeBord)  # B = plate + border
mergePanel.connectInput(1, tPanel)     # A = panel

# --- FX: key out the pale bg, scale + translate to canvas center -----------
def make_keyer(label, src):
    # ChromaKeyer is the working keyer. The openfx-misc Keyer node is a
    # no-op in this build (proven: all modes + show settings pass the pale
    # image through ~98% opaque inside its bbox). ChromaKeyer with the
    # pale-pink key color keys the bg clean (SL: 91.6% transparent inside
    # bbox, transparent RGB 0, opaque RGB = the black lines).
    key = node(app, 'net.sf.openfx.ChromaKeyerPlugin', 'Key_' + label)
    VC(key, 'keyColor', 0.98, 0.92, 0.92)
    key.connectInput(0, src)
    return key

def keyed_fx(reader, label, scale, tx, ty):
    # Single key before the Transform. The Transform preserves a working
    # key's matte (proven with ChromaKeyer: SL 3.3x -> 95.2% transparent
    # inside bbox, transp RGB 0; SH 2.5x -> figures kept, bg transparent).
    # The earlier "Transform destroys alpha" finding was the broken Keyer.
    key = make_keyer(label, reader)
    t = node(app, 'net.sf.openfx.TransformPlugin', 'FXscale_' + label)
    V(t, 'scale', scale, scale)
    V(t, 'translate', tx, ty)   # move input-center onto canvas center (640,640)
    t.connectInput(0, key)
    return t

readSH10 = app.createReader(IN + '/fx/SH-10.png')
readSH11 = app.createReader(IN + '/fx/SH-11.png')
# SH cells 444x444, center (222,222): translate (418,418), scale 3.1 -> 1376px
fxSH10 = keyed_fx(readSH10, 'SH10', 2.5, 418, 418)
fxSH11 = keyed_fx(readSH11, 'SH11', 2.5, 418, 418)

readSL = app.createReader(IN + '/fx/SL-%02d.png')
V(readSL, 'firstFrame', 1)
V(readSL, 'lastFrame', 12)
V(readSL, 'timeOffset', -48)
C(readSL, 'before', 'Loop')
C(readSL, 'after', 'Loop')
cropSL = node(app, 'net.sf.openfx.CropPlugin', 'SL_cropBorder')
V(cropSL, 'bottomLeft', 12, 12)
V(cropSL, 'size', 394, 390)
V(cropSL, 'reformat', True)
cropSL.connectInput(0, readSL)
# cropped SL RoD 12..406 x 12..402, center (209,207): translate (431,433), scale 3.3
fxSL = keyed_fx(cropSL, 'SL', 3.3, 431, 433)

swFX = node(app, 'net.sf.openfx.switchPlugin', 'Switch_FX')
swFX.connectInput(0, fxSH10)
swFX.connectInput(1, fxSH11)
swFX.connectInput(2, fxSL)
K(swFX, 'which', [(1, 0), (24, 0), (25, 1), (48, 1), (49, 2), (72, 2)])

# glow: blurred copy of the keyed FX, screened over the keyed FX
blurFX = node(app, 'net.sf.cimg.CImgBlur', 'FX_glowBlur')
V(blurFX, 'size', 25, 25)
V(blurFX, 'expandRoD', True)
V(blurFX, 'premult', True)  # blur premultiplied: transparent bg pixels are
# black RGB, so the blur cannot smear the keyed-out pale-pink bg into a veil
# (the veil that washed shot 3 out: f54 center luma std 35.9 vs f49 85.1)
blurFX.connectInput(0, swFX)
mergeGlow = node(app, 'net.sf.openfx.MergeScreen', 'Merge_FXglow')
V(mergeGlow, 'mix', 0.25)
mergeGlow.connectInput(0, swFX)     # B = keyed FX
mergeGlow.connectInput(1, blurFX)   # A = blurred FX, screened over
mergeFX = node(app, 'net.sf.openfx.MergePlugin', 'Merge_FX_over')
C(mergeFX, 'operation', 'over')
mergeFX.connectInput(0, mergePanel)  # B = plate + panel
mergeFX.connectInput(1, mergeGlow)   # A = FX + glow
K(mergeFX, 'mix', [(1, 0), (6, 0.4), (18, 0.4), (24, 0),
                   (25, 0), (30, 0.4), (42, 0.4), (48, 0),
                   (49, 0), (54, 0.75), (66, 0.75), (72, 0)])

# --- finish: grade (NOT on shot 3 -- pink speed-lines safety window) -------
gradeFin = node(app, 'net.sf.openfx.GradePlugin', 'Finish_grade')
VC(gradeFin, 'gamma', 1.02, 1.02, 1.02)
K(gradeFin, 'mix', [(1, 1), (48, 1), (49, 0), (72, 0)])
gradeFin.connectInput(0, mergeFX)
grain = node(app, 'net.sf.openfx.SeGrain', 'Finish_grain')
V(grain, 'grainIntensityRed', 0.06)
V(grain, 'grainIntensityGreen', 0.06)
V(grain, 'grainIntensityBlue', 0.06)
grain.connectInput(0, gradeFin)
cropFin = node(app, 'net.sf.openfx.CropPlugin', 'Finish_crop1280')
V(cropFin, 'bottomLeft', 0, 0)
V(cropFin, 'size', 1280, 1280)
V(cropFin, 'reformat', True)
cropFin.connectInput(0, grain)

# --- FIXUP: Natron auto-ADDS a centering translate to Transform nodes when
# they are connected (compensation relative to the HD project center 960,540).
# It stacks on top of any translate set before connecting (proven in the v1
# .ntp: FXscale_SH10 stored (-1131.8,-249.8) = my (418,418) + auto (-1549.8,
# -667.8), throwing the FX fully off-canvas -- the f6/f30/f54 test frames had
# NO visible FX at all; the f6-f1 diff I first read as "FX contribution" was
# just the panel push-in). So translate is set HERE, after every connection,
# and verified in the saved .ntp before rendering. ---
V(tBG, 'translate', 0, 0)
V(tBord, 'translate', 0, 0)
V(tPanel, 'translate', 0, 0)
V(fxSH10, 'translate', 418, 418)
V(fxSH11, 'translate', 418, 418)
V(fxSL, 'translate', 431, 433)
log('translate fixup applied (post-connect)')

# --- write: FIXED 1280x1280 (project format stays HD; this governs output) --
writer = app.createWriter(W + '/proof/cut000b-v1-satsuei-%04d.png')
C(writer, 'formatType', 'fixed')
V(writer, 'NatronParamFormatSize', 1280, 1280)
V(writer, 'NatronParamFormatPar', 1.0)
V(writer, 'firstFrame', 1)
V(writer, 'lastFrame', 72)
try:
    writer.getParam('overwrite').setValue(True)
except Exception as e:
    log('overwrite set failed: %r' % e)
writer.connectInput(0, cropFin)

app.saveProjectAs(W + '/graphs/cut000b-satsuei-v1.ntp')
log('SAVED graphs/cut000b-satsuei-v1.ntp')
LOG.close()
print('BUILD-DONE')
