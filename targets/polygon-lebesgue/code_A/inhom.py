"""Inhomogeneous sums f(t) = sum_{M1<=m<=M2} {alpha m + theta} e(mt) (boundary terms of general polygons, NP Sec. 6).

Evidence only.  Compares ||f||_1 with (2/pi^3) log^2 N, N = M2 - M1, for several shifts theta and windows
[M1, M2] = [a*lam, b*lam] (including windows containing 0 and negative m).
"""
import sys
import numpy as np
import mpmath as mp
from ilam import l1_norm

C0 = 2 / np.pi ** 3


def frac_inhom(alpha, theta, M1, M2):
    m = np.arange(M1, M2 + 1, dtype=np.float64)
    a_hi = np.float64(alpha)
    a_lo = np.float64(mp.mpf(alpha) - mp.mpf(float(a_hi)))
    x = m * a_hi
    x = x - np.floor(x)
    x = x + m * a_lo + theta
    return x - np.floor(x)


def run(name, alpha, windows, thetas, lams, R=8):
    print("# %s  C0=2/pi^3=%.6f" % (name, C0))
    print("# %9s %6s %6s %8s %10s %10s %9s" % ("lam", "a", "b", "theta", "||f||_1", "C0log^2N", "diff"))
    for lam in lams:
        for (a, b) in windows:
            M1, M2 = int(np.ceil(a * lam)), int(np.floor(b * lam))
            N = M2 - M1
            for th in thetas:
                val = l1_norm(frac_inhom(alpha, th, M1, M2), R)
                pred = C0 * np.log(N) ** 2
                print("%11d %6.2f %6.2f %8.4f %10.4f %10.4f %9.4f" % (lam, a, b, th, val, pred, val - pred))
        sys.stdout.flush()


if __name__ == "__main__":
    mp.mp.dps = 40
    phi = (mp.sqrt(5) - 1) / 2
    windows = [(0.0, 1.0), (-1.0, 2.0), (0.5, 0.8)]
    thetas = [0.0, 0.3141, 0.7]
    lams = [3000, 30000, 300000, 1000000]
    run("golden", phi, windows, thetas, lams)
