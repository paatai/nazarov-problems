# Curated by Paata Ivanisvili
"""
Floating point test (independent quadrature; NOT part of the proof) of the three integrated inequalities in the proof of Proposition 1.3 of PROOF_n3_n4.md (n = 3) with
the multipliers of given certificates, on five explicit bodies with cubic symmetry that are NOT solutions:
 (C) charts + area identities [step (iii)], (T) trace inequality [step (ii)], (Q) spectral inequality [step (i)] with the shortest direction replaced by an arbitrary one.
For each certificate the three averages must be >= 0 (up to quadrature error).   needs numpy, sympy.
Usage: python3 test_on_bodies.py cert_n3/A800.json cert_n3/N910.json cert_n3/C980.json     (about 30 s per file)
"""
import sys, json, numpy as np, sympy as sy
from math import comb, factorial, pi, sqrt
X = sy.symbols('x0:3', real=True); r = sy.sqrt(sum(v * v for v in X))
q4 = sum(v ** 4 for v in X) / r ** 4 - sy.Rational(3, 5); q6 = X[0] ** 2 * X[1] ** 2 * X[2] ** 2 / r ** 6 + sy.Rational(1, 22) * q4 - sy.Rational(1, 105)
# support functions x of the polar body; cubic symmetry => covariance position automatically
BODIES = {'c4+': r * (1 + sy.Rational(1, 12) * q4), 'c4-': r * (1 - sy.Rational(1, 12) * q4), 'c6+': r * (1 + sy.Rational(7, 5) * q6), 'c6-': r * (1 - sy.Rational(7, 5) * q6), 'mix': r * (1 + sy.Rational(1, 20) * q4 - q6)}
n = 22; JM = 28
g, w = np.polynomial.legendre.leggauss(n); ph = 2 * np.pi * np.arange(2 * n) / (2 * n)
ct = np.repeat(g, 2 * n); p = np.tile(ph, n); wt = np.repeat(w / 2, 2 * n) / (2 * n); st = np.sqrt(1 - ct ** 2)
u = np.stack([st * np.cos(p), st * np.sin(p), ct], 1); e1 = np.stack([ct * np.cos(p), ct * np.sin(p), -st], 1); e2 = np.stack([-np.sin(p), np.cos(p), 0 * p], 1)
I = lambda f: (wt * f).sum()
def leg(J, v):
    P = [np.ones_like(v), v]
    for k in range(1, J): P.append(((2 * k + 1) * v * P[-1] - k * P[-2]) / (k + 1))
    return P
