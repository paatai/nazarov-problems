"""Corollary 8.6 / Theorems 8.7-8.8 of main.tex: binary stacks Y = Y_{L,3}(V_{2^p}).

Claims checked:
  (S1) I_1(Y) = (2/3)^{L-1} 2^{pL};  I_tau(Y) >= I_1(Y) for tau < 1;
  (S2) all mutual distances of Y are >= Delta = 3^{1-L} 2^{-p}, |y_i - y_0| <= 1;
  (S3) for L >= 2 the canonical scale pair is D* = 1, Delta* = 3^{1-L} min{1, 2 sin(pi 2^{-p})};
  (S4) Remark 8.3: canonical pair of V_{2^p} is (1, 2 sin(pi 2^{-p})) for p >= 3.
Methods: exact DP over Q (p = 1, 2) and Q(sqrt2) (p = 3); mpmath DP at 50 digits (q <= 384); numpy DP in double
precision (q <= 1024); brute force over all switching sequences for q <= 16.
For fixed p the first L blocks of Y_{Lmax,3} are 3^{L-Lmax} Y_{L,3}, so one DP pass over Y_{Lmax,3} gives I_1(Y_{L,3})
for all L <= Lmax (I_tau is invariant under similarities).
"""
from fractions import Fraction
import math
import itertools

import mpmath
import numpy as np

from lib4 import (block_V, stack, log_I_brute, theta_num, Q2, exact_I1_squared, sigma1)

mpmath.mp.dps = 50


def target_log(p, L, kind="float"):
    if kind == "mp":
        return (L - 1) * mpmath.log(mpmath.mpf(2) / 3) + p * L * mpmath.log(2)
    return (L - 1) * math.log(2 / 3) + p * L * math.log(2)


def dp_prefix(y, log_inv_tau, kind):
    q = len(y) - 1
    if kind == "mp":
        F = [mpmath.mpf(0)] + [mpmath.inf] * q
        for t in range(1, q + 1):
            acc, best = mpmath.mpf(0), mpmath.inf
            for s in range(t - 1, -1, -1):
                acc += mpmath.log(abs(y[t] - y[s]))
                c = F[s] + log_inv_tau + acc
                if c < best:
                    best = c
            F[t] = best
        den = [mpmath.mpf(0)]
        for j in range(1, q + 1):
            den.append(den[-1] + mpmath.log(abs(y[j] - y[0])))
        return [F[t] - den[t] for t in range(q + 1)]
    y = np.asarray(y, dtype=complex)
    F = np.full(q + 1, np.inf)
    F[0] = 0.0
    for t in range(1, q + 1):
        lg = np.log(np.abs(y[t] - y[:t]))
        F[t] = np.min(F[:t] + log_inv_tau + np.cumsum(lg[::-1])[::-1])
    den = np.concatenate([[0.0], np.cumsum(np.log(np.abs(y[1:] - y[0])))])
    return F - den


print("(S1) I_1(Y_{L,3}(V_{2^p})) vs (2/3)^{L-1} 2^{pL}")
for p, Lmax, kind in [(1, 10, "mp"), (2, 8, "mp"), (3, 7, "mp"), (4, 6, "mp"), (5, 6, "mp"), (6, 6, "mp"),
                      (7, 6, "float"), (8, 4, "float")]:
    N = 2 ** p
    w = block_V(N, kind)
    Y = stack(w, Lmax, mpmath.mpf(3) if kind == "mp" else 3.0)
    lit0 = mpmath.mpf(0) if kind == "mp" else 0.0
    G = dp_prefix(Y, lit0, kind)
    errs = [float(abs(G[L * N] - target_log(p, L, kind))) for L in range(1, Lmax + 1)]
    lit = mpmath.log(2) if kind == "mp" else math.log(2)  # tau = 1/2
    Gt = dp_prefix(Y, lit, kind)
    gaps = [float(Gt[L * N] - G[L * N]) for L in range(1, Lmax + 1)]
    print(f"  p={p} L=1..{Lmax} ({kind}): max |log I_1 - log target| = {max(errs):.2e};"
          f" log I_(1/2) - log I_1 for L=1..{Lmax}: {[round(g, 4) for g in gaps]} (>= log 2 = 0.6931 expected >= 0)")

print("  brute force over all switching sequences (double), q <= 16:")
for p, L in [(1, 1), (1, 2), (1, 4), (1, 8), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (4, 1)]:
    Y = stack(block_V(2 ** p, "float"), L, 3.0)
    print(f"    p={p} L={L} q={len(Y) - 1}: |log I_1 - log target| = {abs(log_I_brute(Y, 0.0, 'float') - target_log(p, L)):.1e}")

