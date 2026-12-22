"""How the certificates were found (NOT part of the proof; the proof only uses verify_exact.py / verify_symbolic.py).

Ansatz: F = N/D^k, D = 1+c x^2, N = q D^k m^(q-1) u + sum_{j=2..q} b_j(x) u^j m^(q-j), deg b_j <= j-1+2k, b_j of parity j-1.
Variables (m,t,u,x) with w = m+t.  A semidefinite program maximizes lambda subject to
    D^K * P_F = sum_i z_i^T G_i z_i,   G_i >= lambda I,
where z_1, z_2 list the monomials m^a t^b u^e x^d, a+b+e = q/2, (b,e) != (0,0), d <= e+K, split by the parity of e+d.
Then the b_j are rounded to rationals, the Gram matrices are recomputed, rounded and projected exactly onto the
affine space of the identity (every matrix entry belongs to exactly one monomial, so the residual is distributed evenly).

usage: search_certificate.py q c k K denominator_b denominator_G out.json
    certificate_q4.json     : 4 1 0 0 1000 10000
    certificate_q6.json     : 6 1 0 0 1000 10000
    certificate_q8.json     : 8 4 1 2 100 1000
    certificate_q8_alt.json : 8 3 1 2 10 10000
(for q = 8 the polynomial ansatz k = 0 with K = 0, 1, 2 gave lambda < 0 for every c tried)
"""
import json, math, sys
from collections import defaultdict
from fractions import Fraction as Fr
import numpy as np
import cvxpy as cp


def pmul(A, B):
    R = defaultdict(Fr)
    for a, x in A.items():
        for b, y in B.items():
            R[tuple(i + j for i, j in zip(a, b))] += x * y
    return {k: v for k, v in R.items() if v != 0}


def padd(*terms):
    R = defaultdict(Fr)
    for s, A in terms:
        for a, x in A.items():
            R[a] += s * x
    return {k: v for k, v in R.items() if v != 0}


def ppow(A, n):
    R = {(0, 0, 0, 0): Fr(1)}
    for _ in range(n):
        R = pmul(R, A)
    return R


def pdiff(A, i):
    R = {}
    for a, x in A.items():
        if a[i] > 0:
            b = list(a); b[i] -= 1
            R[tuple(b)] = x * a[i]
    return R


def mon(m=0, t=0, u=0, x=0, c=1):
    return {(m, t, u, x): Fr(c)}


def L_term(N, c, k, K):
    """D^K (F_x + F_u (xu - t) - x F) for F = N/D^k"""
    D = padd((1, mon()), (Fr(c), mon(x=2)))
    main = padd((1, pdiff(N, 3)),
                (1, pmul(pdiff(N, 2), padd((1, mon(x=1, u=1)), (-1, mon(t=1))))),
                (-1, pmul(mon(x=1), N)))
    out = pmul(ppow(D, K - k), main)
    if k > 0:
        out = padd((1, out), (-2 * Fr(c) * k, pmul(ppow(D, K - k - 1), pmul(mon(x=1), N))))
    return out


def build(q, c, k, K):
    D = padd((1, mon()), (Fr(c), mon(x=2)))
    base = padd((1, ppow(padd((1, mon(m=1)), (1, mon(t=1))), q)), (-1, mon(u=q)), (-1, mon(m=q)))
    N1 = pmul({(q - 1, 0, 1, 0): Fr(q)}, ppow(D, k))
    const = padd((1, pmul(ppow(D, K), base)), (1, L_term(N1, c, k, K)))
    U = [(j, d) for j in range(2, q + 1) for d in range(j - 1 + 2 * k, -1, -2)]
    return const, U, [L_term(mon(u=j, m=q - j, x=d), c, k, K) for j, d in U]


def bases(q, K):
    h, B = q // 2, [[], []]
    for b in range(h + 1):
        for e in range(h + 1 - b):
            if b + e > 0:
                for d in range(e + K + 1):
                    B[(e + d) % 2].append((h - b - e, b, e, d))
    return B


def gram_sdp(const, B, L=()):
    """maximize lambda; the coefficients of the polynomials in L are free variables"""
    G = [cp.Variable((len(b), len(b)), symmetric=True) for b in B]
    a = cp.Variable(len(L)) if L else None
    lam = cp.Variable()
    rows = defaultdict(list)
    for b, g in zip(B, G):
        for r, e in enumerate(b):
            for s, f in enumerate(b):
                rows[tuple(x + y for x, y in zip(e, f))].append(g[r, s])
    keys = set(rows) | set(const) | {k for d in L for k in d}
    cons = [lam <= 1] + [g >> lam * np.eye(len(b)) for b, g in zip(B, G)]
    for key in sorted(keys):
        rhs = float(const.get(key, 0))
        for n, d in enumerate(L):
            if key in d:
                rhs = rhs + float(d[key]) * a[n]
        cons.append((cp.sum(cp.hstack(rows[key])) if key in rows else 0) == rhs)
    pr = cp.Problem(cp.Maximize(lam), cons)
    pr.solve(solver="CLARABEL")
    return lam.value, None if a is None else a.value, [g.value for g in G]


def exact_gram(P, B, Gnum, den):
    G = [[[Fr(round((g[r, s] + g[s, r]) / 2 * den), den) for s in range(len(b))] for r in range(len(b))] for b, g in zip(B, Gnum)]
    ent = defaultdict(list)
    for i, b in enumerate(B):
        for r, e in enumerate(b):
            for s, f in enumerate(b):
                ent[tuple(x + y for x, y in zip(e, f))].append((i, r, s))
    for key, idx in ent.items():
        res = P.get(key, Fr(0)) - sum(G[i][r][s] for i, r, s in idx)
        for i, r, s in idx:
            G[i][r][s] += res / len(idx)
    return G


if __name__ == "__main__":
    q, c, k, K = int(sys.argv[1]), Fr(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    den_b, den_G, out = int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
    const, U, L = build(q, c, k, K)
    B = bases(q, K)
    lam, a, _ = gram_sdp(const, B, L)
    print("free coefficients: lambda = %.6f" % lam)
    b = [Fr(round(v * den_b), den_b) for v in a]
    P = padd((1, const), *zip(b, L))
    lam, _, Gn = gram_sdp(P, B)
    print("rounded coefficients: lambda = %.6f" % lam)
    G = exact_gram(P, B, Gn, den_G)
    json.dump({"q": q, "c": str(c), "k": k, "K": K, "N": [[j, d, str(v)] for (j, d), v in zip(U, b)],
               "bases": B, "gram": [[[str(v) for v in row] for row in g] for g in G]}, open(out, "w"))
    print("written", out, "- now run verify_exact.py and verify_symbolic.py on it")
