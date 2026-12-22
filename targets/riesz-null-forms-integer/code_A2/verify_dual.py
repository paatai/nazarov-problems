# Curated by Paata Ivanisvili
"""Exact verification of the dual certificates (Section 4 of constructor_A2.md).

A certificate is a record {s, d, sh, kappa}: s (integer or "p/q"), d an integer, kappa a dictionary "i,j,k" -> rational,
i <= j <= k integers with i+j+k = sh.  Put mu = d-s, h = d/2, u_i = ((mu+3)/2-sh)/3 + i.  Checked, with rational numbers only
(standard library):
 (0) u_i > 1/2 for every index i that occurs, so that all exponents (mu+1)/2-u_i lie in (0, mu/2);
 (1) the polynomial P(X,e) of (4.3) is computed:
       P = sum_t kappa_t Q_t,  Q_t = sum over the distinct cyclic rotations (a,b,c) of t=(i,j,k) of
           rho(a+b) * prod_{m<=j<min(a,b)} |A_j|^2 * Re prod_{min(a,b)<=j<max(a,b)} A_j,
       A_j = X+e+u_j(h-u_j) + i*eta*(h-2u_j),  e = eta^2,  m = smallest index,  rho(n) = c(2u_0+n)/c(2u_0),  c(n) = Gamma(h+1-n)/Gamma(n-1);
 (2) P(0,0) = 0  (X = X_1 = 0 is l = 1, tau = 0);
 (3) with X_l = (l-1)(l+d-1)/4: for l = 0,...,l0-1 the polynomial P(X_l,e) (for l = 1: P(0,e)/e) is positive on [0,infinity),
     by Sturm's theorem;
 (4) P(X,e) > 0 for all real X >= X_{l0}, e >= 0: the quadrant is divided into boxes [x0,x1) x [e0,e1) (x1, e1 may be infinite);
     after the substitution X = (x0+x1 y)/(1+y) (or X = x0+y), and the same for e, the polynomial (times (1+y)^deg) has only
     non-negative coefficients and a positive constant term.
Consequence: P(X_l,e) >= 0 for all integers l >= 0 and all e >= 0, with equality only for (l,e) = (1,0).
usage: python3 verify_dual.py [file]
"""
import json
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
L0 = 6


# ---------- polynomials in (X, e): dict (i, j) -> Fraction ----------
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Fr(0)) + c * v
    return {k: v for k, v in r.items() if v != 0}


def mul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            r[(i + k, j + l)] = r.get((i + k, j + l), Fr(0)) + a * b
    return {k: v for k, v in r.items() if v != 0}


E = {(0, 1): Fr(1)}


def cmul(z, w):
    """(r1 + i eta s1)(r2 + i eta s2), eta^2 = e"""
    (r1, s1), (r2, s2) = z, w
    return add(mul(r1, r2), mul(E, mul(s1, s2)), -1), add(mul(r1, s2), mul(s1, r2))


def big_p(s, d, sh, kappa):
    mu = Fr(d) - s
    h = Fr(d, 2)
    u0 = ((mu + 3) / 2 - sh) / 3
    idx = sorted({i for t in kappa for i in t})
    m, top = idx[0], idx[-1]
    u = lambda i: u0 + i
    assert all(sum(t) == sh and list(t) == sorted(t) for t in kappa)
    assert all(u(i) > Fr(1, 2) for i in idx)                       # exponents (mu+1)/2-u_i in (0, mu/2)
    assert all((mu + 1) / 2 - u(i) > 0 for i in idx)
    assert 1 < 2 * u0 < h + 1                                        # c(2u_0) > 0
    A = {}
    for j in range(m, top + 1):
        re = {(1, 0): Fr(1), (0, 1): Fr(1)}
        if u(j) * (h - u(j)) != 0:
            re[(0, 0)] = u(j) * (h - u(j))
        A[j] = (re, {(0, 0): h - 2 * u(j)} if h != 2 * u(j) else {})
    rho = {0: Fr(1)}                                               # rho(n) = c(2u0+n)/c(2u0)
    for n in range(0, 2 * top + 1):
        rho[n + 1] = rho[n] / ((h - 2 * u0 - n) * (2 * u0 + n - 1))
    for n in range(0, 2 * m - 1, -1):
        rho[n - 1] = rho[n] * ((h - 2 * u0 - n + 1) * (2 * u0 + n - 2))
    pre = {m: {(0, 0): Fr(1)}}                                     # prod_{m<=j<i} |A_j|^2
    for j in range(m, top + 1):
        re, im = A[j]
        pre[j + 1] = mul(pre[j], add(mul(re, re), mul(E, mul(im, im))))

    def re_prod(lo, hi):
        z = ({(0, 0): Fr(1)}, {})
        for j in range(lo, hi):
            z = cmul(z, A[j])
        return z[0]

    P = {}
    for t, k in kappa.items():
        rots = {t, (t[1], t[2], t[0]), (t[2], t[0], t[1])}
        q = {}
        for a, b, _ in rots:
            q = add(q, mul(pre[min(a, b)], re_prod(min(a, b), max(a, b))), rho[a + b])
        P = add(P, q, k)
    return P


# ---------- univariate positivity: Sturm ----------
def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def ev(a, x):
    r = Fr(0)
    for c in reversed(a):
        r = r * x + c
    return r