# exact: p = 1 (points real) and p = 2 (points in r*{1,-1,i,-i}): squared distances rational
print("  exact rational DP:")
for p, Lmax in [(1, 8), (2, 6)]:
    N = 2 ** p
    roots = {0: (1, 0), 1: (-1, 0), 2: (0, 1), 3: (0, -1)}  # v_0..v_3 = 1, -1, i, -i
    for L in range(1, Lmax + 1):
        pts = [(Fraction(0), Fraction(0))]
        for k in range(1, L + 1):
            r = Fraction(3) ** (k - L)
            for t in range(1, N + 1):
                a, b = roots[t - 1]
                pts.append((r * a, r * b))
        sq = lambda i, j: (pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2
        num, den = exact_I1_squared(sq, len(pts) - 1)
        tgt = (Fraction(2, 3) ** (L - 1) * 2 ** (p * L)) ** 2
        assert num == tgt * den, (p, L, num / den, tgt)
        # (S2) exact separation
        q = len(pts) - 1
        Delta2 = (Fraction(3) ** (1 - L) / 2 ** p) ** 2
        allmin = min(sq(i, j) for i, j in itertools.combinations(range(q + 1), 2))
        assert allmin >= Delta2 and max(sq(0, i) for i in range(1, q + 1)) <= 1
        if L >= 2:
            d2 = {1: Fraction(4), 2: Fraction(2)}[p]
            dstar2 = min(sq(i, j) for i, j in itertools.combinations(range(q), 2))
            assert dstar2 == Fraction(9) ** (1 - L) * min(Fraction(1), d2), (p, L, dstar2)
    print(f"    p={p}, L=1..{Lmax}: I_1(Y)^2 = ((2/3)^(L-1) 2^(pL))^2 exactly; separation >= Delta and Delta* formula exact")

# exact: p = 3 in Q(sqrt2)
TWO_COS = {0: (2, 0), 1: (0, 1), 2: (0, 0), 3: (0, -1), 4: (-2, 0), 5: (0, -1), 6: (0, 0), 7: (0, 1)}
for L in range(1, 5):
    N = 8
    rad = [Fraction(0)] + [Fraction(3) ** (k - L) for k in range(1, L + 1) for _ in range(N)]
    ex = [0] + [theta_num(t - 1, 3) for k in range(1, L + 1) for t in range(1, N + 1)]

    def sq(i, j):
        ri, rj = rad[i], rad[j]
        c = TWO_COS[(ex[i] - ex[j]) % 8]
        return Q2(ri * ri + rj * rj - ri * rj * c[0], -ri * rj * c[1])

    q = L * N
    num, den = exact_I1_squared(sq, q)
    tgt = Fraction(2, 3) ** (L - 1) * 2 ** (3 * L)
    assert num == den * Q2(tgt * tgt), L
    Delta2 = Q2((Fraction(3) ** (1 - L) / 8) ** 2)
    pairs = [sq(i, j) for i, j in itertools.combinations(range(q + 1), 2)]
    assert all(not (x < Delta2) for x in pairs)
    if L >= 2:
        dst = min((sq(i, j) for i, j in itertools.combinations(range(q), 2)), key=float)
        assert all(not (x < dst) for x in (sq(i, j) for i, j in itertools.combinations(range(q), 2)))
        assert dst == Q2(Fraction(9) ** (1 - L)) * Q2(2, -1), (L, dst)  # (2 sin(pi/8))^2 = 2 - sqrt2 < 1
print("    p=3, L=1..4: I_1(Y)^2 = ((2/3)^(L-1) 2^(3L))^2 exactly in Q(sqrt2); separation and Delta* exact")

print("(S2)-(S3) separation and canonical pair, double precision, p <= 8, L <= 6:")
worst_sep, worst_can = np.inf, 0.0
for p in range(1, 9):
    for L in range(1, 7):
        if L * 2 ** p > 1600:
            continue
        Y = np.array(stack(block_V(2 ** p, "float"), L, 3.0))
        q = len(Y) - 1
        Dm = np.abs(Y[:, None] - Y[None, :])
        iu = np.triu_indices(q + 1, 1)
        Delta = 3.0 ** (1 - L) * 2.0 ** (-p)
        worst_sep = min(worst_sep, Dm[iu].min() / Delta)
        assert np.abs(Y[1:]).max() <= 1 + 1e-15
        if L >= 2:
            iu2 = np.triu_indices(q, 1)
            dstar = Dm[:q, :q][iu2].min()
            pred = 3.0 ** (1 - L) * min(1.0, 2 * math.sin(math.pi * 2.0 ** (-p)))
            worst_can = max(worst_can, abs(dstar / pred - 1))
            assert abs(np.abs(Y[1:]).max() - 1) < 1e-15
print(f"  min over (p, L) of (min distance)/Delta = {worst_sep:.4f} (>= 1 required); "
      f"max relative error of the Delta* formula = {worst_can:.1e}")

print("(S4) canonical pair of V_{2^p} (Remark 8.3):")
for p in range(1, 11):
    V = np.array(block_V(2 ** p, "float"))
    q = len(V) - 1
    Dm = np.abs(V[:q, None] - V[None, :q])
    dstar = Dm[np.triu_indices(q, 1)].min()
    print(f"  p={p}: D*={np.abs(V[1:]).max():.6f}, Delta*={dstar:.6f}, 2 sin(pi 2^-p)={2 * math.sin(math.pi / 2 ** p):.6f},"
          f" D*/Delta*={1 / dstar:.2f}, I_1=2^p={2 ** p}")
