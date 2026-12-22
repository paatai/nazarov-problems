# Curated by Paata Ivanisvili
"""Exact verification of the certificates of the paper: the kernel of order 15 (Proposition 4.4), the positive kernels in dimension 60 (Proposition 4.6)
and the dual certificates (Proposition 5.5).  Standard library only; integers and fractions, no floating point numbers.

A kernel of order sigma is given by a list of terms [a, b, c, x] (a <= b and c integers, a+b+c = -sigma, x rational):
   B = sum of x (P^a Q^b + P^b Q^a) R^c / 2.   Let -K be the smallest exponent, and T = t^2.
Polynomial (2.11), in dimension d:
   Pol(Lam,T) = sum over the terms with c < 0 of  x/(-c-1)! * prod_{0<=i<K+c} (d/2-K+i) * Re( prod_{-K<=i<a} A_i * conj prod_{-K<=i<b} A_i ),
   A_i = Lam + T + (sigma/2+i)((d-sigma)/2-i-1) + i t (d/2-sigma-2i-1),     Lam = Lam_l = l(l+d-2)/4.
Polynomial (4.2), for all dimensions:
   Pi(z,T) = sum over the terms with c < 0 of  x/(-c-1)! * Re( prod_{-K<=i<a} (z+i+it) * conj prod_{-K<=i<b} (z+i+it) ).

Part 1 (certificates["positive"]).  Order s odd, h = (s+1)/2, dimension d.  Checked:
 (C1) the sum of x over the terms with the same multiset {a,b,c} is 1 for {1-h,-h,0}, -1/2 for {1,-h,-h}, and 0 for all others;
 (C2) for all integers e < 1-h and 0 <= n < 2(1-h-e):  sum of x c^n (1[a=e]+1[b=e]) = 0,  and  sum over the terms with c = e of x (a^n+b^n) = 0;
 (C3) h <= K < d/2;  Pol = T Pol1;  Pol1(Lam_l,T) > 0 for all integers l >= 0 and all T >= 0:
      Pol1(Lam_{l0}+Lam',T) has only coefficients >= 0 and a positive constant term; for 0 <= l < l0 Sturm's theorem.
Part 2 (certificates["order15"]).  The first kernel of part 1 (order 15, K = 11).  With z_n = (n+15)/2, D(z,T) = prod_{1<=r<=11} ((z-r)^2+T), Pi = T Pi1:
 (i)   for 0 <= n <= 12 the sum over i >= 0, n+2i <= 25, of (1/2)_i/i! Pi1(z_{n+2i},T)/D(z_{n+2i},T), written over the least common multiple of the
       denominators, has a numerator that is > 0 for all T >= 0 (Sturm's theorem);
 (ii)  Pi1(z_n,T) > 0 for 13 <= n <= 320 and all T >= 0 (Sturm's theorem);
 (iii) ((9(X+160)+T)(3(X+160)^2+10T))^k Pi1(168+X,T) has only coefficients >= 0 and a positive constant term.
Part 3 (certificates["dual"]).  A pair (s,d), delta = d-s, and a list [a1, a2, a3, w] of integers, 1 <= a_i < delta/2, a1+a2+a3 = delta.  With the
 polynomials Pol_a of S_a = sum of P^(-a1)Q^(-a2)R^(-a3) over the distinct permutations (sigma = delta, K = the largest integer < delta/2 for all a)
 and Pol = sum of w Pol_a / Pol_a(Lam_1,0):
 (D1) all Pol_a(Lam_1,0) > 0 and the sum of the w is 0 (so Pol(Lam_1,0) = 0);
 (D2) Pol(Lam_l,T) > 0 for 0 <= l < l0, l != 1, T >= 0, and Pol(Lam_1,T)/T > 0 for T >= 0 (Sturm's theorem);
 (D3) for l = l0+u the polynomial Pol in u, T has only coefficients >= 0 and a positive constant term.
usage: python3 verify.py            (about three minutes)
"""
import json
import os
from fractions import Fraction as Fr
from math import factorial, gcd

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- polynomials in two variables: dict (i,k) -> Fraction; the second variable is T ----------
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def mul(p, q):
    r = {}
    for (a, c), v in p.items():
        for (e, g), w in q.items():
            m = (a + e, c + g)
            r[m] = r.get(m, 0) + v * w
    return {k: v for k, v in r.items() if v != 0}


def const(c):
    return {(0, 0): Fr(c)} if c != 0 else {}


TT, ONE = {(0, 1): Fr(1)}, {(1, 0): Fr(1)}


def products(factor, lo, top):
    """prod_{lo<=i<e} factor(i) for lo <= e <= top as pairs (real part, imaginary part / t); factor(i) is such a pair"""
    phi = {lo: (const(1), {})}
    for i in range(lo, top):
        (x, y), (re, im) = phi[i], factor(i)
        phi[i + 1] = (add(mul(x, re), mul(TT, mul(y, im)), -1), add(mul(x, im), mul(y, re)))
    return phi


