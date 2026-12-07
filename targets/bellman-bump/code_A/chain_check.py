"""Exact check of the chain configuration used in constructor_A.md, Theorem A.

I_0 = [0,1]; D_j = [0, 2^-j] (j = 0..M, M = m*n); annuli R_j = [2^-(j+1), 2^-j].
u = 2^M on D_M, 0 elsewhere.  v = (3/2) s 2^-j on R_j, v = s 2^-M on D_M.
Charged intervals: J_k = D_{mk}, k = 0..n, with a = 1 - 2^-m (k < n), a = 1 (k = n).
We recompute every Bellman point x_I = (u_I, v_I, L_I, A_I) from the definitions (finite sums),
check the dyadic dynamics, the membership in the domain, the products along the segments joining
the two children, and the telescoped lower bound.  Everything in exact rationals.
"""
from fractions import Fraction as Fr
import math, sys


def build(m, n, s):
    M = m * n
    # dyadic intervals that matter: D_j (j=0..M), R_j (j=0..M-1), and the two halves of D_M
    # (all other dyadic intervals lie inside some R_j or inside D_M, where u, v are constant
    #  and no interval is charged, so their Bellman points equal that of R_j or of the halves of D_M).
    a = {}
    for k in range(n + 1):
        a[m * k] = (1 - Fr(1, 2 ** m)) if k < n else Fr(1)
    pts = {}
    # averages of u and v on D_j
    for j in range(M + 1):
        length = Fr(1, 2 ** j)
        int_u = Fr(1)  # all mass of u sits in D_M
        int_v = s * Fr(1, 2 ** M) * Fr(1, 2 ** M)  # on D_M
        for i in range(j, M):
            int_v += Fr(3, 2) * s * Fr(1, 2 ** i) * Fr(1, 2 ** (i + 1))
        uj, vj = int_u / length, int_v / length
        # A and L from the definitions: sums over charged D_i, i >= j
        A = sum((a[i] * Fr(1, 2 ** i) for i in a if i >= j), Fr(0)) / length
        L = Fr(0)
        for i in a:
            if i >= j:
                ui = Fr(2 ** i)
                vi = s * Fr(1, 2 ** i)
                L += a[i] * ui * vi * Fr(1, 2 ** i)
        L /= length
        pts[('D', j)] = (uj, vj, L, A)
    for j in range(M):
        pts[('R', j)] = (Fr(0), Fr(3, 2) * s * Fr(1, 2 ** j), Fr(0), Fr(0))
    pts[('H', M)] = (Fr(2 ** M), s * Fr(1, 2 ** M), Fr(0), Fr(0))  # halves of D_M
    return a, pts


def check(m, n, s, P, delta, c, d1, verbose=False):
    a, pts = build(m, n, s)
    M = m * n
    ok = True
    # 1. dynamics x_I = (x_+ + x_-)/2 + a_I (0,0,u v,1) for I = D_j
    for j in range(M + 1):
        x = pts[('D', j)]
        kids = (pts[('D', j + 1)], pts[('R', j)]) if j < M else (pts[('H', M)], pts[('H', M)])
        aj = a.get(j, Fr(0))
        e = (0, 0, x[0] * x[1], 1)
        for t in range(4):
            if x[t] != (kids[0][t] + kids[1][t]) / 2 + aj * e[t]:
                ok = False
                print('dynamics fail', j, t)
    # 2. domain: uv <= delta/?, L <= P sqrt(uv), A in [0,1]; charged points have L >= uv
    for key, x in pts.items():
        u, v, L, A = x
        if not (0 <= A <= 1 and u * v <= s and L >= 0 and L * L <= P * P * u * v):
            ok = False
            print('domain fail', key, x)
    for j in a:
        u, v, L, A = pts[('D', j)]
        if L < u * v:
            ok = False
            print('charged point below L=uv', j)
    # 3. segments [x_R, x_D(j+1)]: max of product along the segment, and L <= P sqrt(uv)
    worst = Fr(0)
    for j in range(M):
        p, q = pts[('R', j)], pts[('D', j + 1)]
        for i in range(0, 401):
            t = Fr(i, 400)
            u = p[0] + t * (q[0] - p[0]); v = p[1] + t * (q[1] - p[1]); L = p[2] + t * (q[2] - p[2])
            worst = max(worst, u * v / s)
            if L * L > P * P * u * v:
                ok = False
                print('segment leaves L<=P sqrt(uv)', j, t)
    # 4. telescoped bound: 1 >= n s (1-2^-m)(c - d1 (1+2^-m)/2) + s (c - d1/2)
    lower = n * s * (1 - Fr(1, 2 ** m)) * (c - d1 * (1 + Fr(1, 2 ** m)) / 2) + s * (c - d1 / 2)
    if verbose:
        print(f'm={m} n={n}: dynamics/domain ok={ok}; max uv/s on segments = {float(worst):.6f} (9/8 = 1.125);'
              f' telescoped lower bound for B(x_I0) = {float(lower):.4f} vs u_I0 = 1')
    return ok, worst, lower


if __name__ == '__main__':
    s = Fr(1, 100); P = Fr(1, 2); delta = Fr(9, 8) * s
    c = Fr(1); d1 = Fr(19, 10)  # d1 < 2c
    for m in (1, 2, 3, 5):
        for n in (3, 10):
            check(m, n, s, P, delta, c, d1, verbose=True)
    # how large n must be for a contradiction with d1 = 1.9 c, m = 6
    m = 6
    per_step = s * (1 - Fr(1, 2 ** m)) * (c - d1 * (1 + Fr(1, 2 ** m)) / 2)
    print('per charged step gain (m=6, d1=1.9c):', float(per_step), ' n needed > ', math.ceil(1 / per_step))
