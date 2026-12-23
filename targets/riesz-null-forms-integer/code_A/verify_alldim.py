# Curated by Paata Ivanisvili
"""Exact verification of the forms of order s = 5, 7, 9, 11, 13 that are positive in ALL dimensions (Section 5 of constructor_A.md).

Data (forms_alldim.json): for each s = 2H-1 the integer K, the coefficients beta(u,v), u > v, of
      L = sum beta(u,v) (P^{u-H} Q^{v-H} - P^{v-H} Q^{u-H}) R^{1-u-v},
the polynomials W_0,...,W_K, and for s = 13 the sum-of-squares data.  B = V L, V = P d_P - Q d_Q + (P-Q) d_R.
Checked, with rational numbers only:
 (1) vertex sum:  B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = 2(s-1) p_s;
 (2) structure:   L = (P-Q)(PQ)^{-H} R^{1-H} sum_k (D/(PQR))^k W_k,  W_k symmetric in P,Q, homogeneous of degree H-1+k, W_k(1,0,1)=0;
 (3) the polynomial Pi(x,e) of (2.7) is recomputed from beta and Pi(x_n,e) > 0 for all x_n=(n-1)/2, n=0,1,2,..., and all e >= 0.
usage: python3 verify_alldim.py            (only the standard library)
"""
import json
import os
from fractions import Fraction as Fr
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- polynomials as dictionaries exponent tuple -> Fraction
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0:
            del r[k]
    return r


def mul(p, q):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(a + b for a, b in zip(k, l))
            r[m] = r.get(m, 0) + v * w
    return {k: v for k, v in r.items() if v != 0}


def power(p, n):
    r = {tuple([0] * len(next(iter(p)))): Fr(1)}
    for _ in range(n):
        r = mul(r, p)
    return r


# ---------- Laurent polynomials in P,Q,R
def L_of(beta, H):
    L = {}
    for (u, v), b in beta.items():
        L = add(L, {(u - H, v - H, 1 - u - v): b, (v - H, u - H, 1 - u - v): -b})
    return L


def V(L):
    r = {}
    for (a, b, c), v in L.items():
        for k, co in (((a, b, c), a - b), ((a + 1, b, c - 1), c), ((a, b + 1, c - 1), -c)):
            if co:
                r[k] = r.get(k, 0) + v * co
    return {k: v for k, v in r.items() if v != 0}


def vertex_sum(B):
    r = {}
    for (a, b, c), v in B.items():                      # B(P,Q,R) + B(P,R,Q) + B(Q,R,P)
        for k in ((a, b, c), (a, c, b), (c, a, b)):
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def p_s(H):
    r = {}
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):   # (X+Y-Z)/(2 (XY)^H)
        for m, sg in ((i, 1), (j, 1), (k, -1)):
            e = [0, 0, 0]
            e[i] -= H
            e[j] -= H
            e[m] += 1
            r[tuple(e)] = r.get(tuple(e), 0) + Fr(sg, 2)
    return r


D = {(2, 0, 0): Fr(1), (0, 2, 0): Fr(1), (0, 0, 2): Fr(1), (1, 1, 0): Fr(-2), (0, 1, 1): Fr(-2), (1, 0, 1): Fr(-2)}


# ---------- the polynomial Pi(x,e), formula (2.7)
def Pi(beta, H, K):
    top = max(u for u, _ in beta)
    pre = {-K: {(0, 0): Fr(1)}}
    for j in range(-K, top):
        pre[j + 1] = mul(pre[j], {(2, 0): Fr(1), (1, 0): Fr(2 * j), (0, 0): Fr(j * j), (0, 1): Fr(1)} if j else {(2, 0): Fr(1), (0, 1): Fr(1)})
    tot = {}
    for (u, v), b in beta.items():
        assert v >= -K and u > v
        if u + v < 2:
            continue                                    # 1/Gamma(u+v-1) = 0
        re, im = {(0, 0): Fr(1)}, {}                    # product of (x+j+i eta), im divided by eta
        for j in range(v, u):
            xj = {(1, 0): Fr(1), (0, 0): Fr(j)} if j else {(1, 0): Fr(1)}
            re, im = add(mul(re, xj), mul({(0, 1): Fr(1)}, im), -1), add(mul(im, xj), re)
        tot = add(tot, mul(pre[v], im), b * Fr(factorial(H - 2), factorial(u + v - 2)))
    return tot


def at_x(p, x):
    r = {}
    for (i, j), v in p.items():
        r[j] = r.get(j, 0) + v * x ** i
    return [r.get(j, Fr(0)) for j in range(max(r) + 1)]


