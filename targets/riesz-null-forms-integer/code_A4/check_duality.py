# Curated by Paata Ivanisvili
"""Exact test of Theorem 8 (duality s <-> d-s) of constructor_A4.md on the forms of [A].

For a form L of order s = 2H-1 (Laurent polynomial in P,Q,R given by beta(u,v), see (2.1) of [A]) and k >= 0, box^k L is computed, box = d_P d_Q + d_Q d_R + d_R d_P.
Checked with rational numbers only, for D = 2s+2k:
 (1) box^k L has again the form (2.1), of order s+2k;  the vertex sum of V box^k L is 2(s-1) ((H)_k)^2 p_{s+2k};
 (2) the multipliers (2.9) of [A] in dimension D satisfy   b_l[V box^k L] = prod_{i<k} (((s+l)/2+i)^2+eta^2) * b_l[V L];
     both sides are |G_{-K}|^2 tau eta times polynomials in x=(l-1)/2 and e=eta^2 of degree <= n in e and <= 2n in x (n = H+k+K+1), and they are compared on a grid of (2n+1) x (n+1) points, so this is a proof for the given k;
 (3) for the form of order 13: the common value is > 0 for l = 0,...,12 and all e >= 0 (Sturm), D = 26+2k.   [Not needed: this is Proposition 4.1 of [A].]
usage: python3 check_duality.py            (standard library)
"""
import json
import os
from fractions import Fraction as Fr
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))
CA = os.path.join(HERE, "..", "code_A")


def L_of(beta, H):
    L = {}
    for (u, v), b in beta.items():
        for key, sg in (((u - H, v - H, 1 - u - v), 1), ((v - H, u - H, 1 - u - v), -1)):
            L[key] = L.get(key, 0) + sg * b
    return {k: v for k, v in L.items() if v}


def box(L):
    r = {}
    for (a, b, c), v in L.items():
        for key, co in (((a - 1, b - 1, c), a * b), ((a, b - 1, c - 1), b * c), ((a - 1, b, c - 1), c * a)):
            if co:
                r[key] = r.get(key, 0) + v * co
    return {k: v for k, v in r.items() if v}


def beta_of(L, H):
    """inverse of L_of; fails if L is not of the form (2.1)"""
    beta = {}
    for (a, b, c), v in L.items():
        u, w = a + H, b + H
        assert c == 1 - u - w and L.get((b, a, c), 0) == -v
        if u > w:
            beta[(u, w)] = v
    return beta


def V(L):
    r = {}
    for (a, b, c), v in L.items():
        for k, co in (((a, b, c), a - b), ((a + 1, b, c - 1), c), ((a, b + 1, c - 1), -c)):
            if co:
                r[k] = r.get(k, 0) + v * co
    return {k: v for k, v in r.items() if v}


def vertex_sum(B):
    r = {}
    for (a, b, c), v in B.items():
        for k in ((a, b, c), (a, c, b), (c, a, b)):
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def p_s(H, c):
    r = {}
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        for m, sg in ((i, 1), (j, 1), (k, -1)):
            e = [0, 0, 0]
            e[i] -= H
            e[j] -= H
            e[m] += 1
            r[tuple(e)] = r.get(tuple(e), 0) + Fr(sg, 2) * c
    return r


def reduced(beta, D, K, x, e):
    """sum beta(u,v) Gamma(Delta-u-v)/Gamma(u+v-1) |G_v/G_{-K}|^2 Im(prod_{v<=j<u} a_j)/eta , Delta = D/2+1 (D even)"""
    De = D // 2 + 1
    a = lambda j: ((x + j) * (x + De - j - 1) + e, De - 1 - 2 * j)         # a_j = A + i eta B
    tot = Fr(0)
    for (u, v), b in beta.items():
        if u + v < 2:
            continue
        assert u + v < De and v >= -K
        w = Fr(b) * factorial(De - u - v - 1) / factorial(u + v - 2)
        for j in range(-K, v):
            A, B = a(j)
            w *= A * A + e * B * B
        re, im = Fr(1), Fr(0)
        for j in range(v, u):
            A, B = a(j)
            re, im = re * A - e * im * B, re * B + im * A
        tot += w * im
    return tot


def interpolate(vals):
    """polynomial (list of coefficients) with values vals at 0,1,2,..."""
    n = len(vals)
    d = [Fr(v) for v in vals]
    newton = []
    for i in range(n):
        newton.append(d[0])
        d = [(d[j + 1] - d[j]) / (i + 1) for j in range(len(d) - 1)]
    p = [Fr(0)]
    for i in reversed(range(n)):
        q = [Fr(0)] * (len(p) + 1)
        for j, c in enumerate(p):
            q[j + 1] += c
            q[j] -= i * c
        q[0] += newton[i]
        p = q
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def positive_on_halfline(p):
    """p > 0 on [0,infinity) by Sturm's theorem"""
    if p[0] <= 0 or p[-1] <= 0:
        return False
    seq = [p, [i * c for i, c in enumerate(p)][1:]]
    while len(seq[-1]) > 1 or seq[-1][0] != 0:
        a, b = seq[-2][:], seq[-1]
        if len(b) == 1:
            break
        while len(a) >= len(b):
            f = a[-1] / b[-1]
            for i in range(len(b)):
                a[len(a) - len(b) + i] -= f * b[i]
            a.pop()
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        if a == [0] or not a:
            break
        seq.append([-c for c in a])
    ch = lambda s: sum(1 for i in range(len(s) - 1) if s[i] * s[i + 1] < 0)
    return ch([q[0] for q in seq if q[0] != 0]) - ch([q[-1] for q in seq]) == 0


def main():
    forms = json.load(open(os.path.join(CA, "forms_alldim.json")))
    for s in ("5", "7", "9", "11", "13"):
        f = forms[s]
        H, K = f["H"], f["K"]
        s = int(s)
        beta = {tuple(map(int, k.split(","))): Fr(v) for k, v in f["beta"].items()}
        L = L_of(beta, H)
        ok_all = []
        for k in range(0, 8 if s < 13 else 6):
            Hk = H + k
            bk = beta_of(L, Hk)
            poch = Fr(1)
            for i in range(k):
                poch *= (H + i) ** 2
            assert vertex_sum(V(L)) == p_s(Hk, 2 * (s - 1) * poch)
            D, n = 2 * s + 2 * k, H + k + K + 1
            for l2 in range(-1, 2 * n):                                    # x = l2/2
                x = Fr(l2, 2)
                for e in range(n + 1):
                    f1 = reduced(bk, D, K, x, e)
                    f0 = reduced(beta, D, K, x, e)
                    for i in range(k):
                        f0 *= (x + H + i) ** 2 + e
                    assert f1 == f0
            ok_all.append((s + 2 * k, D))
            if s == 13:
                for l in range(0, 13):
                    p = interpolate([reduced(beta, D, K, Fr(l - 1, 2), e) for e in range(n + 1)])
                    assert positive_on_halfline(p)
            L = box(L)
        print("order %d: identities (1), (2) hold for (s+2k,D) =" % s, ok_all, "; positivity (3) for l<=12 checked" if s == 13 else "", flush=True)


if __name__ == "__main__":
    main()
