# Curated by Paata Ivanisvili
# Hostile audit A: the contraction of Section 4 of constructor_A.md in closed form.
# Auditor's formula (A3):   (C h)(t) = prod_j(d/dt + i lambda_j) [ e(t) (V^n h)(t) ],   (V h)(t) = int_0^t h,
#                           e(t) = mean over the simplex of exp(-i t sum theta_j lambda_j).
# (1) transform of C h at s in the upper half-plane against the simplex mean of hhat(m_theta(s)), h = polynomial on (0,1), 0 afterwards
#     (general h: the moments of order 1..n-1 do not vanish, C h has unbounded support)
# (2) largest eigenvalue of h -> ||C h||^2 on L^2(0,T), h in polynomials of degree <= D (must be <= 1; it is a compression of the contraction)
# (3) the same for the truncations: ||C h||_{L^2(0,tau)} <= ||h||_{L^2(0,tau)} is the case T = tau, because C is causal
# usage: t6_contraction.py trials seed
import sys, random
from math import comb, factorial
from flint import acb, arb, acb_mat, ctx, fmpq
import numpy as np
ctx.dps = 60
J = acb(0, 1)


def rat(x, d=2**17): return fmpq(int(round(x * d)), d)


def mag(z): return float(abs(z).upper())


def gauss(M, cache={}):
    if M not in cache:
        cache[M] = [((1 + x) / 2, w / 2) for x, w in (arb.legendre_p_root(M, k, weight=True) for k in range(M))]
    return cache[M]


def simplex_nodes(n, M):
    g = gauss(M); nodes = [((), arb(1), arb(1))]
    for d in range(n - 1):
        k = n - 2 - d
        nodes = [(th + (rem * (1 - x),), rem * x, w * v * (k + 1) * x**k) for th, rem, w in nodes for x, v in g]
    return [(th + (rem,), w) for th, rem, w in nodes]


def e_table(lam, N):
    """Taylor coefficients of e and of its derivatives up to order n = len(lam)"""
    n = len(lam); h = [acb(1)] + [acb(0)] * N
    for x in lam:
        for k in range(1, N + 1): h[k] += x * h[k - 1]
    c = []; f = arb(1); p = acb(1)
    for k in range(N + 1):
        if k: f *= k; p *= -J
        c.append(p * h[k] / (f * comb(k + n - 1, n - 1)))
    tab = [c]
    for m in range(n): tab.append([tab[-1][k] * k for k in range(1, len(tab[-1]))])
    return tab


def e_derivs(tab, n, t):
    out = []
    for c in tab:
        s = acb(0)
        for x in reversed(c): s = s * t + x
        out.append(s)
    return out


def pval(p, t):
    s = acb(0)
    for c in reversed(p): s = s * t + c
    return s


def pder(p): return [p[k] * k for k in range(1, len(p))] or [acb(0)]


def Vn(p, n):
    """n-fold integration from 0 of a polynomial"""
    for _ in range(n): p = [acb(0)] + [p[k] / (k + 1) for k in range(len(p))]
    return p


def elem(lam):
    el = [acb(1)]
    for l in lam:
        new = [acb(0)] * (len(el) + 1)
        for r, x in enumerate(el): new[r] += x * J * l; new[r + 1] += x
        el = new
    return el


def ders(w, n):
    wd = [w]
    for _ in range(n): wd.append(pder(wd[-1]))
    return wd


def Chs(el, tab, wds, t):
    """values at t of prod(D + i lam_j)[e w] for a list of polynomials w given with their derivatives"""
    n = len(el) - 1; ed = e_derivs(tab, n, t)
    co = [sum((el[j] * comb(j, r) * ed[j - r] for j in range(r, n + 1)), acb(0)) for r in range(n + 1)]
    return [sum((co[r] * pval(wd[r], t) for r in range(n + 1)), acb(0)) for wd in wds]


def rand_lam(rng, n, sc):
    typ = rng.choice(['real', 'complex'])
    return [acb(arb(rat(rng.uniform(-1, 1) * sc)), arb(rat(-rng.random() * sc)) if typ == 'complex' else arb(0)) for _ in range(n)], typ


