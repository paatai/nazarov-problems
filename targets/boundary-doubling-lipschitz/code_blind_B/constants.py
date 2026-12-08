"""Checks of the elementary constants used in blind_reconstruction_B.md (evidence only, no proof depends on it).

kappa(a) = log((2+a)/(1-a)) / log((4-a)/(2+a)).
H1: gamma = beta*sqrt(1+L^2) <= 1/100, K = (L+gamma)/(1-gamma), c_* = 2 sqrt(1+K^2)/(1-beta),
    a = 5 c_* beta, claim: a <= 4/33, kappa(a)-1 <= 3.99 a, 19.95 c_* <= 41 sqrt(1+L^2), beta(1+K) < 1.
H3: eps_L = 1/(20 sqrt(1+L^2)); claim c_*(L,eps_L)*eps_L < 1/4 and eps_L(1+L_1) < 1, L_1 = (20L+1)/19.
"""
import numpy as np


def kappa(a):
    return np.log((2 + a) / (1 - a)) / np.log((4 - a) / (2 + a))


def cstar(L, beta):
    g = beta * np.sqrt(1 + L**2)
    K = (L + g) / (1 - g)
    return 2 * np.sqrt(1 + K**2) / (1 - beta), K, g


out = []
a = np.linspace(1e-9, 4 / 33, 200001)
r = (kappa(a) - 1) / a
out.append(f"max_(0<a<=4/33) (kappa(a)-1)/a = {r.max():.6f}  (claim < 3.99)")

Ls = np.concatenate([np.linspace(0, 10, 2001), np.logspace(1, 6, 2001)])
worst_c = 0.0
worst_C = 0.0
worst_a = 0.0
worst_side = 0.0
for L in Ls:
    bmax = 1 / (100 * np.sqrt(1 + L**2))
    for beta in np.linspace(0, bmax, 51)[1:]:
        c, K, g = cstar(L, beta)
        worst_c = max(worst_c, c / np.sqrt(1 + L**2))
        aa = 5 * c * beta
        worst_a = max(worst_a, aa)
        C = (kappa(aa) - 1) / beta
        worst_C = max(worst_C, C / np.sqrt(1 + L**2))
        worst_side = max(worst_side, beta * (1 + K))
out.append(f"H1: max c_*/sqrt(1+L^2) = {worst_c:.5f} (claim <= 2.0507)")
out.append(f"H1: max a = 5 c_* beta = {worst_a:.5f} (claim <= 4/33 = {4/33:.5f})")
out.append(f"H1: max (kappa(a)-1)/(beta sqrt(1+L^2)) = {worst_C:.4f} (claim <= 41)")
out.append(f"H1: max beta(1+K) = {worst_side:.5f} (claim < 1)")

worst = 0.0
worst2 = 0.0
for L in Ls:
    eps = 1 / (20 * np.sqrt(1 + L**2))
    c, K, g = cstar(L, eps)
    worst = max(worst, c * eps)
    L1 = (20 * L + 1) / 19
    worst2 = max(worst2, eps * (1 + L1))
    assert abs(K - L1) < 1e-9 * (1 + L1)
out.append(f"H3: max c_*(L,eps_L) eps_L = {worst:.5f} (claim < 1/4)")
out.append(f"H3: max eps_L (1+L_1) = {worst2:.5f} (claim < 1)")

txt = "\n".join(out)
print(txt)
open(__file__.replace("constants.py", "constants_out.txt"), "w").write(txt + "\n")
