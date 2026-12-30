# Curated by Paata Ivanisvili
# Hostile audit A, test of Theorem 2 of constructor_A.md (one polynomial q for all left end points a).  Independent of code_A.
#
# (1) explicit q.  The auditor's closed form of the contraction of Section 4 (see the report, Section 2):
#        (C h)(t) = prod_j(d/dt + i lambda_j) [ e(t) int_0^t (t-u)^{n-1}/(n-1)! h(u) du ],   e(t) = mean over the simplex of exp(-i t sum theta_j lambda_j),
#     hence (integration by parts over (0,b))
#        q(u) = sum_{j=1}^n p_j(b) * prod_{i>j}(d/dt + i lambda_i)[ e(t)(t-u)^{n-1}/(n-1)! ]_{t=b},   p_j = prod_{i<j}(-d/dt + i lambda_i) p .
#     Checked: q(0) = p(0), deg q <= n-1, and max over a grid of a in [0,b) of int_a^b|q|^2 / int_a^b|p|^2 <= 1.
# (2) feasibility without any formula: second order cone programme  min tau : q(0)=p(0), int_a^b|q|^2 <= tau int_a^b|p|^2 for all a of a grid (n = 2, 3).
# usage: t3_theorem2.py trials_explicit trials_socp seed
import sys, random
from math import comb, factorial
import numpy as np
from flint import acb, arb, acb_mat, ctx, fmpq
ctx.dps = 80
J = acb(0, 1)


def rat(x, d=2**17):      # dyadic, so that arb(rat(x)) is exact and equality tests are decided
    return fmpq(int(round(x * d)), d)


def gauss(M, cache={}):
    if M not in cache:
        cache[M] = [((1 + x) / 2, w / 2) for x, w in (arb.legendre_p_root(M, k, weight=True) for k in range(M))]
    return cache[M]


