# Curated by Paata Ivanisvili
"""Test of the lead `lead_variance.md` (NOT part of the verified record): variance of the number N of level components of the random plane wave
inside a square of side L. Prediction: Var N <= C L^3 at every level l, and Var N ~ (1/2)(l mu'(l))^2 I(L), I(L) = double integral of J_0(|x-y|)^2 over
the square ~ (2.9732/pi) L^3, mu(l) = density of components of {F=l}. At l=0 the leading term vanishes.
Count: components of {F>l} and of {F<l} that do not touch the boundary of the square (= closed components of {F=l} inside).
Run: nice -n 10 python3 variance_test.py [samples] > variance_test.out"""
import sys
import numpy as np
from scipy.ndimage import label
from scipy.special import j0

rng = np.random.default_rng(96225)
H = 0.6
LV = (0.0, 0.35, 0.45, 0.55, 0.95, 1.0, 1.05)
S8 = np.ones((3, 3), int)


def rpw(n):
    L = n * H * 1.4143
    M = int(0.62 * L) + 60
    th = np.pi * (np.arange(M) + rng.uniform()) / M
    z = (rng.normal(size=M) + 1j * rng.normal(size=M)) / np.sqrt(M)
    x = np.arange(n) * H
    A = np.exp(1j * np.outer(x, np.cos(th))) * z
    B = np.exp(1j * np.outer(x, np.sin(th)))
    return A.real @ B.real.T - A.imag @ B.imag.T


def inner(mask, st):
    lab, k = label(mask, structure=st)
    b = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return k - (b > 0).sum()


samples = int(sys.argv[1]) if len(sys.argv) > 1 else 400
res = {}
for n in (84, 167, 334, 667):
    L = (n - 1) * H
    m = samples if n < 600 else samples // 2
    N = np.zeros((m, len(LV)))
    for i in range(m):
        F = rpw(n)
        for k, l in enumerate(LV):
            N[i, k] = inner(F > l, None) + inner(F < l, S8)
    res[n] = (L, N)
    dens = N.mean(0) / L ** 2
    x = np.linspace(0, L, 4001); d = x[:-1] + (x[1] - x[0]) / 2
    # I(L) = 4 int_0^L int_0^L (L-a)(L-b) J_0(|(a,b)|)^2 da db
    a = (np.arange(1500) + .5) * L / 1500
    I = 4 * (((L - a)[:, None] * (L - a)[None, :]) * j0(np.hypot(a[:, None], a[None, :])) ** 2).sum() * (L / 1500) ** 2
    print("L=%6.1f (%d samples), I(L)/L^3 = %.4f" % (L, m, I / L ** 3))
    for k, l in enumerate(LV):
        if l in (0.0, 0.45, 1.0):
            v = N[:, k].var(ddof=1)
            s = "" if l == 0 else ""
            if l > 0:
                dmu = (dens[k + 1] - dens[k - 1]) / (LV[k + 1] - LV[k - 1])
                pred = 0.5 * (l * dmu) ** 2 * I
                s = "; mu'=%.5f, predicted leading term %.1f, ratio Var/prediction %.2f" % (dmu, pred, v / pred)
            print("   level %.2f: density %.5f, Var N = %8.1f (+-%.0f%%), Var/L^3 = %.2e, Var/L^2 = %.4f%s"
                  % (l, dens[k], v, 100 * np.sqrt(2 / m), v / L ** 3, v / L ** 2, s), flush=True)
