# Curated by Paata Ivanisvili
"""Paper audit 1 of nodal-concentration-exponent: independent numerical checks of the lemmas (evidence only).
 1. Lemma 2.3: Fourier coefficients lambda_k(r)^2 of P_n(1-2 s^2 sin^2(phi/2)); the generating identity; decay for |k| >= C r.
 2. Lemma 2.4: n sin(theta) |d^n_{kl}(theta)|^2 / (1+|k-l|+|k+l|) is bounded; D tau <= C K^{9/2} n^{-1/2}.
 3. (3.1), Lemma 3.1 and Proposition 3.3 for Gaussian laws Q = N(0, I+b P_B), K = 1: exact covariances, quadrature on the sphere.
 4. Lemma 6.3: covariance of xi at latitude vt for n = 100, 400, 1600 against the limit.
 5. (6.1), relative entropy and density bound of Section 6.3, on random samples of the chi-square variable."""
import numpy as np
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(20261222)
def legendre(n, x):
    a, b = np.ones_like(x), x.copy()
    if n == 0: return a
    for j in range(1, n): a, b = b, ((2*j+1)*x*b-j*a)/(j+1)
    return b
def logY(n, mlist, lat):
    """log |Y_m|(lat), normalised so that the sum over |m| <= n of Y_m^2 is 1, and the sign; upward recurrence in the degree with rescaling"""
    from scipy.special import gammaln
    x, c = np.sin(lat), np.cos(lat); L, S = [], []
    for m in mlist:
        lg = .5*(gammaln(2*m+2)-np.log(4*np.pi)-2*gammaln(m+1))-m*np.log(2)+m*np.log(c)+.5*np.log(4*np.pi/(2*n+1)); p0 = np.ones_like(x); p1 = np.sqrt(2*m+3)*x
        if n == m: p1 = p0
        for j in range(m+2, n+1):
            A = np.sqrt((4*j*j-1)/(j*j-m*m)); Bq = np.sqrt(((j-1)**2-m*m)/(4*(j-1)**2-1)); p0, p1 = p1, A*(x*p1-Bq*p0)
            if j % 50 == 0: q = np.maximum(np.maximum(abs(p0), abs(p1)), 1e-300); p0, p1, lg = p0/q, p1/q, lg+np.log(q)
        L.append(np.log(np.maximum(abs(p1), 1e-300))+lg); S.append(np.sign(p1))
    return np.array(L), np.array(S)
print("1. modes of high order, n = 3000")
n = 3000; nu = np.sqrt(n*(n+1)); M = 4096; ph = 2*np.pi*np.arange(M)/M
for r in (1., 3., 10., 30.):
    s = np.sin(r/nu); lam2 = np.fft.fft(legendre(n, 1-2*s*s*np.sin(ph/2)**2)).real/M
    ks = np.arange(0, 500); ll = logY(n, ks, np.array([np.pi/2-r/nu]))[0][:, 0]; err = np.abs(lam2[:500]-np.exp(2*ll)).max()
    ok = ll <= -ks*np.log(8); first = next(k for k in ks if ok[k:].all())
    print("   r = %4.0f: sum of lambda_k^2 = %.12f (should be 1), Fourier coefficients against associated Legendre functions: %.1e, lambda_k <= 8^-k for all k >= %d (k/r = %.1f)" % (r, lam2.sum(), err, first, first/r))
def dcol(n, l, th):
    """d^n_{ml}(theta), m = -n..n, for l = 0, 1, ..., from the symmetric tridiagonal eigenproblem: exact via rotation matrices of J_y"""
    m = np.arange(-n, n+1); c = np.sqrt(n*(n+1)-m[:-1]*(m[:-1]+1.0))/2
    return m, c
