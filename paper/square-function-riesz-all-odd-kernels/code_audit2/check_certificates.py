# Curated by Paata Ivanisvili
"""Independent check of anc/certificates.json (Propositions 4.2 and 5.5 of the paper).  Standard library only, exact arithmetic.
Nothing is imported from anc/verify.py.  Differences: (C2) is tested through binomial coefficients (Taylor coefficients of the functions
g_e, h_e in the proof of Lemma 2.3); the polynomial (2.11) is computed with Gaussian rationals and interpolation; positivity is proved by
Bernstein subdivision (interval, rectangle, triangle), not by Sturm sequences or multipliers.
Order 13: positivity for all dimensions at once.  With xi_n = (n+13)/2, K = 9 and
    Q(xi,T) = sum_{c<0} x/(-c-1)! Re( prod_{-K<=r<a}(xi+r+it) conj prod_{-K<=r<b}(xi+r+it) ),   T = t^2,
Gauss' formula for 2F1(1) gives, for every d > 2K,
    b_l(tau) = pi^{d/2-1}/2 * sum_{k>=0} |Gamma(xi_{l+2k}-K+it)|^2 Q(xi_{l+2k},T) / (k! Gamma(l+k+d/2)),
so Q(xi_n,T) = T Q1(xi_n,T) with Q1 > 0 for all n >= 0 and T >= 0 gives the positivity for all d >= 19.
"""
import json
import os
import re
import sys
from fractions import Fraction as Fr
from math import comb, factorial, gcd

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, "..")


def lcmden(vals):
    d = 1
    for v in vals:
        d = d * v.denominator // gcd(d, v.denominator)
    return d


# ---------------- positivity by Bernstein subdivision ----------------
def halves(row):
    """de Casteljau at 1/2; both halves are multiplied by 2^(len-1)"""
    n = len(row) - 1
    L, R, cur = [], [], row[:]
    for r in range(n + 1):
        L.append(cur[0] << (n - r))
        R.append(cur[-1] << (n - r))
        cur = [cur[i] + cur[i + 1] for i in range(len(cur) - 1)]
    return L, R[::-1]


def positive_1(p):
    """p(T) > 0 for all T in [0,oo), and the leading coefficient is positive.  p: list of rationals"""
    while p and p[-1] == 0:
        p = p[:-1]
    if not p or p[0] <= 0 or p[-1] <= 0:
        return False
    n = len(p) - 1
    q = [Fr(p[i]) / comb(n, i) for i in range(n + 1)]
    # a scaling of T that makes the coefficients comparable
    best = min(range(-40, 41), key=lambda e: max(abs(c) * Fr(2) ** (e * i) for i, c in enumerate(q)) / min(q[0], q[-1] * Fr(2) ** (e * n)))
    q = [c * Fr(2) ** (best * i) for i, c in enumerate(q)]
    m = lcmden(q)
    stack, count = [([int(c * m) for c in q], 0)], 0
    while stack:
        row, dep = stack.pop()
        count += 1
        if min(row) > 0:
            continue
        if row[0] <= 0 or row[-1] <= 0 or dep > 60:
            return False
        L, R = halves(row)
        stack += [(L, dep + 1), (R, dep + 1)]
    return True


def positive_2(q, scale):
    """q(X,T) > 0 for X,T >= 0, also at infinity (leading form > 0); q: dict (i,j) -> rational.
    Homogenization with X = scale*x/w, T = scale*y/w on the triangle x+y+w = 1."""
    N = max(i + j for i, j in q)
    b = {}
    for i in range(N + 1):
        for j in range(N + 1 - i):
            k = N - i - j
            b[(i, j, k)] = Fr(q.get((i, j), 0)) * Fr(scale) ** (i + j) * Fr(factorial(i) * factorial(j) * factorial(k), factorial(N))
    m = lcmden(b.values())
    b = {e: int(v * m) for e, v in b.items()}
    V = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    stack, count = [(b, V, 0)], 0
    while stack:
        b, V, dep = stack.pop()
        count += 1
        if min(b.values()) > 0:
            continue
        if min(b[(N, 0, 0)], b[(0, N, 0)], b[(0, 0, N)]) <= 0 or dep > 60:
            return False, count
        # split the longest edge
        den = [sum(v) for v in V]
        P = [[Fr(c, s) for c in v] for v, s in zip(V, den)]
        e = max(((0, 1), (0, 2), (1, 2)), key=lambda e: sum((P[e[0]][r] - P[e[1]][r]) ** 2 for r in range(3)))
        o = 3 - e[0] - e[1]
        A, B = {}, {}
        for k in range(N + 1):
            row = []
            for r in range(N - k + 1):
                idx = [0, 0, 0]
                idx[o], idx[e[0]], idx[e[1]] = k, N - k - r, r
                row.append(b[tuple(idx)])
            L, R = halves(row)
            for r in range(N - k + 1):
                idx = [0, 0, 0]
                idx[o], idx[e[0]], idx[e[1]] = k, N - k - r, r
                A[tuple(idx)] = L[r] << k
                B[tuple(idx)] = R[r] << k
        M = [(P[e[0]][r] + P[e[1]][r]) / 2 for r in range(3)]
        VA, VB = [list(x) for x in P], [list(x) for x in P]
        VA[e[1]], VB[e[0]] = M, M
        stack += [(A, VA, dep + 1), (B, VB, dep + 1)]
    return True, count


