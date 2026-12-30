# Curated by Paata Ivanisvili
# (A) Q[m] of (2.4) directly in R^3 (no extension) for m = combinations of Gaussians centred on the e_1-axis: smallest value of Q[m]/u(e_1)^2.
# (B) the lower bound of the certificate: gamma_0 = gamma^{-1} int t^{a_0} lam dp, lam = 1/(M^{-1})_{44}, with an own vectorized M(p) from (4.3).
import sys, numpy as np
from scipy.special import hyp1f1, gamma as Ga
from scipy.linalg import eigh
fn = sys.argv[1]; L = open(fn).read().strip().split('\n'); s, s1, e, m, i0, j0, eta, eta1, eta2 = [int(x)/1000 for x in L[1].split()[:9]]
T = [(w[0], int(w[1]), int(w[2])/1000, int(w[3])/1000, int(w[4])/1000, int(w[5]), int(w[6])/1e9) for w in (l.split() for l in L[2:])]
N = s1+1; n0 = 1-(s1-s)/2; a0 = s1-3; gam = np.pi**1.5*Ga((s1-2)/2)/Ga((s1+1)/2)
Hr = lambda r, R: sum(c*r**l*R**j*((1+R*R)/2)**(g/2) for ty, _, l, j, g, k, c in T if ty == 'H')
h1 = lambda r, R: n0*r**(-s-1)+Hr(r, R)
h0 = lambda r, R: R**(e-s-1)*h1(r/R, 1/R)
def pot(v2, tau):                              # phi * Gaussian (value, derivative with respect to v2)
    q = (s1-1)/2; A = (2*tau*tau)**(-q)*Ga(1.5-q)/Ga(1.5)/(s1-1); x = -v2/(2*tau*tau)
    return A*hyp1f1(q, 1.5, x), A*(q/1.5)*hyp1f1(q+1, 2.5, x)*(-1/(2*tau*tau))
def quadrature(nr=70, nt=48):                  # points (y1,r) with weights 2 pi r dr dy1: polar around x (radius<1/2), around 0 (<1/2), the rest by polar around 1/2
    X, W = np.polynomial.legendre.leggauss(nr); Y, V = np.polynomial.legendre.leggauss(nt); P = []
    def polar(cx, lo, hi, mask=None, pieces=1):
        for k in range(pieces):
            A, B = np.log(lo)+(np.log(hi)-np.log(lo))*k/pieces, np.log(lo)+(np.log(hi)-np.log(lo))*(k+1)/pieces
            u = (A+B)/2+(B-A)/2*X; z = np.exp(u); c = Y; Z, C = np.meshgrid(z, c, indexing='ij'); wt = np.outer((B-A)/2*W*z**3, V)*2*np.pi
            P.append((cx+Z*C, Z*np.sqrt(1-C*C), wt))
    polar(1., 1e-7, .5, pieces=6); polar(0., 1e-7, .5, pieces=6)
    # outside of both balls: cylinder-type splitting by the plane y1=1/2, polar coordinates about the nearer centre, radius from 1/2 to the plane or to Rmax
    for cx, sg in ((1., 1), (0., -1)):
        c = Y; ct = c
        for lo, hi, half in ((-1, -1e-9, True), (0, 1, False)):
            cc = (lo+hi)/2+(hi-lo)/2*Y; wc = (hi-lo)/2*V       # cc = cosine with respect to the outer direction
            for C, wC in zip(cc, wc):
                Rm = 60. if C >= 0 else min(60., .5/(-C))
                if Rm <= .5: continue
                np_ = 3; ed = np.exp(np.linspace(np.log(.5), np.log(Rm), np_+1))
                for A, B in zip(ed[:-1], ed[1:]):
                    z = (A+B)/2+(B-A)/2*X; P.append(((cx+sg*z*C)[None], (z*np.sqrt(1-C*C))[None], ((B-A)/2*W*z*z*wC*2*np.pi)[None]))
    return [np.concatenate([q[i].ravel() for q in P]) for i in range(3)]
y1, r, w = quadrature(); rho = np.hypot(y1-1, r); R = np.hypot(y1, r)
print('quadrature points', len(w), ' test int Gaussian:', (w*np.exp(-((y1-.3)**2+r*r)/2)).sum()/(2*np.pi)**1.5)
cen, tau = [], []
for t in (.5, .25, .12, .06, .03, .015):
    for sg in (1, -1): cen += [1+sg*2*t, sg*2*t]; tau += [t*.8]*2
    cen += [1, 0]; tau += [t*.8]*2
for c in (-6, -3, -1.5, .5, 2.5, 4, 8): cen.append(c); tau.append(max(.3, abs(c)/3))
cen, tau = np.array(cen, float), np.array(tau); n = len(cen); keep = [i for i in range(n)]
mj = [np.exp(-((y1-c)**2+r*r)/(2*t*t))/(2*np.pi*t*t)**1.5 for c, t in zip(cen, tau)]; F = []; ux = []
h1v, h0v = h1(rho, R), h0(rho, R)
for c, t in zip(cen, tau):
    u, du = pot((y1-c)**2+r*r, t); g1, gr = 2*(y1-c)*du, 2*r*du; u1 = pot((1-c)**2, t)[0]; ux.append(u1)
    F.append(-((y1-1)*g1+r*gr)*rho**(-s-1)+h1v*u-h0v*u1)
