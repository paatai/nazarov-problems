"""Extend the exact log I_1 computation (DP only, no reduction bound) to larger L, to confirm the quadratic
growth log I_1 ~ c L^2 continues.  Prints L, q, D/Delta = 3^L, exact log I_1, and log I_1 / L^2."""
import sys
import numpy as np
from itau import log_itau

ALPHA = (np.sqrt(5.0) - 1.0) / 2.0


def choose_m(i):
    m = 1
    while (3.0 ** i) * ALPHA ** (m + 1) >= 1.0:
        m += 1
    return m


def fib(m):
    F = [1, 2]
    while len(F) < m:
        F.append(F[-1] + F[-2])
    return F[m - 1]


def configuration(L):
    pts = [0.0 + 0.0j]
    for i in range(1, L + 1):
        a = np.arange(fib(choose_m(i)))
        pts.extend((3.0 ** i) * np.exp(2j * np.pi * a * ALPHA))
    pts.append(3.0 ** (L + 1) + 0.0j)
    return np.array(pts)


if __name__ == "__main__":
    for L in [int(x) for x in sys.argv[1:]] or [10]:
        y = configuration(L)
        q = len(y) - 1
        li = log_itau(y)
        print("L=%2d  q=%7d  D/Delta=3^L=%d  exact log I_1 = %.4f  log I_1 / L^2 = %.4f  logI_1/(L log3)=%.3f"
              % (L, q, 3 ** L, li, li / L ** 2, li / (L * np.log(3.0))), flush=True)