def shift_x(p, x0):
    r = {}
    for (i, j), v in p.items():
        q = power({(1, 0): Fr(1), (0, 0): Fr(x0)}, i) if x0 else {(i, 0): Fr(1)}
        r = add(r, mul(q, {(0, j): v}))
    return r


# ---------- Sturm sequences: number of zeros of a polynomial (list of coefficients) in (0,infinity)
def trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def rem(a, b):
    a = a[:]
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        for i in range(len(b)):
            a[len(a) - len(b) + i] -= f * b[i]
        a = trim(a[:-1])
        if not a:
            break
    return a


def positive_on_halfline(p):
    """p(e) > 0 for all e >= 0"""
    p = trim(p)
    if not p or p[0] <= 0 or p[-1] <= 0:
        return False
    if all(c >= 0 for c in p):
        return True
    seq = [p, trim([i * c for i, c in enumerate(p)][1:])]
    while seq[-1]:
        r = rem(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])
    changes = lambda s: sum(1 for a, b in zip(s, s[1:]) if a * b < 0)
    s0 = [q[0] for q in seq if q[0] != 0]
    s1 = [q[-1] for q in seq]
    return changes(s0) - changes(s1) == 0


def ldl_positive(M):
    A = [r[:] for r in M]
    n = len(A)
    for i in range(n):
        if A[i][i] <= 0:
            return False
        for j in range(i + 1, n):
            f = A[j][i] / A[i][i]
            for k in range(i, n):
                A[j][k] -= f * A[i][k]
    return True


def main():
    data = json.load(open(os.path.join(HERE, "forms_alldim.json")))
    print("Curated by Paata Ivanisvili")
    print("Output of verify_alldim.py (exact rational arithmetic)")
    for s in sorted(map(int, data)):
        d = data[str(s)]
        H, K = d["H"], d["K"]
        assert s == 2 * H - 1
        beta = {tuple(map(int, k.split(","))): Fr(v) for k, v in d["beta"].items()}
        L = L_of(beta, H)
        assert add(vertex_sum(V(L)), p_s(H), -2 * (s - 1)) == {}
        tot = {}
        for k, W in enumerate(d["W"]):
            w = {tuple(m): Fr(c) for m, c in W}
            assert all(sum(m) == H - 1 + k and min(m) >= 0 for m in w)
            assert all(w.get((b, a, c), 0) == v for (a, b, c), v in w.items())
            assert sum(v for (a, b, c), v in w.items() if b == 0) == 0                  # W_k(1,0,1) = 0
            t = mul(w, power(D, k))
            tot = add(tot, {(a - k, b - k, c - k): v for (a, b, c), v in t.items()})
        tot = mul(tot, {(1 - H, -H, 1 - H): Fr(1), (-H, 1 - H, 1 - H): Fr(-1)})
        assert add(tot, L, -1) == {}
        p = Pi(beta, H, K)
        cert = d["cert"]
        first = cert["n0"]
        x0 = Fr(first - 1, 2)
        for n in range(first):
            assert positive_on_halfline(at_x(p, Fr(n - 1, 2)))
        q = shift_x(p, x0)
        if cert["type"] == "coefficients":
            assert all(v >= 0 for v in q.values()) and q[(0, 0)] > 0
        elif cert["type"] == "discriminant":            # q = A e^2 + B e + C : A,C > 0 and 4AC-B^2 > 0 on X >= 0
            A, B, C = ({(i,): v for (i, j), v in q.items() if j == m} for m in (2, 1, 0))
            assert max(j for _, j in q) == 2
            disc = add(mul({(0,): Fr(4)}, mul(A, C)), mul(B, B), -1)
            for f in (A, C, disc):
                assert positive_on_halfline([f.get((i,), Fr(0)) for i in range(max(k[0] for k in f) + 1)])
        elif cert["type"] == "sos":                     # q = sum X^a e^b v^T G v
            tot = {}
            for blk in cert["blocks"]:
                G = [[Fr(c) for c in r] for r in blk["G"]]
                assert all(G[i][j] == G[j][i] for i in range(len(G)) for j in range(len(G))) and ldl_positive(G)
                a, b = blk["factor"]
                for i, m in enumerate(blk["monomials"]):
                    for j, l in enumerate(blk["monomials"]):
                        k = (a + m[0] + l[0], b + m[1] + l[1])
                        tot[k] = tot.get(k, 0) + G[i][j]
            assert any(blk["factor"] == [0, 0] and [0, 0] in blk["monomials"] for blk in cert["blocks"])
            assert add(tot, q, -1) == {}
        print("s=%2d: vertex sum = %d p_s; structure with K=%d; Pi > 0 for n<%d (each n separately) and for all real x >= %s (%s): OK" % (s, 2 * (s - 1), K, first, x0, cert["type"]))
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
