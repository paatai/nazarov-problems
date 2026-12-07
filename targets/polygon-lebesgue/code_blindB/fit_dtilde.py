"""Least-squares fit int_Q |Dtilde_lambda| = a log^2 + b log + c for several polygons (evidence for Lemma A).
Only the continuous kernel is computed (cheap), on the same midpoint grids as polykernel.analyse."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import numpy as np
from polykernel import ConvexPolygon

phi = (1 + 5 ** 0.5) / 2
r2 = 2 ** 0.5
x2 = r2 / (phi + r2)
P1 = np.array([1.0, -1 / phi]); P2 = P1 + 0.5 * np.array([1.0, 1 + r2]); P3 = np.array([0.6, 0.6 * phi])
polys = {
    "W_phi (s=3)": ConvexPolygon([(0, 0), (1, 0), (1, phi)]),
    "tri2 (s=3)": ConvexPolygon([(0, 0), (1, 0), (x2, phi * x2)]),
    "quad4 (s=4)": ConvexPolygon([(0, 0), tuple(P1), tuple(P2), tuple(P3)]),
}


def int_dtilde(poly, lam, over=4, chunk=256):
    xs, ys = poly.v[:, 0] * lam, poly.v[:, 1] * lam
    Nt = 2 * int(np.ceil(over * (xs.max() - xs.min() + 1) / 2))
    Ns = 2 * int(np.ceil(over * (ys.max() - ys.min() + 1) / 2))
    t = (np.arange(Nt) + 0.5) / Nt - 0.5
    s_all = (np.arange(Ns) + 0.5) / Ns - 0.5
    tot = 0.0
    for k0 in range(0, Ns, chunk):
        TT, SS = np.meshgrid(t, s_all[k0:k0 + chunk])
        tot += np.abs(lam * lam * poly.F(lam * TT, lam * SS)).sum()
    return tot / (Nt * Ns)


lams = np.array([16, 32, 64, 128, 256, 512, 1024, 2048, 4096])
for name, poly in polys.items():
    vals = np.array([int_dtilde(poly, lam) for lam in lams])
    L = np.log(lams)
    A = np.vstack([L ** 2, L, np.ones_like(L)]).T
    coef = np.linalg.lstsq(A, vals, rcond=None)[0]
    s = 4 if "s=4" in name else 3
    print(f"{name}: values {np.round(vals, 4).tolist()}")
    print(f"   fit a={coef[0]:.5f} (theory 2s/pi^3={2*s/np.pi**3:.5f}), b={coef[1]:.4f}, c={coef[2]:.4f}")
    resid = vals - 2 * s / np.pi ** 3 * L ** 2
    print(f"   (value - 2s/pi^3 log^2)/log: {np.round(resid / L, 4).tolist()}", flush=True)
