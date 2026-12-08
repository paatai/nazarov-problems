"""rho_n (zeros of p_n^{n/28} in I_n) for several n, the Prop. C lower bound, and the certified
count m(m-1) + 2m'(rho_n - 1) divided by n^2, compared with 1/4 + I(eta)/(14 pi) and 1/4 + c_0(1/28)."""
import sys
import numpy as np
from math import log, sqrt, pi, asin, sin
from legendre import pnm

theta1 = 0.0970632485134102
mu = 1 / 28
c0 = 0.00108207226169433


def Iint(lo, hi, N=400001):
    th = np.linspace(lo, hi, N)
    return np.trapezoid(np.sqrt(np.maximum(0, 1 - mu ** 2 / np.sin(th) ** 2)), th)


ns = [int(a) for a in sys.argv[1:]] or [1008, 2800, 5600, 11200]
for eta in [0.01, 0.001]:
    tha = asin(mu) + eta
    q = 1 - mu ** 2 / sin(tha) ** 2
    Ieta = Iint(tha, theta1)
    print(f"eta={eta}: I(eta)={Ieta:.6f}, 1/4+I/(14pi)={0.25 + Ieta / (14 * pi):.7f}, 1/4+c0={0.25 + c0:.7f}")
    for n in ns:
        m, mp_ = n // 2, n // 28
        hi = theta1 - n ** -0.5
        th = np.linspace(tha, hi, 30 * n)
        sg = pnm(n, mp_, th)[0]
        rho = int(np.sum(sg[:-1] * sg[1:] < 0))
        lower = n / pi * (Ieta - n ** -0.5) - 1 - log((1 + 1 / n) ** 2 / q) / (4 * pi)
        N = m * (m - 1) + 2 * mp_ * max(rho - 1, 0)
        print(f"  n={n:6d} rho_n={rho:5d} PropC lower={lower:9.2f}  count/n^2={N / n ** 2:.7f}"
              f"  excess over 1/4: {N / n ** 2 - 0.25:+.7f}")
