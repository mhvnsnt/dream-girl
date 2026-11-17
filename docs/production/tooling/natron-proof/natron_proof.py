# -*- coding: utf-8 -*-
# natron_proof.py — V4 proof comp through Natron 2.5.0 (headless).
# Layer stack (same stack as the Blender template, Natron spelling):
#   Read BG plate -> Grade (morning) -> Merge(body card, over)
#   -> Grade (final) -> Write frame 1.
# Run: ~/workspace/tools/natron/natron-render.sh natron_proof.py
# Env: NPROOF_OUT (out dir), NPROOF_BG, NPROOF_BODY.
import os
import NatronEngine

OUT = os.environ.get("NPROOF_OUT",
                     os.path.expanduser("~/workspace/_dg-production-line-v4-20261114/natron-proof"))
BG = os.environ.get("NPROOF_BG",
                    os.path.expanduser("~/workspace/dream-girl/episodes/ep01/cut101-quezada-morning/cut101-v2/plates/bg-room-v2.png"))
BODY = os.environ.get("NPROOF_BODY",
                      os.path.join(OUT, "body-card-k1.png"))
os.makedirs(OUT, exist_ok=True)
logf = open(os.path.join(OUT, "natron_proof_log.txt"), "w")

def log(*a):
    s = " ".join(str(x) for x in a)
    logf.write(s + "\n"); logf.flush(); print(s)

log("NATRON_VERSION", NatronEngine.natron.getNatronVersionString())
try:
    bg = app.createNode("fr.inria.built-in.Read", 1)
    bg.getParam("filename").set(BG)
    log("READ_BG", BG)
    body = app.createNode("fr.inria.built-in.Read", 1)
    body.getParam("filename").set(BODY)
    log("READ_BODY", BODY)
    # Morning grade on the BG: multiply (4-dim colour param) warm.
    grade = app.createNode("net.sf.openfx.GradePlugin", 1)
    mult = grade.getParam("multiply")
    mult.setValue(1.04, 0)
    mult.setValue(1.02, 1)
    mult.setValue(0.98, 2)
    grade.connectInput(0, bg)
    log("GRADE_BG", "multiply 1.04/1.02/0.98")
    merge = app.createNode("net.sf.openfx.MergePlugin", 1)
    merge.getParam("operation").setValue("over")
    merge.connectInput(0, grade)
    merge.connectInput(1, body)
    log("MERGE", "over")
    final = app.createNode("net.sf.openfx.GradePlugin", 1)
    final.connectInput(0, merge)
    w = app.createNode("fr.inria.built-in.Write", 1)
    outpath = os.path.join(OUT, "natron-proof-frame1.png")
    w.getParam("filename").set(outpath)
    w.connectInput(0, final)
    log("RENDER", outpath)
    app.render(w, 1, 1)
    ok = os.path.exists(outpath) and os.path.getsize(outpath) > 0
    log("OUTPUT_EXISTS", ok, outpath,
        os.path.getsize(outpath) if os.path.exists(outpath) else -1)
    log("RESULT", "PASS" if ok else "FAIL")
except Exception as e:
    log("FAIL", e)
logf.close()
