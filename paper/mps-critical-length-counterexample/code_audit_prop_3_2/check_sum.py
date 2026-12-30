# Curated by Paata Ivanisvili
"""The whole sum f of Proposition 3.2 for small K: exact list, gaps, ranks, M/16, and int|f| for all signs."""
from fractions import Fraction as F
import itertools
import math
import numpy as np
from check_block import block, direct


def run(r, k0, K, alpha, dens=20):
    assert 2**k0 >= r
    R = F(0)
    full, parts = [], []
    M = F(0)
    for k in range(k0, K + 1):
        L, b, n = 2**k, alpha / k, math.ceil(F(k) / alpha**2)
        P, bl = block(L, r, n, b, R)
        assert bl[0][0] == R
        first = len(full)
        full += [(x, a / n, k) for x, a in bl]
        assert len(full) - first <= 4 * n * (L + r - 1) <= 8 * n * L
        assert len(full) <= 16 * n * L                      # rank of the last element of block k
        assert sum(abs(a) for x, a, kk in full[first:]) == L
        assert math.log(L + r) <= (k + 1) * math.log(2) + 1e-15 <= 2 * k
        R = R + (4 * n - 4) * P + L
        assert bl[-1][0] == R - 1
        M += F(1, n)
        parts.append((k, L, n, b, P, bl))
    fr = [x for x, a, k in full]
    gaps = [y - x for x, y in zip(fr, fr[1:])]
    delta = F(1, r)
    assert min(gaps) == 1 and max(gaps) < 1 + delta and len(set(fr)) == len(fr)
    rhs = float(sum(abs(a) / j for j, (x, a, k) in enumerate(full, 1)))
    assert rhs >= M / 16
    G = 2 * int(dens * (float(fr[-1]) + 10))
    tau = (np.arange(G) + .5) / G
    H, U, V = [], [], []
    for (k, L, n, b, P, bl) in parts:
        f = np.array([float(x) for x, a in bl if a != 0])
        c = np.array([float(a) / n for x, a in bl if a != 0])
        h = direct(f, c, tau - .5)
        aE = np.abs(np.sin(np.pi * L * tau) / np.sin(np.pi * tau))
        s = np.minimum(1, r * np.pi / 2 / np.maximum(aE, 1e-300))
        H.append(h); U.append(h * s); V.append(h * (1 - s))
    m2u = sum((np.abs(u) ** 2).mean() for u in U)
    mv = sum(np.abs(v).mean() for v in V)
    vals = []
    for sg in itertools.product((1, -1), repeat=len(H) - 1):
        vals.append(np.abs(H[0] + sum(s * h for s, h in zip(sg, H[1:]))).mean())
    Mf, al = float(M), float(alpha)
    ok = m2u <= 4 * r * r * Mf and mv <= 32 * al * Mf and min(vals) <= 2 * r * math.sqrt(Mf) + 32 * al * Mf
    print("r=%d k=%d..%d alpha=%s: N=%5d (nonzero %5d), max gap %.4f < %.4f, M=%.4f | sum|a_j|/j=%.4f >= M/16=%.4f | "
          "sum int|u|^2/n^2=%.4f <= 4r^2M=%.3f | sum int|v|/n=%.5f <= 32aM=%.3f | int|f|: min %.4f max %.4f <= %.3f  %s" % (
              r, k0, K, alpha, len(full), sum(1 for x in full if x[1] != 0), max(gaps), 1 + 1 / r, Mf, rhs, Mf / 16, m2u, 4 * r * r * Mf, mv, 32 * al * Mf,
              min(vals), max(vals), 2 * r * math.sqrt(Mf) + 32 * al * Mf, "ok" if ok else "FAILS"))


run(2, 1, 3, F(1, 2))
run(2, 1, 4, F(1, 2), 12)
run(3, 2, 4, F(1, 2), 12)
run(2, 1, 2, F(1, 4))
run(3, 2, 3, F(1, 3), 12)
run(5, 3, 4, F(1, 2), 12)
