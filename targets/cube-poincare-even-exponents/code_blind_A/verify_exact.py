"""Exact verification of the certificates (integers and fractions only, no floating point in any test).

A certificate file contains: q (even), D = 1 + c x^2, exponents k, K, the coefficients b_{j,d} of
    N(x,u,m) = q D^k m^(q-1) u + sum_{j=2..q} sum_d b_{j,d} x^d u^j m^(q-j),      F = N / D^k,
two lists of monomials m^a t^b u^e x^d (exponent vectors [a,b,e,d]) and two symmetric rational matrices.

What is verified:
 (1) the polynomial identity, in the variables (m,t,u,x) with w = m + t,
        D^K * [ w^q - u^q - m^q + F_x + F_u (m + x u - w) - x F ]  =  sum_i  z_i^T G_i z_i ,
 (2) every G_i is positive definite: all pivots of the exact LDL^T factorization are > 0,
 (3) no monomial of z_i is a pure m^a x^d (so every square vanishes at u = 0, w = m; information only).
(1) and (2) imply  w^q - u^q - m^q + F_x + F_u (m + x u - w) - x F >= 0  for all real x, u, w, m.
"""
import json, sys, time
from fractions import Fraction as Fr
from math import comb


def mul(A, B):
    R = {}
    for a, x in A.items():
        for b, y in B.items():
            e = (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])
            R[e] = R.get(e, 0) + x * y
    return {e: v for e, v in R.items() if v != 0}


def lin(*terms):
    R = {}
    for s, A in terms:
        for e, v in A.items():
            R[e] = R.get(e, 0) + s * v
    return {e: v for e, v in R.items() if v != 0}


def power(A, n):
    R = {(0, 0, 0, 0): Fr(1)}
    for _ in range(n):
        R = mul(R, A)
    return R


def diff(A, i):
    R = {}
    for e, v in A.items():
        if e[i]:
            f = list(e); f[i] -= 1
            R[tuple(f)] = v * e[i]
    return R


ONE = {(0, 0, 0, 0): Fr(1)}
M, T, U, X = [{tuple(int(i == j) for i in range(4)): Fr(1)} for j in range(4)]


def pivots(G):
    n = len(G)
    A = [r[:] for r in G]
    out = []
    for i in range(n):
        p = A[i][i]
        out.append(p)
        if p <= 0:
            return out
        for r in range(i + 1, n):
            f = A[r][i] / p
            if f:
                for s in range(i, n):
                    A[r][s] -= f * A[i][s]
    return out


def verify(path):
    t0 = time.time()
    C = json.load(open(path))
    q, k, K, c = C["q"], C["k"], C["K"], Fr(C["c"])
    assert q % 2 == 0 and c > 0 and (K >= k + 1 or (k == 0 and K == 0))
    D = lin((1, ONE), (c, mul(X, X)))
    N = mul(power(D, k), {(q - 1, 0, 1, 0): Fr(q)})
    for j, d, v in C["N"]:
        assert 2 <= j <= q and d >= 0
        N = lin((1, N), (Fr(v), {(q - j, 0, j, d): Fr(1)}))
    w = lin((1, M), (1, T))
    base = lin((1, power(w, q)), (-1, {(0, 0, q, 0): Fr(1)}), (-1, {(q, 0, 0, 0): Fr(1)}))
    # D^K F_x = D^(K-k) N_x - 2 c k x D^(K-k-1) N ,   D^K F_u = D^(K-k) N_u ,   D^K F = D^(K-k) N
    drift = lin((1, mul(X, U)), (-1, T))                       # m + x u - w
    lhs = lin((1, mul(power(D, K), base)),
              (1, mul(power(D, K - k), diff(N, 3))),
              (1, mul(power(D, K - k), mul(diff(N, 2), drift))),
              (-1, mul(power(D, K - k), mul(X, N))))
    if k > 0:
        lhs = lin((1, lhs), (-2 * c * k, mul(power(D, K - k - 1), mul(X, N))))
    rhs = {}
    allpiv = []
    for B, G in zip(C["bases"], C["gram"]):
        G = [[Fr(v) for v in row] for row in G]
        n = len(B)
        assert len(G) == n and all(len(r) == n for r in G)
        assert all(G[r][s] == G[s][r] for r in range(n) for s in range(n)), "not symmetric"
        assert len(set(map(tuple, B))) == n
        for r in range(n):
            for s in range(n):
                e = tuple(a + b for a, b in zip(B[r], B[s]))
                rhs[e] = rhs.get(e, 0) + G[r][s]
        p = pivots(G)
        allpiv.append((n, len(p) == n and all(v > 0 for v in p), min(p)))
    rhs = {e: v for e, v in rhs.items() if v != 0}
    identity = (lhs == rhs)
    vanish = all(b[1] + b[2] > 0 for B in C["bases"] for b in B)
    pd = all(ok for _, ok, _ in allpiv)
    print(f"{path}: q={q}, D=1+{c}x^2, k={k}, K={K}, unknown coefficients {len(C['N'])}, monomials in the identity {len(lhs)}")
    print("   identity exact:", identity, "| blocks:", [n for n, _, _ in allpiv],
          "| positive definite:", [ok for _, ok, _ in allpiv],
          "| smallest pivot (rounded for display):", [round(float(p), 5) for _, _, p in allpiv],
          "| squares vanish at u=0,w=m:", vanish)
    print("   RESULT:", "CERTIFICATE VALID" if identity and pd else "FAILED", f"({time.time()-t0:.1f} s)")
    return identity and pd


if __name__ == "__main__":
    ok = [verify(p) for p in sys.argv[1:]]
    sys.exit(0 if ok and all(ok) else 1)
