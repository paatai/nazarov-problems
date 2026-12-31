# Curated by Paata Ivanisvili
# Q[m] of (2.4) of NR1 directly in R^3 (no extension, no fields F_a, F_b, F, g) for the kernels of R12, R13: smallest value of Q[m]/u(e_1)^2 over combinations of 43 Gaussians
# on the e_1-axis, compared with the bound gamma_0 = omega_0 E(s)/gamma that Theorems 5 and 7 give, omega_0 = 2 pi/(s'-2). (Part of direct_Q.py of the R10 audit, new input format.)
import sys, numpy as np
from scipy.special import hyp1f1, gamma as Ga
from scipy.linalg import eigh
fn, sval, Eval = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); L = open(fn).read().strip().split('\n'); w0 = [int(x) for x in L[1].split()]; DU = 1e5 if w0[0] > 1e5 else 1e4; s = sval; s1, e = w0[1]/DU, w0[2]/DU; sm, hm = [int(x)/1e6 for x in L[2].split()[:2]]; d = s-w0[0]/DU
T = [(w[0], int(w[1]), int(w[2])/DU-d, int(w[3])/DU-d, int(w[4])/DU+2*d, int(w[5]), (int(w[6])+int(w[7])*(s-sm)/hm)/1e9) for w in (l.split() for l in L[3:])]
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
val, vec = np.linalg.eigh(Q*np.outer(D, D)); q = ux*D; ok = val > 1e-7
print('%s s=%.4f: Q positive on %d of %d independent functions (smallest normalized eigenvalue %.2e); min Q/u(x)^2 = %.5f ; bound of the certificate gamma_0 = %.5f' % (fn, s, ok.sum(), n, val[ok].min(), 1/((vec[:, ok].T @ q)**2/val[ok]).sum(), 2*np.pi/(s1-2)*Eval/gam), '; negative eigenvalues below -1e-9:', int((val < -1e-9).sum()))
