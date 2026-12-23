# Curated by Paata Ivanisvili
"""Exact verification of the positive forms of large order (Theorem 7 of constructor_A3.md).

Data (certificates_strip.json): records {s, d, l0, kappa, k, c}; s = 2H-1 odd, d > s an integer; k >= 0 and c > 0 integers
(k = 0 if absent); kappa: "p,q,r" -> rational,
0 <= p < q < r, p+q+r = H.  The form is the kernel of [I] plus the null forms of the triples:
   L = L_0 + sum kappa_t L_t,
   L_0: beta(H,0) = 1, beta(1,0) = -1;   L_t for t = (p,q,r): beta(q,p) = 1, beta(r,q) = 1, beta(r,p) = -1,
   L(beta) = sum beta(u,v) (P^{u-H} Q^{v-H} - P^{v-H} Q^{u-H}) R^{1-u-v},   B = V L,  V = P dP - Q dQ + (P-Q) dR.
Checked, with integers and rational numbers only (standard library):
 (1) u > v >= 0, u+v <= H for all pairs, sum over u of beta(u,0) = 0;
 (2) the vertex sum of V L is 2(s-1) p_s (identity of Laurent polynomials);
 (3) the polynomial  P(X,e) = sum_{u+v>=2} beta(u,v) r(u+v) prod_{j<v}|a_j|^2 eta^{-1} Im prod_{v<=j<u} a_j,
     a_j = X+e+j(h-j) + i eta (h-2j), e = eta^2, h = d/2, r(n) = prod_{n<=i<H} (h-i)(i-1)   ((2.10) of constructor_A.md),
     is positive at X = X_l = (l-1)(l+d-1)/4 for all integers l >= 0 and all e >= 0:
      l >= l0: all coefficients of (X'+e+c)^k P(X_{l0}+X', e) are >= 0 and the constant term is > 0;
      l <  l0: all coefficients of (e+c)^k P(X_l, e) are >= 0 and the constant term is > 0.
By Proposition 2.6 of constructor_A.md the pair (s,d) is positive.
usage: python3 verify_strip.py [file]
"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- (2): Laurent polynomials in P, Q, R : dict (i,j,k) -> Fraction ----------
def add_to(p, k, v):
    v = p.get(k, 0) + v
    if v == 0:
        p.pop(k, None)
    else:
        p[k] = v


def V(L):
    r = {}
    for (i, j, k), v in L.items():                       # V(P^i Q^j R^k) = (i-j) P^i Q^j R^k + k (P-Q) P^i Q^j R^{k-1}
        add_to(r, (i, j, k), (i - j) * v)
        add_to(r, (i + 1, j, k - 1), k * v)
        add_to(r, (i, j + 1, k - 1), -k * v)
    return r


def vertex_sum(B):
    r = {}
    for (i, j, k), v in B.items():                       # B(P,Q,R) + B(P,R,Q) + B(Q,R,P)
        for key in ((i, j, k), (i, k, j), (k, i, j)):
            add_to(r, key, v)
    return r


def check_vertex_sum(beta, H, s):
    L = {}
    for (u, v), b in beta.items():
        add_to(L, (u - H, v - H, 1 - u - v), b)
        add_to(L, (v - H, u - H, 1 - u - v), -b)
    S = vertex_sum(V(L))
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):       # subtract 2(s-1) p_s, p_s = 1/2 sum (P+Q-R)(PQ)^{-H}
        for m, c in ((i, 1), (j, 1), (k, -1)):
            e = [0, 0, 0]
            e[i] -= H
            e[j] -= H
            e[m] += 1
            add_to(S, tuple(e), -(s - 1) * c)
    return not S


# ---------- (3): integer polynomials in (X', e): list over powers of e of lists over powers of X' ----------
def scale(p, c):
    return [[c * x for x in row] for row in p]


def add(p, q):
    n = max(len(p), len(q))
    out = []
    for k in range(n):
        a = p[k] if k < len(p) else []
        b = q[k] if k < len(q) else []
        if len(a) < len(b):
            a, b = b, a
        out.append([x + b[i] if i < len(b) else x for i, x in enumerate(a)])
    return out


def mul_lin(p, c, bivar):
    """p * (4X' + 4e + c)   (4e + c if not bivar)"""
    n = len(p)
    out = []
    for k in range(n + 1):
        a = p[k] if k < n else []
        b = p[k - 1] if k >= 1 else []
        m = max(len(a) + (1 if bivar and a else 0), len(b))
        row = [0] * m
        for i, x in enumerate(a):
            row[i] += c * x
            if bivar:
                row[i + 1] += 4 * x
        for i, x in enumerate(b):
            row[i] += 4 * x
        out.append(row)
    while out and not any(out[-1]):
        out.pop()
    return out


def times_e(p):
    return [[]] + p


def big_p(beta, H, d, X4, bivar):
    """P(X,e) times a positive constant, integer coefficients, in X' = X - X4/4 (or X = X4/4 fixed) and e"""
    r = {H: Fr(1)}
    for n in range(H - 1, 1, -1):
        r[n] = r[n + 1] * (Fr(d, 2) - n) * (n - 1)
    # 4 a_j = 4X' + 4e + C_j + i eta I_j, with 4X = X4 + 4X'
    C = [X4 + 2 * j * d - 4 * j * j for j in range(H + 1)]
    I = [2 * d - 8 * j for j in range(H + 1)]
    pairs = {}
    for (u, v), b in beta.items():
        if u + v >= 2 and b != 0:
            pairs.setdefault(v, {})[u] = b * r[u + v] / Fr(4) ** (u + v)
    D = lcm(*[c.denominator for x in pairs.values() for c in x.values()])
    tot = []
    pre = [[1]]
    for v in range(max(pairs) + 1):
        if v in pairs:
            re, im = pre, []
            for u in range(v + 1, max(pairs[v]) + 1):
                j = u - 1
                re, im = add(mul_lin(re, C[j], bivar), scale(times_e(im), -I[j])), add(scale(re, I[j]), mul_lin(im, C[j], bivar))
                if u in pairs[v]:
                    c = pairs[v][u]
                    tot = add(tot, scale(im, c.numerator * (D // c.denominator)))
        pre = add(mul_lin(mul_lin(pre, C[v], bivar), C[v], bivar), scale(times_e(pre), I[v] ** 2))
    return tot


def times_power(p, k, c, bivar):
    """p * (X'+e+c)^k  (or p * (e+c)^k)"""
    for _ in range(k):
        out = []
        for m in range(len(p) + 1):
            a = p[m] if m < len(p) else []
            b = p[m - 1] if m >= 1 else []
            row = [0] * max(len(a) + (1 if bivar and a else 0), len(b))
            for i, x in enumerate(a):
                row[i] += c * x
                if bivar:
                    row[i + 1] += x
            for i, x in enumerate(b):
                row[i] += x
            out.append(row)
        while out and not any(out[-1]):
            out.pop()
        p = out
    return p


def nonneg(p):
    return all(x >= 0 for row in p for x in row) and p[0][0] > 0


def verify(rec):
    s, d, l0 = rec["s"], rec["d"], rec["l0"]
    H = (s + 1) // 2
    assert s == 2 * H - 1 and d > s and H >= 3
    beta = {(H, 0): Fr(1), (1, 0): Fr(-1)}
    for t, k in rec["kappa"].items():
        p, q, r = (int(x) for x in t.split(","))
        assert 0 <= p < q < r and p + q + r == H
        for pair, sg in (((q, p), 1), ((r, q), 1), ((r, p), -1)):
            beta[pair] = beta.get(pair, Fr(0)) + sg * Fr(k)
    beta = {k: v for k, v in beta.items() if v != 0}
    assert all(u > v >= 0 and u + v <= H for u, v in beta)
    assert sum(b for (u, v), b in beta.items() if v == 0) == 0
    assert check_vertex_sum(beta, H, s)
    k, c = int(rec.get("k", 0)), int(rec.get("c", 1))
    assert k >= 0 and c > 0
    assert nonneg(times_power(big_p(beta, H, d, (l0 - 1) * (l0 + d - 1), True), k, c, True))
    for l in range(l0):
        assert nonneg(times_power(big_p(beta, H, d, (l - 1) * (l + d - 1), False), k, c, False)), "l=%d" % l
    return len(beta)


def main():
    fn = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "certificates_strip.json")
    print("Curated by Paata Ivanisvili")
    print("Output of verify_strip.py (exact arithmetic)")
    recs = json.load(open(fn))
    for rec in recs:
        n = verify(rec)
        print("s=%d, d=%d (d-s=%d): vertex sum = 2(s-1) p_s; P(X_l,e) > 0 for all l >= 0, e >= 0 (l0=%d, k=%d, %d null forms, %d coefficients beta): OK"
              % (rec["s"], rec["d"], rec["d"] - rec["s"], rec["l0"], rec.get("k", 0), len(rec["kappa"]), n), flush=True)
    print("ALL %d CERTIFICATES VERIFIED" % len(recs))


if __name__ == "__main__":
    main()
