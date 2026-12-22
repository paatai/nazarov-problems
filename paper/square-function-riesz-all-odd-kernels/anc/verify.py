# Curated by Paata Ivanisvili
"""Exact verification of the certificates of the paper: positive kernels (Proposition 4.2) and dual certificates (Proposition 5.5).
Standard library only; integers and fractions, no floating point numbers.
The entries l0, k, w of certificates.json are the numbers l_0, n, w in the proof of Proposition 4.2; l0 of a dual certificate is l_0 in the proof of Proposition 5.5.

Everything concerns the polynomial (2.11).  Let sigma be the order, d the dimension, and let a kernel be given by a list of terms [a, b, c, x]
(a <= b and c integers, a+b+c = -sigma, x rational):   B = sum of x (P^a Q^b + P^b Q^a) R^c / 2.   Let -K be the smallest exponent.  Then
   Pol(Lam,T) = sum over the terms with c < 0 of  x/(-c-1)! * prod_{0<=i<K+c} (d/2-K+i) * Re( prod_{-K<=i<a} A_i * conj prod_{-K<=i<b} A_i ),
   A_i = Lam + T + (sigma/2+i)((d-sigma)/2-i-1) + i t (d/2-sigma-2i-1),     T = t^2,     Lam = Lam_l = l(l+d-2)/4.

Part 1 (certificates["positive"]).  Order s odd, h = (s+1)/2, dimension d, or all dimensions d >= d0.  Checked:
 (C1) the sum of x over the terms with the same multiset {a,b,c} is 1 for {1-h,-h,0}, -1/2 for {1,-h,-h}, and 0 for all others;
 (C2) for all integers e < 1-h and 0 <= n < 2(1-h-e):  sum of x c^n (1[a=e]+1[b=e]) = 0,  and  sum over the terms with c = e of x (a^n+b^n) = 0;
 (C3) h <= K < d/2;  Pol = T Pol1;  Pol1(Lam_l,T) > 0 for all integers l >= 0 and all T >= 0:
      fixed d:   with T = (d^2/4)T', Lam = Lam_{l0}+(d^2/4)Lam':  (Lam'+T'+w)^k Pol1 has only coefficients >= 0 and a positive constant term;
                 for 0 <= l < l0 the same holds for (T'+w)^k Pol1(Lam_l,T);
      d >= d0:   Pol1 at l = l0+u, d = d0+v is sum u^i v^j p_ij(T); all p_ij >= 0 on [0,oo), and p_00 > 0 on [0,oo) (Sturm's theorem);
                 for 0 <= l < l0 the same holds for Pol1 at d = d0+v.
Part 2 (certificates["dual"]).  A pair (s,d), delta = d-s, and a list [a1, a2, a3, w] of integers, 1 <= a_i < delta/2, a1+a2+a3 = delta.  With the
 polynomials Pol_a of S_a = sum of P^(-a1)Q^(-a2)R^(-a3) over the distinct permutations (sigma = delta, K = the largest integer < delta/2 for all a)
 and Pol = sum of w Pol_a / Pol_a(Lam_1,0):
 (D1) all Pol_a(Lam_1,0) > 0 and the sum of the w is 0 (so Pol(Lam_1,0) = 0);
 (D2) Pol(Lam_l,T) > 0 for 0 <= l < l0, l != 1, T >= 0, and Pol(Lam_1,T)/T > 0 for T >= 0 (Sturm's theorem);
 (D3) for l = l0+u the polynomial Pol in u, T has only coefficients >= 0 and a positive constant term.
usage: python3 verify.py            (a few minutes)
"""
import json
import os
from fractions import Fraction as Fr
from math import factorial, gcd

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- polynomials in three variables: dict (i,j,k) -> Fraction; the third variable is T ----------
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def mul(p, q):
    r = {}
    for (a, b, c), v in p.items():
        for (e, f, g), w in q.items():
            m = (a + e, b + f, c + g)
            r[m] = r.get(m, 0) + v * w
    return {k: v for k, v in r.items() if v != 0}


