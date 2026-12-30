# Curated by Paata Ivanisvili
# Hostile audit A, test of Section 3 of constructor_A.md: identity (3.4), the function h_Lambda, the norm (3.7).  Independent of code_A.
#
# F(z) = int_a^b h(t) e^{izt} dt, h = Riesz representative of q -> q(0) on polynomials of degree < n in L^2(a,b).
# Left side of (3.4):  F_Lambda(s) = 1 + omega(s) sum_{k>=n} a_k C(k-1,n-1)^{-1} h_{k-n}(s-lambda_1,...,s-lambda_n)      (series)
# Right side:          mean over the simplex of F(m_theta(s)), m_theta(s) = 1/sum theta_j/(s-lambda_j)                  (Gauss quadrature)
# Third expression (found by the auditor, equivalent to Remark 2; no essential singularities at all):
#                      F_Lambda(s) = 1 + omega(s) * mean over theta of Phi(s - sum theta_j lambda_j),  Phi(z) = (F(z)-1)/z^n.
# Explicit h_Lambda:   h_Lambda = delta_0 - prod_j(d/dt + i lambda_j)[ w(t) e(t) ],  e(t) = mean of exp(-i t sum theta_j lambda_j),
#                      w^{(n)} = delta_0 - h, w = 0 for t<0  (Remark 2: w = t^{n-1} g/(n-1)!).
# usage: t2_identity34.py trials seed
import sys, random
from math import comb, factorial
from flint import acb, arb, acb_mat, arb_mat, ctx, fmpq
ctx.dps = 60
J = acb(0, 1)


def rat(x, d=10**4):
    return fmpq(int(round(x * d)), d)