def positive_box(q, X1, Y1):
    """q(X,Y) > 0 on [0,X1] x [0,oo) (Y1 is None), or on [0,X1] x [0,Y1]; q: dict (i,j) -> rational; also at Y = oo (leading coefficient in Y)"""
    m, n = max(i for i, _ in q), max(j for _, j in q)
    c = [[Fr(q.get((i, j), 0)) * X1 ** i * (Y1 ** j if Y1 is not None else 1) for j in range(n + 1)] for i in range(m + 1)]
    # power basis on [0,1] to Bernstein basis in the first variable; in the second one the same, or homogenized for [0,oo]
    c = [[sum(Fr(comb(i, k), comb(m, k)) * c[k][j] for k in range(i + 1)) for j in range(n + 1)] for i in range(m + 1)]
    if Y1 is None:
        c = [[c[i][j] / comb(n, j) for j in range(n + 1)] for i in range(m + 1)]
    else:
        c = [[sum(Fr(comb(j, k), comb(n, k)) * c[i][k] for k in range(j + 1)) for j in range(n + 1)] for i in range(m + 1)]
    den = lcmden([v for row in c for v in row])
    stack, count = [([[int(v * den) for v in row] for row in c], 0)], 0
    while stack:
        b, dep = stack.pop()
        count += 1
        if min(min(row) for row in b) > 0:
            continue
        if min(b[0][0], b[0][-1], b[-1][0], b[-1][-1]) <= 0 or dep > 60:
            return False, count
        if dep % 2:
            b = [list(x) for x in zip(*b)]
        A, B = zip(*[halves(list(col)) for col in zip(*b)])
        A, B = [list(x) for x in zip(*A)], [list(x) for x in zip(*B)]
        if dep % 2:
            A, B = [list(x) for x in zip(*A)], [list(x) for x in zip(*B)]
        stack += [(A, dep + 1), (B, dep + 1)]
    return True, count


def positive_xi(q, x0, lam):
    """q(xi,T) > 0 for xi >= x0, T >= 0.  The Newton polygon of q has an edge on i+j = N and one on i+2j = W; let J = W-N.
    T <= lam*xi: with x = 1/xi, V = T/xi the function q x^N is a polynomial in x and V, 0 <= x <= 1/x0, 0 <= V <= lam.
    T >= lam*xi: with U = T/xi^2 = lam*x+Y, Y >= 0, and w = xi/T <= 1/lam the function q T^(-J) x^(W-2J) is the polynomial
        sum_{j>=J} c_ij x^(W-i-2j) U^(j-J) + sum_{j<J} c_ij x^(N-i-j) w^(J-j);
    its Bernstein coefficients with respect to w on [0,1/lam] are polynomials in x and Y >= 0; all of them are tested."""
    N, W = max(i + j for i, j in q), max(i + 2 * j for i, j in q)
    J = W - N
    ok, c1 = positive_box({(N - i - j, j): v for (i, j), v in q.items()}, 1 / Fr(x0), Fr(lam))
    if not ok:
        return False, c1
    for r in range(J + 1):
        f = {}
        for (i, j), v in q.items():
            if j >= J:
                for k in range(j - J + 1):                 # U^(j-J) = (lam x + Y)^(j-J)
                    e = (W - i - 2 * j + k, j - J - k)
                    f[e] = f.get(e, 0) + v * comb(j - J, k) * Fr(lam) ** k
            else:
                e = (N - i - j, 0)
                f[e] = f.get(e, 0) + v * Fr(comb(r, J - j), comb(J, J - j)) / Fr(lam) ** (J - j)
        ok, c = positive_box({k: v for k, v in f.items() if v}, 1 / Fr(x0), None)
        c1 += c
        if not ok:
            return False, c1
    return True, c1


