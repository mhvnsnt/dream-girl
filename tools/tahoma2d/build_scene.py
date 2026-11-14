#!/usr/bin/env python3
"""Build a Tahoma2D .tnz scene (format 71.1) for the Dream Girl proof.
Format reference: konkomaji/opentoonz-mcp otmcp/tnz.py (MIT License, Copyright 2026 konkomaji),
verified against OpenToonz v1.8.0 sources + tcomposer renders. Adapted for Tahoma2D 1.6.3.
The .tnz format is TOStream XML-like: NO <?xml ?> header (parser fails on it).
"""
import sys

INTERP = {"linear": "L", "constant": "C", "ease": "Ep", "speed": "S", "exp": "Exp"}

def _num(v):
    return f"{v:.6g}" if isinstance(v, float) else str(v)

def _q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def _param(tag, keys):
    keys = sorted(keys, key=lambda k: k[0])
    out = [f"<{tag}><default>{_num(keys[0][1])}</default><keyframes>"]
    prev = None
    for frame, value, interp, ease_in, ease_out in keys:
        code = INTERP.get(interp, "L")
        inner = ""
        if prev is not None:
            pc = INTERP.get(prev[2], "L")
            if pc == "L":
                inner = f"<prev>{_num(value)}</prev>"
            elif pc == "Ep":
                inner = f"<prev>{_num(value)} {_num(-abs(ease_in))}</prev>"
            elif pc == "S":
                inner = f"<prev>{_num(value)} -3 0</prev>"
        if code == "Ep":
            body = f"{frame} {_num(value)} {_num(ease_out)}"
        elif code == "S":
            body = f"{frame} {_num(value)} 3 0"
        else:
            body = f"{frame} {_num(value)}"
        out.append(f"<{code}>{inner}{body}</{code}>")
        prev = (frame, value, interp, ease_in, ease_out)
    out.append(f"</keyframes></{tag}>")
    return "".join(out)

def _stage_params(params):
    order = ["x", "y", "z", "so", "sx", "sy", "sc", "rot", "shx", "shy"]
    return "".join(_param(t, params[t]) for t in order if params.get(t))

def _output(name, frames, fps, output_path):
    return (f'<output name="{name}"><range>0 {frames - 1}</range><step>1</step><shrink>1</shrink>'
            f'<applyShrinkToViewer>0</applyShrinkToViewer><fps>{_num(float(fps))}</fps>'
            f'<path>{_q(output_path)}</path><bpp>32</bpp><multimedia>0</multimedia>'
            f'<threadsIndex>2</threadsIndex><maxTileSizeIndex>0</maxTileSizeIndex><subcameraPrev>0</subcameraPrev>'
            f'<stereoscopic>0 0.05</stereoscopic><resquality>0</resquality><fieldprevalence>0</fieldprevalence>'
            f'<gamma>1</gamma><timestretch>25 25</timestretch><formatsProperties></formatsProperties></output>')

