# Curated by Paata Ivanisvili
"""
Floating point test (quadrature on S^{n-1}, n = 4, 5; NOT part of the proof) of the chain theorem (Appendix A of PROOF_n3_n4.md, used in (G4)) on explicit smooth bodies:
 (a) each identity  0 = int phi_i[(i+1)sigma_{i+1}-(m-i)x sigma_i] + (phi_i)_x w D_i + (phi_i)_R (w/R) E_{i+1}  for random polynomials phi_i(R,x),
 (b) the Jacobian of theta -> nu has total mass 1 and maps the last term to <J_2(y,S)>  (checked through the total sum),
 (c) D_j, E_j >= 0,   (d) for n = 4: the two special inequalities (8) of Section 2.2.   needs numpy, scipy, sympy.   Usage: python3 identities_chain.py   (about 90 s)
"""
import numpy as np, sympy as sy, itertools, math
def sphere(n, N):
    """product quadrature on S^{n-1}: points, weights (sum 1)"""
    # u_n = t1, rest scaled ; density of t on S^{k-1}: (1-t^2)^{(k-3)/2}
    pts = None; ph = 2 * np.pi * np.arange(2 * N) / (2 * N); pts = np.stack([np.cos(ph), np.sin(ph)], 1); w = np.full(2 * N, 1 / (2 * N))
    for k in range(3, n + 1):
        al = (k - 3) / 2
        from scipy.special import roots_gegenbauer, roots_legendre
        if k == 3: t, wt = roots_legendre(N)
        else: t, wt = roots_gegenbauer(N, al + .5)
        wt = wt / wt.sum(); s = np.sqrt(1 - t ** 2)
        pts = np.concatenate([np.repeat(t, len(pts))[:, None], (s[:, None, None] * pts[None]).reshape(-1, k - 1)], 1); w = (wt[:, None] * w[None]).ravel()
    return pts, w
def esym(M):
    """elementary symmetric functions of the eigenvalues, M: (N,k,k)"""
    ev = np.linalg.eigvalsh(M); k = M.shape[1]; e = [np.ones(len(M))] + [np.zeros(len(M)) for _ in range(k)]
    for i in range(k):
        for j in range(i + 1, 0, -1): e[j] = e[j] + ev[:, i] * e[j - 1]
    return e
rng = np.random.default_rng(2)
for n, N in ((4, 18), (5, 12)):
    m = n - 1; X = sy.symbols('x0:%d' % n, real=True); r = sy.sqrt(sum(v * v for v in X)); U, wt = sphere(n, N); I = lambda f: (wt * f).sum()
    ax = [sy.Rational(9, 10), 1, sy.Rational(23, 20), sy.Rational(21, 20), sy.Rational(19, 20)][:n]
    bodies = {'ellipsoid': sy.sqrt(sum((c * v) ** 2 for c, v in zip(ax, X))), 'quartic': r * (1 + sy.Rational(1, 25) * X[0] ** 4 / r ** 4 - sy.Rational(1, 30) * X[1] ** 2 * X[2] ** 2 / r ** 4 + sy.Rational(1, 40) * X[0] * X[3] ** 3 / r ** 4)}
    for name, F in bodies.items():
        gr = [sy.diff(F, v) for v in X]; he = [[sy.diff(g, v) for v in X] for g in gr]; f0, f1, f2 = (sy.lambdify(X, z, 'numpy') for z in (F, gr, he))
        x = f0(*U.T); P = np.stack([np.broadcast_to(q, len(U)) for q in f1(*U.T)], 1); HH = np.array([[np.broadcast_to(q, len(U)) for q in row] for row in f2(*U.T)]).transpose(2, 0, 1)
        a = P - x[:, None] * U; w = (a * a).sum(1); R = np.sqrt(x * x + w)
        # tangent frames with e1 = a/|a|
        fr = np.zeros((len(U), n, n)); fr[:, :, 0] = U; fr[:, :, 1] = a / np.sqrt(w)[:, None]; fr[:, :, 2:] = rng.normal(size=(len(U), n, n - 2)); q, rr = np.linalg.qr(fr)
        q = q * np.sign(np.einsum('nii->ni', rr))[:, None, :]; E = q[:, :, 1:]; A = np.einsum('nia,nij,njb->nab', E, HH, E)
        sA = esym(A); sB = esym(A[:, 1:, 1:]) + [np.zeros(len(U))]; D = sB; Ej = [s - d for s, d in zip(sA, D)]
        print('n=%d %-9s min eig A %.3f, min D_j %.2e, min E_j %.2e, mass of x det A/R^n = %.10f' % (n, name, np.linalg.eigvalsh(A).min(), min(d.min() for d in D[:-1]), min(e.min() for e in Ej[1:]), I(x * sA[m] / R ** n)))
        res = []; tot = 0
        phi = []
        for i in range(m):
            c = rng.normal(size=(3, 3)); ph = sum(c[p, s] * R ** p * x ** s for p in range(3) for s in range(3)); pR = sum(c[p, s] * p * R ** (p - 1) * x ** s for p in range(1, 3) for s in range(3)); px = sum(c[p, s] * s * R ** p * x ** (s - 1) for p in range(3) for s in range(1, 3)); phi.append((ph, pR, px))
            res.append(I(ph * ((i + 1) * sA[i + 1] - (m - i) * x * sA[i]) + px * w * D[i] + pR * w / R * Ej[i + 1]))
        print('    residuals of the identities i=0..m-1:', ' '.join('%.1e' % z for z in res))
        # total: <J1> + sum C_D D + C_E E + <J2>_nu with <J2>_nu computed by the change of variables theta->nu
        J1 = -m * x * phi[0][0] + phi[0][2] * w; J2 = (m * phi[m - 1][0] + phi[m - 1][1] * w / R) * R ** n / x; mid = 0
        for j in range(1, m): mid = mid + (j * phi[j - 1][0] - (m - j) * x * phi[j][0] + phi[j][2] * w) * D[j] + (j * phi[j - 1][0] + phi[j - 1][1] * w / R - (m - j) * x * phi[j][0]) * Ej[j]
        print('    <J1>+<J2>_nu+middle = %.1e' % (I(J1) + I(J2 * x * sA[m] / R ** n) + I(mid)))
        if n == 4:
            JJ = x * sA[m] / R ** n; y = R; qq = R ** 4 / x ** 2 - R ** 2             # at nu: y=R, S=x
            print('    (8): <6x^2-2|a|^2> - <6y^2-4|q|^2> = %.4e >= 0 ;  dual: <6/y^2-2|q|^2/y^4> - <6/x^2-4|a|^2/x^4> = %.4e >= 0' % (I(6 * x * x - 2 * w) - I((6 * y * y - 4 * qq) * JJ), I((6 / y ** 2 - 2 * qq / y ** 4) * JJ) - I(6 / x ** 2 - 4 * w / x ** 4)))
