"""Lemma F (conjecture) check: density f(s; y0) of the hitting time of 1/2 by BESQ^{2-gamma/4} from y0.
Quantity reported: max over a grid of s of s*f(s; y0)/gamma^{1/2}, for y0 = 1/2 + (gamma/4-2)*T.
Laplace transform: E exp(-lam T_{1/2}) = (y0/y1)^{mu/2} K_mu(sqrt(2 lam y0)) / K_mu(sqrt(2 lam y1)), mu = gamma/8.
Usage: python lemmaF_check.py gamma dps T1 T2 ...      (Talbot, 21 points per T)
       METHOD=dehoog NPTS=7 python lemmaF_check.py ...  (de Hoog; needed for gamma=1e4, where the
       default Talbot contour fails because the poles of the transform sit at |lam| ~ mu^2)
"""
import os
import sys
import numpy as np
import mpmath as mp

g = float(sys.argv[1])
mp.mp.dps = int(sys.argv[2])
Ts = [float(x) for x in sys.argv[3:]]
METHOD = os.environ.get("METHOD", "talbot")
NPTS = int(os.environ.get("NPTS", "21"))
mu = mp.mpf(g) / 8
y1 = mp.mpf(1) / 2
for T in Ts:
    y0 = y1 + (mp.mpf(g) / 4 - 2) * mp.mpf(T)
    F = lambda lam: (y0 / y1) ** (mu / 2) * mp.besselk(mu, mp.sqrt(2 * lam * y0)) / mp.besselk(mu, mp.sqrt(2 * lam * y1))
    # spread: Gaussian sd 2 sqrt2 T/sqrt(g) for T >> 1/g; for small T, drift-diffusion near y=1/2
    sd = max(2 * np.sqrt(2) * T / np.sqrt(g), np.sqrt(8 * T) / g)
    ss = [T + k * sd for k in np.linspace(-2.5, 2.5, NPTS)]
    best = (0.0, None)
    for s in ss:
        if s <= 0:
            continue
        v = float(mp.invertlaplace(F, s, method=METHOD))
        if s * v > best[0]:
            best = (s * v, s)
    print(f"g={g:7.0f} T={T:8.4f} (gT={g * T:7.2f}): max s f(s)/g^(1/2) = {best[0] / np.sqrt(g):.4f} at s/T = {best[1] / T:.3f}", flush=True)
