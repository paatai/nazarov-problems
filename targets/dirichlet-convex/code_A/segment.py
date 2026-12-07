"""Circular segment W_c = {x^2+y^2 <= 1, y >= -c} (0 < c < 1): one horizontal chord, two corners, one arc (class K of Theorem G).
L(lambda W_c) via lattice rows, Lt via Dt(xi) = int_y e(y xi2) sin(2 pi xi1 X(y))/(pi xi1) dy, y = lam sin p, Gauss-Legendre in p.
|D(-xi1, xi2)| = |D(xi1, xi2)| (symmetry in x), so xi1 in [0,1/2], xi2 in [-1/2,1/2].  Evidence only.
Usage: python3 segment.py osf lam_list c_list"""
import sys, time
import numpy as np
from lebesgue import lebesgue_rows


def rows_segment(lam, c):
    n = np.arange(int(np.ceil(-c * lam - 1e-12)), int(np.floor(lam + 1e-12)) + 1)
    X = np.sqrt(np.clip(lam * lam - n * n, 0.0, None))
    r = np.floor(X + 1e-12).astype(np.int64)
    return n, -r, r


def cont_segment(lam, c, osf=4):
    p0 = -np.arcsin(c); p1 = np.pi / 2
    nodes = int(1.6 * 2 * np.pi * lam * 0.75 * (p1 - p0) / 2) + 200
    p, w = np.polynomial.legendre.leggauss(nodes)
    p = p0 + (p + 1) * (p1 - p0) / 2; w = w * (p1 - p0) / 2
    M1 = int(osf * lam) + 8; M2 = int(osf * 2 * lam) + 8
    xi1 = (np.arange(M1) + 0.5) / (2 * M1)
    xi2 = (np.arange(M2) + 0.5) / M2 - 0.5
    A = np.exp(2j * np.pi * lam * np.outer(xi2, np.sin(p)))
    B = (w * lam * np.cos(p))[:, None] * np.sin(2 * np.pi * np.outer(lam * np.cos(p), xi1)) / (np.pi * xi1)[None, :]
    return np.abs(A @ B).mean()


if __name__ == "__main__":
    osf = float(sys.argv[1])
    lams = [float(v) for v in sys.argv[2].split(",")]
    cs = [float(v) for v in sys.argv[3].split(",")]
    print(f"# circular segment {{x^2+y^2<=1, y>=-c}}, osf={osf}")
    print("#   c      lam          L         Lt    L/Lt  L/sqrt(lam) Lt/sqrt(lam)  sec")
    for c in cs:
        for lam in lams:
            t = time.time()
            n, lo, hi = rows_segment(lam, c)
            L = lebesgue_rows(n, lo, hi, int(osf * (2 * hi.max() + 4)), int(osf * (len(n) + 4)), x1_half=True)
            Lt = cont_segment(lam, c, osf)
            print(f"{c:5.2f} {lam:8.2f} {L:10.4f} {Lt:10.4f} {L/Lt:7.4f} {L/np.sqrt(lam):9.4f} {Lt/np.sqrt(lam):9.4f} {time.time()-t:6.1f}", flush=True)
