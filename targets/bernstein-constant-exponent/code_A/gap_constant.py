# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (floating point).  Theorem 3: 3^p (R(p) - lambda(p)) -> 3/16 = 0.1875.
First-order version of the exact identity (5.3): Q_0(p) = int w h_0^2/(e^{2u_0}-1) / int w h_0^2, where tau_0, h_0 belong to the top
eigenfunction of the linear operator K_p and e^{-u_0(x)} = e^{-x} A_0(-x)/|A_0(x+i0)|, A_0(z) = int tau_0(t) dt/(t-z).
Usage: python3 gap_constant.py p1 p2 ...
"""
import sys
import numpy as np
from math import lgamma


def Q0(p, n=6000):
    X = p + 14 * np.sqrt(p) + 45
    h = X / n
    x = (np.arange(n) + 0.5) * h
    lw = p * np.log(x) - x - lgamma(p)                 # w/Gamma(p)
    w = np.exp(lw)
    C = 1 / (x[:, None] + x[None, :])
    tau = w / (x + p)
    lam = 1.0
    for _ in range(200):
        H = C @ tau * h
        t1 = w * H
        lam1 = np.sum(t1) / np.sum(tau)
        tau = t1 / np.sum(t1)
        if abs(lam1 - lam) < 1e-15:
            break
        lam = lam1
    H = C @ tau * h
    d = x[None, :] - x[:, None]
    np.fill_diagonal(d, 1.0)
    diff = (tau[None, :] - tau[:, None]) / d
    dt = np.gradient(tau, x)
    np.fill_diagonal(diff, dt)
    PV = diff.sum(axis=1) * h + tau * np.log((X - x) / x)
    mod = np.sqrt(PV ** 2 + (np.pi * tau) ** 2)
    e2u = np.exp(-2 * x) * (H / mod) ** 2              # e^{-2 u_0}
    q = np.sum(w * H ** 2 * e2u / (1 - e2u)) / np.sum(w * H ** 2)
    return 2 * lam, q


for a in sys.argv[1:]:
    p = float(a)
    l, q = Q0(p)
    print(f"p={a}: lambda={l:.12f}, 3^p lambda Q_0 = {l*q*3**p:.6f}   (3/16 = 0.1875)", flush=True)