def combine(terms, phi, K, weight):
    tot = {}
    for c in sorted({t[2] for t in terms if t[2] < 0}):
        q = {}
        for a, b, cc, x in terms:
            if cc == c:
                q = add(q, add(mul(phi[a][0], phi[b][0]), mul(TT, mul(phi[a][1], phi[b][1]))), x)
        tot = add(tot, q, weight(c) / factorial(-c - 1))
    return tot


def pol(sigma, terms, lam, d, K):
    """the polynomial (2.11); lam is a polynomial that stands for Lam"""
    hd = Fr(d, 2)

    def factor(i):
        return add(add(lam, TT), const((Fr(sigma, 2) + i) * (hd - Fr(sigma, 2) - i - 1))), const(hd - sigma - 2 * i - 1)

    def weight(c):
        r = Fr(1)
        for i in range(K + c):
            r *= hd - K + i
        return r
    return combine(terms, products(factor, -K, max(max(t[0], t[1]) for t in terms)), K, weight)


def pi(terms, z, K):
    """the polynomial (4.2); z is a polynomial that stands for z"""
    return combine(terms, products(lambda i: (add(z, const(i)), const(1)), -K, max(max(t[0], t[1]) for t in terms)), K, lambda c: Fr(1))


def over_T(p):
    assert all(k[1] >= 1 for k in p), "not divisible by T"
    return {(a, c - 1): v for (a, c), v in p.items()}


def integral(vals):
    den = 1
    for v in vals:
        den = den * v.denominator // gcd(den, v.denominator)
    return den


# ---------- sign tests ----------
def coefficients_nonneg(q):
    """only coefficients >= 0 and a positive constant term"""
    return all(v >= 0 for v in q.values()) and q.get((0, 0), 0) > 0


