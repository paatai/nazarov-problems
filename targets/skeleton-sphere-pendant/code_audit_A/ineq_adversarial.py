# (a) Lemma 1 against direct quadrature; (b) adversarial maximisation of |M|/(2 pi lambda) over psi = polynomial of degree <= d
# at prescribed area fraction lambda: 1/2 (hypothesis of Theorem 1, equality case) and beyond it (0.6, 0.7, 0.75, 0.8, 0.9).
import numpy as np, sys
from numpy.polynomial import polynomial as Po
from scipy.optimize import minimize
from ineq_direct import integrals, scaled, delta, Pval
def disc(g0, g1, nt=4096):              # f = e^H (g0, g1), |f| = 1 on the circle; returns lambda, M/pi from Lemma 1, P
    E = np.exp(2j*np.pi*np.arange(nt)/nt); a, b = Po.polyval(E, g0), Po.polyval(E, g1)
    h = np.fft.fft(-0.5*np.log(np.abs(a)**2+np.abs(b)**2))/nt; g = np.zeros(nt, complex); g[0] = h[0]; g[1:nt//2] = 2*h[1:nt//2]
    e = np.exp(np.fft.ifft(g)*nt); F = np.array([np.fft.fft(e*a)/nt, np.fft.fft(e*b)/nt])[:, :nt//2]
    n = np.arange(nt//2); s = (np.abs(F)**2).sum(0)
    return (n*s).sum(), 2*(n[:-1]*(F[:, 1:]*F[:, :-1].conj()).sum(0)).sum()-(F[:, 1]*F[:, 0].conj()).sum()/s[0], 1-s[0]
if __name__ == "__main__":
    rng = np.random.default_rng(11); err = 0
    for _ in range(40):
        g1 = (rng.normal(size=5)+1j*rng.normal(size=5))*0.6**np.arange(5); g0 = np.array([1, -rng.uniform(0, .7)*np.exp(2j*np.pi*rng.random())])
        c = scaled(g0, g1, rng.uniform(.05, .5))
        if c is None: continue
        l, M = integrals(g0, c*g1); L, B, P = disc(g0, c*g1); err = max(err, abs(l-L), abs(M-B), abs(P-Pval(g0, c*g1)))
    print("Lemma 1: max |quadrature - coefficient formula| over 40 random psi:", err, flush=True)
    one = np.array([1.0+0j]); deg = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for lam in (0.25, 0.5, 0.6, 0.7, 0.74, 0.76, 0.8, 0.9):
        best = (0, None)
        def obj(v):
            g1 = np.concatenate([[v[0]], v[1:]]).astype(complex); c = scaled(one, g1, lam)
            if c is None: return 0.0
            L, B, P = disc(one, c*g1); return -abs(B)/(2*L)
        for tr in range(4):
            v0 = np.concatenate([[rng.normal()*.3], (np.arange(1, deg+1)*rng.uniform(.3, .9)**np.arange(1, deg+1))*(-1.0)**np.arange(deg)*(1+.2*rng.normal(size=deg))])
            res = minimize(obj, v0, method="Nelder-Mead", options=dict(maxfev=900, xatol=1e-5, fatol=1e-9))
            if -res.fun > best[0]: best = (-res.fun, res.x)
        g1 = best[1].astype(complex); c = scaled(one, g1, lam); L, B, P = disc(one, c*g1)
        print("lambda=%.2f  max |M|/(2 pi lambda) = %.6f  P=%.4f  2 lambda-|M|/pi=%.6f  delta(P)=%s" % (lam, best[0], P, 2*L-abs(B), "%.6f" % delta(P) if P < .5 else "-"), flush=True)
