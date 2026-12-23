# Curated by Paata Ivanisvili
"""Table for audit_extension_B.md: for each d
  k_FM: least k not excluded by the first moment bound of Theorem 2, k(1-1/k)^(d/2) >= 1 (integers);
  k_A : least k for which the hypothesis (H) of Theorem A (blind_reconstruction_A.md) holds for (d,k); (H) is proved by the
        step method of closed_bound.py, and its failure for all smaller k >= 3 by an exact rational evaluation at one point;
  k_B : least k >= 3 with k ln k >= d-1 (Theorem B)."""
from fractions import Fraction as Fr
from math import comb, log, floor
from closed_bound import verify, floor_k_ln_k

def exact_gap(d, k, x):
    """P(M>=2) - (2/k)(1+N x) P(M=2), N = d-2, exact; its sign is the sign of g(x) - x g'(x) for g = g_{d,k}"""
    N = d - 2; S = [comb(k, r) * (1 - r * (1 - x) / k) ** N for r in range(k + 1)]
    p2 = sum((-1) ** r * comb(r, 2) * S[r] for r in range(2, k + 1))
    pge2 = sum((-1) ** r * (r - 1) * S[r] for r in range(2, k + 1))
    return pge2 - Fr(2, k) * (1 + N * x) * p2

def fails(d, k):
    best = min(range(1, 200), key=lambda j: float(exact_gap(d, k, Fr(j, 200))))
    return exact_gap(d, k, Fr(best, 200)) < 0

def holds(d, k):
    try: verify(k, d - 1); return True
    except AssertionError: return False

if __name__ == "__main__":
    print("  d  k_FM  k_A  k_B"); rows = []
    for d in range(3, 41):
        kfm = next(k for k in range(1, 100) if k * k * (k - 1) ** d >= k ** d)
        ka = next(k for k in range(3, 100) if holds(d, k))
        assert all(fails(d, k) for k in range(3, ka)), (d, ka)
        kb = next(k for k in range(3, 100) if floor_k_ln_k(k) >= d - 1)
        rows.append((d, kfm, ka, kb)); print("%3d %5d %4d %4d" % rows[-1], flush=True)
    print("large d:      d      k_FM      k_B     d/(2 ln d)   d/ln d   k_B/k_FM")
    for d in (100, 1000, 10**4, 10**5, 10**6, 10**9):
        lo, hi = 2, d
        while hi - lo > 1:            # k_FM by bisection in floating point (information only)
            m = (lo + hi) // 2
            if log(m) + d / 2 * log(1 - 1 / m) >= 0: hi = m
            else: lo = m
        kfm = hi; lo, hi = 2, d
        while hi - lo > 1:
            m = (lo + hi) // 2
            if m * log(m) >= d - 1: hi = m
            else: lo = m
        kb = hi
        print("%16d %9d %8d %14.1f %8.1f %9.3f" % (d, kfm, kb, d / (2 * log(d)), d / log(d), kb / kfm))
