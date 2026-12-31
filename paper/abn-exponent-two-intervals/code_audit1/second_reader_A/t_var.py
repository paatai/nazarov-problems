# Curated by Paata Ivanisvili
"""Lemma 4.2 (variation formula), Lemma 4.1(c) Jacobian, Lemma 4.1(d) omission of slits, the 4*eta bound of Theorem 4.8."""
import numpy as np
from comb import *

rng = np.random.default_rng(7)
worst = 0
ctrl = 0
minsv = 9
for _ in range(60):
    N = int(rng.integers(1, 6))
    E = rand_E(rng, N, gapmin=0.05)
    C = Comb(E)
    k = C.kappa()
    hd = rng.normal(size=N)
    ends = E.reshape(-1)
    vel = np.array([np.sum(hd / (k * (p - C.xi))) for p in ends])
    s = 1e-5 * np.min(np.diff(ends)) / (1 + np.max(np.abs(vel)))
    Dp = (Comb((ends + s * vel).reshape(-1, 2)).data() - Comb((ends - s * vel).reshape(-1, 2)).data()) / (2 * s)
    worst = max(worst, np.max(np.abs(Dp[:N])), np.max(np.abs(Dp[N:] - hd)))
    # control: wrong sign / wrong kappa must be seen
    vel2 = np.array([np.sum(hd / (1.01 * k * (p - C.xi))) for p in ends])
    Dp2 = (Comb((ends + s * vel2).reshape(-1, 2)).data() - Comb((ends - s * vel2).reshape(-1, 2)).data()) / (2 * s)
    ctrl = max(ctrl, np.max(np.abs(Dp2[N:] - hd)))
print("Lemma 4.2: max |p_i-dot|, |h_i-dot - prescribed| =", worst, "   control (kappa off by 1%):", ctrl)

# (d): omit slits
bad = 0
mn1 = mn2 = 9
cnt = 0
for _ in range(60):
    N = int(rng.integers(2, 6))
    E = rand_E(rng, N, gapmin=0.05)
    C = Comb(E)
    p, h = C.p(), C.h
    keep = np.sort(rng.choice(N, size=int(rng.integers(1, N)), replace=False))
    try:
        E2 = from_slits(p[keep], h[keep], E[keep])
    except Exception as ex:
        bad += 1
        continue
    cnt += 1
    L2 = np.sum(E2[:, 1] - E2[:, 0])
    mn1 = min(mn1, C.L - L2)
    for a in range(len(keep) - 1):
        i, j = keep[a], keep[a + 1]
        gap = sum(E[m + 1, 0] - E[m, 1] for m in range(i, j))
        gap2 = E2[a + 1, 0] - E2[a, 1]
        mn2 = min(mn2, gap2 - gap)
print("Lemma 4.1(d): cases", cnt, "failed solves", bad, " min(|E|-|E''|) =", mn1, " min(gap''-gap) =", mn2)

# start of a new slit
worst4 = -9
wl = -9
cnt = bad = 0
for _ in range(60):
    N = int(rng.integers(1, 5))
    E = rand_E(rng, N, gapmin=0.05)
    C = Comb(E)
    p, h = C.p(), C.h
    pn = p[-1] + 10 ** rng.uniform(-1, 0.5)
    eta = 10 ** rng.uniform(-3, -1.5)
    # preimage of pn under theta on the right of E
    x = brentq(lambda x: (Comb(E).a[0] * 0 + x + sum(0 for _ in [0])) - x + 1, 0, 1) if False else None
    xg = E[-1, 1] + (pn - p[-1]) + 0.1
    X = C.X(xg)
    guess = np.vstack([E, [xg - eta / X, xg + eta / X]])
    try:
        E2 = from_slits(np.append(p, pn), np.append(h, eta), guess)
    except Exception:
        bad += 1
        continue
    cnt += 1
    newl = E2[-1, 1] - E2[-1, 0]
    old = np.concatenate([E[:, 1] - E[:, 0], E[1:, 0] - E[:-1, 1]])
    new = np.concatenate([E2[:-1, 1] - E2[:-1, 0], E2[1:-1, 0] - E2[:-2, 1]])
    ch = old - new
    worst4 = max(worst4, np.max(ch) / newl, -np.min(ch) / newl)
    wl = max(wl, newl / (4 * eta))
print("Thm 4.8 start: cases", cnt, "failed", bad, " max change/new length =", worst4, " max new length/(4 eta) =", wl)
