# Curated by Paata Ivanisvili
"""Floating point tests for blind_reconstruction_A5.md (no part of the proofs)."""
import sys, os, io, runpy, contextlib, numpy as np, sympy as sp
from numpy.polynomial.legendre import leggauss
here = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7)
def load(m):
    sys.argv = ['verify.py', str(m)]
    with contextlib.redirect_stdout(io.StringIO()): return runpy.run_path(os.path.join(here, 'verify.py'))
# ---------- 1. Octonions: random automorphisms of the Albert algebra, law of <h,u> against (1.1)
def cd(n):                 # structure constants by Cayley-Dickson: (a,b)(c,d) = (ac - d* b, da + b c*)
    if n == 1: return np.ones((1, 1, 1))
    M = cd(n // 2); h = n // 2; C = np.zeros((n, n, n)); conj = np.diag([1.] + [-1.] * (h - 1)); C[:h, :h, :h] = M
    for i in range(h):
        for j in range(h):
            ei, ej = np.eye(h)[i], np.eye(h)[j]; mul = lambda p, q_: np.einsum('i,j,ijk->k', p, q_, M)
            C[h + i, h + j, :h] = -mul(conj @ ej, ei); C[i, h + j, h:] = mul(ej, ei); C[h + i, j, h:] = mul(ei, conj @ ej)
    return C
O = cd(8); mul = lambda p, q_: np.einsum('ni,nj,ijk->nk', p, q_, O, optimize=True); J_ = np.array([1.] + [-1.] * 7); con = lambda p: p * J_
def det(d, x): return d[:, 0] * d[:, 1] * d[:, 2] - (d * (x ** 2).sum(2)).sum(1) + 2 * mul(mul(x[:, 0], x[:, 1]), x[:, 2])[:, 0]        # x_0=h23, x_1=h31, x_2=h12
def rot(d, x):
    n = len(d); Q, R = np.linalg.qr(rng.normal(size=(n, 3, 3))); H = np.zeros((n, 3, 3, 8)); 
    for i in range(3): H[:, i, i, 0] = d[:, i]
    H[:, 1, 2] = x[:, 0]; H[:, 2, 1] = con(x[:, 0]); H[:, 2, 0] = x[:, 1]; H[:, 0, 2] = con(x[:, 1]); H[:, 0, 1] = x[:, 2]; H[:, 1, 0] = con(x[:, 2])
    H = np.einsum('nij,njkl,nmk->niml', Q, H, Q, optimize=True); return np.stack([H[:, i, i, 0] for i in range(3)], 1), np.stack([H[:, 1, 2], H[:, 2, 0], H[:, 0, 1]], 1)
def spin(d, x): a = rng.normal(size=(len(d), 8)); a /= np.linalg.norm(a, axis=1)[:, None]; return d, np.stack([mul(mul(a, x[:, 0]), a), mul(con(a), x[:, 1]), mul(x[:, 2], con(a))], 1)
def orbit(lam, n, steps=20):     # with 8-10 factors the walk on F_4 is visibly not yet mixed (3-4 standard errors), from 12 factors on it is
    d = np.tile(np.array(lam, float), (n, 1)); x = np.zeros((n, 3, 8))
    for _ in range(steps): d, x = spin(*rot(d, x))
    return rot(d, x)
gx, gw = leggauss(40)
def law(lam, uu, fun, m):   # right side of (1.1)
    l1, l2, l3 = lam; M1 = (l1 + l2) / 2 + (l1 - l2) / 2 * gx; M2 = (l2 + l3) / 2 + (l2 - l3) / 2 * gx; a, b, o = np.meshgrid(M1, M2, gx, indexing='ij'); W = np.einsum('i,j,k->ijk', gw, gw, gw) * (a - b) * (np.abs((l1 - a) * (l2 - a) * (l3 - a) * (l1 - b) * (l2 - b) * (l3 - b))) ** (m / 2 - 1) * (1 - o * o) ** (m / 2 - 1)
    L = (uu[0] + uu[1]) / 2 * (a + b) + (uu[0] - uu[1]) / 2 * (a - b) * o + uu[2] * (sum(lam) - a - b); return (W * fun(L)).sum() / W.sum()
n = 400000; lam = (1.1, 0.2, -1.3); d, x = orbit(lam, n); e2 = d[:, 0] * d[:, 1] + d[:, 0] * d[:, 2] + d[:, 1] * d[:, 2] - (x ** 2).sum((1, 2))
print('1. random elements of the F_4-orbit of diag%s: max error of trace, second invariant, determinant: %.1e %.1e %.1e' % (lam, abs(d.sum(1) - sum(lam)).max(), abs(e2 - (lam[0] * lam[1] + lam[0] * lam[2] + lam[1] * lam[2])).max(), abs(det(d, x) - np.prod(lam)).max()))
for uu in ((1 / np.sqrt(2), -1 / np.sqrt(2), 0.), (.6, .1, -.7), (.3, -.9, .6)):
    v = d @ np.array(uu); fs = [('v^2', lambda s: s ** 2), ('v^3', lambda s: s ** 3), ('v^4', lambda s: s ** 4), ('|v|', np.abs), ('cos 4v', lambda s: np.cos(4 * s)), ('exp(-20v^2)', lambda s: np.exp(-20 * s * s))]
    print('   u=(%.2f,%.2f,%.2f): sample mean / formula (standard error):' % uu, '; '.join('%s %.5f/%.5f(%.5f)' % (nm, f(v).mean(), law(lam, uu, f, 8), f(v).std() / np.sqrt(n)) for nm, f in fs))
w = orbit((1., 0., 0.), n)[0]; print('   diagonal of a random idempotent: E w1^2=%.5f (Dirichlet(4,4,4): %.5f), E w1w2w3=%.6f (%.6f)' % ((w[:, 0] ** 2).mean(), 4 * 5 / (12 * 13), w.prod(1).mean(), 64 / (12 * 13 * 14)))

for m in (8, 4):
    ns = load(m); k = m // 2; z, Y = ns['z'], ns['Y']; Aij, Bij, lamb, t = ns['Aij'], ns['Bij'], [None] + [float(l) for l in ns['lam'][1:]], ns['t']
    fA = {key: sp.lambdify((z, Y), v, 'numpy') for key, v in Aij.items()}; fB = {key: sp.lambdify((z, Y), v, 'numpy') for key, v in Bij.items()}; R = ns['R']; cc = float(ns['cc'].p) / float(ns['cc'].q)
    # ---------- 2. Omega by quadrature against the expansion (2.1)
    g2, h2 = leggauss(60)
    X, Yv = 1.1, .35
    def Om2(X, Yv, E, T):      # r1=rho*s, r2=rho*(1-s), s split at A/(A+B), rho from the root of rho=|T+V|
        A, B, S = X - Yv, X + Yv, 4 * Yv / 3; from math import factorial as fa; D = fa(3 * k - 1) / fa(k - 1) ** 3 / (A * B * (A + B)) ** (2 * k - 1); tot = 0; s0 = A / (A + B); V0 = T + E * S
        for lo, hi in ((0, s0), (s0, 1)):
            for s, hs in zip(lo + (hi - lo) * (g2 + 1) / 2, h2 * (hi - lo) / 2):
                c = E * (2 * s - 1); r0 = abs(V0) / (1 - c * np.sign(V0)); rm = B / (1 - s) if lo == 0 else A / s; rr = r0 + (rm - r0) * (g2 + 1) / 2; r1, r2 = rr * s, rr * (1 - s)
                tot += hs * (((A - r1) * r1 * (B + r1) * (A + r2) * r2 * (B - r2)) ** (k - 1) * (1 - ((V0 + c * rr) / rr) ** 2) ** (k - 1) * rr * h2).sum() * (rm - r0) / 2
        return D * tot
    def ex(E, T): return (sum(float(c.p) / float(c.q) * Yv ** dd * X ** (m - 2 - i - dd) * T ** i * E ** j for (i, j), cs in R.items() for dd, c in cs.items()) + cc / (X * X - Yv * Yv) * (T + E * 4 * Yv / 3) ** m) / X ** (m - 1)
    ex0 = lambda E, T: ex(E, T) - cc / (X * X - Yv * Yv) * (T + E * 4 * Yv / 3) ** m / X ** (m - 1)
    print('2. m=%d: Omega at X=1.1, Y=0.35 (quadrature - expansion), without and with the term of order m:' % m, '; '.join('E=%.2f T=%.2f: %.1e %.1e' % (E, T, Om2(X, Yv, E, T) - ex0(E, T), Om2(X, Yv, E, T) - ex(E, T)) for E, T in ((.1, .1), (.2, .1), (-.1, .3), (.2, .3))))
    # ---------- 3. random arcs
    phf = np.poly1d([float(c) for c in sp.Poly(ns['phi'], t).all_coeffs()]); dph = phf.deriv(); G, H = leggauss(30)
    def arcdata(th, r):
        dx, de = -np.sin(th) * r, np.cos(th) * r; a = .5 * (de.sum() - dx.sum() / np.sqrt(3)); xi = np.concatenate(([0], np.cumsum(dx))) + np.sqrt(3) * a; et = (np.concatenate(([0], np.cumsum(de))) - a) * np.sqrt(3); y0, y1, x0, x1 = et[:-1], et[1:], xi[:-1], xi[1:]; W = ((y1 - y0) / 2)[:, None] * H; uu = (G + 1) / 2
        yy = y0[:, None] + (y1 - y0)[:, None] * uu; xx = x0[:, None] + (x1 - x0)[:, None] * uu; zz = np.maximum(xx ** 2 - yy ** 2, 0); sg = np.sqrt(3) * np.tan(th)[:, None] + 0 * yy; de_ = -sg * xx + yy; return xx, yy, zz, sg, de_, W, xi.min()
    def quot(th, r):
        xx, yy, zz, sg, de_, W, xmin = arcdata(th, r); al = {key: (zz ** m * f(zz, yy) * W).sum() for key, f in fA.items()}; ta = yy / xx; D0 = (xx ** m * zz ** m * (phf(sg) - phf(ta) - dph(ta) * (sg - ta)) * W).sum() / (4 * m)
        oddchk = max(abs(al[key] - (zz ** m * f(zz, yy) * de_ * W).sum()) / (zz ** m * abs(fA[key](zz, yy)) * W).sum() for key, f in fB.items()); c0 = -al[2, 0]; x_ = al[1, 1] / (2 * c0); p = lambda n: np.poly1d([al[i, n - i] for i in range(n, 0, -1)] + [0.])
        if m == 8:
            p4, p6, p8 = p(4), p(6), p(8); y_ = p4.deriv()(x_) / (2 * c0); nu = [c0 * x_ ** 2, p4(x_), p6(x_) + c0 * y_ ** 2, p8(x_) + p6.deriv()(x_) * y_ + .5 * p4.deriv(2)(x_) * y_ ** 2]
        else: y_ = 0.; nu = [c0 * x_ ** 2, p(4)(x_)]
        L = sum((-1) ** j * lamb[j + 1] * nu[j] for j in range(k)); w_ = zz ** m * abs(fA[2, 0](zz, yy)) * W; ymin = min(-yy.min(), yy.max()); lem = max((w_ * np.maximum(yy, 0)).sum(), (w_ * np.maximum(-yy, 0)).sum()) / w_.sum() / xmin
        return L / D0, abs(x_) / xmin, abs(y_) / xmin, lem, oddchk, D0 / al[0, 0], al, nu
    th = np.linspace(-np.pi / 6, np.pi / 6, 25); st = np.zeros(6); best = None
    for it in range(3000):
        r = rng.random(25) ** rng.choice([1, 4, 12]) * rng.choice([0, 1], 25, p=[.5, .5]); r[rng.integers(25)] += rng.choice([0, 1, 10]); r = r + 1e-9; Q = quot(th, r); st = np.maximum(st, np.array(Q[:6])); 
        if best is None or Q[0] > best[0]: best = (Q[0], r)
    tri = np.full(25, 1e-9); tri[-1] = 1.; QT = quot(th, tri); st = np.maximum(st, np.array(QT[:6]))
    print('3. m=%d: 3000 random arcs and the triangle: largest -ell_m(N)/(P_K-A_K)(q) = %.4f, |x|/min X = %.4f, |y|/min X = %.4f, quotient of Lemma 6 = %.4f (bound 0.6667), error of (6.2) %.0e, (P_K-A_K)/A_K at q up to %.2f; triangle: %.4f' % ((m,) + tuple(st) + (QT[0],)))
    r = best[1].copy(); val = best[0]; sg_ = .5
    for it in range(4000):
        r2 = r * np.exp(sg_ * rng.normal(size=25) * (rng.random(25) < .3)) + 1e-12; v = quot(th, r2 / r2.sum())[0]
        if v > val: val, r = v, r2 / r2.sum()
        elif it % 400 == 399: sg_ *= .7
    print('   local maximization of the quotient: %.4f' % val)
    al, nu = quot(th, best[1])[6:]; pol = lambda T, E: sum(v * T ** i * E ** j for (i, j), v in al.items() if i > 0)
    from scipy.optimize import minimize_scalar
    xs = al[1, 1] / (-2 * al[2, 0]); err = []
    for E in (.1, .05):
        o = minimize_scalar(lambda T: -pol(T, E), bounds=(xs * E - abs(xs * E) - 1e-3, xs * E + abs(xs * E) + 1e-3), method='bounded', options=dict(xatol=1e-14)); err.append((-o.fun - sum(nu[j] * E ** (2 * j + 2) for j in range(k))) / nu[0] / E ** 2)
    print('   max over T minus sum nu_j E^(2j), relative, at E=0.1, 0.05: %.1e %.1e' % tuple(err))
