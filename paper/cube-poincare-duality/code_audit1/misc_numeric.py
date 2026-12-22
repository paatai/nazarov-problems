# Curated by Paata Ivanisvili
"""Audit 1.  Numerical spot checks (evidence only; the proofs were checked by hand).

(a) Proposition 1.3(a): the function f_* of the companion paper, own evaluation of R_p(f_*) on a grid of [1, 1.1122].
(b) (7.1), Lemma 7.1, Proposition 1.3(b), Theorem 1 at p = 4/3 near the equality cases.
(c) Lemma 4.1 for general q_1 (random maps normalised at both end points) and (4.5).
(d) Theorem 4 and Lemmas 8.1, 8.3, 8.4 for random data with values in R^d.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import sys, math
import numpy as np
from mpmath import mp, mpf, binomial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from optimise import setup, starts

rng = np.random.default_rng(77)

# ---- (a)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "poincare-cube-lp", "code", "r5_F_n20001.txt")
Nj = [int(l) for l in open(path) if l.strip() and not l.startswith("#")]
assert len(Nj) == 114 and Nj == sorted(Nj)
n, m = 20001, 10000
F = [None] * (n + 1)
for k in range(m + 1, n + 1):
    j = k - m
    F[k] = mpf(Nj[j - 1]) / 10 ** 6 if j <= 114 else mpf(1)
    F[n - k] = -F[k]
mp.dps = 40
w, lv, g2 = [], [], []
two = mpf(2) ** (-n)
b = binomial(n, m + 1)
for k in range(m + 1, m + 2500):                     # levels beyond carry no gradient; their mass is added with |F| = 1
    w.append(b * two)
    up = (F[k + 1] - F[k]) ** 2 * (n - k) / 4
    dn = (F[k] - F[k - 1]) ** 2 * k / 4
    g2.append(up + dn)
    lv.append(F[k])
    b = b * (n - k) / (k + 1)
rest = 1 - 2 * sum(w)
worst = None
for i in range(0, 57):
    p = min(mpf(1) + mpf(i) / 500, mpf("1.1122"))
    grad = 2 * sum(a * gg ** (p / 2) for a, gg in zip(w, g2) if gg)
    f = 2 * sum(a * abs(x) ** p for a, x in zip(w, lv)) + rest
    worst = min(worst, f - grad) if worst is not None else f - grad
p = mpf("1.1122")
grad = 2 * sum(a * gg ** (p / 2) for a, gg in zip(w, g2) if gg)
f = 2 * sum(a * abs(x) ** p for a, x in zip(w, lv)) + rest
print("(a) f_*: min over the grid of E|f|^p - E|grad f|^p = %s;  R_1.1122 = %s < 1" % (mp.nstr(min(worst, f - grad), 8), mp.nstr(grad / f, 8)))

# ---- (b)
mx7, mxs, mxb, mn1 = 0, 0, 0, 9
for nn in (1, 2, 3, 4, 5, 6):
    X, W, sz, D, T = setup(nn)
    for g in starts(nn, X, W, sz, rng, 400):
        if not np.any(g):
            continue
        r = np.sqrt(((T @ g) ** 2).sum(0))
        mxs = max(mxs, r.max() / (np.pi / 2 * np.abs(g).max()))
        for q in (4.0, 4.5, 6.0, 9.0, 20.0):
            mx7 = max(mx7, (r ** q).mean() / ((np.pi / 2) ** (q - 4) * (np.abs(g) ** q).mean()))
        f0 = g - g.mean()
        if np.abs(f0).max() > 1e-12:
            G = np.sqrt(((D @ g) ** 2).sum(0))
            for p in (1.01, 1.1, 1.2, 1.3, 4 / 3):
                mxb = max(mxb, (2 / np.pi) ** (4 - 3 * p) * (np.abs(f0) ** p).mean() / (G ** p).mean())
print("(b) largest quotients: Lemma 7.1 %.6f, (7.1) %.9f, Prop. 1.3(b) %.9f   (all must be <= 1)" % (mxs, mx7, mxb))

# ---- (c)
worst = 0
from scipy.optimize import minimize
for trial in range(60):
    q1 = rng.uniform(2.2, 9)
    kx, ky, d = rng.integers(2, 5), rng.integers(2, 6), rng.integers(1, 4)
    mu, nu = rng.uniform(0.2, 3, kx), rng.uniform(0.2, 3, ky)
    A = rng.standard_normal((ky, d, kx))
    def ratio(g, q):
        h = np.sqrt(((A @ g) ** 2).sum(1))
        return ((nu * h ** q).sum() / (mu * np.abs(g) ** q).sum()) ** (1 / q)
    def norm(q):
        return max(-minimize(lambda z: -ratio(z, q), rng.standard_normal(kx), method="BFGS").fun for _ in range(12))
    N = max(norm(2), norm(q1))
    for th in (0.2, 0.5, 0.8):
        worst = max(worst, norm(2 + th * (q1 - 2)) / N)
print("(c) Lemma 4.1: largest ||R||_q / max(||R||_2, ||R||_{q1}) over 60 random maps: %.6f (must be <= 1)" % worst)
bad = 0
for _ in range(4000):
    lam, t = 10 ** rng.uniform(-6, 2), 10 ** rng.uniform(-2, 1)
    a = np.linspace(0, t, 4001)
    L = ((t - a) ** 2 + lam * a ** 4).min()
    bad += not (lam * t ** 4 - 4 * lam ** 2 * t ** 6 <= L * (1 + 1e-9) + 1e-15 and L <= lam * t ** 4 * (1 + 1e-12))
print("    (4.5) violated in %d of 4000 random cases" % bad)

# ---- (d)
Cst = 2 + np.pi / 2
m3 = m4a = m4b = 0
l1u = l1l = 0
for nn in (1, 2, 3, 4, 5):
    X, W, sz, D, T = setup(nn)
    N = 1 << nn
    P2 = W @ np.diag((sz >= 2).astype(float)) @ W.T / N
    for k in range(400):
        d = int(rng.integers(1, 4))
        c = rng.standard_normal((N, d)) * np.exp(-rng.uniform(0, 3) * sz)[:, None] * 10.0 ** rng.uniform(-1, 1, (N, 1)) ** rng.integers(0, 2)
        g = W @ c
        if k % 3 == 0:
            g = X @ rng.standard_normal((nn, d)) + 10.0 ** (-rng.uniform(0, 3)) * g
        nm = lambda u: np.sqrt((u ** 2).sum(-1))
        for q in (2.0002, 2.001):
            h = np.einsum("jxy,yk->jxk", T, g)
            th = np.sqrt((g.mean(0) ** 2).sum() + (h ** 2).sum((0, 2)))
            m4a = max(m4a, (th ** q).mean() / (nm(g) ** q).mean())
        for p in (1.9991, 1.9999):
            h = np.einsum("jxy,yk->jxk", D, g)
            th = np.sqrt((g.mean(0) ** 2).sum() + (h ** 2).sum((0, 2)))
            m4b = max(m4b, (nm(g) ** p).mean() / (th ** p).mean())
        k2 = P2 @ g
        if nn >= 2 and np.abs(k2).max() > 1e-9:
            h = np.einsum("jxy,yk->jxk", T, k2)
            bb = np.sqrt((h ** 2).sum((0, 2)))
            for de in (0.001, 0.3, 2.0):
                al = 10.0 ** rng.uniform(-2, 1)
                m3 = max(m3, (np.maximum(al, bb) ** de * bb ** 2).mean() / (0.5 * Cst ** de * (np.maximum(al, nm(g)) ** de * nm(g) ** 2).mean()))
for _ in range(200000):
    d = 2
    a, b = rng.standard_normal(d) * 10 ** rng.uniform(-2, 2), rng.standard_normal(d) * 10 ** rng.uniform(-2, 2)
    if rng.random() < 0.3:
        b = -a * rng.uniform(0.5, 1.5)
    de = rng.uniform(1e-3, 0.25)
    q = 2 + de
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    G_ = np.linalg.norm(a + b) ** q - na ** q - q * na ** (q - 2) * (a @ b)
    base = max(na, nb) ** de * nb ** 2
    if nb > 1e-4 * na:                              # avoid cancellation
        l1u = max(l1u, G_ / ((1 + 4 * de) * base))
        l1l = max(l1l, (1 - 4 * de) * base / G_)
print("(d) largest quotients: Lemma 8.1 upper %.6f lower %.6f, Lemma 8.3 %.6f, Theorem 4(a) %.9f, Theorem 4(b) %.9f (all <= 1)" % (l1u, l1l, m3, m4a, m4b))
