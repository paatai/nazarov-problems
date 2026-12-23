# Curated by Paata Ivanisvili
"""Independent exact check of the certificates in anc/certificates.json (paper audit 1).  Standard library only, integers and fractions.

It does not use anc/verify.py.  Differences:
 - with tau = 2t the factors are 4A_j = (l+sigma+2j+i tau)(l+d-sigma-2j-2-i tau); products are formed as polynomials in tau with Gaussian integers;
 - positivity on [0,oo) by Bernstein coefficients and bisection (no Sturm sequences);
 - all l >= l1 (and all d >= d0) by finite differences: f(l1+u) = sum_k binom(u,k) (Delta^k f)(l1), so it suffices that all differences
   up to the degree of f in l (and in d) are >= 0 on [0,oo) and that f(l1) > 0; the numbers l1 are found by the program.
usage: python3 recheck.py [path of certificates.json]"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import comb, factorial, lcm

HERE = os.path.dirname(os.path.abspath(__file__))


def lin(p, a, e):
    """p = (re, im), lists of integers (coefficients in tau); returns p * (a + e i tau), e = 1 or -1"""
    x, y = p
    n = len(x) + 1
    r = [0] * n
    s = [0] * n
    for k in range(n - 1):
        r[k] += a * x[k]
        s[k] += a * y[k]
        r[k + 1] -= e * y[k]
        s[k + 1] += e * x[k]
    return r, s


def mult(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def P(terms, sg, d, K, l):
    """the polynomial (2.11) at Lambda_l as a list of fractions (coefficients of y = tau^2 = 4 t^2)"""
    top = max(max(a, b) for a, b, c, x in terms)
    phi = {-K: ([1], [0])}
    for j in range(-K, top):
        phi[j + 1] = lin(lin(phi[j], l + sg + 2 * j, 1), l + d - sg - 2 * j - 2, -1)
    tot = []
    for a, b, c, x in terms:
        if c >= 0:
            continue
        w = Fr(x) / factorial(-c - 1) / 4 ** (a + b + 2 * K)
        for n in range(K + c):
            w *= Fr(d, 2) - K + n
        u = mult(phi[a][0], phi[b][0])
        v = mult(phi[a][1], phi[b][1])
        if len(tot) < len(u):
            tot += [Fr(0)] * (len(u) - len(tot))
        for k in range(len(u)):
            tot[k] += w * (u[k] + v[k])
    assert all(z == 0 for z in tot[1::2]), "odd powers of tau"
    return tot[0::2]


def positive(p, strict=True):
    """p > 0 on [0,oo) (or: p >= 0, by coefficients or by positivity on (0,oo))"""
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    if not p:
        return not strict
    m = 1
    for z in p:
        m = lcm(m, z.denominator)
    p = [int(z * m) for z in p]
    if strict and p[0] <= 0:
        return False
    if all(z >= 0 for z in p):
        return True
    while p[0] == 0:
        p = p[1:]
    if p[0] < 0 or p[-1] < 0:
        return False
    n = len(p) - 1
    # y = S x/(1-x): Bernstein coefficients c_i S^i / binom(n,i); S = power of 2 near (c_0/c_n)^(1/n)
    e = (p[0].bit_length() - p[-1].bit_length()) // n if n else 0
    L = 1
    for i in range(n + 1):
        L = lcm(L, comb(n, i))
    b = [p[i] * (2 ** (e * i) if e >= 0 else 2 ** (-e * (n - i))) * (L // comb(n, i)) for i in range(n + 1)]
    stack = [(b, 0)]
    while stack:
        b, depth = stack.pop()
        if min(b) > 0:
            continue
        if b[0] <= 0 or b[-1] <= 0 or depth > 60:
            return False
        left, right, cur = [], [], b[:]
        for k in range(n + 1):
            left.append(cur[0] << (n - k))
            right.append(cur[-1] << (n - k))
            cur = [cur[i] + cur[i + 1] for i in range(len(cur) - 1)]
        stack.append((left, depth + 1))
        stack.append((right[::-1], depth + 1))
    return True


def diff(rows):
    """rows of polynomials f(l1), f(l1+1), ...; returns all differences Delta^k f(l1)"""
    n = max(map(len, rows))
    rows = [r + [Fr(0)] * (n - len(r)) for r in rows]
    out = []
    while rows:
        out.append(rows[0])
        rows = [[y - x for x, y in zip(a, b)] for a, b in zip(rows, rows[1:])]
    return out


def tail(f, deg, start, step):
    """smallest l1 = start + i step such that all differences are >= 0 on [0,oo) and f(l1) > 0"""
    l1 = start
    while True:
        D = diff([f(l1 + i) for i in range(deg + 1)])
        if positive(D[0]) and all(positive(q, False) for q in D[1:]):
            return l1
        l1 += step
        assert l1 < 3000


def c12(s, terms):
    h = (s + 1) // 2
    cls = {}
    for a, b, c, x in terms:
        assert a + b + c == -s
        k = tuple(sorted((a, b, c)))
        cls[k] = cls.get(k, 0) + x
    want = {tuple(sorted((1 - h, -h, 0))): Fr(1), tuple(sorted((1, -h, -h))): Fr(-1, 2)}
    assert {k: v for k, v in cls.items() if v != 0} == want, "C1"
    low = min(min(t[:3]) for t in terms)
    for e in range(low, 1 - h):
        for n in range(2 * (1 - h - e)):
            assert sum(x * Fr(c) ** n * ((a == e) + (b == e)) for a, b, c, x in terms) == 0, "C2"
            assert sum(x * (Fr(a) ** n + Fr(b) ** n) for a, b, c, x in terms if c == e) == 0, "C2"
    return -low


def main(path):
    data = json.load(open(path))
    for r in data["positive"]:
        s, d = r["s"], r.get("d", r.get("d0"))
        terms = [(a, b, c, Fr(x)) for a, b, c, x in r["terms"]]
        K = c12(s, terms)
        assert (s + 1) // 2 <= K and 2 * K < d and s < d
        deg = 2 * (3 * K - s)

        def f(l, dd=d):
            p = P(terms, s, dd, K, l)
            assert p[0] == 0, "not divisible by T"
            return p[1:]
        if "d" in r:
            l1 = tail(f, deg, 0, 5)
            assert all(positive(f(l)) for l in range(l1))
            print("s = %d, d = %d: OK (l1 = %d, %d differences)" % (s, d, l1, deg + 1), flush=True)
        else:
            dd = 3 * K - s                                     # degree in d
            l1 = 20
            rows = [[f(l1 + i, d + j) for i in range(deg + 1)] for j in range(dd + 1)]
            A = [diff(row) for row in rows]                    # differences in l for every d
            assert positive(A[0][0])
            for k in range(deg + 1):
                assert all(positive(q, False) for q in diff([A[j][k] for j in range(dd + 1)])), k
            for l in range(l1):
                B = diff([f(l, d + j) for j in range(dd + 1)])
                assert positive(B[0]) and all(positive(q, False) for q in B[1:]), l
            print("s = %d, all d >= %d: OK (l1 = %d, %d x %d differences)" % (s, d, l1, deg + 1, dd + 1), flush=True)
    for r in data["dual"]:
        s, d = r["s"], r["d"]
        de = d - s
        K = (de - 1) // 2
        assert sum(t[3] for t in r["terms"]) == 0
        ts = []
        for a in r["terms"]:
            w, a = a[3], a[:3]
            assert sum(a) == de and max(a) <= K and min(a) >= 1
            perm = {(a[i], a[j], a[k]) for i in range(3) for j in range(3) for k in range(3) if len({i, j, k}) == 3}
            t = [(-x, -y, -z, Fr(1)) for x, y, z in perm]      # <a,b;c> summed over all distinct permutations gives S_a
            n = P(t, de, d, K, 1)[0]
            assert n > 0
            ts += [(x, y, z, Fr(w) / n) for x, y, z, _ in t]
        g = lambda l: P(ts, de, d, K, l)
        deg = 2 * (3 * K - de)
        l1 = tail(g, deg, 20, 20)
        for l in range(l1):
            p = g(l)
            if l == 1:
                assert p[0] == 0
                p = p[1:]
            assert positive(p), l
        print("dual (s,d) = (%d,%d): OK (l1 = %d, %d differences)" % (s, d, l1, deg + 1), flush=True)
    print("ALL CERTIFICATES CONFIRMED")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "anc", "certificates.json"))
