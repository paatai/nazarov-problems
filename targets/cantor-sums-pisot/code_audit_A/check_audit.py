# Curated by Paata Ivanisvili
"""Independent checks for the hostile audit A of constructor_A.md (N190(b), Pisot ratios).

Nothing here is used in a proof.  Written without the constructor's script.
 (1) Lemma 1 and Theorem 2: e_n from the integer recurrence, g_n = c*theta^n - e_n, sum |g_n| in
     interval arithmetic, compared with the closed formulas and with the coefficients of 1/P
     obtained from the linear system P*p = delta.
 (2) Theorem 2(iii), Corollary 3: exact checks for D = 2..14 (coefficient condition, irreducibility
     over Q, exactly one zero outside the closed unit disc by the Schur-Cohn recursion in rationals,
     position of theta), dimension sums in interval arithmetic.
 (3) Step 1 of the proof of Theorem 1': exact integer parts for random digit strings.
 (4) Geometric test of (2): length of a cover of K_1 + lambda*K_2 for lambda = s_l/t_k against the bound.
 (5) Recount of the pairs of degree <= 2 with exact comparisons, and for the variant of Remark 2 with the multipliers
     c = (u+v*theta)/P'(theta), |u|,|v| <= 6 (floating point, upper bounds for the infimum).
 (6) The infimum of sum ||c*theta^n|| at theta = 1+sqrt2: the finite list of norms used in Section 5 of the audit.
"""
import itertools
import math
import random
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp
from mpmath import iv, mp, mpf

mp.dps = 60
iv.dps = 60
X = sp.symbols("x")


def horner(P, z):
    r = 0
    for c in P:
        r = r * z + c
    return r


def deriv(P):
    n = len(P) - 1
    return [c * (n - i) for i, c in enumerate(P[:-1])]


def theta_iv(P, lo, hi, it=230):
    """bisection for the unique root in (lo, hi), rational end points"""
    lo, hi = F(lo), F(hi)
    slo = horner(P, lo) > 0
    for _ in range(it):
        m = (lo + hi) / 2
        if (horner(P, m) > 0) == slo:
            lo = m
        else:
            hi = m
    return lo, hi


def f2iv(a, b):
    lo = iv.mpf(a.numerator) / a.denominator
    hi = iv.mpf(b.numerator) / b.denominator
    return iv.mpf([lo.a, hi.b])


def zeros_inside(P, r):
    """number of zeros in |z| < r (Schur-Cohn recursion in rationals); None if the recursion degenerates"""
    n = len(P) - 1
    f = [F(c) * F(r) ** i for i, c in enumerate(P[::-1])]      # f[i] = coefficient of z^i of P(r z)
    prod, inside = F(1), 0
    while n > 0:
        a0, an = f[0], f[n]
        d = a0 * a0 - an * an
        if d == 0:
            return None
        prod *= d
        inside += prod < 0          # Henrici: zeros inside = number of negative partial products
        f = [a0 * f[i] - an * f[n - i] for i in range(n)]
        n -= 1
    return inside


def roots_outside(P):
    """number of zeros with |z| > 1, from exact counts in |z| < 19/20 and |z| < 21/20 (must agree)"""
    a, b = zeros_inside(P, F(19, 20)), zeros_inside(P, F(21, 20))
    assert a is not None and a == b, (P, a, b)
    return len(P) - 1 - a


def lam_interval(P, lo, hi, N=400):
    """interval for sum |g_n|: e_n by recurrence, g_n = c*theta^n - e_n for 0 <= n < N, geometric tails"""
    D = len(P) - 1
    a, b = theta_iv(P, lo, hi, it=230 + 4 * N)
    iv.dps = 60 + int(N * math.log10(float(b))) + 30
    th = f2iv(a, b)
    c = 1 / horner([iv.mpf(int(v)) for v in deriv(P)], th)
    e = [0] * (D - 1) + [1]
    while len(e) < N:
        e.append(-sum(P[i] * e[-i] for i in range(1, D + 1)))
    s = c / (th - 1)               # n < 0
    pw = iv.mpf(1)
    gs = []
    for n in range(N):
        g = c * pw - e[n]
        gs.append(g)
        s += abs(g)
        pw *= th
    iv.dps = 60
    return th, c, gs, e, iv.mpf([mp.mpf(s.a), mp.mpf(s.b)])


