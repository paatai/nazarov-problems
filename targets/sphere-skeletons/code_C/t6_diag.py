"""Diagnostic (floating point): for failed boxes, margin of the centre-optimised polygon at the centre and at the 8 corners
of the box (normalised cosine, poly.poly_margin).  usage: python3 t6_diag.py failed_lines.txt nmax"""
import sys, itertools
import numpy as np
from clib import best_chord, in_Ch
from cover3 import chord_verts, opt_poly
from poly import poly_margin

n = 0
for line in open(sys.argv[1]):
    s = line.split(); box = list(map(float, s[:6]))
    kx = (box[0] + box[1]) / 2; ky = (box[2] + box[3]) / 2; l = (box[4] + box[5]) / 2
    rho = np.exp(l); wc = complex(kx, ky) / rho ** 2
    mc, th, r = best_chord(wc, rho, nth=25, nr=25)
    best = (mc, chord_verts(th, r))
    for m in (1, 2):
        mm, v = opt_poly(wc, rho, th, r, m)
        if mm > best[0]:
            best = (mm, v)
    v = best[1]
    cm = []
    for cx, cy, cl in itertools.product(box[0:2], box[2:4], box[4:6]):
        rr = np.exp(cl); w = complex(cx, cy) / rr ** 2
        cm.append(poly_margin(v, w, rr, 1500) if in_Ch(w, rr) else np.nan)
    print(f"box k=({box[0]:.4f},{box[1]:.4f})x({box[2]:.4f},{box[3]:.4f}) l=({box[4]:.3f},{box[5]:.3f}) centre {best[0]:.4f} "
          f"corners min {np.nanmin(cm):.4f} max {np.nanmax(cm):.4f}  m={len(v) - 2}", flush=True)
    n += 1
    if n >= int(sys.argv[2]):
        break