def primitive(p):
    g = 0
    for c in p:
        g = gcd(g, c)
    return [c // g for c in p]


def zeros(p):
    """Sturm's theorem: number of distinct zeros in (0,oo) of an integer polynomial (list of coefficients) with p(0) != 0"""
    seq = [primitive(p), primitive([i * c for i, c in enumerate(p)][1:])] if len(p) > 1 else [p]
    while len(seq[-1]) > 1:
        a, b = seq[-2][:], seq[-1]
        while len(a) >= len(b):                             # remainder times a positive number
            f, g = a[-1], b[-1]
            if g < 0:
                f, g = -f, -g
            n = len(a) - len(b)
            a = [g * c for c in a]
            for i, c in enumerate(b):
                a[n + i] -= f * c
            a.pop()
            while a and a[-1] == 0:
                a.pop()
            if a:
                a = primitive(a)
        if not a:
            break
        seq.append([-c for c in a])
    var = lambda s: sum(1 for x, y in zip(s, s[1:]) if (x > 0) != (y > 0))
    return var([r[0] for r in seq if r[0] != 0]) - var([r[-1] for r in seq])


def positive_on_halfline(p):
    """p > 0 on [0,oo); p is a list of fractions or integers"""
    den = integral([Fr(c) for c in p])
    p = [int(c * den) for c in p]
    while p[-1] == 0:
        p.pop()
    if p[0] <= 0 or p[-1] <= 0:
        return False
    return all(c >= 0 for c in p) or zeros(p) == 0


def at(p, x):
    """p(x,T) as a list of coefficients"""
    r = {}
    for (a, c), v in p.items():
        r[c] = r.get(c, 0) + v * x ** a
    return [r.get(i, Fr(0)) for i in range(max(r) + 1)]


def shifted(p, q):
    """p(q,T) for a polynomial q"""
    pw, r = [const(1)], {}
    for i in range(max(a for a, _ in p)):
        pw.append(mul(pw[-1], q))
    for (a, c), v in p.items():
        r = add(r, {(i, k + c): x * v for (i, k), x in pw[a].items()})
    return r


# ---------- part 1 ----------
def check_form(s, terms):
    h = (s + 1) // 2
    assert s == 2 * h - 1
    cls = {}
    for a, b, c, x in terms:
        assert a <= b and a + b + c == -s
        key = tuple(sorted((a, b, c)))
        cls[key] = cls.get(key, 0) + x
    want = {tuple(sorted((1 - h, -h, 0))): Fr(1), tuple(sorted((1, -h, -h))): Fr(-1, 2)}
    assert all(k in cls for k in want) and all(v == want.get(k, 0) for k, v in cls.items()), "C1"
    for e in range(min(min(t[:3]) for t in terms), 1 - h):
        for n in range(2 * (1 - h - e)):
            assert sum(x * c ** n * ((a == e) + (b == e)) for a, b, c, x in terms) == 0, "C2"
            assert sum(x * (a ** n + b ** n) for a, b, c, x in terms if c == e) == 0, "C2"


def read(rec):
    terms = [(a, b, c, Fr(x)) for a, b, c, x in rec["terms"]]
    return terms, -min(min(t[:3]) for t in terms)


def positive(rec):
    s, d, l0 = rec["s"], rec["d"], rec["l0"]
    terms, K = read(rec)
    check_form(s, terms)
    assert (s + 1) // 2 <= K and 2 * K < d and s < d
    p = over_T(pol(s, terms, ONE, d, K))
    L = lambda l: Fr(l * (l + d - 2), 4)
    assert coefficients_nonneg(shifted(p, add(ONE, const(L(l0))))), "large l"
    assert all(positive_on_halfline(at(p, L(l))) for l in range(l0)), "small l"
    return "s = %d, d = %d: %d terms, K = %d, l0 = %d" % (s, d, len(terms), K, l0)


# ---------- part 2 ----------
def order15(rec, k):
    s, (terms, K) = rec["s"], read(rec)
    check_form(s, terms)
    assert (s, K) == (15, 11)
    p = over_T(pi(terms, ONE, K))
    z = lambda n: Fr(n + 15, 2)
    linear = lambda n: [abs(z(n) - r) for r in range(1, K + 1)]            # D(z_n,T) is the product of a^2+T, a in this list
    for n in range(13):
        N = list(range(n, 26, 2))
        lcm = []
        for m in N:
            for a in set(linear(m)):
                lcm += [a] * (linear(m).count(a) - lcm.count(a))
        num, w = {}, Fr(1)
        for i, m in enumerate(N):
            q = {(0, j): c for j, c in enumerate(at(p, z(m))) if c != 0}
            for a in set(lcm):
                for _ in range(lcm.count(a) - linear(m).count(a)):
                    q = mul(q, add(TT, const(a * a)))
            num = add(num, q, w)
            w *= Fr(2 * i + 1, 2 * i + 2)
        assert positive_on_halfline(at(num, 0)), "(i), n = %d" % n
        assert n != 1 or lcm.count(0) == 1
    assert all(positive_on_halfline(at(p, z(n))) for n in range(13, 321)), "(ii)"
    q = shifted(p, add(ONE, const(168)))
    den = integral(q.values())
    q = {m: int(v * den) for m, v in q.items()}
    y = add(ONE, const(160))
    f = add(mul(const(9), y), TT)
    g = add(mul(const(3), mul(y, y)), TT, 10)
    for _ in range(k):
        for u in (f, g):
            q = mul(q, {m: int(v) for m, v in u.items()})
    assert coefficients_nonneg(q), "(iii)"
    return "s = 15, K = 11, k = %d: (i) n <= 12, (ii) 13 <= n <= 320, (iii) z >= 168 (%d coefficients)" % (k, len(q))


# ---------- part 3 ----------
def dual(rec):
    s, d, l0 = rec["s"], rec["d"], rec["l0"]
    delta = d - s
    K = (delta - 1) // 2
    assert len({tuple(t[:3]) for t in rec["terms"]}) == len(rec["terms"]) and sum(t[3] for t in rec["terms"]) == 0, "D1"
    L = lambda l: Fr(l * (l + d - 2), 4)
    tot = {}
    for a1, a2, a3, w in rec["terms"]:
        assert a1 >= a2 >= a3 >= 1 and a1 <= K and a1 + a2 + a3 == delta
        terms = []
        for c in {a1, a2, a3}:                              # S_a as a kernel: the factor of R has the exponent -c
            r = [a1, a2, a3]
            r.remove(c)
            terms.append((-r[0], -r[1], -c, Fr(2 if r[0] != r[1] else 1)))
        q = pol(delta, terms, ONE, d, K)
        n = at(q, L(1))[0]
        assert n > 0, "D1"
        tot = add(tot, q, w / n)
    for l in range(l0):
        p = at(tot, L(l))
        if l == 1:
            assert p[0] == 0
            p = p[1:]
        assert positive_on_halfline(p), "D2, l = %d" % l
    lam = {(0, 0): L(l0), (1, 0): Fr(2 * l0 + d - 2, 4), (2, 0): Fr(1, 4)}                     # Lam_l for l = l0+u
    assert coefficients_nonneg(shifted(tot, lam)), "D3"
    return "(s,d) = (%d,%d), d-s = %d: %d terms, K = %d, l0 = %d" % (s, d, delta, len(rec["terms"]), K, l0)


if __name__ == "__main__":
    data = json.load(open(os.path.join(HERE, "certificates.json")))
    print("Curated by Paata Ivanisvili")
    print("Output of verify.py (exact arithmetic)")
    for r in data["positive"]:
        print("positive kernel, " + positive(r) + ": VERIFIED", flush=True)
    print("kernel of order 15, " + order15(data["positive"][0], data["order15"]["k"]) + ": VERIFIED", flush=True)
    for r in data["dual"]:
        print("dual certificate, " + dual(r) + ": VERIFIED", flush=True)
    print("ALL CERTIFICATES VERIFIED: %d KERNELS, ORDER 14, %d DUAL CERTIFICATES" % (len(data["positive"]), len(data["dual"])))