import scipy.linalg as sl
def dmat(n, thetas, L, R=None):
    """real Wigner matrix d^n_{m,l}(theta) for |l| <= L, all m, by diagonalising J_x (tridiagonal): d = exp(-i theta J_y)"""
    m, c = dcol(n, 0, 0); w, V = sl.eigh_tridiagonal(np.zeros(2*n+1), c)   # J_x = V w V^T
    D = np.exp(-0.5j*np.pi*m)                                              # J_y = D^* J_x D with a diagonal phase
    out = []; r = slice(None) if R is None else slice(n-R, n+R+1)          # R: only the rows |m| <= R
    for th in thetas:
        U = (V[r]*np.exp(-1j*th*w))@V[n-L:n+L+1].T.conj(); out.append(np.conj(D)[r, None]*U*D[None, n-L:n+L+1])
    return np.array(out)
print("2. correlation of modes")
for n in (50, 200, 800):
    th = np.concatenate([np.geomspace(.2/n, .5, 40), np.linspace(.55, np.pi/2, 20)]); d = dmat(n, th, 5, 5); k = np.arange(-5, 6)
    sub = np.abs(d)**2; w = 1+np.abs(k[:, None]-k[None])+np.abs(k[:, None]+k[None]); q = (n*np.sin(th))[:, None, None]*sub/w; txt = []
    x, wx = leggauss(3*n+100); d2 = dmat(n, np.arccos(x), 5, 5)
    for K in (1, 2, 5):
        nm = np.array([np.linalg.norm(a[5-K:5+K+1, 5-K:5+K+1], 2) for a in d2]); tau = np.sum(wx*nm**3)/2; txt.append("K=%d: %.3f" % (K, (2*n+1)*tau*np.sqrt(n)/K**4.5))
    print("   n = %4d: sup of n sin|d|^2/(1+|k-l|+|k+l|) = %.3f;  D tau n^(1/2)/K^(9/2): %s" % (n, q.max(), ", ".join(txt)))
from scipy.special import eval_jacobi, gammaln
n, th = 30, np.linspace(.05, 3.05, 31); d = np.abs(dmat(n, th, 6, 6))**2; worst = 0
for k in range(-6, 7):
    for l in range(-6, 7):
        al, be, m = abs(k-l), abs(k+l), n-max(abs(k), abs(l)); lh = (al+be+1)*np.log(2)-np.log(2*m+al+be+1)+gammaln(m+al+1)+gammaln(m+be+1)-gammaln(m+al+be+1)-gammaln(m+1)
        t = np.cos(th); worst = max(worst, np.abs(d[:, k+6, l+6]-2/(2*n+1)*(1-t)**al*(1+t)**be*eval_jacobi(m, al, be, t)**2/np.exp(lh)).max())
print("   |d^n_{kl}|^2 = (2/D) w p_m^2 with orthonormal Jacobi polynomials, n = 30, |k|, |l| <= 6: largest error %.1e" % worst)
print("3. second-order entropy inequality, K = 1, F = indicator of {a_0^2 > q|a|^2}, q = 0.33 and 0.8 (invariant under rotations about x), s_0 = 0.01")
xg, wg = leggauss(400); pg = 2*np.pi*(np.arange(60)+.5)/60; X = np.sqrt(1-xg**2); om = np.stack([np.repeat(xg, 60), np.outer(X, np.cos(pg)).ravel(), np.outer(X, np.sin(pg)).ravel()], 1); wo = np.repeat(wg, 60)/120
F1 = (om[:, 0]**2 > 1/3).astype(float); F2 = (om[:, 0]**2 > .8).astype(float); s0 = .01
def meanF(S):
    Si = np.linalg.inv(S); q = np.einsum('ni,...ij,nj->...n', om, Si, om)**-1.5/np.sqrt(np.linalg.det(S))[..., None]; return q@(wo*F1), q@(wo*F2), q@wo