def const(c):
    return {(0, 0, 0): Fr(c)} if c != 0 else {}


TT = {(0, 0, 1): Fr(1)}


def pol(sigma, terms, lam, dd, K):
    """the polynomial (2.11); lam and dd are polynomials that stand for Lam and d"""
    top = max(max(t[0], t[1]) for t in terms)
    hd = {k: v / 2 for k, v in dd.items()}
    base = add(lam, TT)
    phi = {-K: (const(1), {})}                              # real part and (imaginary part)/t of prod_{-K<=i<e} A_i
    for i in range(-K, top):
        re = add(base, mul(const(Fr(sigma, 2) + i), add(hd, const(-Fr(sigma, 2) - i - 1))))
        im = add(hd, const(-sigma - 2 * i - 1))
        x, y = phi[i]
        phi[i + 1] = (add(mul(x, re), mul(TT, mul(y, im)), -1), add(mul(x, im), mul(y, re)))
    tot = {}
    for c in sorted({t[2] for t in terms if t[2] < 0}):
        q = {}
        for a, b, cc, x in terms:
            if cc == c:
                q = add(q, add(mul(phi[a][0], phi[b][0]), mul(TT, mul(phi[a][1], phi[b][1]))), x / factorial(-c - 1))
        for i in range(K + c):
            q = mul(q, add(hd, const(i - K)))
        tot = add(tot, q)
    return tot


def over_T(p):
    assert all(k[2] >= 1 for k in p), "not divisible by T"
    return {(a, b, c - 1): v for (a, b, c), v in p.items()}


def integral(vals):
    den = 1
    for v in vals:
        den = den * v.denominator // gcd(den, v.denominator)
    return den


# ---------- sign tests ----------
def signs(q, k, w, var):
    """(sum of the variables in var + w)^k q has only coefficients >= 0 and a positive constant term"""
    den = integral(q.values())
    q = {m: int(v * den) for m, v in q.items()}
    for _ in range(k):
        r = {}
        for m, v in q.items():
            r[m] = r.get(m, 0) + w.numerator * v
            for j in var:
                e = tuple(m[i] + (i == j) for i in range(3))
                r[e] = r.get(e, 0) + w.denominator * v
        q = r
    return all(v >= 0 for v in q.values()) and q.get((0, 0, 0), 0) > 0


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


def nonneg(p, strict):
    """p >= 0 on [0,oo), or p > 0 on [0,oo) if strict; p is a list of integers with p[-1] != 0"""
    if strict and p[0] <= 0:
        return False
    if all(c >= 0 for c in p):
        return True
    while p[0] == 0:
        p = p[1:]
    return p[0] > 0 and p[-1] > 0 and zeros(p) == 0


def by_T(q):
    """coefficients of u^i v^j as integer polynomials in T (one common factor)"""
    den = integral(q.values())
    G = {}
    for (a, b, c), v in q.items():
        G.setdefault((a, b), {})[c] = int(v * den)
    return {k: [g.get(i, 0) for i in range(max(g) + 1)] for k, g in G.items()}


def all_nonneg(q):
    G = by_T(q)
    return (0, 0) in G and all(nonneg(p, k == (0, 0)) for k, p in G.items())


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


def lam_poly(l, dd):
    return {m: v / 4 for m, v in mul(l, add(add(l, dd), const(-2))).items()}