def e_derivs(lam, t, N=140):
    """e^{(m)}(t), m = 0..n, e(t) = sum_k (-it)^k/k! * h_k(lambda)/C(k+n-1,n-1)   (moments of the uniform measure on the simplex)"""
    n = len(lam)
    h = [acb(1)] + [acb(0)] * N
    for x in lam:
        for k in range(1, N + 1):
            h[k] += x * h[k - 1]
    c = [(-J)**k * h[k] / (factorial(k) * comb(k + n - 1, n - 1)) for k in range(N + 1)]
    out = []
    for m in range(n + 1):
        s = acb(0)
        for k in range(N, m - 1, -1):
            s = s * t + c[k] * (factorial(k) // factorial(k - m))
        out.append(s)
    return out


def explicit_q(lam, cf, b):
    """p(t) = sum cf_j e^{i lam_j t} (distinct frequencies); coefficients of q in powers of u"""
    n = len(lam)
    ed = e_derivs(lam, arb(b))
    q = [acb(0)] * n
    for j in range(n):                    # j = number of factors already moved to p
        pj = acb(0)
        for c, l in zip(cf, lam):
            f = acb(1)
            for i in range(j): f *= J * (lam[i] - l)
            pj += c * f * (J * l * arb(b)).exp()
        # polynomial prod_{i>j}(D + i lam_i), coefficients
        el = [acb(1)]
        for i in range(j + 1, n):
            new = [acb(0)] * (len(el) + 1)
            for r, x in enumerate(el):
                new[r] += x * J * lam[i]; new[r + 1] += x
            el = new
        for m, x in enumerate(el):        # D^m [ e(t)(t-u)^{n-1}/(n-1)! ] at t=b
            for r in range(m + 1):        # r derivatives on (t-u)^{n-1}
                if r > n - 1: continue
                k = n - 1 - r
                fac = pj * x * comb(m, r) * ed[m - r] / factorial(k)      # times (b-u)^k
                for s in range(k + 1):
                    q[s] += fac * comb(k, s) * arb(b)**(k - s) * (-1)**s
    return q


def int_p2(lam, cf, a, b):
    s = acb(0)
    for c, l in zip(cf, lam):
        for d, m in zip(cf, lam):
            z = J * (l - m.conjugate())
            s += c * d.conjugate() * (((z * b).exp() - (z * a).exp()) / z if not (l.real == m.real and l.imag == -m.imag) else acb(b - a))
    return s.real


def int_q2(q, a, b):
    s = acb(0)
    for i, x in enumerate(q):
        for k, y in enumerate(q):
            s += x * y.conjugate() * (b**(i + k + 1) - a**(i + k + 1)) / (i + k + 1)
    return s.real


def mag(z): return float(abs(z).upper())


def rand_p(rng, n, b):
    sc = rng.choice([0.2, 1, 3, 8]) / b
    typ = rng.choice(['real', 'complex'])
    while True:
        re = [rat(rng.uniform(-1, 1) * sc) for _ in range(n)]
        if len(set(re)) == n: break
    im = [rat(-rng.random() * sc) if typ == 'complex' else fmpq(0) for _ in range(n)]
    lam = [acb(arb(x), arb(y)) for x, y in zip(re, im)]
    kind = rng.choice(['generic', 'peak', 'flat at b'])
    if kind == 'generic':
        cf = [acb(rat(rng.gauss(0, 1)), rat(rng.gauss(0, 1))) for _ in range(n)]
    elif kind == 'peak':       # extremal for some a: p = reproducing kernel at 0 of L^2(a0,b)
        a0 = arb(rat(rng.choice([0, 0.3, 0.7]) * b)); bb = arb(rat(b))
        G = acb_mat(n, n)
        for i in range(n):
            for k in range(n):
                z = J * (lam[k] - lam[i].conjugate())
                G[i, k] = ((z * bb).exp() - (z * a0).exp()) / z if not (re[i] == re[k] and im[i] == -im[k]) else acb(bb - a0)
        x = G.solve(acb_mat(n, 1, [acb(1)] * n)); cf = [x[i, 0] for i in range(n)]
    else:                      # p has a zero of order n-1 at b
        cf = []
        for i in range(n):
            d = acb(1)
            for k in range(n):
                if k != i: d *= J * (lam[i] - lam[k])
            cf.append((-J * lam[i] * arb(rat(b))).exp() / d)
    return lam, cf, typ, kind


def part1(trials, rng):
    worst = {}; w0 = 0.0
    for t in range(trials):
        n = rng.choice([2, 3, 4, 5]); b = rng.choice([0.5, 1.0, 2.0]); bb = arb(rat(b))
        lam, cf, typ, kind = rand_p(rng, n, b)
        q = explicit_q(lam, cf, rat(b))
        p0 = sum(cf, acb(0))
        w0 = max(w0, mag(q[0] - p0) / mag(p0))
        m = None
        for i in range(0, 40):
            a = bb * i / 40 if i < 36 else bb * (1 - arb(10)**(-(i - 34)))
            r = int_q2(q, a, bb) / int_p2(lam, cf, a, bb)
            if m is None or r > m: m = r
        key = (n, typ, kind)
        if key not in worst or m > worst[key]: worst[key] = m
    print('(1) explicit q: relative error of q(0)=p(0): %.1e' % w0)
    for k in sorted(worst):
        print('    n=%d %-8s %-10s max over p and a of int_a^b|q|^2/int_a^b|p|^2 = %.12f  (1 - max = %s)' % (*k, float(worst[k].mid()), (1 - worst[k]).str(4)))


def part2(trials, rng):
    import cvxpy as cp
    worst = {}
    for t in range(trials):
        n = rng.choice([2, 3]); b = 1.0
        lam, cf, typ, kind = rand_p(rng, n, b)
        p0 = sum(cf, acb(0)); cf = [c / p0 for c in cf]
        grid = [i / 25 for i in range(25)] + [0.98, 0.99, 0.995]
        x = cp.Variable(n - 1, complex=True); tau = cp.Variable()
        cons = []
        for a in grid:
            G = np.array([[(1 - a**(i + k + 1)) / (i + k + 1) for k in range(n)] for i in range(n)])
            # better conditioning: Gauss-Legendre sampling of q on (a,1)
            xs, ws = np.polynomial.legendre.leggauss(n + 1)
            ts = a + (1 - a) * (xs + 1) / 2; wt = np.sqrt((1 - a) * ws / 2)
            P = float(int_p2(lam, cf, arb(rat(a)), arb(1)).mid())
            A = (wt[:, None] * np.vander(ts, n, increasing=True)) / np.sqrt(P)
            cons.append(cp.norm(A[:, 0] + A[:, 1:] @ x, 2) <= tau)
        pr = cp.Problem(cp.Minimize(tau), cons)
        pr.solve(solver=cp.CLARABEL)
        key = (n, typ, kind)
        v = pr.value**2
        worst[key] = max(worst.get(key, 0), v)
    print('(2) conic feasibility (no formula used): min over q of max over the grid of the ratio, worst case over p; must be <= 1')
    for k in sorted(worst): print('    n=%d %-8s %-10s %.9f' % (*k, worst[k]))


if __name__ == '__main__':
    rng = random.Random(int(sys.argv[3]))
    part1(int(sys.argv[1]), rng)
    sys.stdout.flush()
    part2(int(sys.argv[2]), rng)