def coeffs_linear_system(P, M=160):
    """p_n, |n| <= M, from the truncated system sum_i P_i p_{n-i} = delta_n (floating point)"""
    D = len(P) - 1
    low = P[::-1]
    size = 2 * M + 1
    A = np.zeros((size, size))
    for r in range(size):
        for i in range(D + 1):
            col = r - i + (D - 1)
            if 0 <= col < size:
                A[r, col] = low[i]
    rhs = np.zeros(size)
    rhs[M] = 1
    return np.abs(np.linalg.solve(A, rhs)).sum()


def part1():
    print("(1) Lambda in interval arithmetic")
    s13, s5 = mp.sqrt(13), mp.sqrt(5)
    data = [
        ([1, -3], 2.5, 3.5, mpf(1) / 2, "3"),
        ([1, -4], 3.5, 4.5, mpf(1) / 3, "4"),
        ([1, -5], 4.5, 5.5, mpf(1) / 4, "5"),
        ([1, -6], 5.5, 6.5, mpf(1) / 5, "6"),
        ([1, -4, 1], 3, 4, mpf(1) / 2, "2+sqrt3"),
        ([1, -5, 1], 4, 5, mpf(1) / 3, "(5+sqrt21)/2"),
        ([1, -3, -1], 3, 4, (13 + 2 * s13) / 39, "(3+sqrt13)/2"),
        ([1, -4, -1], 4, 5, (5 + s5) / 20, "2+sqrt5"),
        ([1, -5, -1], 5, 6, None, "(5+sqrt29)/2"),
        ([1, -2, -1], 2, 3, (2 + mp.sqrt(2)) / 4, "1+sqrt2"),
        ([1, -3, 1], 2, 3, mpf(1), "(3+sqrt5)/2"),
        ([1, -5, 0, 1], 4, 5, mpf(1) / 3, "x^3-5x^2+1"),
        ([1, -5, 0, -1], 5, 6, None, "x^3-5x^2-1"),
        ([1, -4, 0, 0, 1], 3, 4, mpf(1) / 2, "x^4-4x^3+1"),
        ([1, -5, 0, 0, -1], 5, 6, None, "x^4-5x^3-1"),
    ]
    for P, lo, hi, exact, name in data:
        th, c, gs, e, s = lam_interval(P, F(lo), F(hi), N=60)
        # tail for n >= 60: |g_n| <= C r^n is far below 1e-9 in all these cases (checked by the last terms)
        last = max(abs(g).b for g in gs[-6:])
        ls = coeffs_linear_system(P)
        ok = exact is None or abs(mpf(s.mid) - exact) < mpf(10) ** -9
        ok = ok and abs(float(s.mid) - ls) < 1e-9 and e[len(P) - 2] == 1 and last < 1e-9
        print(f"  {name:14s} Lambda = {float(s.mid):.10f}  linear system {ls:.10f}"
              f"  formula {'' if exact is None else mp.nstr(exact, 11)}  {'ok' if ok else 'FAIL'}")
        assert ok


def part2():
    print("(2) families of Corollary 3, D = 2..14")
    log = iv.log
    for A, eps in ((5, 1), (5, -1), (4, 1)):
        worst = None
        for D in range(2, 15):
            P = [1, -A] + [0] * (D - 2) + [eps]
            assert A > 1 + abs(eps)
            assert roots_outside(P) == 1, (A, eps, D)
            fac = sp.factor_list(sp.Poly(P, X))[1]
            assert len(fac) == 1 and fac[0][1] == 1, fac
            lo, hi = (F(A - 1), F(A)) if eps > 0 else (F(A), F(A + 1))
            assert horner(P, lo) * horner(P, hi) < 0
            a, b = theta_iv(P, lo, hi)
            assert a > 2 and max(abs(a - A), abs(b - A)) <= F(1) / a + F(1, 10 ** 30)
            th = f2iv(a, b)
            d = log(iv.mpf(2)) / log(th)
            other = {5: [iv.mpf(3)], 4: [iv.mpf(4)]}[A]
            if (A, eps) == (5, 1):
                other.append((3 + iv.sqrt(iv.mpf(13))) / 2)
            for o in other:
                t = d + log(iv.mpf(2)) / log(o)
                assert t.a > 1
                worst = t.a if worst is None else min(worst, t.a)
        print(f"  x^D-{A}x^(D-1){eps:+d}: Pisot, irreducible, > 2 for D = 2..14; smallest dimension sum used {mp.nstr(mpf(worst), 8)}")
    l2 = log(iv.mpf(2))
    q13, q5 = (3 + iv.sqrt(iv.mpf(13))) / 2, 2 + iv.sqrt(iv.mpf(5))
    print("  d_a, d_b, sum for (3+sqrt13)/2, 2+sqrt5:", mp.nstr(mpf((l2 / log(q13)).a), 8), mp.nstr(mpf((l2 / log(q5)).a), 8),
          mp.nstr(mpf((l2 / log(q13) + l2 / log(q5)).a), 8))
    assert (l2 / log(q13)).a > 0.58 and (l2 / log(q5)).a > 0.48 and (l2 / log(iv.mpf(5))).a > 0.43
    for n in (4, 5, 6, 7):
        t = l2 / log(iv.mpf(3)) + l2 / log(iv.mpf(n))
        print(f"  integers 3,{n}: dimension sum {mp.nstr(mpf(t.a), 8)}")
        assert (t.a > 1) == (n <= 6)
    r2 = 1 + iv.sqrt(iv.mpf(2))
    g2 = (3 + iv.sqrt(iv.mpf(5))) / 2
    v = (r2 - 2) * (g2 - 2)
    print("  Theorem 5 example: product", mp.nstr(mpf(v.b), 8), " dimension sum", mp.nstr(mpf((l2 / log(r2) + l2 / log(g2)).a), 8))
    print("  (1+sqrt2, 5): product", mp.nstr(mpf(((r2 - 2) * 3).a), 8), " Lambda sum", mp.nstr((2 + mp.sqrt(2)) / 4 + mpf(1) / 4, 8))