def build(width, height, fps, frames, bg, dpi, levels, columns, camera_params, output_path):
    """levels: list of (name, path, dpi). columns: list of dict(level_idx, cells, name, visible, params)."""
    ids = iter(range(1, 100000))
    lx, ly = width / dpi, height / dpi
    cam = (f"<cameraSize>{_num(lx)} {_num(ly)}</cameraSize><cameraRes>{width} {height}</cameraRes>"
           f"<cameraXPrevalence>1</cameraXPrevalence><interestRect>0 0 -1 -1</interestRect>")
    x = [f'<tnz framecount="{frames}" version="71.1">',
         "<generator>Tahoma2D 1.6.3 (dream-girl wire-in)</generator>",
         "<properties>",
         f"<cameras><camera>{cam}</camera></cameras>",
         f"<outputs>{_output('main', frames, fps, output_path)}{_output('preview', frames, fps, output_path)}</outputs>",
         f"<bgColor>{' '.join(str(c) for c in bg)}</bgColor>",
         "<markers>6 0</markers><subsampling>1 1</subsampling>",
         f"<fieldguide>16 {_num(width / height)}</fieldguide>",
         "</properties>"]
    level_id = {}
    x.append("<levelSet><levels>")
    for i, (name, path, ldpi) in enumerate(levels):
        lid = next(ids)
        level_id[i] = lid
        x.append(f"<level id='{lid}'>{_q(name)}<info dpix=\"{ldpi:.6f}\" dpiy=\"{ldpi:.6f}\"/>"
                 f"<path>{_q(path)}</path></level>")
    x.append("</levels>")
    x.append('<folder name="Cast" type="default"><levels>')
    for i in range(len(levels)):
        x.append(f"<level id='{level_id[i]}'/>")
    x.append("</levels></folder></levelSet>")
    x.append("<xsheet><columns>")
    colfx_ids = []
    for ci, col in enumerate(columns):
        lid = level_id[col["level_idx"]]
        status = 0 if col.get("visible", True) else 3
        x.append(f"<levelColumn id='{next(ids)}'><status>{status}</status><cells>")
        cells = col["cells"]
        r = 0
        while r < len(cells):
            f = cells[r]
            if not f:
                r += 1
                continue
            n, inc = 1, 0
            if r + 1 < len(cells) and cells[r + 1]:
                inc = cells[r + 1] - f
                n = 2
                while r + n < len(cells) and cells[r + n] and cells[r + n] == f + n * inc:
                    n += 1
            x.append(f"<cell>{r} {n} <level id='{lid}'/> {f} {inc}</cell>")
            r += n
        fid = next(ids)
        colfx_ids.append(fid)
        x.append(f"</cells><fx><Toonz_columnFx id='{fid}'><params></params><ports></ports>"
                 f"<dagNodePos>{-200} {ci * 60}</dagNodePos><numberId>{ci + 1}</numberId>"
                 f"<fxId>{_q('')}</fxId><opened>1</opened></Toonz_columnFx></fx></levelColumn>")
    x.append("</columns>")
    x.append("<pegbars>")
    x.append('<pegbar id="Table"><parent id="None" handle="B" parentHandle="B"/><isOpened>0</isOpened>'
             '<center>0 0 0 0</center><status>0</status><nodePos>0 0</nodePos></pegbar>')
    x.append('<pegbar id="Camera1" activeboth="yes"><parent id="Table" handle="B" parentHandle="B"/>'
             f'<isOpened>0</isOpened><center>0 0 0 0</center><status>0</status>{_stage_params(camera_params)}'
             f'<nodePos>0 0</nodePos><camera>{cam}</camera></pegbar>')
    for ci, col in enumerate(columns):
        name = f"<name>{_q(col['name'])}</name>" if col.get("name") else ""
        x.append(f'<pegbar id="Col{ci + 1}"><parent id="Table" handle="B" parentHandle="B"/>{name}'
                 f'<isOpened>0</isOpened><center>0 0 0 0</center><status>0</status>'
                 f'{_stage_params(col.get("params", {}))}<nodePos>0 0</nodePos></pegbar>')
    x.append("</pegbars>")
    x.append("<fxnodes>")
    if colfx_ids:
        x.append("<terminal>" + "".join(f"<fxnode><Toonz_columnFx id='{i}'/></fxnode>" for i in colfx_ids)
                 + "</terminal>")
    xs = next(ids)
    x.append(f"<xsheet><Toonz_xsheetFx id='{xs}'><params></params><ports></ports><numberId>1</numberId>"
             f"<fxId>{_q('')}</fxId><opened>1</opened></Toonz_xsheetFx></xsheet>")
    x.append(f"<output><Toonz_outputFx id='{next(ids)}'><params></params><ports><source>"
             f"<Toonz_xsheetFx id='{xs}'/></source></ports><numberId>1</numberId>"
             f"<fxId>{_q('')}</fxId><opened>1</opened></Toonz_outputFx></output>")
    x.append("<grid_dimension>0</grid_dimension></fxnodes>")
    x.append("</xsheet></tnz>\n")
    return "\n".join(x)

if __name__ == "__main__":
    # Ozzie test: 12 drawings on twos = 24 frames @ 24fps, 1280x1280, diary-pink bg
    # Level path is ABSOLUTE for the proof (no project file needed for tcomposer).
    level_dir = sys.argv[1]          # dir holding ozzie_a.0001.png ... .0012.png
    out_tnz = sys.argv[2]            # where to write the .tnz
    out_path = sys.argv[3]           # tcomposer output path pattern, e.g. +outputs/out..png or /abs/path/out..png
    cells = []
    for d in range(1, 13):
        cells += [d, d]              # each drawing held 2 frames (on twos)
    scene = build(
        width=1280, height=1280, fps=24, frames=24,
        bg=(255, 220, 233, 255),     # diary pink #FFDCE9
        dpi=120.0,
        levels=[("ozzie_a", f"{level_dir}/ozzie_a..png", 120.0)],
        columns=[{"level_idx": 0, "cells": cells, "name": "ozzie_a", "visible": True, "params": {}}],
        camera_params={},
        output_path=out_path,
    )
    with open(out_tnz, "w") as f:
        f.write(scene)
    print(f"wrote {out_tnz} ({len(scene)} bytes), {len(cells)} frames, 12 drawings on twos")
