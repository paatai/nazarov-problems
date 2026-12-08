"""Phase 2, sanity check [numerical]: |ell_K(theta) - ell_K(theta + pi/2)| at random theta (not interpolation nodes),
in 512-bit arithmetic, for the M=256 bodies of Thm 3. Every value must lie below the certified bound of Thm 3.
Usage: python crosscheck_random.py n_points delta1 delta2 ...
"""
import sys
import random
import numpy as np
from flint import arb, ctx

ctx.prec = 512
PI = arb.pi()
tol = arb(2) ** (-ctx.prec + 12)
random.seed(1)


def load(d):
    c = {}
    for ln in open(f"hp_gn_coeffs_d{d}_M256.txt"):
        p = ln.split()
        if len(p) == 2 and not ln.startswith("#"):
            c[int(p[0])] = arb(p[1])
    return c


def rho_d(c, phi):
    r, rp = arb(0), arb(0)
    for k, v in c.items():
        r += v * (k * phi).cos()
        rp -= k * v * (k * phi).sin()
    return r, rp


def end(c, cf, kk, tha, side):
    th = float(tha.mid())
    g = lambda p: float(np.cos(p * kk) @ cf) * np.cos(p - th) - 1
    lo, hi = th, th + side * np.pi / 2
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
    phi = arb((lo + hi) / 2)
    for _ in range(40):
        r, rp = rho_d(c, phi)
        st = (r * (phi - tha).cos() - 1) / (rp * (phi - tha).cos() - r * (phi - tha).sin())
        phi = (phi - st).mid()
        if abs(st) < tol:
            break
    return phi


def ell(c, cf, kk, th):
    a, b = end(c, cf, kk, th, -1), end(c, cf, kk, th, 1)
    assert 0 < float((th - a).mid()) < np.pi / 2 and 0 < float((b - th).mid()) < np.pi / 2
    return (th - a).tan() + (b - th).tan()


n = int(sys.argv[1])
for d in sys.argv[2:]:
    c = load(d)
    kk = np.array(sorted(c))
    cf = np.array([float(c[k].mid()) for k in kk])
    worst = 0.0
    for _ in range(n):
        th = arb(random.uniform(0, np.pi))
        worst = max(worst, abs(float((ell(c, cf, kk, th) - ell(c, cf, kk, th + PI / 2)).mid())))
    print(f"delta={d}, M=256: max over {n} random theta of |ell_K - ell_RK| = {worst:.3e}", flush=True)