def part3(trials=300):
    print("(3) Step 1 with exact integer parts, random digit strings")
    rng = random.Random(20261221)
    for P, lo, hi, w in (([1, -3, -1], 3, 4, 1), ([1, -4, -1], 4, 5, 1), ([1, -5, 0, 0, 1], 4, 5, 1), ([1, -5, 0, -1], 5, 6, 1),
                         ([1, -4, 1], 3, 4, 1), ([1, -7, 2, -1], 6, 7, 2), ([1, -9, 0, 3], 8, 9, 3)):
        assert roots_outside(P) == 1
        th, c, gs, e, L = lam_interval(P, F(lo), F(hi), N=120)
        thf = mpf(th.mid)
        cf = mpf(c.mid)
        neg = [cf * thf ** (-n) for n in range(1, 121)]
        g = [mpf(x.mid) for x in gs]
        Gp = sum(x for x in neg) + sum(x for x in g if x > 0)
        Gm = sum(-x for x in g if x < 0)
        assert abs(Gp + Gm - mpf(L.mid)) < mpf(10) ** -9
        hiV, loV = -mpf(10), mpf(10)
        for _ in range(trials):
            k = rng.randrange(0, 100)
            d = [rng.choice((0, w)) if rng.random() < 0.7 else rng.randint(0, w) for _ in range(k + 121)]
            integer = sum(d[j] * e[k - j] for j in range(k + 1))
            short = sum(d[j] * g[k - j] for j in range(k + 1)) + sum(d[k + n] * neg[n - 1] for n in range(1, 121))
            mp.dps = 160
            a, b = theta_iv(P, F(lo), F(hi), it=700)
            t = mpf(a.numerator) / a.denominator
            cc = 1 / horner(deriv(P), t)
            full = cc * sum(d[j] * t ** (k - j) for j in range(len(d)))
            assert abs(full - integer - short) < mpf(10) ** -30
            mp.dps = 60
            assert -w * Gm - mpf(10) ** -40 <= short <= w * Gp + mpf(10) ** -40
            hiV, loV = max(hiV, short), min(loV, short)
        print(f"  P={P}, w={w}: short part in [{float(loV):.4f},{float(hiV):.4f}] of [{float(-w*Gm):.4f},{float(w*Gp):.4f}], w*Lambda={float(w*L.mid):.4f}")


def cantor_points(r, n):
    pts = np.zeros(1)
    for j in range(n):
        pts = np.concatenate([pts, pts + (1 - r) * r ** j])
    return np.sort(pts)


def cover_length(a, b, lam, n, m):
    p, q = cantor_points(a, n), lam * cantor_points(b, m)
    w = a ** n + lam * b ** m
    s = np.sort((p[:, None] + q[None, :]).ravel())
    gaps = np.diff(s)
    return float(np.minimum(gaps, w).sum() + w), float(1 + lam)