def pmul(p, q):
    r = [acb(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def pval(p, t):
    s = acb(0)
    for c in reversed(p):
        s = s * t + c
    return s


def pder(p):
    return [p[k] * k for k in range(1, len(p))] or [acb(0)]


def riesz(n, a, b):
    G = arb_mat(n, n, [(b**(i + j + 1) - a**(i + j + 1)) / (i + j + 1) for i in range(n) for j in range(n)])
    x = G.solve(arb_mat(n, 1, [arb(1)] + [arb(0)] * (n - 1)))
    return [x[i, 0] for i in range(n)]


def kappa(n, a, b):
    R = (b + a) / (b - a)
    P = [arb(1), R]
    for k in range(1, n):
        P.append(((2 * k + 1) * R * P[k] - k * P[k - 1]) / (k + 1))
    return sum(((2 * k + 1) * P[k]**2 for k in range(n)), arb(0)) / (b - a)


def gauss(M, cache={}):
    if M not in cache:
        cache[M] = [((1 + x) / 2, w / 2) for x, w in (arb.legendre_p_root(M, k, weight=True) for k in range(M))]
    return cache[M]


def simplex_nodes(n, M):
    """Duffy coordinates: probability weights of the uniform measure on the simplex"""
    g = gauss(M)
    nodes = [((), arb(1), arb(1))]          # (theta so far, remaining mass, weight)
    for d in range(n - 1):
        k = n - 2 - d                       # density (k+1) x^k for the remaining mass fraction x
        nodes = [(th + (rem * (1 - x),), rem * x, w * v * (k + 1) * x**k) for th, rem, w in nodes for x, v in g]
    return [(th + (rem,), w) for th, rem, w in nodes]


def hsym(m, xs):
    h = [acb(1)] + [acb(0)] * m
    for x in xs:
        for k in range(1, m + 1):
            h[k] += x * h[k - 1]
    return h


def mag(z):
    return float(abs(z).upper()) if hasattr(abs(z), 'upper') else float(abs(z))


def test(n, a, b, lam, rng, M, N=110, Mt=30, verbose=True):
    a = arb(a); b = arb(b)
    h = riesz(n, a, b); kap = kappa(n, a, b)
    mom = [sum((c * (b**(i + m + 1) - a**(i + m + 1)) / (i + m + 1) for i, c in enumerate(h)), arb(0)) for m in range(N)]
    ak = [J**m * mom[m] / factorial(m) for m in range(N)]
    assert mag(ak[0] - 1) < 1e-25 and all(mag(ak[k]) < 1e-25 for k in range(1, n)), 'moments'
    assert mag(h[0] - kap) < 1e-20 * float(kap.mid()), 'h(0) = kappa'
    L = max(mag(l) for l in lam)
    nod = simplex_nodes(n, M)
    assert mag(sum((w for _, w in nod), arb(0)) - 1) < 1e-25

    def omega(s):
        r = acb(1)
        for l in lam: r *= s - l
        return r

    def FL_series(s):
        hs = hsym(N - n - 1, [s - l for l in lam])
        return 1 + omega(s) * sum((ak[k] / comb(k - 1, n - 1) * hs[k - n] for k in range(n, N)), acb(0))

    def FL_mean(s):
        v = [1 / (s - l) for l in lam]
        r = acb(0)
        for th, w in nod:
            r += w * pval(ak, 1 / sum((t * x for t, x in zip(th, v)), acb(0)))
        return r

    def FL_third(s):
        r = acb(0)
        for th, w in nod:
            r += w * pval(ak[n:], s - sum((t * l for t, l in zip(th, lam)), acb(0)))
        return 1 + omega(s) * r
    e1 = e3 = 0.0
    pts = [acb(rat(rng.uniform(-2, 2) * L), rat(rng.uniform(0.6, 2) * (L + 0.3))) for _ in range(3)]
    for _ in range(3):
        r = (3.05 + rng.random()) * L; phi = -3.14159 * rng.random()
        pts.append(acb(rat(r), 0) * (J * arb(rat(phi))).exp())          # |s| > 3L in the lower half-plane
    for s in pts:
        A = FL_series(s); B = FL_mean(s); C = FL_third(s); sc = max(1.0, mag(A))
        e1 = max(e1, mag(A - B) / sc); e3 = max(e3, mag(A - C) / sc)
    # w on (a,b): polynomial with w^{(n)} = -h and w = t^{n-1}/(n-1)! to order n at a
    w = [acb(0)] * (2 * n)
    w[n - 1] += arb(1) / factorial(n - 1)
    for i, c in enumerate(h):
        q = [acb(0)] * (i + n + 1); q[i + n] = acb(arb(factorial(i)) / factorial(i + n))
        d = q[:]; tay = [acb(0)] * n
        for r in range(n):
            val = pval(d, a) / factorial(r)
            for m in range(r + 1):
                tay[m] += val * comb(r, m) * (-a)**(r - m)
            d = pder(d)
        for r in range(n): q[r] -= tay[r]
        for r, x in enumerate(q): w[r] -= c * x
    wd = [w]
    for _ in range(n): wd.append(pder(wd[-1]))
    zb = max(mag(pval(wd[r], b)) for r in range(n))        # w has a zero of order n at b (w = 0 for t > b)
    el = [acb(1)]
    for l in lam: el = pmul(el, [J * l, acb(1)])
    mu = [(sum((t * l for t, l in zip(th, lam)), acb(0)), wt) for th, wt in nod]

    def hL(t):
        ed = [acb(0)] * (n + 1)
        for m, wt in mu:
            x = wt * (-J * t * m).exp()
            for r in range(n + 1):
                ed[r] += x; x = x * (-J * m)
        s = acb(0)
        for j, c in enumerate(el):
            for r in range(j + 1):
                s += c * comb(j, r) * pval(wd[r], t) * ed[j - r]
        return -s
    ts = [(a + (b - a) * x, (b - a) * v) for x, v in gauss(Mt)]
    hv = [hL(t) for t, _ in ts]
    er = max(mag(sum((v * y * (J * l * t).exp() for (t, v), y in zip(ts, hv)), acb(0)) - 1) for l in lam)
    et = 0.0
    for _ in range(4):
        s = acb(rat(rng.uniform(-2, 2) * (L + 0.5)), rat(rng.uniform(-2, 2) * (L + 0.5)))
        A = FL_series(s)
        et = max(et, mag(sum((v * y * (J * s * t).exp() for (t, v), y in zip(ts, hv)), acb(0)) - A) / max(1.0, mag(A)))
    nrm = sum((v * abs(y)**2 for (t, v), y in zip(ts, hv)), arb(0))
    ratio = float((nrm / kap).mid())
    if verbose:
        print('n=%d [a,b]=[%s,%s] lambda=%s' % (n, a.str(3, radius=False), b.str(3, radius=False), [(round(float(l.real.mid()), 3), round(float(l.imag.mid()), 3)) for l in lam]))
        print('   (3.4): |series - simplex mean| <= %.1e on D;  third form: %.1e;  w^(r)(b), r<n: %.1e' % (e1, e3, zb))
        print('   h_Lambda: |int h e^{i lam t} - 1| <= %.1e; |transform - F_Lambda| <= %.1e; ||h_Lambda||^2/kappa = %.12f' % (er, et, ratio))
        sys.stdout.flush()
    return e1, e3, er, et, ratio


if __name__ == '__main__':
    trials = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
    worst = [0.0] * 4; mx = 0
    for t in range(trials):
        n = [2, 2, 3, 3, 4][t % 5]
        a = rng.choice([0, 0, 0.3, 1.0]); b = a + rng.choice([0.7, 1.0])
        sc = rng.choice([0.3, 1.0, 2.5])
        typ = rng.choice(['real', 'complex', 'double'])
        re = [rng.uniform(-1, 1) * sc for _ in range(n)]
        im = [-rng.random() * sc if typ == 'complex' else 0.0 for _ in range(n)]
        lam = [acb(rat(x), rat(y)) for x, y in zip(re, im)]
        if typ == 'double': lam[1] = lam[0]
        r = test(n, rat(a), rat(b), lam, rng, M={2: 60, 3: 30, 4: 14}[n])
        for i in range(4): worst[i] = max(worst[i], r[i])
        mx = max(mx, r[4])
    print('WORST errors: (3.4) %.1e, third form %.1e, reproduction %.1e, transform %.1e; max ||h_Lambda||^2/kappa = %.12f' % (*worst, mx))
