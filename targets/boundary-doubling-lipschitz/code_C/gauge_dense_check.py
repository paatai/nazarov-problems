"""Dense re-evaluation of tau_g for the optimized P1 gauges of gauge_sector.py (constructor_C.md, section 6).

The optimizer controls tau_g at 10 sample points per triangle; here tau_g is evaluated on a barycentric grid of order 16
(153 points per triangle) for the same optimized g, to check that the maximum over each triangle is not missed.

Run:  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -B gauge_dense_check.py > output_gauge_dense.txt
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gauge_sector as gs  # noqa: E402
import spiral_pencil_fem as spf  # noqa: E402


def bary_grid(m):
    pts = [(i / m, j / m, 1 - (i + j) / m) for i in range(m + 1) for j in range(m + 1 - i)]
    return np.array(pts)


if __name__ == "__main__":
    print("Dense check of tau_g for optimized gauges (constructor_C.md, section 6)\n")
    P1 = lambda x: 0.3 + 0.5 * np.cos(2 * x)
    P5 = lambda x: 1.0 + 0.3 * np.cos(2 * x)
    Bd = bary_grid(16)
    for name, psi, beta, n in [("P1: psi=0.3+0.5cos(2x)", P1, 1.1, 32), ("P1: psi=0.3+0.5cos(2x)", P1, 1.2, 32),
                               ("P5: psi=1+0.3cos(2x)", P5, 1.4, 32)]:
        try:
            z, tri, bmask = spf.spiral_mesh(psi, beta, n)
        except ValueError as err:
            print(f"=== {name}: beta={beta}, mesh n={n}: skipped ({err})")
            continue
        g, hist = gs.optimize_gauge(z, tri, beta)
        area, gr, lam2, Xe, x2 = gs.geometry(z, tri, B=Bd)
        gv = np.einsum("ei,eid->ed", g[tri], gr)
        t2 = gs.tau2(gv, beta, lam2, Xe, x2)[0]
        t_sample = hist[-1][1]
        t_dense = np.sqrt(t2.max())
        e, q = np.unravel_index(np.argmax(t2), t2.shape)
        zq = np.einsum("k,kd->d", Bd[q], z[tri[e]])
        print(f"=== {name}: beta={beta}, mesh n={n}: max tau at 10 sample points/triangle = {t_sample:.4f}; "
              f"on 153 points/triangle = {t_dense:.4f} (at |z| = {np.hypot(*zq):.3f}, boundary triangle: "
              f"{bool(bmask[tri[e]].any())})")