def part4():
    print("(4) length of a cover of C_a + lambda*C_b at lambda = s_l/t_k, against L*(diam + 2/t_k) with L = Lambda_1+Lambda_2")
    cases = [((3 + math.sqrt(13)) / 2, 1 / math.sqrt(13), (13 + 2 * math.sqrt(13)) / 39, 2 + math.sqrt(5), 1 / math.sqrt(20), (5 + math.sqrt(5)) / 20,
              "(3+sqrt13)/2, 2+sqrt5"),
             (3.0, 1.0, 0.5, (5 + math.sqrt(21)) / 2, 1 / math.sqrt(21), 1 / 3, "3, (5+sqrt21)/2"),
             (4.0, 1.0, 1 / 3, 2 + math.sqrt(3), 1 / math.sqrt(12), 0.5, "4, 2+sqrt3")]
    for t1, c1, L1, t2, c2, L2, name in cases:
        a, b = 1 / t1, 1 / t2
        for k in range(3, 8):
            best = None
            for l in range(0, 12):
                lam = (c2 * t2 ** l / (1 - b)) / (c1 * t1 ** k / (1 - a))
                if 0.6 <= lam <= 1.8:
                    best = (l, lam)
            if best is None:
                continue
            l, lam = best
            n = k + 5
            m = max(1, round(n * math.log(t1) / math.log(t2)))
            if n + m > 24:
                continue
            cov, diam = cover_length(a, b, lam, n, m)
            tk = c1 * t1 ** k / (1 - a)
            bound = (L1 + L2) * (diam + 2 / tk)
            cov2, _ = cover_length(a, b, lam * 1.07, n, m)
            print(f"  {name:22s} k={k} l={l} lambda={lam:.4f}: cover/diam {cov/diam:.4f} (bound {bound/diam:.4f}); nearby lambda*1.07: {cov2/(1+1.07*lam):.4f}")


def pisot_le2(maxth=26):
    """(A, B): theta = largest root of x^2 - A x + B, |theta'| < 1 < 2 < theta <= maxth; integers as (N, None)"""
    out = [(N, None) for N in range(3, maxth)]
    for A in range(1, maxth + 2):
        for B in range(-3 * maxth, 3 * maxth):
            disc = A * A - 4 * B
            if B == 0 or disc <= 0 or math.isqrt(disc) ** 2 == disc:
                continue
            # conjugate in (-1,1) and theta > 1 <=> P(1) < 0 < P(-1); theta > 2 <=> P(2) < 0; theta < maxth <=> P(maxth) > 0 with A < 2 maxth
            if 1 - A + B < 0 < 1 + A + B and 4 - 2 * A + B < 0 and maxth ** 2 - A * maxth + B > 0:
                out.append((A, B))
    return out


def val(p):
    if p[1] is None:
        return mpf(p[0])
    return (p[0] + mp.sqrt(p[0] ** 2 - 4 * p[1])) / 2


def Lam(p):
    if p[1] is None:
        return mpf(1) / (p[0] - 1)
    A, B = p
    if B > 0:
        return mpf(1) / abs(1 - A + B)
    d = mp.sqrt(A * A - 4 * B)
    return A / (d * (d + B - 1))


def squarefree_field(p):
    if p[1] is None:
        return 1
    d = p[0] ** 2 - 4 * p[1]
    f = 1
    for q, e in sp.factorint(d).items():
        if e % 2:
            f *= q
    return f


def dependent(p, q):
    """log ratio rational?  Same field is necessary (Lemma 3(b)); then compare exact powers"""
    if squarefree_field(p) != squarefree_field(q):
        return False
    r = mp.log(val(q)) / mp.log(val(p))
    for m in range(1, 13):
        n = int(mp.nint(r * m))
        if n >= 1 and abs(r * m - n) < mpf(10) ** -40:
            return True
    return False


def star(p, R=6):
    """min over (u, v) of sum_n ||c theta^n||, c = (u+v theta)/P'(theta); floating point"""
    def fr(x):
        return abs(x - round(x))
    if p[1] is None:
        return min(sum(fr(u * float(p[0]) ** (-n)) for n in range(1, 40)) for u in range(1, R + 1))
    A, B = p
    th, d = float(val(p)), math.sqrt(A * A - 4 * B)
    tc = B / th
    best = 9.0
    for u in range(0, R + 1):
        for v in range(-R, R + 1):
            if (u, v) == (0, 0):
                continue
            c, x = (u + v * th) / d, (u + v * tc) / d
            t = sum(fr(c * th ** (-n)) for n in range(1, 80))
            while abs(x) > 1e-13:
                t += fr(x)
                x *= tc
            best = min(best, t)
    return best


