# Curated by Paata Ivanisvili
"""Exact verification of Proposition 2 of constructor_A6.md: forms of odd order s = 2H-1 that are positive in ONE dimension d, class (K2) with K >= 0.

Data (certificates_fd6.json): a list of records s, d, K, beta(u,v), W_0..W_K, l1, k, c.   Checked for each record, with rational numbers only:
 (1) v >= -K and u+v < d/2+1 for all pairs;  (2) vertex sum of V L = 2(s-1) p_s;  (3) structure (K2);
 (4) P(X,e) = sum_{u+v>=2} beta(u,v) r(u+v) prod_{-K<=j<v} |a_j|^2 * Im(prod_{v<=j<u} a_j)/eta,  a_j = X+e+j(h-j)+i eta (h-2j),  h = d/2, e = eta^2,
     r(n) = c(n)/c(H), c(n) = Gamma(h+1-n)/Gamma(n-1), is computed as a polynomial in X and e;
 (5) P(X_l,e) > 0 for all e >= 0, l = 0,...,l1-1, X_l = (l-1)(l+d-1)/4 (Sturm sequences);
 (6) (X'+e+c)^k P(X_{l1}+X',e) has only non-negative coefficients and a positive constant term; since X_l >= X_{l1} for l >= l1, P(X_l,e) > 0 for all l >= l1, e >= 0.
usage: python3 verify_fd.py            (standard library; uses the elementary functions of ../code_A/verify_alldim.py)
"""
import json
import os
import sys
import time
from fractions import Fraction as Fr
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
from verify_alldim import D, L_of, V, add, at_x, mul, p_s, positive_on_halfline, power, shift_x, vertex_sum  # noqa: E402


def big_P(beta, H, K, d):
    h = Fr(d, 2)
    r = {}
    for n in range(2, H + K + 1):
        v = Fr(1)
        for q in range(n, H):
            v *= (h - q) * (q - 1)
        for q in range(H, n):
            v /= (h - q) * (q - 1)
        r[n] = v
    top = max(u for u, _ in beta)
    e = {(0, 1): Fr(1)}
    A = {j: {(1, 0): Fr(1), (0, 1): Fr(1), (0, 0): Fr(j) * (h - j)} for j in range(-K, top)}
    A = {j: {k: v for k, v in p.items() if v != 0} for j, p in A.items()}
    B = {j: h - 2 * j for j in range(-K, top)}
    pre = {-K: {(0, 0): Fr(1)}}
    for j in range(-K, top):
        n2 = add(mul(A[j], A[j]), e, B[j] ** 2)
        pre[j + 1] = mul(pre[j], n2)
    tot = {}
    for v in sorted({v for _, v in beta}):
        re, im = {(0, 0): Fr(1)}, {}
        for u in range(v + 1, top + 1):
            a, b = A[u - 1], B[u - 1]
            re, im = add(mul(re, a), mul(e, im), -b), add(mul(im, a), re, b)
            if (u, v) in beta and u + v >= 2:
                tot = add(tot, mul(pre[v], im), beta[(u, v)] * r[u + v])
    return tot


def integer(p):
    den = 1
    for v in p.values():
        den = lcm(den, v.denominator)
    return {k: int(v * den) for k, v in p.items()}


def check(rec):
    s, d, K = rec["s"], rec["d"], rec["K"]
    H = (s + 1) // 2
    beta = {tuple(map(int, k.split(","))): Fr(v) for k, v in rec["beta"].items()}
    assert s % 2 == 1 and s < d and all(u > v >= -K and 2 * (u + v) < d + 2 for u, v in beta)
    L = L_of(beta, H)
    assert add(vertex_sum(V(L)), p_s(H), -2 * (s - 1)) == {}
    tot = {}
    assert len(rec["W"]) == K + 1
    for k, W in enumerate(rec["W"]):
        w = {tuple(m): Fr(c) for m, c in W}
        assert all(sum(m) == H - 1 + k and min(m) >= 0 for m in w)
        assert all(w.get((b, a, c), 0) == v for (a, b, c), v in w.items())
        assert sum(v for (a, b, c), v in w.items() if b == 0) == 0                      # W_k(1,0,1) = 0
        tot = add(tot, {(a - k, b - k, c - k): v for (a, b, c), v in mul(w, power(D, k)).items()})
    tot = mul(tot, {(1 - H, -H, 1 - H): Fr(1), (-H, 1 - H, 1 - H): Fr(-1)})
    assert add(tot, L, -1) == {}
    p = big_P(beta, H, K, d)
    X = lambda l: Fr((l - 1) * (l + d - 1), 4)
    l1 = rec["l1"]
    assert all(positive_on_halfline(at_x(p, X(l))) for l in range(l1))
    q = integer(shift_x(p, X(l1)))
    assert rec["c"] > 0 and rec["k"] >= 0
    for _ in range(rec["k"]):
        q = mul(q, {(1, 0): 1, (0, 1): 1, (0, 0): rec["c"]})
    assert all(v >= 0 for v in q.values()) and q[(0, 0)] > 0
    return len(beta), max(a for a, _ in p), max(b for _, b in p)


def main():
    t0 = time.time()
    print("Curated by Paata Ivanisvili\nOutput of verify_fd.py (exact rational arithmetic)")
    for rec in json.load(open(os.path.join(HERE, "certificates_fd6.json"))):
        nb, dx, de = check(rec)
        print("(s,d) = (%d,%d): K = %d, %d coefficients, degree of P: %d in X, %d in e; l < %d by Sturm, l >= %d with k = %d, c = %d: OK (%.0f s)"
              % (rec["s"], rec["d"], rec["K"], nb, dx, de, rec["l1"], rec["l1"], rec["k"], rec["c"], time.time() - t0), flush=True)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
