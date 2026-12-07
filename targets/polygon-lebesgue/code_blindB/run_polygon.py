"""Polygons with several irrational sides (no two parallel): evidence for the general decomposition
L = int|Dtilde| + sum_{irrational sides} ||beta_Gamma||_1 + small, and for non-interaction of different slopes."""
import sys, time
import numpy as np
from polykernel import ConvexPolygon, analyse

phi = (1 + 5 ** 0.5) / 2
r2 = 2 ** 0.5
which = sys.argv[1] if len(sys.argv) > 1 else "tri2"
lams = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [16, 32, 64, 128, 256, 512]
if which == "tri2":       # slopes 0, phi, -sqrt2
    x2 = r2 / (phi + r2)
    poly = ConvexPolygon([(0, 0), (1, 0), (x2, phi * x2)])
elif which == "quad4":    # slopes -1/phi, 1+sqrt2, (irrational), phi
    P1 = np.array([1.0, -1 / phi])
    P2 = P1 + 0.5 * np.array([1.0, 1 + r2])
    P3 = np.array([0.6, 0.6 * phi])
    poly = ConvexPolygon([(0, 0), tuple(P1), tuple(P2), tuple(P3)])
else:
    raise SystemExit("unknown polygon")
print(which, "vertices:", np.round(poly.v, 6).tolist())
print("slopes:", [round(sd[0], 6) for sd in poly.sides()], "eps:", [sd[4] for sd in poly.sides()])
print(" lam     L      intDt   intR  intR/log  sep.defect  interact.defect  total=L-Dt-sum||beta_irr||  total/log  grid")
for lam in lams:
    t0 = time.time()
    out = analyse(poly, lam, over=4)
    lg = np.log(lam)
    irr = [i for i, a in enumerate(out["alphas"]) if abs(a) > 1e-12]   # here: every non-horizontal side is irrational
    sum_beta_all = sum(out["beta_l1"])
    sum_beta_irr = sum(out["beta_l1"][i] for i in irr)
    sep = out["DtB"] - out["Dt"] - out["Bsum"]
    inter = out["Bsum"] - sum_beta_all
    total = out["L"] - out["Dt"] - sum_beta_irr
    print(f"{lam:5d} {out['L']:8.4f} {out['Dt']:8.4f} {out['R']:7.4f} {out['R']/lg:7.4f} {sep:10.4f} {inter:12.4f} "
          f"{total:14.4f} {total/lg:12.4f}   {out['grid']} ({time.time()-t0:.0f}s)", flush=True)
    print("       ||beta_G||_1 per side:", [round(b, 4) for b in out["beta_l1"]],
          " 2d check:", [round(b, 4) for b in out["B_each_2d"]], flush=True)
