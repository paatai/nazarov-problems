# Curated by Paata Ivanisvili
"""Exact verification of the certificates of the paper: positive kernels (Propositions 4.2 and 4.4) and dual certificates (Proposition 5.5).
Standard library only; integers and fractions, no floating point numbers.

A kernel of order sigma is given by a list of terms [a, b, c, x]  (a <= b and c integers, a+b+c = -sigma, x rational):
   B = sum of x (P^a Q^b + P^b Q^a) R^c / 2.   Let -K be the smallest exponent.  Checked for the kernels of Propositions 4.2 and 4.4 (s odd, h = (s+1)/2):
 (C1) the sum of x over the terms with the same multiset {a,b,c} is 1 for {1-h,-h,0}, -1/2 for {1,-h,-h}, and 0 for all others;
 (C2) for all integers e < 1-h and 0 <= n < 2(1-h-e):  sum of x c^n (1[a=e]+1[b=e]) = 0,  and  sum over the terms with c = e of x (a^n+b^n) = 0.

Part 1, Proposition 4.2 (certificates["positive"], dimension d = 60; certificates["example"]: the kernel that is printed in Section 4.1, d = 56).  With the polynomial (2.11)
   Pol(Lam,T) = sum over the terms with c < 0 of  x/(-c-1)! * prod_{0<=i<K+c} (d/2-K+i) * Re( prod_{-K<=i<a} A_i * conj prod_{-K<=i<b} A_i ),
   A_i = Lam + T + (s/2+i)((d-s)/2-i-1) + i t (d/2-s-2i-1),     T = t^2,     Lam = Lam_l = l(l+d-2)/4 :
 (C3) h <= K < d/2;  Pol = T Pol1;  Pol1(Lam_l,T) > 0 for all integers l >= 0 and all T >= 0:
      for 0 <= l < l0 = 80 by Sturm's theorem;  for l = l0+u the polynomial Pol1 in u, T has only coefficients >= 0 and a positive constant term.
Part 2, Proposition 4.4 (the first kernel of part 1, of order 15).  With the polynomials (4.1)
   Num(xi,T) = sum over the terms with c < 0 of  x/(-c-1)! * Re( prod_{-K<=r<a} (xi+r+it) * conj prod_{-K<=r<b} (xi+r+it) ),   Den(xi,T) = prod_{1<=r<=K} ((xi-r)^2+T),
   and xi_n = (n+15)/2 :   Num = T Num1,  and
 (i)  for n = 0,...,12:  sum over k >= 0 with xi_n+k <= 20 of (1/2)_k/k! Num1(xi_n+k,T)/Den(xi_n+k,T) has a numerator that is > 0 on [0,oo) (Sturm's theorem);
 (ii) for n = 13,...,321:  Num1(xi_n,T) > 0 on [0,oo) (Sturm's theorem);  for xi = 168+X:  Num1(168+X,T) [(9X+1440+T)(3X^2+960X+76800+10T)]^40
      has only coefficients >= 0 and a positive constant term.
 Remark (not used in a proof): Num1(xi_n,T) < 0 at one point T = T_n for each n = 3,...,12 (list "negative" in certificates["order15"]).
Part 3, Proposition 5.5 (certificates["dual"]).  A pair (s,d), delta = d-s, and a list [a1, a2, a3, w] of integers, 1 <= a_i < delta/2, a1+a2+a3 = delta.  With the
 polynomials Pol_a of S_a = sum of P^(-a1)Q^(-a2)R^(-a3) over the distinct permutations (order delta, K = the largest integer < delta/2 for all a)
 and Pol = sum of w Pol_a / Pol_a(Lam_1,0):
 (D1) all Pol_a(Lam_1,0) > 0 and the sum of the w is 0 (so Pol(Lam_1,0) = 0);
 (D2) Pol(Lam_l,T) > 0 for 0 <= l < l0, l != 1, T >= 0, and Pol(Lam_1,T)/T > 0 for T >= 0 (Sturm's theorem);
 (D3) for l = l0+u the polynomial Pol in u, T has only coefficients >= 0 and a positive constant term.
usage: python3 verify.py            (about three minutes)
"""
import json
import os
from fractions import Fraction as Fr
from math import comb, factorial, gcd

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- polynomials in two variables: dict (i,j) -> Fraction; the second variable is T ----------
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def mul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0) + v * w
    return {k: v for k, v in r.items() if v != 0}


