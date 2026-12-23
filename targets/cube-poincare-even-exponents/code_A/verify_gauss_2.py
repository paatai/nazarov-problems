# Curated by Paata Ivanisvili
"""Exact verification no. 2 (needs sympy) of certificate_q6.json and certificate_q8.json, organised differently from verify_gauss_1.py.

s is entered as a function of (x,b,m) and differentiated symbolically; P is formed literally from its definition; the claim
    b^4 (1+x^2)^2 P(g,m,b,x) = sum G_ij v_i v_j   with z = x b
is checked by expanding both sides in Z[g,m,b,x] after clearing denominators.  Positive definiteness is checked by the signs of
all leading principal minors, computed with the fraction-free (Bareiss) algorithm on the integer matrix D*G.
"""
import json
import os
from math import gcd
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
g, m, b, x = sp.symbols("g m b x")


def leading_minors(A):
    """Bareiss: after step k the entry A[k][k] is the leading minor of order k+1"""
    A = [r[:] for r in A]
    n, prev, out = len(A), 1, [A[0][0]]
    for k in range(n - 1):
        if A[k][k] == 0:
            return out + [0]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
        out.append(A[k + 1][k + 1])
    return out


def check(q):
    d = json.load(open(os.path.join(HERE, f"certificate_q{q}.json")))
    G = [[sp.Rational(t) for t in r] for r in d["G"]]
    n = len(G)
    D = 1
    for t in [t for r in G for t in r] + [sp.Rational(c) for _, _, c in d["s"]]:
        D = D * t.q // gcd(D, t.q)
    num = sum(sp.Rational(c) * b**k * x**l * m**(q - k) for k, l, c in d["s"])
    s = num / (1 + x**2)
    P = g**q - b**q - m**q + sp.diff(s, b) * (g - m - x * b) - sp.diff(s, x) + x * s
    left = sp.Poly(sp.cancel(sp.together(P * (1 + x**2)**2)) * D * b**4, g, m, b, x)
    v = [sum(c * g**e[0] * m**e[1] * (x * b)**e[2] * b**e[3] for e, c in vec) for vec in d["vectors"]]
    vp = [sp.Poly(t, g, m, b, x) for t in v]
    right = sp.Poly(0, g, m, b, x)
    for i in range(n):
        w = sp.Poly(0, g, m, b, x)
        for j in range(n):
            if G[i][j] != 0:
                w += vp[j] * int(D * G[i][j])
        right += vp[i] * w
    assert (left - right).is_zero
    A = [[int(D * t) for t in r] for r in G]
    assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
    mins = leading_minors(A)
    assert len(mins) == n and all(t > 0 for t in mins)
    # behaviour at b = 0: s vanishes and s_b(x,0,m) = -q m^(q-1), as used in the text (remark only)
    print(f"q={q}: identity verified symbolically; {n} leading principal minors positive; s(x,0,m)={sp.simplify(s.subs(b, 0))},",
          "s_b(x,0,m)=", sp.simplify(sp.diff(s, b).subs(b, 0)))


if __name__ == "__main__":
    check(6)
    check(8)
    print("ALL CHECKS PASSED")
