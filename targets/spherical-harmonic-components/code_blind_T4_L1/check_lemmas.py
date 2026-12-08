"""Sanity check (floating point) of Lemma 1 (cap upper bound) and of the amplitude bound (2.1)
for P_n^m, m=n/2, and P_n^k, k=n/28."""
import numpy as np
from legendre_log import logP
from constants import Phi_mu
from certify import logmax

for n in [280, 1120]:
    nu = n + 0.5
    m, k = n // 2, n // 28
    for j in [m, k]:
        lM, tt = logmax(n, j)
        mu = np.sqrt(j * j - 0.25) / nu
        # Lemma 1: log Phat_j(theta) <= 0.5 log(sin tt/sin theta) - nu Phi_mu(theta)
        ths = np.linspace(0.02, tt * 0.999, 40)
        _, lp = logP(n, j, ths)
        bound = np.array([0.5 * np.log(np.sin(tt) / np.sin(t)) - nu * Phi_mu(t, mu) for t in ths])
        slack = bound - (lp - lM)
        # (2.1): at local maxima of |P| in the oscillatory zone, |Phat| >= A_j/nu
        th = np.linspace(tt + 0.01, np.pi / 2, 60000)
        _, l2 = logP(n, j, th)
        loc = (l2[1:-1] > l2[:-2]) & (l2[1:-1] > l2[2:])
        Aj = 2 / np.pi * np.sqrt(mu)
        ratio = np.exp(l2[1:-1][loc] - lM) / (Aj / nu)
        print(f"n={n} j={j}: Lemma1 min slack (log) = {slack.min():.3f} (>=0 expected); "
              f"(2.1) min over local maxima of |Phat|/(A_j/nu) = {ratio.min():.3f} (>=1 expected)")