# ---------------- polynomials ----------------
class C(tuple):
    """polynomial in X and T times 1 or t: pair (re, im) with value re + i t im, dicts (i,j) -> rational"""


def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v}


def pmul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0) + v * w
    return {k: v for k, v in r.items() if v}


TT = {(0, 1): Fr(1)}


def cmul(x, y):
    return (padd(pmul(x[0], y[0]), pmul(TT, pmul(x[1], y[1])), -1), padd(pmul(x[0], y[1]), pmul(x[1], y[0])))


def realpart(terms, K, factor, weight):
    """sum over c<0 of x/(-c-1)! weight(c) Re( prod_{-K<=j<a} F_j conj prod_{-K<=j<b} F_j ), F_j = factor(j) = (re, im)"""
    top = max(max(t[0], t[1]) for t in terms)
    pro = {-K: ({(0, 0): Fr(1)}, {})}
    for j in range(-K, top):
        pro[j + 1] = cmul(pro[j], factor(j))
    tot = {}
    for a, b, c, x in terms:
        if c < 0:
            u, v = pro[a], pro[b]
            re_ = padd(pmul(u[0], v[0]), pmul(TT, pmul(u[1], v[1])))
            tot = padd(tot, re_, x * weight(c) / factorial(-c - 1))
    return tot


def pol(sigma, d, terms, K):
    """(2.11) as a polynomial in X = Lambda and T"""
    def F(j):
        al = (Fr(sigma, 2) + j) * (Fr(d - sigma, 2) - j - 1)
        return ({(1, 0): Fr(1), (0, 1): Fr(1), (0, 0): al} if al else {(1, 0): Fr(1), (0, 1): Fr(1)},
                {(0, 0): Fr(d, 2) - sigma - 2 * j - 1} if Fr(d, 2) != sigma + 2 * j + 1 else {})

    def w(c):
        r = Fr(1)
        for n in range(K + c):
            r *= Fr(d, 2) - K + n
        return r
    return realpart(terms, K, F, w)


def polQ(terms, K):
    """the polynomial Q(xi,T) of the docstring; X = xi"""
    return realpart(terms, K, lambda j: ({(1, 0): Fr(1), (0, 0): Fr(j)} if j else {(1, 0): Fr(1)}, {(0, 0): Fr(1)}), lambda c: Fr(1))


def by_x(q, x):
    r = {}
    for (i, j), v in q.items():
        r[j] = r.get(j, 0) + v * x ** i
    return [r.get(j, Fr(0)) for j in range(max(r) + 1)]


def shift(q, x0):
    r = {}
    for (i, j), v in q.items():
        for k in range(i + 1):
            r[(k, j)] = r.get((k, j), 0) + v * comb(i, k) * x0 ** (i - k)
    return {k: v for k, v in r.items() if v}


def overT(q):
    assert all(j >= 1 for _, j in q)
    return {(i, j - 1): v for (i, j), v in q.items()}


def binom(c, n):
    r = Fr(1)
    for i in range(n):
        r = r * (c - i) / (i + 1)
    return r


def structure(s, terms):
    """(C1), (C2)"""
    h = (s + 1) // 2
    sums = {}
    for a, b, c, x in terms:
        assert a + b + c == -s
        k = tuple(sorted((a, b, c)))
        sums[k] = sums.get(k, 0) + x
    sums = {k: v for k, v in sums.items() if v}
    assert sums == {tuple(sorted((1 - h, -h, 0))): 1, tuple(sorted((1, -h, -h))): Fr(-1, 2)}
    lo = min(min(t[:3]) for t in terms)
    for e in range(lo, 1 - h):
        for n in range(2 * (1 - h - e)):
            assert sum(x * binom(c, n) * ((a == e) + (b == e)) for a, b, c, x in terms) == 0
            assert sum(x * (binom(a, n) + binom(b, n)) for a, b, c, x in terms if c == e) == 0
    return -lo


