"""Curated by Paata Ivanisvili
N197, second reading: exact integer computation for T. Correia, "Certified local algorithms for independent sets and Max-Cut in large-girth
regular graphs" (version 1.0), Section 3 and Table 2. Written from the text of Section 3 only.

State before a round: z (open stubs = z^2), x[i] = number of live nodes of degree i, unit 1/(dV) per original vertex.
All masses are integers; every rounding is a floor that is realized by a coin (forward) or lowers a lower bound (backward).
usage: python3 second_reading_exact.py d [D C]   (d = 3, 4, 5, 6; default D, C as in the text)"""
import sys
from math import comb, factorial
from itertools import combinations_with_replacement as cwr

d = int(sys.argv[1]); U = 10 ** 22; V = U * U; L = 2520; K = 9
D, C = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else ((40000, 200) if d == 3 else (4000, 60)); delta = U // D
LISTS = {1: [(j,) for j in range(1, 10)], 2: list(cwr(range(1, 10), 2)),
         3: [J for J in cwr(range(3, 8), 3) if J[2] >= 4], 4: [J for J in cwr(range(3, 8), 4) if J[2] + J[3] >= 8]}


def coef(J):
    r = factorial(len(J))
    for i in set(J): r //= factorial(J.count(i))
    return r


COEF = {J: coef(J) for k in LISTS for J in LISTS[k]}


def dec(m): return f'0.{m * 10 ** 16 // (d * V):016d}'                          # density, cut after 16 digits


def choose(z, x):
    M = delta * z
    if 20 * x[1] > M: return 'star', 1, min(x[1], M)
    if 10 * x[2] > M: return 'star', 2, min(x[2], M)
    j = max(i for i in range(1, K + 1) if 10 * x[i] > M)
    if d >= 4 and j <= d:
        if 10 * x[3] > M: return 'star', 3, min(x[3], M)
        if d >= 5 and 10 * x[4] > M: return 'star', 4, min(x[4], M)
    return 'del', j, min(x[j], 3 * M)


def flows(z, x, kind, k, t):
    """e, a, used stars f[J], retained flows W[i][j], y"""
    T = sum(i * x[i] for i in range(1, K + 1)); e = L * -((k * t - T) // (L * z)); assert 0 < e < z
    a, r = divmod(T - z * e, k); assert r == 0 and 0 < a <= x[k] and T <= z * z
    y = list(x); y[k] -= a; f = {}; used = [0] * (K + 1)
    if kind == 'star':
        num = [0] + [j * y[j] * e ** (j - 1) for j in range(1, K + 1)]
        for J in LISTS[k]:
            n = a * COEF[J]
            for j in J: n *= num[j]
            if n:
                fj = L * (n // (L * z ** (sum(J) + k)))
                if fj:
                    f[J] = fj
                    for j in J: used[j] += fj
    W = [[0] * (K + 1) for _ in range(K + 1)]
    for i in range(1, K + 1):
        if y[i]:
            zi = z ** i
            for h in range(i + 1):
                n = y[i] * comb(i, h) * (z - e) ** h * e ** (i - h)
                if h == 1: n -= used[i] * zi; assert n >= 0
                W[i][i - h] = L * (n // (L * zi))
    return e, a, f, W, y, used


z, x = d * U, [0] * (K + 1); x[d] = L * (d * V // L); hist = []; base = 0; count = {}
while C * z > U:
    kind, k, t = choose(z, x); e, a, f, W, y, used = flows(z, x, kind, k, t); hist.append((z, x, kind, k, t)); count[kind, k] = count.get((kind, k), 0) + 1
    base += sum(f.values()) + sum(W[i][0] for i in range(1, K + 1))
    nx = [0] + [sum(W[i][j] for i in range(j, K + 1)) for j in range(1, K + 1)]
    if k >= 2:
        for J, fj in f.items():
            m = J[0] + J[1] - 2
            if m == 0: base += fj
            elif m <= K: nx[m] += fj
    z, x = e, nx
T0 = len(hist); print(f'd={d}: rounds {T0}, base {dec(base)}, types {dict(sorted(count.items()))}', flush=True)

Y = [[0] * (K + 1) for _ in range(K + 1)]; bonus = 0; xp = x
for i in range(1, K + 1): Y[i][0] = x[i]
for z, x, kind, k, t in reversed(hist):
    e, a, f, W, y, used = flows(z, x, kind, k, t)
    P = [[V] + [0] * K] + [[V * c // xp[j] if xp[j] else 0 for c in Y[j]] for j in range(1, K + 1)]      # P[j][c], P[j][j] = selected
    N = [[0] * (K + 1) for _ in range(K + 1)]
    for i in range(1, K + 1):
        N[i][i] += W[i][0]
        for j in range(1, i + 1):
            if W[i][j]:
                N[i][i] += W[i][j] * P[j][j] // V
                for c in range(j): N[i][c] += W[i][j] * P[j][c] // V
        N[i][0] += y[i] - used[i] - sum(W[i])                                       # discarded passive nodes: excluded, no marks
    if kind == 'del':
        H = sum((i - j) * W[i][j] * sum(P[j][:j]) // V for i in range(2, K + 1) for j in range(1, i)); b = V * H // (z * (z - e)); assert 0 <= b <= V
        for j in range(k + 1): N[k][j] += a * comb(k, j) * b ** j * (V - b) ** (k - j) // V ** k
        bonus += a * b ** k // V ** k
    else:
        N[k][0] += a - sum(f.values())                                              # unused centres
        for J, fj in f.items():
            if k == 1: N[1][1] += fj; N[J[0]][0] += fj; continue
            i, j = J[0], J[1]; m = i + j - 2
            for r in J[2:]: N[r][0] += fj
            if m == 0: N[1][1] += 2 * fj; N[k][0] += fj; continue
            if m > K: N[k][k] += fj; N[i][0] += fj; N[j][0] += fj; continue
            q = fj * P[m][m] // V; N[i][i] += q; N[j][j] += q; N[k][0] += q
            for c in range(m):
                if not P[m][c]: continue
                if k > 2: q = fj * P[m][c] // V; N[k][k] += q; N[i][0] += q; N[j][0] += q; continue
                for l in range(max(0, c - j + 1), min(c, i - 1) + 1):
                    q = fj * P[m][c] * comb(i - 1, l) * comb(j - 1, c - l) // (V * comb(m, c))
                    if l == i - 1: N[i][i] += q; N[2][0] += q; N[j][c - l + 1] += q
                    elif c - l == j - 1: N[j][j] += q; N[2][0] += q; N[i][l + 1] += q
                    else: N[2][2] += q; N[i][l] += q; N[j][c - l] += q
    assert all(0 <= sum(N[i]) <= x[i] and min(N[i]) >= 0 for i in range(1, K + 1))
    Y, xp = N, x
tot = base + bonus; sel = sum(Y[i][i] for i in range(1, K + 1))
claim = {3: 445464, 4: 400880, 5: 365276, 6: 336039}[d]
print(f'd={d}: bonus {dec(bonus)}, total {dec(tot)}, final mass of the colour "selected" (lower bound) {dec(sel)}')
if len(sys.argv) <= 3: print(f'd={d}: total > 0.{claim} in exact integers: {tot * 10 ** 6 > claim * d * V}')
