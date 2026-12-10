"""Optimized constant in the proof of R2: with c = mu s, eta = mu h (0 < eta < c),
  (F2a):  s f(s)/sqrt(gamma) <= (C2/sqrt2) (c/(c-eta)) (1 + (4 pi eta mu)^{-1/2})
  (F2b):  s f(s)/sqrt(gamma) <= C2' (c/sqrt(c-eta)) (1 + (4 pi eta mu)^{-1/2})
C_F(mu) = sup_c min_eta min(F2a, F2b); worst case mu = 12.5 (gamma = 100)."""
import numpy as np

C2, C2p = 0.199471, 0.303265


def CF(mu):
    cs = np.exp(np.linspace(np.log(1e-3), np.log(1e4), 1500))
    worst, cw = 0, None
    for c in cs:
        eta = c * np.exp(np.linspace(np.log(1e-6), np.log(1 - 1e-6), 3000))
        f = 1 + (4 * np.pi * eta * mu) ** -0.5
        A = C2 / np.sqrt(2) * c / (c - eta) * f
        B = C2p * c / np.sqrt(c - eta) * f
        v = np.min(np.minimum(A, B))
        if v > worst:
            worst, cw = v, c
    return worst, cw


for mu in [12.5, 125, 1250, 1e6]:
    w, c = CF(mu)
    print(f"mu={mu:g}: optimized C_F <= {w:.4f} (worst at mu*s = {c:.3g});  paper's split gives max(1.5271 C2, 2.1596 C2') = {max(1.5271*C2, 2.1596*C2p):.4f}")