def const(c):
    return {(0, 0): Fr(c)} if c != 0 else {}


XX, TT = {(1, 0): Fr(1)}, {(0, 1): Fr(1)}


def combine(terms, K, factor, weight):
    """sum over the terms with c < 0 of x/(-c-1)! weight(c) Re( prod_{-K<=i<a} f_i conj prod_{-K<=i<b} f_i ),  f_i = re + i t im, (re, im) = factor(i)"""
    pro = {-K: (const(1), {})}
    for i in range(-K, max(max(t[0], t[1]) for t in terms)):
        (x, y), (re, im) = pro[i], factor(i)
        pro[i + 1] = (add(mul(x, re), mul(TT, mul(y, im)), -1), add(mul(x, im), mul(y, re)))
    tot = {}
    for a, b, c, x in terms:
        if c < 0:
            u, v = pro[a], pro[b]
            tot = add(tot, add(mul(u[0], v[0]), mul(TT, mul(u[1], v[1]))), x * weight(c) / factorial(-c - 1))
    return tot


def pol(sigma, d, terms, K):
    """the polynomial (2.11) in Lam and T"""
    def weight(c):
        r = Fr(1)
        for i in range(K + c):
            r *= Fr(d, 2) - K + i
        return r
    return combine(terms, K, lambda i: (add(add(XX, TT), const((Fr(sigma, 2) + i) * (Fr(d - sigma, 2) - i - 1))), const(Fr(d, 2) - sigma - 2 * i - 1)), weight)


def over_T(p):
    assert all(j >= 1 for _, j in p), "not divisible by T"
    return {(i, j - 1): v for (i, j), v in p.items()}


def compose(p, q):
    """p(q(X),T) for a polynomial q in X"""
    pw = [const(1)]
    for _ in range(max(i for i, _ in p)):
        pw.append(mul(pw[-1], q))
    r = {}
    for (i, j), v in p.items():
        r = add(r, {(a, j): x * v for (a, _), x in pw[i].items()})
    return r


def at(p, x):
    """p(x,T): list of coefficients"""
    r = [Fr(0)] * (1 + max(j for _, j in p))
    for (i, j), v in p.items():
        r[j] += v * x ** i
    while r and r[-1] == 0:
        r.pop()
    return r


def integral(vals):
    den = 1
    for v in vals:
        den = den * v.denominator // gcd(den, v.denominator)
    return den


# ---------- sign tests ----------
def signs(q, factors=(), n=0):
    """(product of the factors)^n q has only coefficients >= 0 and a positive constant term"""
    den = integral(q.values())
    q = {m: int(v * den) for m, v in q.items()}
    for f in factors:
        den = integral(f.values())
        f = {m: int(v * den) for m, v in f.items()}
        assert min(f.values()) > 0 and (0, 0) in f
        for _ in range(n):
            q = mul(q, f)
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


def positive(p):
    """p > 0 on [0,oo); p is a list of rational coefficients with p[-1] != 0"""
    den = integral(p)
    p = [int(v * den) for v in p]
    return p[0] > 0 and p[-1] > 0 and (all(c >= 0 for c in p) or zeros(p) == 0)


# ---------- parts 1 and 2 ----------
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
    low = min(min(t[:3]) for t in terms)
    for e in range(low, 1 - h):
        for n in range(2 * (1 - h - e)):
            assert sum(x * c ** n * ((a == e) + (b == e)) for a, b, c, x in terms) == 0, "C2"
            assert sum(x * (a ** n + b ** n) for a, b, c, x in terms if c == e) == 0, "C2"
    return -low


def kernel(rec):
    return [(a, b, c, Fr(x)) for a, b, c, x in rec["terms"]]


def large(p, l0, d):
    """for l = l0+u the polynomial p(Lam_l,T) in u, T has only coefficients >= 0 and a positive constant term"""
    return signs(compose(p, {(2, 0): Fr(1, 4), (1, 0): Fr(2 * l0 + d - 2, 4), (0, 0): Fr(l0 * (l0 + d - 2), 4)}))


