#!/usr/bin/env python3
"""measure_quad.py — measure a flat surface's four corners in a plate image.

Finds the largest convex quadrilateral in the image (blur -> Canny ->
dilate -> contours -> approxPolyDP) and prints its corners in TL/TR/BR/BL
order. This is the MEASURED input to place_on_surface.py --corners:
the corners come from the pixels, not from a hand guess.

Method [PROVEN]: the document-scanner pipeline (page detection = four
corner correspondences; a flat page photographed with perspective means
a homography). Corner ordering by sum/difference: x+y smallest = TL,
x+y largest = BR, y-x smallest = TR, y-x largest = BL.

Usage: measure_quad.py IMAGE [--show OUT] [--top N]
  --top N: print the N largest quads (default 3) so the operator picks
  the right surface instead of trusting the largest blindly.
"""
import argparse

import cv2
import numpy as np


def order(pts):
    pts = pts.reshape(4, 2).astype(np.float32)
    s = pts.sum(axis=1)
    d = np.diff(pts, axis=1).flatten()
    return np.array([pts[np.argmin(s)], pts[np.argmin(d)],
                     pts[np.argmax(s)], pts[np.argmax(d)]],
                    dtype=np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--show", default=None)
    args = ap.parse_args()
    img = cv2.imread(args.image)
    if img is None:
        raise SystemExit(f"cannot read {args.image}")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(gray, 50, 150)
    edges = cv2.dilate(edges, None, iterations=1)
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST,
                                   cv2.CHAIN_APPROX_SIMPLE)
    quads = []
    for c in contours:
        area = cv2.contourArea(c)
        if area < 1000:
            continue
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        if len(approx) == 4 and cv2.isContourConvex(approx):
            quads.append((area, approx))
    quads.sort(key=lambda t: -t[0])
    print(f"{args.image} {img.shape[1]}x{img.shape[0]}")
    for i, (area, q) in enumerate(quads[:args.top]):
        o = order(q)
        print(f"quad {i} area {int(area)} corners TL TR BR BL:")
        for p in o:
            print(f"  {p[0]:.1f},{p[1]:.1f}")
    if args.show and quads:
        vis = img.copy()
        for i, (area, q) in enumerate(quads[:args.top]):
            cv2.drawContours(vis, [q], -1, (0, 0, 255), 3)
            o = order(q)
            for j, p in enumerate(o):
                cv2.circle(vis, tuple(p.astype(int)), 8, (255, 0, 0), -1)
                cv2.putText(vis, f"{i}.{j}", tuple((p + [10, -10]).astype(int)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
        cv2.imwrite(args.show, vis)
        print(f"annotated {args.show}")


if __name__ == "__main__":
    main()