def part6():
    print("(6) theta = 1+sqrt2: smallest norms of r/P for integer sequences r with sum |r| <= 3")
    D, th, tc, N = 2 * 2 ** 0.5, 1 + 2 ** 0.5, 1 - 2 ** 0.5, 120
    n = np.arange(-N, N + 1)
    g = np.where(n < 0, th ** np.minimum(n, 0) / D, tc ** np.maximum(n, 0).astype(float) / D)

    def sh(m):
        v = np.zeros(2 * N + 101)
        v[m:m + 2 * N + 1] = g
        return v

    G = [sh(m) for m in range(61)]
    out = [(k * np.abs(G[0]).sum(), (k,)) for k in (1, 2, 3)]
    for m in range(1, 51):
        for s in (1, -1):
            for i, j in ((1, 1), (2, 1), (1, 2)):
                out.append((np.abs(i * G[0] + s * j * G[m]).sum(), (i, s * j, m)))
    for m1 in range(1, 25):
        for m2 in range(m1 + 1, m1 + 25):
            for s1 in (1, -1):
                for s2 in (1, -1):
                    out.append((np.abs(G[0] + s1 * G[m1] + s2 * G[m2]).sum(), (1, s1, s2, m1, m2)))
    out.sort(key=lambda t: t[0])
    print("   smallest:", [(round(float(a), 6), b) for a, b in out[:4]], " (2+sqrt2)/4 =", round((2 + 2 ** 0.5) / 4, 6))
    assert abs(out[0][0] - (2 + 2 ** 0.5) / 4) < 1e-12 and out[1][0] > 1
    print("   overlap of two clusters at distance >= 25: at most", round(18 * 28 * th ** -12.5, 5))
    l2 = math.log(2)
    for q in (3, 4, 5, 6, 7, 8, 25, 26):
        print(f"   1/a = 1+sqrt2, 1/b = {q}: (1/a-2)(1/b-2) = {(th - 2) * (q - 2):.4f}, Lambda sum = {(2 + 2 ** 0.5) / 4 + 1 / (q - 1):.4f},"
              f" d_a+d_b = {l2 / math.log(th) + l2 / math.log(q):.5f}")
    v = 3 + mp.sqrt(5)
    c = (v - 1) / (2 * mp.sqrt(5))
    s = sum(abs(c * v ** k - mp.nint(c * v ** k)) for k in range(-60, 60))
    print("   3+sqrt5, c = (theta-1)/P'(theta): sum of ||c theta^n||, |n| <= 60:", mp.nstr(s, 12), " 1/sqrt5 =", mp.nstr(1 / mp.sqrt(5), 12),
          " dimension sum with 1/a = 3:", mp.nstr(mp.log(2) / mp.log(3) + mp.log(2) / mp.log(v), 8))


def part5():
    print("(5) pairs of Pisot numbers of degree <= 2, both > 2")
    Ps = pisot_le2()
    print("  number of Pisot numbers of degree <= 2 in (2,26):", len(Ps))
    cnt = dict(all=0, thm5=0, thm1=0, thm1_int2=0, thm1_int1=0, thm1_int0=0, rest=0, variant=0)
    stars = {}
    l2 = mp.log(2)
    vals = {p: (val(p), Lam(p), l2 / mp.log(val(p))) for p in Ps}
    for p, q in itertools.combinations(Ps, 2):
        vp, Lp, dp = vals[p]
        vq, Lq, dq = vals[q]
        if dp + dq <= 1:
            continue
        if dependent(p, q):
            continue
        cnt["all"] += 1
        t5 = (vp - 2) * (vq - 2)
        if t5 <= 1:
            assert Lp + Lq >= 1
            cnt["thm5"] += 1
        elif Lp + Lq < 1 - mpf(10) ** -40:
            cnt["thm1"] += 1
            cnt["thm1_int%d" % ((p[1] is None) + (q[1] is None))] += 1
        else:
            cnt["rest"] += 1
            for r in (p, q):
                stars.setdefault(r, None)
                if stars[r] is None:
                    stars[r] = star(r)
            cnt["variant"] += stars[p] + stars[q] < 1 - 1e-9
    print("  ", cnt, "; left over:", cnt["rest"] - cnt["variant"])


if __name__ == "__main__":
    todo = sys.argv[1:] or ["1", "2", "3", "4", "5", "6"]
    for t in todo:
        {"1": part1, "2": part2, "3": part3, "4": part4, "5": part5, "6": part6}[t]()