PM = leg(JM, u @ u.T)                                # P_j(u.u')
def proj(f, j): return (2 * j + 1) * (PM[j] @ (wt * f))
def cheb(c, t): return np.polynomial.chebyshev.chebval(t, c)
def rjf(j): return (-1) ** (j // 2) * comb(j, j // 2) / 4 ** (j // 2)
def body(name, R):
    """x and its derivatives for the body rotated by the orthogonal matrix R"""
    F = BODIES[name]; gr = [sy.diff(F, v) for v in X]; he = [[sy.diff(q, v) for v in X] for q in gr]
    fF, fg, fh = (sy.lambdify(X, z, 'numpy') for z in (F, gr, he)); U = u @ R
    x = fF(*U.T); P = np.stack([np.broadcast_to(q, len(U)) for q in fg(*U.T)], 1) @ R.T
    HH = np.array([[np.broadcast_to(q, len(U)) for q in row] for row in fh(*U.T)]).transpose(2, 0, 1); HH = np.einsum('ij,njk,lk->nil', R, HH, R)
    a = np.stack([(P * e1).sum(1), (P * e2).sum(1)], 1)
    A = np.stack([np.stack([np.einsum('ni,nij,nj->n', s, HH, t) for t in (e1, e2)], 1) for s in (e1, e2)], 1)
    return x, a, A
def grad(f):
    """gradient of a band limited function through its harmonic projections (finite differences of the kernel are avoided: use Legendre derivatives)"""
    c = u @ u.T; out = np.zeros((len(u), 2)); D = [np.zeros_like(c), np.ones_like(c)]
    for k in range(1, JM): D.append(D[-2] + (2 * k + 1) * PM[k])
    for j in range(2, JM + 1, 2):
        K = (2 * j + 1) * D[j] * wt * f
        out[:, 0] += (K * (e1 @ u.T)).sum(1); out[:, 1] += (K * (e2 @ u.T)).sum(1)
    return out
def test(fn):
    C = json.load(open(fn)); o = C['opts']; V = C['v']; L1, L2, H = C['L1'], C['L2'], C['H']; g_ = 1 / L1 - 1; g2 = g_ ** 2; a0 = 1 / H; b0 = 1 / L1 - a0
    worst = {}
    rng = np.random.default_rng(3)
    for name in BODIES:
        QQ, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        x, a, A = body(name, QQ)
        # rescale so that the values fit into [1/H,1/L1]
        s = (1 / L1 - 1 / H) / (x.max() - x.min()) if (x.max() - x.min()) > (1 / L1 - 1 / H) else 1.
        if x.max() > 1 / L1 or x.min() < 1 / H:
            m = 1.0; x2 = m + (x - m) * min(1, .95 * min((1 / L1 - m) / (x.max() - m), (m - 1 / H) / (m - x.min()))); fac = (x2 - m)[0] / (x - m)[0]
            A = A * fac + (1 - fac) * np.eye(2); a = a * fac; x = x2
        W = (a * a).sum(1); R = np.sqrt(x * x + W); tr = A[:, 0, 0] + A[:, 1, 1]; det = A[:, 0, 0] * A[:, 1, 1] - A[:, 0, 1] ** 2
        assert det.min() > 0 and R.max() <= 1 / L1 + 1e-9, (name, det.min(), R.max())
        J = x * det / R ** 3; t = lambda z: 2 * (z - a0) / b0 - 1
        # (C)
        qq = R ** 2 * W / x ** 2; c1, c2 = V['cc']
        c = I(cheb(V['p0'], t(x)) + cheb(V['p1'], t(x)) * W / g2 + c1 / g2 * (2 * x ** 2 - W) + c2 / g2 * (-2 / x ** 2 - W / x ** 4)) \
            + I((cheb(V['q0'], t(R)) + cheb(V['q1'], t(R)) * qq / g2 + c1 / g2 * (-2 * R ** 2 - qq) + c2 / g2 * (2 / R ** 2 - qq / R ** 4)) * J)
        # y = Funk(x^-2)
        f = x ** -2; y = sum(rjf(j) * proj(f, j) for j in range(0, JM + 1, 2)); gy = grad(y)
        ok = (y.min() > a0) and (y.max() < 1 / L1)
        # (T): test with y replaced by min(x,.) not needed: any function with a0<=y<=x ; use y2=x-th*(x-a0) with 0<th<1
        th = .3; y2 = x - th * (x - a0); ay = (1 - th) * W; D1 = o['D1']; P, Q, Rr = (1 / L1 - x) / b0, (x - y2) / b0, (y2 - a0) / b0; T = 0
        pw = lambda z, k: z ** k if k > 0 else np.ones_like(z); dpw = lambda z, k: k * pw(z, k - 1) if k else 0 * z
        for (i, j, k), cf in zip([(i, j, D1 - i - j) for i in range(D1 + 1) for j in range(D1 + 1 - i)], V['f1']):
            m = max(cf, 0) * factorial(D1) / (factorial(i) * factorial(j) * factorial(k))
            if m == 0: continue
            phx = (-dpw(P, i) * pw(Q, j) * pw(Rr, k) + pw(P, i) * dpw(Q, j) * pw(Rr, k)) / b0; phy = (-pw(P, i) * dpw(Q, j) * pw(Rr, k) + pw(P, i) * pw(Q, j) * dpw(Rr, k)) / b0
            T += m * I(2 * x * pw(P, i) * pw(Q, j) * pw(Rr, k) - phx * W - phy * ay)
        # (Q) with y=Funk(x^-2): pole e = third axis
        F = np.array([1 + 0 * x, (f - 1) / g_, (x - 1.5 + f / 2) / g2, (x ** -5 - 1 - 2.5 * (f - 1)) / g2, (1 / y - 2 + y) / g2, (y - 1) / g_])
        M = np.zeros((6, 6)); M1 = np.zeros((5, 5)); k = 0
        for i in range(6):
            for j in range(i, 6): M[i, j] = M[j, i] = V['M'][k]; k += 1
        k = 0
        for i in range(5):
            for j in range(i, 5): M1[i, j] = M1[j, i] = V['M1'][k]; k += 1
        Fx = np.array([-2 * x ** -3 / g_, (1 - x ** -3) / g2, (-5 * x ** -6 + 5 * x ** -3) / g2, 0 * x, 0 * x]); Fy = np.array([0 * x, 0 * x, 0 * x, (1 - y ** -2) / g2, 1 / g_ + 0 * x])
        ay = (a * gy).sum(1); yy = (gy * gy).sum(1)
        q = I(np.einsum('in,ij,jn->n', F, M, F)) + I(np.einsum('in,ij,jn->n', Fx, M1, Fx) * W + 2 * np.einsum('in,ij,jn->n', Fx, M1, Fy) * ay + np.einsum('in,ij,jn->n', Fy, M1, Fy) * yy)
        F0 = np.array([I(z) for z in F]); lam = -(F0 @ M @ F0) + 0
        # functional at the pole
        Xf = f - 1; X0 = I(Xf); Pv = {}; val = 0
        for (nm, v), om in zip(C['ax'], C['w']):
            Pj = leg(JM, np.array([v]))
            for j in range(2, JM + 1, 2):
                xe = (2 * j + 1) * I(Xf * leg(j, u[:, 2])[j]); rr = rjf(j)
                val += om * xe * (rr if nm == 'Ze' else (-rr * rr if nm == 'RZe' else -Pj[j][0]))
        ts = sum(C['t'])
        qv = q + lam - val + ts
        print('  %-4s x in [%.3f,%.3f] y in [%.3f,%.3f] (C)=%.4f (T)=%.4f (Q)-bound=%.4f   [Q-part %.4f, functional %.4f, sum t %.4f]' % (name, x.min(), x.max(), y.min(), y.max(), c, T, qv, q + lam, val, ts))
        worst[name] = (c, T, qv); sys.stdout.flush()
    return min(min(z) for z in worst.values())
for fn in sys.argv[1:]:
    print(fn); m = test(fn); print('   worst %.5f' % m, 'OK' if m > -1e-6 else 'VIOLATION')