for n in (50, 200):
    x, wx = leggauss(n+60); th = np.arccos(x); dd = dmat(n, th, 1); mm = np.arange(-n, n+1); D = 2*n+1
    v0, vp, vm = dd[:, :, 1], dd[:, :, 2], dd[:, :, 0]      # modes 0, +1, -1 at x of the basis functions Y_m
    # real coordinates (a_0, sqrt2 Re a_1, sqrt2 Im a_1) of Y_m: complex vectors, their outer products summed over a symmetric set B are real
    c1 = v0; c2 = (vp+vm*(-1))/np.sqrt(2); c3 = (vp-vm*(-1))/(1j*np.sqrt(2)); W = np.stack([c1, c2, c3], 2)
    chk = np.einsum('t,tmi,tmj->ij', wx/2, W, W.conj()); print("   n = %d: avg Pi^* Pi check, trace-normalised: |avg - I| = %.1e (all m)" % (n, abs(chk-np.eye(3)).max()))
    tau1 = np.sum(wx*np.array([np.linalg.norm(a[n-1:n+2, :], 2) for a in dd])**3)/2
    for name, B in (("|m| >= .95 n", np.abs(mm) >= .95*n), ("|m| <= .1 n", np.abs(mm) <= .1*n), ("random half", None)):
        if B is None: h = rng.random(n+1) < .5; B = h[np.abs(mm)]
        Sx = np.einsum('m,tmi,tmj->tij', B.astype(float), W, W.conj()).real; row = []
        for b in (.1, .5, 2., 10.):
            eta = B.sum()/2*(b-np.log1p(b))/D; A = meanF(np.eye(3)*(1+s0)+b*Sx); Z = meanF(np.eye(3)[None]*(1+s0)); d1, d2 = np.sum(wx*A[0])/2-Z[0][0], np.sum(wx*A[1])/2-Z[1][0]
            row.append("b=%g: eta=%.4f %.4f %.4f" % (b, eta, d1/eta, d2/eta))
        print("      B: %-13s change of the mean divided by eta, for the two F:  %s" % (name, ";  ".join(row)))
print("4. covariance of xi at latitude vt (b = 1), rho = 0.5, pairs y, y'")
rho = .5; ys = [((0., 0.), (0., 0.)), ((1., 2.), (-.5, 0.)), ((3., -1.), (0., 2.)), ((0., 4.), (0., -3.))]
for vt in (0., .3, .45, .7):
    line = []
    for (y, yp) in ys:
        lim = np.sum((np.abs(np.cos(vt)*np.cos(pp := 2*np.pi*(np.arange(400000)+.5)/400000)) >= np.cos(rho))*np.cos((y[0]-yp[0])*np.cos(pp)+(y[1]-yp[1])*np.sin(pp)))/400000; vals = []
        for n in (100, 400, 1600):
            nu = np.sqrt(n*(n+1)); ml = np.arange(int(np.ceil(n*np.cos(rho))), n+1)
            def pt(u):   # exponential map at latitude vt, longitude 0, u = (east, north)
                r = np.hypot(*u)/nu; a = np.array([np.cos(vt), 0, np.sin(vt)]); e = np.array([0, 1., 0]); no = np.array([-np.sin(vt), 0, np.cos(vt)])
                p = np.cos(r)*a+(np.sin(r)/max(r, 1e-300))*(u[0]*e+u[1]*no)/nu; return np.arcsin(p[2]), np.arctan2(p[1], p[0])
            (la, lo), (lb, lp) = pt(y), pt(yp); Ly, Sy = logY(n, ml, np.array([la, lb])); vals.append(np.sum(2*np.exp(Ly.sum(1))*Sy.prod(1)*np.cos(ml*(lo-lp))))
        line.append("%.4f [%s]" % (lim, ", ".join("%.4f" % v for v in vals)))
    print("   vt = %.2f: limit [n = 100, 400, 1600]: %s" % (vt, "  ".join(line)))
print("5. Section 6.3: exponents")
for eps, a, A2 in ((.002, .06, 50.), (.0005, .06, 50.)):
    rho = 16*eps/a; b = A2/rho; n = 10**7; dd = 2*(n-int(np.ceil(n*np.cos(rho)))+1)
    print("   eps = %.4f: rho = %.3f, dim = %d <= rho^2 n+2 = %d, entropy/(A^2 rho n) = %.3f (claimed <= 1), exponent 2b(dim+log(2a/eps))/(A^2 rho n) = %.3f (claimed <= 3)" % (eps, rho, dd, rho**2*n+2, dd/2*(b-np.log1p(b))/(A2*rho*n), 2*b*(dd+np.log(2*a/eps))/(A2*rho*n)))
