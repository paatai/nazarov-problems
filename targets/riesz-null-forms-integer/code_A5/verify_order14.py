# Curated by Paata Ivanisvili
"""Exact verification of Proposition 5.1 of constructor_A5.md: a form B0 = V L of order 15 (H = 8, K = 3) for which all the sums
      F_n(e) = sum_{i>=0} (1/2)_i/i! * Pi(x_n+i,e)/D(x_n+i,e),   x_n=(n-1)/2,   D(x,e) = prod_{r=-K}^{H-1} ((x+r)^2+e),
are > 0 for all n = 0,1,2,... and all e > 0.

Data (form15.json): beta(u,v), W_0,...,W_3, the numbers n1, X1, x0, the multipliers q1, q2 and the exponent k.
Checked, with rational numbers only:
 (1) vertex sum of B0 = 28 p_15;   (2) structure (K2) of L with K = 3;
 (3) Pi(x,e), formula (2.7) of constructor_A.md, is computed from beta;
 (4) for n = 0,...,n1: the numerator of  P_n(e) = sum over the i with x_n+i <= X1  is > 0 on [0,infinity)  (Sturm sequence);
 (5) for every n > n1 with x_n <= x0: Pi(x_n,e) > 0 for all e >= 0 (Sturm sequence);
 (6) Pi(x0+X,e) (9X+1440+e)^k (3X^2+960X+76800+10e)^k has only non-negative coefficients and a positive constant term; so Pi > 0 for all real x >= x0, e >= 0.
usage: python3 verify_order14.py            (standard library; uses the elementary functions of ../code_A/verify_alldim.py)
"""
import json
import os
import sys
import time
from fractions import Fraction as Fr
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
from verify_alldim import D, L_of, Pi, V, add, at_x, mul, p_s, positive_on_halfline, power, shift_x, vertex_sum  # noqa: E402


def weight(i):                                             # (1/2)_i / i!
    r = Fr(1)
    for t in range(i):
        r *= Fr(2 * t + 1, 2 * (t + 1))
    return r


def factors(x, H, K):
    """D(x,e) = prod (a^2+e): multiset {a: multiplicity}"""
    c = {}
    for r in range(-K, H):
        c[abs(x + r)] = c.get(abs(x + r), 0) + 1
    return c


def numerator(p, H, K, xn, X1):
    """numerator of sum_{i: xn+i<=X1} w_i Pi(xn+i,e)/D(xn+i,e) over the least common denominator; list of coefficients in e"""
    xs = []
    while xn + len(xs) <= X1:
        xs.append(xn + len(xs))
    need = {}
    for x in xs:
        for a, c in factors(x, H, K).items():
            need[a] = max(need.get(a, 0), c)
    tot = {}
    for i, x in enumerate(xs):
        q = {j: c for j, c in enumerate(at_x(p, x))}
        have = factors(x, H, K)
        for a, c in need.items():
            for _ in range(c - have.get(a, 0)):
                r = {}
                for j, v in q.items():
                    r[j] = r.get(j, 0) + v * a * a
                    r[j + 1] = r.get(j + 1, 0) + v
                q = r
        for j, v in q.items():
            tot[j] = tot.get(j, 0) + weight(i) * v
    return [tot.get(j, Fr(0)) for j in range(max(tot) + 1)]


def main():
    t0 = time.time()
    d = json.load(open(os.path.join(HERE, "form15.json")))
    H, K, s = d["H"], d["K"], d["s"]
    assert (H, K, s) == (8, 3, 15)
    beta = {tuple(map(int, k.split(","))): Fr(v) for k, v in d["beta"].items()}
    L = L_of(beta, H)
    assert add(vertex_sum(V(L)), p_s(H), -2 * (s - 1)) == {}
    tot = {}
    for k, W in enumerate(d["W"]):
        w = {tuple(m): Fr(c) for m, c in W}
        assert all(sum(m) == H - 1 + k and min(m) >= 0 for m in w)
        assert all(w.get((b, a, c), 0) == v for (a, b, c), v in w.items())
        assert sum(v for (a, b, c), v in w.items() if b == 0) == 0                      # W_k(1,0,1) = 0
        tot = add(tot, {(a - k, b - k, c - k): v for (a, b, c), v in mul(w, power(D, k)).items()})
    tot = mul(tot, {(1 - H, -H, 1 - H): Fr(1), (-H, 1 - H, 1 - H): Fr(-1)})
    assert len(d["W"]) == K + 1 and add(tot, L, -1) == {}
    print("Curated by Paata Ivanisvili\nOutput of verify_order14.py (exact rational arithmetic)")
    print("(1), (2): vertex sum = 28 p_15 and structure (K2) with K = 3: OK; number of coefficients beta:", len(beta))
    p = Pi(beta, H, K)
    print("(3) Pi has degree %d in x and %d in e, %d terms" % (max(a for a, b in p), max(b for a, b in p), len(p)))
    n1, X1, x0 = d["n1"], Fr(d["X1"]), Fr(d["x0"])
    for n in range(n1 + 1):
        q = numerator(p, H, K, Fr(n - 1, 2), X1)
        assert positive_on_halfline(q)
    print("(4) P_n(e) > 0 for n = 0,...,%d and e > 0, with positive numerators on [0,infinity): OK (%.0f s)" % (n1, time.time() - t0))
    n = n1 + 1
    assert Fr(n - 1, 2) - 1 <= X1                         # the terms left out in (4) have x >= x_{n1+1}
    while Fr(n - 1, 2) <= x0:
        assert positive_on_halfline(at_x(p, Fr(n - 1, 2)))
        n += 1
    print("(5) Pi(x_n,e) > 0 for n = %d,...,%d and e >= 0: OK (%.0f s)" % (n1 + 1, n - 1, time.time() - t0))
    q = shift_x(p, x0)
    den = 1
    for v in q.values():
        den = lcm(den, v.denominator)
    q = {k: int(v * den) for k, v in q.items()}
    a, b, c = d["q1"]
    f1 = {(1, 0): a, (0, 0): b, (0, 1): c}
    a, b, c, g = d["q2"]
    f2 = {(2, 0): a, (1, 0): b, (0, 0): c, (0, 1): g}
    assert min(f1.values()) > 0 and min(f2.values()) > 0
    for _ in range(d["k"]):
        q = mul(mul(q, f1), f2)
    assert all(v >= 0 for v in q.values()) and q[(0, 0)] > 0
    print("(6) all %d coefficients of the product with exponent k = %d are non-negative; so Pi(x,e) > 0 for real x >= %s, e >= 0: OK (%.0f s)" % (len(q), d["k"], x0, time.time() - t0))
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
