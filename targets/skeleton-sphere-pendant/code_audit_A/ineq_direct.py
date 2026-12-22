# Independent test of Theorem 1 by direct quadrature of rho (the holomorphic disc f is not used), for meromorphic psi = g1/g0
# with poles inside the disc allowed, scaled so that the area fraction lambda = (1/pi) int rho is exactly the target.
# Then Lemma 1 and delta(P) are compared with these integrals.
import numpy as np, sys
from numpy.polynomial import polynomial as Po
NR, NA = 120, 384
x, w = np.polynomial.legendre.leggauss(NR); r = (x+1)/2; th = 2*np.pi*np.arange(NA)/NA
Z = r[:, None]*np.exp(1j*th); W = (w/2*r)[:, None]*2*np.pi/NA
def integrals(g0, g1):
    a, b = Po.polyval(Z, g0), Po.polyval(Z, g1); da, db = Po.polyval(Z, Po.polyder(g0)), Po.polyval(Z, Po.polyder(g1))
    rho = np.abs(a*db-b*da)**2/(np.abs(a)**2+np.abs(b)**2)**2
    return (rho*W).sum()/np.pi, ((1/Z+Z.conj())*rho*W).sum()/np.pi
nt = 4096; E = np.exp(2j*np.pi*np.arange(nt)/nt)
def Pval(g0, g1):                       # 1-P = exp(L(0) - mean of L over the circle), L = log(|g0|^2+|g1|^2)
    L = np.log(np.abs(Po.polyval(E, g0))**2+np.abs(Po.polyval(E, g1))**2)
    return 1-(abs(g0[0])**2+abs(g1[0])**2)*np.exp(-L.mean())
delta = lambda P: 2-np.sqrt(1-2*P)-np.sqrt((1+P)/(1-P))
def boundary_lambda(g0, g1):            # area fraction from the boundary only (argument-principle type formula): resolves thin bubbles
    a, b = Po.polyval(E, g0), Po.polyval(E, g1); da, db = Po.polyval(E, Po.polyder(g0)), Po.polyval(E, Po.polyder(g1))
    return (np.real(E*(da*a.conj()+db*b.conj()))/(np.abs(a)**2+np.abs(b)**2)).mean()   # (1/4 pi) int d_r log(|g0|^2+|g1|^2)
def scaled(g0, g1, target):             # psi -> c psi ; area is continuous in c, choose the smallest c with the target
    cs = np.exp(np.linspace(-6, 6, 49)); prev = None
    for c in cs:
        l = integrals(g0, c*g1)[0]
        if l >= target:
            if prev is None: return None
            lo, hi = prev, c
            for _ in range(40):
                m = np.sqrt(lo*hi)
                if integrals(g0, m*g1)[0] >= target: hi = m
                else: lo = m
            return lo
        prev = c
    return None
if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5); n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    worst = 0; mn = 9; cnt = 0; poles = 0; skipped = 0
    for it in range(n):
        d0, d1 = rng.integers(0, 4), rng.integers(1, 6)
        g0 = np.concatenate([[1.0], (rng.normal(size=d0)+1j*rng.normal(size=d0))*rng.uniform(0, 1.2)]).astype(complex)
        g1 = (rng.normal(size=d1+1)+1j*rng.normal(size=d1+1))*rng.uniform(0.2, 1)**np.arange(d1+1)
        t = 0.5 if rng.random() < .6 else rng.uniform(0.02, 0.5)
        c = scaled(g0, g1, t)
        if c is None: continue
        l, M = integrals(g0, c*g1); P = Pval(g0, c*g1)
        if abs(boundary_lambda(g0, c*g1)-l) > 1e-7: skipped += 1; continue      # quadrature does not resolve psi
        cnt += 1
        poles += (d0 > 0 and np.any(np.abs(Po.polyroots(g0)) < 1))
        worst = max(worst, abs(M)/(2*l)); mn = min(mn, 2*l-abs(M)-delta(min(P, 0.5)))
        assert P <= l+1e-6 and abs(M) < 2*l, (l, M, P)
    print("samples", cnt, "(skipped, not resolved:", skipped, ")", "with a pole of psi in the disc:", poles, " max |M|/(2 pi lambda) =", worst, " min of (2 lambda-|M|/pi) - delta(P) =", mn)