def positive(rec):
    s, l0 = rec["s"], rec["l0"]
    terms = [(a, b, c, Fr(x)) for a, b, c, x in rec["terms"]]
    check_form(s, terms)
    K = -min(min(t[:3]) for t in terms)
    d = rec.get("d", rec.get("d0"))
    assert (s + 1) // 2 <= K and 2 * K < d and s < d
    if "d" in rec:
        k, w, D = rec["k"], Fr(rec["w"]), Fr(d * d, 4)
        f = lambda lam: {(a, b, c): v * D ** (a + c) for (a, b, c), v in over_T(pol(s, terms, lam, const(d), K)).items()}
        L = lambda l: Fr(l * (l + d - 2), 4)
        assert signs(f({(0, 0, 0): L(l0), (1, 0, 0): Fr(1)}), k, w, (0, 2)), "large l"
        assert all(signs(f(const(L(l))), k, w, (2,)) for l in range(l0)), "small l"
        return "s = %d, d = %d: %d terms, K = %d, l0 = %d, k = %d, w = %s" % (s, d, len(terms), K, l0, k, w)
    dd = {(0, 0, 0): Fr(d), (0, 1, 0): Fr(1)}
    f = lambda l: over_T(pol(s, terms, lam_poly(l, dd), dd, K))
    assert all_nonneg(f({(0, 0, 0): Fr(l0), (1, 0, 0): Fr(1)})), "large l"
    assert all(all_nonneg(f(const(l))) for l in range(l0)), "small l"
    return "s = %d, all d >= %d: %d terms, K = %d, l0 = %d" % (s, d, len(terms), K, l0)


# ---------- part 2 ----------
def dual(rec):
    s, d, l0 = rec["s"], rec["d"], rec["l0"]
    delta = d - s
    K = (delta - 1) // 2
    assert len({tuple(t[:3]) for t in rec["terms"]}) == len(rec["terms"]) and sum(t[3] for t in rec["terms"]) == 0, "D1"
    lam, L = {(1, 0, 0): Fr(1)}, lambda l: Fr(l * (l + d - 2), 4)
    tot = {}
    for a1, a2, a3, w in rec["terms"]:
        assert a1 >= a2 >= a3 >= 1 and a1 <= K and a1 + a2 + a3 == delta
        terms = []
        for c in {a1, a2, a3}:                              # S_a as a kernel: the factor of R has the exponent -c
            r = [a1, a2, a3]
            r.remove(c)
            terms.append((-r[0], -r[1], -c, Fr(2 if r[0] != r[1] else 1)))
        q = pol(delta, terms, lam, const(d), K)
        n = sum(v * L(1) ** a for (a, _, c), v in q.items() if c == 0)
        assert n > 0, "D1"
        tot = add(tot, q, w / n)

    def at(x):
        r = {}
        for (a, _, c), v in tot.items():
            r[c] = r.get(c, 0) + v * x ** a
        r = [r.get(i, Fr(0)) for i in range(max(r) + 1)]
        den = integral(r)
        r = [int(v * den) for v in r]
        while r[-1] == 0:
            r.pop()
        return r
    for l in range(l0):
        p = at(L(l))
        if l == 1:
            assert p[0] == 0
            p = p[1:]
        assert nonneg(p, True), "D2, l = %d" % l
    shift = lam_poly({(0, 0, 0): Fr(l0), (1, 0, 0): Fr(1)}, const(d))
    pw, q = [const(1)], {}
    for i in range(max(a for a, _, _ in tot)):
        pw.append(mul(pw[-1], shift))
    for (a, _, c), v in tot.items():
        q = add(q, {(i, j, k + c): x * v for (i, j, k), x in pw[a].items()})
    assert signs(q, 0, Fr(1), ()), "D3"
    return "(s,d) = (%d,%d), d-s = %d: %d terms, K = %d, l0 = %d" % (s, d, delta, len(rec["terms"]), K, l0)


if __name__ == "__main__":
    data = json.load(open(os.path.join(HERE, "certificates.json")))
    print("Curated by Paata Ivanisvili")
    print("Output of verify.py (exact arithmetic)")
    for r in data["positive"]:
        print("positive kernel, " + positive(r) + ": VERIFIED", flush=True)
    for r in data["dual"]:
        print("dual certificate, " + dual(r) + ": VERIFIED", flush=True)
    print("ALL %d + %d CERTIFICATES VERIFIED" % (len(data["positive"]), len(data["dual"])))
