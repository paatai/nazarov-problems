"""(1) Closed-form 'pairs' family: W = span{(phi_{2j-1} - phi_{2j})/sqrt2 : j <= d}, K_W = sum_j (1 - eps_j cos 2 pi theta),
eps_j = xi_{2j-1} xi_{2j}, S = sum_j eps_j.  For E_s = {K_W <= s} the matrix of T_E on span{phi_1..phi_2d} is block diagonal
with 2x2 blocks [[nu, beta],[beta, nu]], beta = E[1_E (S/d) cos 2 pi theta] >= (1 - s/d) nu, so dim W_E = d whenever beta > nu/2
(in particular for s < d/2).  We compute nu, beta exactly (binomial sums, arccos formulas) for large d.
(2) Lemma 2.1 lower tail: exact mu{K <= 3d/4} for the pairs subspace (closed form) and for random d-dim subspaces of
span{phi_1..phi_m} (exact enumeration of signs, theta grid).  Evidence only; single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import numpy as np
from math import log, acos, sqrt, pi, lgamma, exp


def binom_half(d, k):
    return exp(lgamma(d + 1) - lgamma(k + 1) - lgamma(d - k + 1) - d * log(2.0))


def pairs_family(d, s):
    nu = 0.0
    beta = 0.0
    for kplus in range(d + 1):
        S = 2 * kplus - d
        p = binom_half(d, kplus)
        if S == 0:
            continue
        a = (d - s) / abs(S)
        if a > 1:
            continue
        a = max(a, -1.0)
        nu += p * acos(a) / pi
        beta += p * (abs(S) / d) * sqrt(max(0.0, 1 - a * a)) / pi
    return nu, beta


def pairs_lower_tail(d, frac=0.75):
    """mu{K <= frac*d} = sum_S P(S) m{theta: S cos 2 pi theta >= (1-frac) d}."""
    tot = 0.0
    for kplus in range(d + 1):
        S = 2 * kplus - d
        if S == 0:
            continue
        a = (1 - frac) * d / abs(S)
        if a > 1:
            continue
        tot += binom_half(d, kplus) * acos(a) / pi
    return tot


def kl(q, p=0.5):
    return q * log(q / p) + (1 - q) * log((1 - q) / (1 - p))


def random_subspace_tail(m, d, trials, rng, L=512):
    F = np.arange(1, m + 1)
    xi = np.array(list(itertools.product([1.0, -1.0], repeat=m)))
    th = np.arange(L) / L
    Eth = np.exp(2j * np.pi * np.outer(F, th))  # (m, L)
    worst = 0.0
    for _ in range(trials):
        Z = rng.normal(size=(m, d)) + 1j * rng.normal(size=(m, d))
        Qm, _ = np.linalg.qr(Z)  # orthonormal columns: coefficients a^j_k
        K = np.zeros((xi.shape[0], L))
        for j in range(d):
            fj = xi @ (Qm[:, j][:, None] * Eth)  # (n_omega, L)
            K += np.abs(fj) ** 2
        worst = max(worst, float(np.mean(K <= 0.75 * d)))
    return worst


if __name__ == "__main__":
    print("== (1) pairs family E_s={K_W<=s}: dim W_E = d iff beta > nu/2")
    print(" d    s/d     nu          beta/nu   dimW_E  dim/log(1/nu)  dim/log(6/nu)")
    for d in [6, 10, 20, 40, 80, 160, 320, 640]:
        for sf in [0.25, 0.45, 0.49]:
            nu, beta = pairs_family(d, sf * d)
            dim = d if beta > nu / 2 else 0
            print(f"{d:4d} {sf:5.2f} {nu:12.4e} {beta/nu:8.4f} {dim:6d} {dim/log(1/nu):12.3f} {dim/log(6/nu):12.3f}")
    print(f" limit d->inf, s/d -> 1/2: dim/log(1/nu) -> 1/KL(3/4||1/2) = {1/kl(0.75):.3f}")
    print("== (2a) Lemma 2.1 lower tail, pairs subspace: mu{K <= 3d/4} and rate -log(mu/2)/d (KL(5/8||1/2) = %.4f)" % kl(5 / 8))
    for d in [10, 40, 160, 640, 2560]:
        t = pairs_lower_tail(d)
        print(f"  d={d:5d}  mu={t:12.4e}  rate={-log(t/2)/d:7.4f}")
    print("== (2b) Lemma 2.1 lower tail, random d-dim subspaces of span{phi_1..phi_m} (worst over trials), m=12")
    rng = np.random.default_rng(0)
    for d in [2, 3, 4, 6, 8]:
        w = random_subspace_tail(12, d, trials=6, rng=rng)
        print(f"  d={d}: worst mu{{K<=3d/4}} = {w:.4e}   (2e^(-0.0316 d) = {2*np.exp(-0.0316*d):.3f})")