def fixed_dimension(rec, l0=80):
    s, d = rec["s"], rec["d"]
    terms = kernel(rec)
    K = check_form(s, terms)
    assert (s + 1) // 2 <= K and 2 * K < d and s < d
    q = over_T(pol(s, d, terms, K))
    assert all(positive(at(q, Fr(l * (l + d - 2), 4))) for l in range(l0)), "small l"
    assert large(q, l0, d), "large l"
    return "s = %d, d = %d: %d terms, K = %d" % (s, d, len(terms), K)


def order15(rec, negative):
    terms = kernel(rec)
    K = check_form(15, terms)
    assert rec["s"] == 15 and K == 11
    q = over_T(combine(terms, K, lambda r: (add(XX, const(r)), const(1)), lambda c: 1))
    xi = lambda n: Fr(n + 15, 2)
    squares = lambda x: sorted((x - r) ** 2 for r in range(1, K + 1))
    for n in range(13):
        xs = [xi(n) + k for k in range(int(20 - xi(n)) + 1)]
        need = {}
        for x in xs:
            for a in set(squares(x)):
                need[a] = max(need.get(a, 0), squares(x).count(a))
        tot, half = {}, Fr(1)                               # half = (1/2)_k/k!
        for k, x in enumerate(xs):
            p = {(0, j): half * v for j, v in enumerate(at(q, x))}
            for a, m in need.items():
                for _ in range(m - squares(x).count(a)):
                    p = mul(p, add(TT, const(a)))
            tot = add(tot, p)
            half *= Fr(2 * k + 1, 2 * k + 2)
        assert positive(at(tot, Fr(0))), "(i)"
        assert n != 1 or need.get(0) == 1                   # for n = 1 the common denominator contains the factor T once
    assert all(positive(at(q, xi(n))) for n in range(13, 322)), "(ii), n <= 321"
    assert xi(321) == 168
    assert [n for n, _ in negative] == list(range(3, 13))
    assert all(sum(v * Fr(T) ** j for j, v in enumerate(at(q, xi(n)))) < 0 for n, T in negative), "remark"
    f, g = {(1, 0): Fr(9), (0, 0): Fr(1440), (0, 1): Fr(1)}, {(2, 0): Fr(3), (1, 0): Fr(960), (0, 0): Fr(76800), (0, 1): Fr(10)}
    assert signs(compose(q, add(XX, const(168))), [f, g], 40), "(ii), xi >= 168"
    return "s = 15: %d terms, K = %d; (i) n = 0,...,12; (ii) n = 13,...,321 and xi >= 168" % (len(terms), K)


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
        q = pol(delta, d, terms, K)
        n = at(q, L(1))[0]
        assert n > 0, "D1"
        tot = add(tot, q, w / n)
    for l in range(l0):
        p = at(tot, L(l))
        if l == 1:
            assert p[0] == 0
            p = p[1:]
        assert positive(p), "D2, l = %d" % l
    assert large(tot, l0, d), "D3"
    return "(s,d) = (%d,%d), d-s = %d: %d terms, K = %d, l0 = %d" % (s, d, delta, len(rec["terms"]), K, l0)


if __name__ == "__main__":
    data = json.load(open(os.path.join(HERE, "certificates.json")))
    print("Curated by Paata Ivanisvili")
    print("Output of verify.py (exact arithmetic)")
    for r in data["positive"]:
        print("positive kernel, " + fixed_dimension(r) + ": VERIFIED", flush=True)
    assert [(r["s"], r["d"]) for r in data["positive"]] == [(s, 60) for s in (15, 17, 19, 21, 23, 25, 27, 31)]
    print("kernel for order 14, " + order15(data["positive"][0], data["order15"]["negative"]) + ": VERIFIED", flush=True)
    print("example, " + fixed_dimension(data["example"]) + ": VERIFIED", flush=True)
    for r in data["dual"]:
        print("dual certificate, " + dual(r) + ": VERIFIED", flush=True)
    print("ALL CERTIFICATES VERIFIED")
