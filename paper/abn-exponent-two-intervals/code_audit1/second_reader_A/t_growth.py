# Curated by Paata Ivanisvili
"""Lemma 4.6, Proposition 4.7, Theorem 4.8 and Theorem 1.3 on random examples, with controls."""
import numpy as np
from scipy.optimize import minimize
from comb import *

rng = np.random.default_rng(5)

# Lemma 4.6
def parts(mu, pi0, g, f):
    v = f * pi0
    A1 = v * (pi0 - v); tau = g + v; A2 = tau * (tau + mu)
    lhs = (pi0 * np.sqrt(A2 / A1) - mu * np.sqrt(A1 / A2)) / (tau + mu / 2)
    return lhs, 2 * afun(g / (mu + pi0))
n = 4_000_000
mu = 10 ** rng.uniform(-4, 4, n); pi0 = 10 ** rng.uniform(-4, 4, n); g = 10 ** rng.uniform(-6, 4, n); f = rng.uniform(0, 1, n)
half = n // 2
f[:half] = 1 / (1 + 10 ** rng.uniform(-5, 5, half))
l, r = parts(mu, pi0, g, f)
q = l / r
i = np.nanargmin(q)
print("Lemma 4.6: min LHS/RHS over", n, "random points:", q[i], "at mu,pi0,g,f =", mu[i], pi0[i], g[i], f[i])
best = 9
for _ in range(60):
    x0 = np.array([rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(-3, 3)])
    def F(x):
        a, b = parts(10 ** x[0], 1.0, 10 ** x[1], 1 / (1 + np.exp(x[2])))
        return a / b
    s = minimize(F, x0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-10, fatol=1e-14))
    if s.fun < best:
        best, arg = s.fun, s.x
print("  local minimisation: inf LHS/RHS =", best, "at log10 mu/pi0, log10 g/pi0, logit =", arg, " control: with 2a replaced by 2.0002a violated:", best < 1.0001)

# Proposition 4.7: exact derivative from (4.3)
mn = 9; mnc = 9; okshort = True
for _ in range(3000):
    N = int(rng.integers(2, 6))
    E = rand_E(rng, N, gapmin=0.002, small=bool(rng.integers(0, 2)))
    try:
        C = Comb(E)
    except Exception:
        continue
    x = C.xi[-1]; k = C.kappa()[-1]
    vel = 1 / (k * (E.reshape(-1) - x))
    dL = np.sum(vel[1::2] - vel[0::2])
    gg = E[-1, 0] - E[-2, 1]
    rat = dL / (2 * afun(gg / C.L))
    mn = min(mn, rat)
    dl = np.diff(vel)
    okshort &= bool(np.all(dl[:-1] < 0))
print("Prop 4.7: min (dL/deta)/(2a(g/L)) =", mn, " other components and gaps shrink:", okshort)

# Theorem 4.8 and 1.3
mins = 9; minthree = 9; argm = None
def slack(E, idx0, right, left):
    C = Comb(E)
    s = C.L - 2 * C.h[idx0]
    g0 = 0; prev = idx0
    for j in right:
        gg = sum(E[m + 1, 0] - E[m, 1] for m in range(prev, j)); prev = j
        s -= 2 * afun(gg / C.L) * C.h[j]
    prev = idx0
    for j in left:
        gg = sum(E[m + 1, 0] - E[m, 1] for m in range(j, prev)); prev = j
        s -= 2 * afun(gg / C.L) * C.h[j]
    return s
for _ in range(4000):
    N = int(rng.integers(2, 7))
    E = rand_E(rng, N, gapmin=0.002, small=bool(rng.integers(0, 2)))
    i0 = int(rng.integers(0, N))
    right = [j for j in range(i0 + 1, N) if rng.uniform() < 0.7]
    left = [j for j in range(i0 - 1, -1, -1) if rng.uniform() < 0.7]
    try:
        s = slack(E, i0, right, left)
    except Exception:
        continue
    if s < mins:
        mins, argm = s, (E.tolist(), i0, right, left)
print("Theorem 4.8: min slack =", mins, argm)
# optimise the slack for 2 and 3 components (relative to the short lengths)
bb = 9
for _ in range(30):
    x0 = rng.uniform(-2, 0.5, size=4)
    def F(x):
        x = np.clip(x, -4, 1.5)
        l1, l2 = 10 ** x[0], 10 ** x[1]
        L = 1 + l1 + l2
        E = np.array([[0, 1.0], [1 + 10 ** x[2], 1 + 10 ** x[2] + l1]])
        a2 = E[1, 1] + 10 ** x[3]
        E = np.vstack([E, [a2, a2 + l2]]) / L
        return slack(E, 0, [1, 2], []) / ((l1 + l2) / L)
    try:
        s = minimize(F, x0, method="Nelder-Mead", options=dict(maxiter=400))
    except Exception:
        continue
    bb = min(bb, s.fun)
print("Theorem 4.8, r=2: inf slack/(short lengths) after optimisation =", bb)
# Remark 4.9: slack/p for a short second interval
for p in (1e-2, 1e-3, 1e-4):
    D = 0.3
    E = np.array([[0, 1 - p], [1 - p + D, 1 + D]])
    print("  Remark 4.9: p =", p, " slack/p =", slack(E, 0, [1], []) / p)