def part1(trials, rng):
    worst = 0.0
    for t in range(trials):
        n = rng.choice([2, 3]); lam, typ = rand_lam(rng, n, 1.5)
        h = [acb(rat(rng.gauss(0, 1)), rat(rng.gauss(0, 1))) for _ in range(rng.randint(1, 5))]
        s = acb(rat(rng.uniform(-3, 3)), rat(3.0))
        # simplex mean of hhat(m_theta(s)), hhat by Gauss quadrature on (0,1)
        G = gauss(40); hv = [(x, v * pval(h, x)) for x, v in G]

        def hhat(z): return sum((v * (J * z * x).exp() for x, v in hv), acb(0))
        rhs = acb(0)
        for th, w in simplex_nodes(n, 40 if n == 2 else 16):
            rhs += w * hhat(1 / sum((a / (s - l) for a, l in zip(th, lam)), acb(0)))
        # left side: C h on (0,1) and on (1,oo) (V^n h is a polynomial there), integrate up to t = 28 (e^{-3*28} ~ 1e-36, polynomial growth)
        ect = e_table(lam, 300); w1 = Vn(h, n)
        # V^n h for t > 1: Taylor polynomial of degree n-1 at 1
        w2 = [acb(0)] * n; d = w1
        for r in range(n):
            val = pval(d, arb(1)) / factorial(r)
            for m in range(r + 1): w2[m] += val * comb(r, m) * (-1)**(r - m)
            d = pder(d)
        el = elem(lam); D1 = [ders(w1, n)]; D2 = [ders(w2, n)]
        lhs = sum((v * Chs(el, ect, D1, x)[0] * (J * s * x).exp() for x, v in G), acb(0))
        ctx.dps = 90
        for k in range(1, 24):
            lhs += sum((v * Chs(el, ect, D2, x + k)[0] * (J * s * (x + k)).exp() for x, v in gauss(24)), acb(0))
        ctx.dps = 60
        worst = max(worst, mag(lhs - rhs))
    print('(1) |transform of C h (closed form) - simplex mean of hhat(m_theta)| <= %.1e (tail of the integral beyond t=24: about 1e-28)' % worst)


def part2(trials, rng, D=16):
    worst = {}
    for t in range(trials):
        n = rng.choice([2, 3, 4]); T = rng.choice([1.0, 4.0]); lam, typ = rand_lam(rng, n, rng.choice([0.5, 2, 5]) / T * 2)
        TT = arb(rat(T)); ect = e_table(lam, 160)
        # orthonormal shifted Legendre polynomials on (0,T)
        P = [[acb(1)], [acb(-1), acb(2 / TT)]]
        for k in range(1, D):
            a = [x * (2 * k + 1) / (k + 1) for x in P[k]]
            new = [acb(0)] * (k + 2)
            for i, x in enumerate(a): new[i] -= x; new[i + 1] += x * 2 / TT
            for i, x in enumerate(P[k - 1]): new[i] -= x * k / (k + 1)
            P.append(new)
        P = [[x * ((2 * k + 1) / TT).sqrt() for x in p] for k, p in enumerate(P[:D + 1])]
        W = [ders(Vn(p, n), n) for p in P]; el = elem(lam)
        A = np.array([[complex(float(z.real.mid()), float(z.imag.mid())) for z in ((v * TT).sqrt() * y for y in Chs(el, ect, W, x * TT))] for x, v in gauss(40)])
        s = np.linalg.svd(A, compute_uv=False)[0]
        key = (n, typ)
        worst[key] = max(worst.get(key, 0), s)
    print('(2) largest singular value of C on polynomials of degree <= %d in L^2(0,T): %s ; all <= 1 up to rounding: %s' % (D, {k: round(float(v), 10) for k, v in sorted(worst.items())}, all(v < 1 + 1e-10 for v in worst.values())))


if __name__ == '__main__':
    rng = random.Random(int(sys.argv[2])); tr = int(sys.argv[1])
    part1(max(3, tr // 5), rng); sys.stdout.flush()
    part2(tr, rng)
