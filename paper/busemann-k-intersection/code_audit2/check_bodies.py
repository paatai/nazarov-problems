# Curated by Paata Ivanisvili.  Evidence only.
# (D) Corollary 7.2 on examples; (E) k=n-1 without convexity: no bound; (F) Question 3 for k>n/2, n-k not dividing n;
# (G) search for violations among bodies of revolution (evidence only).
import numpy as np, math
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, j1, eval_gegenbauer, poch
from scipy.optimize import minimize
rng = np.random.default_rng(7)

print("(D) Corollary 7.2, N=2: left side / right side of (7.5)")
def Rfun(hat2, k, th):
    x, w = leggauss(40); edges = np.concatenate([[0], np.geomspace(1e-6, 1, 14), np.arange(1.25, 60.01, .25)])
    tot = np.zeros(len(th))
    for a, b in zip(edges[:-1], edges[1:]):
        r = (b-a)/2*x+(a+b)/2; ww = (b-a)/2*w
        for ri, wi in zip(r, ww): tot += wi*ri**(k-1)*hat2(ri, th)
    return tot
sinc2 = lambda t: np.sinc(t)**2
sq = lambda r, th: sinc2(r*np.cos(th))*sinc2(r*np.sin(th))
two = lambda r, th: sq(r, th)*(2*np.cos(np.pi*1.6*r*np.cos(th)))**2                      # two unit squares at distance 1.6
def disc(area):
    R = math.sqrt(area/math.pi); return lambda r, th: (R*j1(2*np.pi*R*r)/r)**2*np.ones(len(th))
th = (np.arange(720)+.5)*2*np.pi/720
for name, h, ar in (("square", sq, 1.0), ("two squares", two, 2.0)):
    for l in (2, 3, 4):
        k = 2/l; a = np.mean(Rfun(h, k, th)**l); b = np.mean(Rfun(disc(ar), k, th[:1])**l)
        print("   %-12s l=%d k=%.3f ratio %.5f" % (name, l, k, a/b))

print("(E) n=3, k=2: rho_L^2 = Y^(2m), Y a random harmonic of degree d; |I_2K|/|I_2B_K| with K = I_1 L (positive constant added)")
def randharm(d, X):                                        # sum of plane-wave type zonal harmonics: Gaussian random harmonic
    M = 300; V = rng.normal(size=(M, 3)); V /= np.linalg.norm(V, axis=1)[:, None]; c = rng.normal(size=M)
    f = np.zeros(X.shape[:-1])
    from scipy.special import eval_legendre
    for s in range(0, M, 100): f += np.tensordot(eval_legendre(d, X@V[s:s+100].T), c[s:s+100], axes=(-1, 0))
    return f, V, c
for d in (16, 40):
    T = 250; U = rng.normal(size=(T, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    A = np.cross(U, rng.normal(size=(T, 3))); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(U, A)
    p = (np.arange(6*d)+.5)*np.pi/(6*d); circ = np.cos(p)[None, :, None]*A[:, None, :]+np.sin(p)[None, :, None]*B[:, None, :]
    P = rng.normal(size=(40000, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    s0 = rng.bit_generator.state; yc, V, c = randharm(d, circ); rng.bit_generator.state = s0; yp, _, _ = randharm(d, P)
    s = math.sqrt(np.mean(yp**2)); yc /= s; yp /= s
    out = []
    for m in (1, 2, 3, 4):
        fL = .01+yp**(2*m); Rf = np.mean(.01+yc**(2*m), axis=1)     # rho_L^2 and its great-circle means
        out.append(np.mean(fL**1.5)/np.mean(Rf**3)**.5)
    print("   degree %d: m=1,2,3,4: %s   (limit for d->infinity: %s)" % (d, np.round(out, 3), [round(float(2**(1.5*m)*gamma(1.5*m+.5)/math.sqrt(math.pi)/float(np.prod(np.arange(2*m-1, 0, -2)))**1.5), 3) for m in (1, 2, 3, 4)]))

print("(F)/(G) zonal functions: multipliers c_j = (-1)^j (k/2)_j/((n-k)/2)_j")
def setup(n, J, Q=400):
    x, w = leggauss(Q); w = w*(1-x*x)**((n-3)/2); w /= w.sum()
    P = np.array([eval_gegenbauer(2*j, (n-2)/2, x)/eval_gegenbauer(2*j, (n-2)/2, 1.0) for j in range(J+1)]); return x, w, P
def norms(n, k, a, P, w):
    c = np.array([(-1)**j*poch(k/2, j)/poch((n-k)/2, j) for j in range(len(a))]); return a@P, (a*c)@P
n, k = 5, 3; x, w, P = setup(n, 2); kp = n-k
for eps in (.2, .5, .9):
    f, h = norms(n, kp, np.array([1, 0, eps]), P, w)       # f = rho_L^{n-kp}, h = rho_K^{n-k}/const,  K = I_2 L
    assert f.min() > 0 and h.min() > 0
    print("   (F) n=5,k=3: rho_L^3 = 1+%.1f P_4: |I_3K|/|I_3B_K| = %.6f" % (eps, (w@f**(5/3))/(w@h**(5/2))**(2/3)))
for n, k in ((6, 2), (9, 3), (5, 2), (7, 2), (7, 3), (8, 3), (9, 4)):
    J = 6; x, w, P = setup(n, J); best = -9
    def obj(b):
        a = np.concatenate([[1], b]); f, h = norms(n, k, a, P, w); mn = min(f.min(), h.min())
        if mn <= 1e-3: return 10-mn
        return -(math.log(w@h**(n/k))*k/n-math.log(w@f**(n/(n-k)))*(n-k)/n)
    for tr in range(8):
        b0 = rng.normal(size=J)*np.array([.5, .8, .6, .4, .3, .2])*rng.uniform(.1, 1)
        while obj(b0) > 5: b0 *= .8
        o = minimize(obj, b0, method='Nelder-Mead', options=dict(maxiter=2500, xatol=1e-9, fatol=1e-13)); best = max(best, -o.fun)
    print("   (G) (n,k)=(%d,%d)%s: largest log(||T_k f||/(lambda ||f||)) found: %.2e" % (n, k, "" if n % k else " k|n", best))