Q = np.array([[(w*f*g).sum() for g in mj] for f in F]); Q = (Q+Q.T)/2; ux = np.array(ux); D = 1/np.sqrt(np.diag(Q)); print('diagonal positive', (np.diag(Q) > 0).all())
ev = np.linalg.eigvalsh(Q*np.outer(D, D)); q = ux*D; val, vec = np.linalg.eigh(Q*np.outer(D, D))
for cut in (1e-3, 1e-5, 1e-7, 1e-9):
    ok = val > cut; print('eigenvalue cut %g, kept %d of %d: min Q/u(x)^2 = %.6f' % (cut, ok.sum(), n, 1/((vec[:, ok].T @ q)**2/val[ok]).sum()))
print('smallest eigenvalues of the normalized form', ev[:4])
# (B)
def M(a, b):                                   # own vectorized matrix from (4.3), Cartesian frame
    P1, r2 = a-1, (a-1)**2+b*b; R2 = a*a+b*b; r, R = np.sqrt(r2), np.sqrt(R2); q = (1+R2)/2; O = np.zeros_like(a)
    def f(l, j, g, k):
        v = r**l*R**j*q**(g/2); W = R2-1; d = [v*(l*A/r2+j*B/R2+g*B/(1+R2)) for A, B in ((P1, a), (b, b))]
        return (v, d) if k == 0 else (v*W**k, [d[i]*W**k+v*k*W**(k-1)*2*B for i, B in ((0, a), (1, b))])
    H, HH, G = O.copy(), [O.copy(), O.copy()], [O.copy(), O.copy()]
    v, d = f(-s-1, e, 0, 0); v2, d2 = f(-s-1, 0, 0, 0); G = [n0*(d[i]-d2[i]) for i in (0, 1)]
    FA, FB, dA, dB, dC = [O.copy(), O.copy()], [O.copy(), O.copy()], O.copy(), O.copy(), O.copy()
    for ty, c, l, j, g, k, co in T:
        v, d = f(l, j, g, k)
        if ty == 'H':
            H += co*v; HH = [HH[i]+co*d[i] for i in (0, 1)]; w0, d0 = f(l, e-s-1-l-j-g, g, 0); G = [G[i]+co*d0[i] for i in (0, 1)]
        else:
            X = (P1, b) if c else (a, b); dv = co*(N*v+X[0]*d[0]+X[1]*d[1])
            if ty == 'A': FA = [FA[i]+co*v*X[i] for i in (0, 1)]; dA += dv
            elif ty == 'B': FB = [FB[i]+co*v*X[i] for i in (0, 1)]; dB += dv
            else: dC += dv
    chi = (1+r2)**-.5; g = [-P1*chi**3, -b*chi**3]; ph = [P1/r, b/r]; kc = ph[0]*g[0]+ph[1]*g[1]+n0*(1-chi)/r; S = (s+1)*r**(-s-1)
    vv = [ph[0], ph[1], -n0/r, kc]; A = np.empty(a.shape+(4, 4))
    for i in range(4):
        for j in range(4): A[..., i, j] = S*vv[i]*vv[j]
    def add(i, j, x):
        A[..., i, j] += x
        if i != j: A[..., j, i] += x
    for i in (0, 1): add(i, i, H); add(i, 2, HH[i]/2+FA[i]); add(i, 3, H*g[i]+chi*HH[i]/2-G[i]/2+FB[i])
    hg = HH[0]*g[0]+HH[1]*g[1]; add(2, 3, hg/2+dB); add(2, 2, dA); add(3, 3, H*(g[0]**2+g[1]**2)+chi*hg-G[0]*g[0]-G[1]*g[1]+dC)
    return A, H
def lamint(n=60):
    X, W = np.polynomial.legendre.leggauss(n); tot = 0; mn = 9e9
    def add(a, b, wt):
        nonlocal tot, mn
        A, H = M(a, b); lam = 1/np.linalg.inv(A)[..., 3, 3]; mn = min(mn, lam.min()); tot += (wt*lam*b**(2+a0)).sum()*2*np.pi/(1+a0)
    th = np.pi/2*(1+X); wt = np.pi/2*W
    for cx, lo, hi in ((1., -7, np.log(.5)), (0., -7, np.log(.5)), (.5, np.log(4), 7)):
        for k in range(6):
            A, B = lo+(hi-lo)*k/6, lo+(hi-lo)*(k+1)/6; z = np.exp((A+B)/2+(B-A)/2*X); Z, TH = np.meshgrid(z, th, indexing='ij'); add(cx+Z*np.cos(TH), Z*np.sin(TH), np.outer((B-A)/2*W*z*z, wt))
    h = 1/64; a = np.arange(-3.5+h/2, 4.5, h); b = np.arange(h/2, 4, h); Aa, Bb = np.meshgrid(a, b, indexing='ij')
    ok = (np.hypot(Aa-1, Bb) > .5)&(np.hypot(Aa, Bb) > .5)&(np.hypot(Aa-.5, Bb) < 4); add(Aa[ok], Bb[ok], np.full(ok.sum(), h*h)); return tot, mn
tot, mn = lamint(); print('lower bound of the certificate: gamma_0 = %.6f (min lam %.3g), gamma = %.6f' % (tot/gam, mn, gam))