def main():
    data = json.load(open(os.path.join(PAPER, "anc", "certificates.json")))
    tex = open(os.path.join(PAPER, "main.tex"), encoding="utf-8").read()
    for r in data["positive"]:
        s = r["s"]
        terms = [(a, b, c, Fr(x)) for a, b, c, x in r["terms"]]
        K = structure(s, terms)
        if "d" in r:
            d = r["d"]
            q = overT(pol(s, d, terms, K))
            L = lambda l: Fr(l * (l + d - 2), 4)
            l0 = 0
            while True:                                    # the smallest l0 for which the test in two variables succeeds quickly
                ok, cnt = positive_2(shift(q, L(l0)), Fr(d * d, 4)) if l0 in (0, 1, 2, 3, 4, 6, 9, 14) else (False, 0)
                if ok:
                    break
                assert l0 < 20 and positive_1(by_x(q, L(l0))), (s, d, l0)
                l0 += 1
            print("positive kernel (%d,%d): %d terms, K = %d, degree %d; l < %d one by one, l >= %d with %d triangles: OK"
                  % (s, d, len(terms), K, max(i + j for i, j in q), l0, l0, cnt), flush=True)
            if (s, d) == (15, 56):
                block = tex[tex.index("As an example we print the shortest kernel"):tex.index("\\begin{proof}[Proof of Theorem~\\ref{thm:range}]")]
                pr = {}
                for a, b, c, sg, num, den in re.findall(r"\\langle(-?\d+),(-?\d+);(-?\d+)\\rangle\\colon(\{-\})?(\d+)/(\d+)", block):
                    pr[(int(a), int(b), int(c))] = Fr(int(num), int(den)) * (-1 if sg else 1)
                assert pr == {(a, b, c): x for a, b, c, x in terms}
                print("   the coefficients printed in Section 4 agree with the file")
        else:
            q = overT(polQ(terms, K))
            n = 0
            while True:
                x = Fr(n + s, 2)
                ok, cnt = positive_xi(q, x, 16) if n in (0, 4, 8, 12, 20, 40, 80, 160, 320) else (False, 0)
                if ok:
                    break
                assert n < 400 and positive_1(by_x(q, x)), n
                n += 1
            print("positive kernel of order %d: %d terms, K = %d; Q1(xi_n,T) > 0 for n < %d one by one, for n >= %d with %d boxes: OK, so all d > %d"
                  % (s, len(terms), K, n, n, cnt, 2 * K), flush=True)
    for r in data["dual"]:
        s, d = r["s"], r["d"]
        delta, K = d - s, (d - s - 1) // 2
        assert sum(t[3] for t in r["terms"]) == 0
        L = lambda l: Fr(l * (l + d - 2), 4)
        tot = {}
        for a1, a2, a3, w in r["terms"]:
            assert min(a1, a2, a3) >= 1 and max(a1, a2, a3) <= K and a1 + a2 + a3 == delta
            perms = {(a1, a2, a3), (a1, a3, a2), (a2, a1, a3), (a2, a3, a1), (a3, a1, a2), (a3, a2, a1)}
            q = pol(delta, d, [(-x, -y, -z, Fr(1)) for x, y, z in perms], K)
            n0 = by_x(q, L(1))[0]
            assert n0 > 0
            tot = padd(tot, q, w / n0)
        p1 = by_x(tot, L(1))
        assert p1[0] == 0 and positive_1(p1[1:])
        l = 0
        while True:
            ok, cnt = positive_2(shift(tot, L(l)), Fr(d * d, 4)) if l in (4, 8, 16, 30, 60, 90, 120, 160, 220, 280, 400) else (False, 0)
            if ok:
                break
            assert l < 500 and (l == 1 or positive_1(by_x(tot, L(l)))), l
            l += 1
        block = tex[tex.index("\\label{prop:dual}"):]
        block = block[block.index("(s,d)=(%d,%d)" % (s, d)):]
        block = block[:block.index("\\par}")]
        pr = {(int(a), int(b), int(c)): int(w) * (-1 if sg else 1) for a, b, c, sg, w in re.findall(r"\$(\d+)\.(\d+)\.(\d+)\\colon(\{-\})?(\d+)\$", block)}
        assert pr == {(a, b, c): w for a, b, c, w in r["terms"]}
        print("dual certificate (%d,%d): %d terms; l < %d one by one, l >= %d with %d triangles: OK; the printed numbers agree with the file"
              % (s, d, len(r["terms"]), l, l, cnt), flush=True)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