def sturm_roots_in(a, lo):
    """number of distinct real roots of a in (lo, infinity) ; a[i] = coefficient of x^i"""
    a = trim(a)
    seq = [a, trim([i * a[i] for i in range(1, len(a))])]
    while seq[-1] and len(seq[-1]) > 1:
        p, q = seq[-2][:], seq[-1]
        while len(p) >= len(q):                                    # remainder of p by q
            f = p[-1] / q[-1]
            n = len(p) - len(q)
            for i in range(len(q)):
                p[n + i] -= f * q[i]
            p = trim(p[:-1])
            if not p:
                break
        if not p:
            break
        seq.append([-c for c in p])

    def changes(vals):
        s = [v for v in vals if v != 0]
        return sum(1 for x, y in zip(s, s[1:]) if (x > 0) != (y > 0))

    at_lo = changes([ev(p, lo) for p in seq])
    at_inf = changes([p[-1] for p in seq])
    return at_lo - at_inf


def positive_on_halfline(a):
    """a > 0 on [0, infinity)"""
    a = trim(a)
    return bool(a) and a[0] > 0 and a[-1] > 0 and sturm_roots_in(a, Fr(0)) == 0


# ---------- bivariate positivity by subdivision ----------
def taylor(a, t):
    a = list(a)
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 2, i - 1, -1):
            a[j] += t * a[j + 1]
    return a


def sub1(a, lo, hi):
    """coefficients in y of (1+y)^(len(a)-1) p((lo+hi*y)/(1+y)), or of p(lo+y) if hi is None"""
    b = taylor(a, lo)
    if hi is None:
        return b
    w = hi - lo
    b = [c * w ** i for i, c in enumerate(b)][::-1]
    return taylor(b, Fr(1))[::-1]


def box_ok(M, x0, x1, e0, e1):
    rows = [sub1(r, e0, e1) for r in M]
    n = len(rows)
    cols = [sub1([rows[i][j] for i in range(n)], x0, x1) for j in range(len(rows[0]))]
    return cols[0][0] > 0 and all(c >= 0 for col in cols for c in col), cols[0][0]


def quadrant(M, X0, scale, maxdepth=40):
    """P > 0 on [X0,inf) x [0,inf) ; returns number of boxes or None"""
    stack = [(X0, None, Fr(0), None, 0)]
    boxes = 0
    while stack:
        x0, x1, e0, e1, dep = stack.pop()
        ok, corner = box_ok(M, x0, x1, e0, e1)
        if ok:
            boxes += 1
            continue
        if corner <= 0 or dep >= maxdepth:
            return None
        if x1 is None and e1 is None:
            splitx = dep % 2 == 0
        elif x1 is None:
            splitx = (e1 - e0) / scale <= max(Fr(1), x0 / scale)
        elif e1 is None:
            splitx = not ((x1 - x0) / scale <= max(Fr(1), e0 / scale))
        else:
            splitx = (x1 - x0) / max(scale, x1) > (e1 - e0) / max(scale, e1)
        if splitx:
            mid = x0 + max(scale, x0) if x1 is None else (x0 + x1) / 2
            stack += [(x0, mid, e0, e1, dep + 1), (mid, x1, e0, e1, dep + 1)]
        else:
            mid = e0 + max(scale, e0) if e1 is None else (e0 + e1) / 2
            stack += [(x0, x1, e0, mid, dep + 1), (x0, x1, mid, e1, dep + 1)]
    return boxes


def verify(rec):
    s, d, sh = Fr(rec["s"]), int(rec["d"]), int(rec.get("sh", 0))
    assert d >= 2 and 1 < s < d
    kappa = {tuple(int(x) for x in t.split(",")): Fr(v) for t, v in rec["kappa"].items() if Fr(v) != 0}
    P = big_p(s, d, sh, kappa)
    assert P.get((0, 0), Fr(0)) == 0                                # multiplier vanishes at l = 1, tau = 0
    Xl = lambda l: Fr((l - 1) * (l + d - 1), 4)
    je = max(j for _, j in P)
    for l in range(L0):
        q = [Fr(0)] * (je + 1)
        for (i, j), v in P.items():
            q[j] += v * Xl(l) ** i
        if l == 1:
            assert q[0] == 0
            q = q[1:]
        assert positive_on_halfline(q), "l=%d" % l
    ix = max(i for i, _ in P)
    M = [[P.get((i, j), Fr(0)) for j in range(je + 1)] for i in range(ix + 1)]
    n = quadrant(M, Xl(L0), Fr(d, 2))
    assert n is not None, "subdivision failed"
    return P, n


def main():
    fn = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "certificates_dual.json")
    print("Curated by Paata Ivanisvili")
    print("Output of verify_dual.py (exact rational arithmetic)")
    recs = json.load(open(fn))
    for rec in recs:
        P, n = verify(rec)
        s, d = Fr(rec["s"]), int(rec["d"])
        print("s=%s, d=%d, d-s=%s: P(0,0) = 0; P(X_l,e) > 0 for all l >= 0, e >= 0, (l,e) != (1,0); degree of P %d, "
              "%d coefficients kappa, %d boxes: OK" % (s, d, d - s, max(i + j for i, j in P), len(rec["kappa"]), n), flush=True)
    print("ALL %d DUAL CERTIFICATES VERIFIED" % len(recs))


if __name__ == "__main__":
    main()
