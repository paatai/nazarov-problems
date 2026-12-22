#!/usr/bin/env python3
"""Exact check of the example (Theorem 4): formula for G0, bounds for the norm,
the mean, the exponential moment; growth of the best kappa along the family."""
from fractions import Fraction as Fr
import math
from chain_tests import solve, eye, psd, gauge, certified_norm

for L in list(range(1, 9)) + [12, 16, 24]:
    n = L + 3                                  # x=0, v_i=i+1, y=L+2
    X, Y, v = 0, L + 2, (lambda i: i + 1)
    r = [[Fr(0)] * n for _ in range(n)]
    def edge(a, b, c):
        r[a][b] = r[b][a] = Fr(c)
    edge(X, v(0), 1); edge(v(L), Y, 2 ** L); edge(X, Y, L)
    for i in range(L):
        edge(v(i), v(i + 1), 2 ** (i + 1))
    Lam = Fr(2 ** (L + 1) * L)
    B = [[-r[i][j] if i != j else sum(r[i]) + (Lam if i == Y else 0) for j in range(n)] for i in range(n)]
    G = solve(B, eye(n))
    assert all(G[i][Y] == 1 / Lam for i in range(n))
    rr = Fr(L, L + 1)
    G0 = lambda i, j: Fr(1, 2 ** max(i, j)) - rr / (1 + rr) * Fr(1, 2 ** (i + j))
    for i in range(L + 1):
        for j in range(L + 1):
            assert G[v(i)][v(j)] == G0(i, j) + 1 / Lam
            assert 0 <= G0(i, j) <= Fr(1, 2 ** max(i, j))
        assert G[X][v(i)] == G0(0, i) / (L + 1) + 1 / Lam
        assert Fr(1, 2 ** (i + 1)) <= G0(0, i) <= Fr(1, 2 ** i)
    # norm for b = 1 on span of the v_i
    om = [Fr(2) ** i for i in range(L + 1)]
    T = [[G[v(i)][v(j)] * om[j] for j in range(L + 1)] for i in range(L + 1)]
    nT = certified_norm(T, om)
    T0 = [[G0(i, j) * om[j] for j in range(L + 1)] for i in range(L + 1)]
    n0 = certified_norm(T0, om)
    assert Fr(1, 2) <= nT <= 7 and Fr(1, 2) <= n0 < Fr(59, 10)
    # best kappa for m=1 and lower bound of kappa for every m (Ptolemy quotient)
    rho4 = lambda a, b: 1 / G[a][b]
    pt = Fr(0)
    for a in range(n):
        for b in range(n):
            for c in range(n):
                pt = max(pt, rho4(a, c) * rho4(b, Y) / max(rho4(a, b) * rho4(c, Y), rho4(b, c) * rho4(a, Y)))
    out = []
    for rho in (Fr(1, 2), Fr(9, 10)):
        b = rho / nT
        q = [Fr(0)] + [b * o for o in om] + [Fr(0)]
        U = [[G[i][j] * q[j] for j in range(n)] for i in range(n)]
        mean = sum(U[X])
        g = gauge(U)
        assert min(g) >= 1
        assert mean <= 2 * b <= 4 * rho and rho / 7 <= b <= 2 * rho
        low = math.exp(float(rho) * (L + 1) / 14) / (L + 1)
        assert float(g[X]) >= math.exp(float(b) * (L + 1) / 2) / (L + 1) >= low * (1 - 1e-12)
        out.append('rho=%s mean=%.4f gauge(x)=%.6g gauge(v0)=%.6g log(gauge)/mean=%.3f' % (rho, mean, g[X], g[1], math.log(g[X]) / mean))
    print('L=%2d ||T||/b=%.4f ||T0||/b=%.4f  kappa>=%.3f |' % (L, nT, n0, math.sqrt(pt) / 2), ' | '.join(out))
print('all exact assertions hold')
