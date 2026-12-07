"""Synthetic check of Lemma C's inequality (evidence only):
lambda_min(T_F on L^2_Lambda) >= min_alpha lambda_min(T_F on L^2_{C_alpha}) - (k/pi) * max_lambda Sigma(lambda),
for Lambda = union of clusters (sizes <= s) separated by gaps >= G, F a random union of k disjoint arcs of total measure m.
Also checks |chi_F^(r)| <= k/(pi |r|).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from scipy.linalg import eigvalsh

rng = np.random.default_rng(1)


def chi_hat_arcs(r, arcs):
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    z = r == 0
    for a, b in arcs:
        out[z] += b - a
        rr = r[~z]
        out[~z] += (np.exp(-2j * np.pi * rr * b) - np.exp(-2j * np.pi * rr * a)) / (-2j * np.pi * rr)
    return out


def random_arcs(k, m):
    lengths = rng.dirichlet(np.ones(k)) * m
    gaps = rng.dirichlet(np.ones(k)) * (1 - m)
    x0 = rng.random()
    arcs, x = [], x0
    for L, g in zip(lengths, gaps):
        arcs.append((x, x + L))
        x += L + g
    return arcs


worst = np.inf
viol = 0
for trial in range(300):
    s = rng.integers(1, 5)
    G = int(rng.integers(5, 200))
    k = int(rng.integers(1, 6))
    m = float(rng.uniform(0.1, 0.9))
    pts, x, cl = [], 0, []
    for c in range(int(rng.integers(2, 25))):
        size = int(rng.integers(1, s + 1))
        span = int(rng.integers(size - 1, size - 1 + 3 * size)) if size > 1 else 0
        offs = np.sort(rng.choice(np.arange(span + 1), size=size, replace=False)) if size > 1 else np.array([0])
        cl.append(x + offs)
        x = x + offs[-1] + G + int(rng.integers(0, 3 * G))
    L = np.concatenate(cl)
    arcs = random_arcs(k, m)
    T = chi_hat_arcs(L[None, :] - L[:, None], arcs)
    T = (T + T.conj().T) / 2
    lam = eigvalsh(T)[0]
    blk = min(eigvalsh((T[np.ix_(np.isin(L, c), np.isin(L, c))]))[0] for c in cl)
    sig = max(np.sum(1.0 / np.abs(L[np.abs(L - y) >= G] - y)) if np.any(np.abs(L - y) >= G) else 0.0 for y in L)
    bound = blk - k * sig / np.pi
    rr = np.arange(1, 2000)
    ok_decay = np.all(np.abs(chi_hat_arcs(rr, arcs)) <= k / (np.pi * rr) + 1e-12)
    if lam < bound - 1e-10 or not ok_decay:
        viol += 1
    worst = min(worst, lam - bound)
print(f"trials=300, violations={viol}, min(lambda_min - bound)={worst:.3e}")
