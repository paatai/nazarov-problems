# Curated by Paata Ivanisvili
"""Exact verification of the certificates in fixed dimension d1 (Section 6 of constructor_A.md).

Data (certificates_fd.json): a list of records {s, d, H, l0, k, c, beta}; s = 2H-1; beta(u,v), u > v >= 0, integers, u+v <= H:
      L = sum beta(u,v) (P^{u-H} Q^{v-H} - P^{v-H} Q^{u-H}) R^{1-u-v},   B = V L.
Checked, with rational numbers only (standard library):
 (1) vertex sum of B = 2(s-1) p_s;
 (2) L = (P-Q)(PQ)^{-H} R^{1-H} W(P,Q,R), W a polynomial, symmetric in P,Q, homogeneous of degree H-1, W(1,0,1)=0
     (all exponents u, v, H-u-v are >= 0, and the sum of beta(u,0) over u vanishes; see (2.3));
 (3) with Z = X+e, a_j = Z + j(d/2-j) + i eta (d/2-2j), e = eta^2, the polynomial
      P(X,e) = sum_{u+v>=2} beta(u,v) r(u+v) prod_{j<v}|a_j|^2 * eta^{-1} Im prod_{v<=j<u} a_j,   r(n) = c(n)/c(H) = prod_{n<=i<H} (d/2-i)(i-1),
     satisfies, with X_l = (l-1)(l+d-1)/4 and Delta = d^2/4:
      l >= l0: (X/Delta + e/Delta + c)^k P(X_{l0}+X, e) has only coefficients >= 0 and a positive constant term;
      l <  l0: (e/Delta + c)^k P(X_l, e) has only coefficients >= 0 and a positive constant term.
     Hence P(X_l,e) > 0 for all integers l >= 0 and all e >= 0.
usage: python3 verify_fd.py [file]
"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import comb

from verify_alldim import L_of, V, add, mul, p_s, vertex_sum

HERE = os.path.dirname(os.path.abspath(__file__))


def big_p(beta, H, d):
    h = Fr(d, 2)
    a = []
    for j in range(H):
        re = {(1, 0): Fr(1)}                            # variables (Z, e)
        if j * (h - j) != 0:
            re[(0, 0)] = j * (h - j)
        im = {(0, 0): h - 2 * j} if h != 2 * j else {}
        a.append((re, im))
    E = {(0, 1): Fr(1)}
    pre = [{(0, 0): Fr(1)}]
    for re, im in a:
        pre.append(mul(pre[-1], add(mul(re, re), mul(E, mul(im, im)))))

    def r(n):
        v = Fr(1)
        for i in range(n, H):
            v *= (h - i) * (i - 1)
        return v
    tot = {}
    for v in sorted({v for _, v in beta}):
        re, im = {(0, 0): Fr(1)}, {}
        acc = {}
        for j in range(v, max(u for u, w in beta if w == v)):
            A, B = a[j]
            re, im = add(mul(re, A), mul(E, mul(im, B)), -1), add(mul(re, B), mul(im, A))
            u = j + 1
            if (u, v) in beta and u + v >= 2:
                acc = add(acc, im, beta[(u, v)] * r(u + v))
        tot = add(tot, mul(pre[v], acc))
    out = {}                                            # Z = X + e
    for (i, j), v in tot.items():
        for m in range(i + 1):
            out[(i - m, j + m)] = out.get((i - m, j + m), 0) + v * comb(i, m)
    return {k: v for k, v in out.items() if v != 0}


def check_signs(q, k, c, two):
    """multiply by (X+e+c)^k (two) or (e+c)^k and test the signs"""
    for _ in range(k):
        r = {}
        for (i, j), v in q.items():
            if two:
                r[(i + 1, j)] = r.get((i + 1, j), 0) + v
            r[(i, j + 1)] = r.get((i, j + 1), 0) + v
            r[(i, j)] = r.get((i, j), 0) + c * v
        q = r
    return all(v >= 0 for v in q.values()) and q.get((0, 0), 0) > 0


def main():
    fn = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "certificates_fd.json")
    print("Curated by Paata Ivanisvili")
    print("Output of verify_fd.py (exact rational arithmetic)")
    recs = json.load(open(fn))
    for rec in recs:
        s, d, H, l0, k, c = rec["s"], rec["d"], rec["H"], rec["l0"], rec["k"], Fr(rec["c"])
        assert s == 2 * H - 1 and d > s and H + 1 <= Fr(d, 2) + 1
        beta = {tuple(map(int, t.split(","))): Fr(v) for t, v in rec["beta"].items()}
        assert all(u > v >= 0 and u + v <= H for u, v in beta) and sum(b for (u, v), b in beta.items() if v == 0) == 0
        assert add(vertex_sum(V(L_of(beta, H))), p_s(H), -2 * (s - 1)) == {}
        p = big_p(beta, H, d)
        D = Fr(d * d, 4)
        Xl = lambda l: Fr((l - 1) * (l + d - 1), 4)
        q = {}
        for (i, j), v in p.items():                     # X = X_{l0} + D X', e = D e'
            for m in range(i + 1):
                q[(m, j)] = q.get((m, j), 0) + v * comb(i, m) * Xl(l0) ** (i - m) * D ** (m + j)
        assert check_signs(q, k, c, True)
        for l in range(l0):
            q = {}
            for (i, j), v in p.items():
                q[(0, j)] = q.get((0, j), 0) + v * Xl(l) ** i * D ** j
            assert check_signs(q, k, c, False)
        print("s=%d, d=%d: vertex sum = %d p_s; P > 0 for all l >= 0, e >= 0 (l0=%d, k=%d, c=%s; %d coefficients beta): OK" % (s, d, 2 * (s - 1), l0, k, c, len(beta)), flush=True)
    print("ALL %d CERTIFICATES VERIFIED" % len(recs))


if __name__ == "__main__":
    main()
