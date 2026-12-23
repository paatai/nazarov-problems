# Beyond the hypothesis: is |M| <= 2 pi lambda still true for area fraction lambda between 1/2 and 3/4 (the cap fails only for lambda > 3/4)?
# Maximise (|M|/pi - 2 lambda)/P^2 over polynomials psi of degree <= d at fixed lambda.  A positive value is a counterexample;
# it is then recomputed with 16 times more nodes and by direct quadrature of rho, and psi is tested for univalence.
import numpy as np, sys
from numpy.polynomial import polynomial as Po
from scipy.optimize import minimize
from ineq_direct import scaled
from ineq_adversarial import disc
one = np.array([1.0+0j]); deg = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
def direct(g1, NR=600, NA=4096):
    x, w = np.polynomial.legendre.leggauss(NR); r = (x+1)/2; Z = r[:, None]*np.exp(2j*np.pi*np.arange(NA)/NA); W = (w/2*r)[:, None]*2*np.pi/NA
    b = Po.polyval(Z, g1); db = Po.polyval(Z, Po.polyder(g1)); rho = np.abs(db)**2/(1+np.abs(b)**2)**2
    return (rho*W).sum()/np.pi, ((1/Z+Z.conj())*rho*W).sum()/np.pi
def univalent(g1, n=3000):              # boundary curve without self-intersections (argument principle): crude test by a polygon
    z = Po.polyval(np.exp(2j*np.pi*np.arange(n)/n), g1); a, b = z, np.roll(z, -1); cnt = 0
    for k in range(2, n-1):
        c, d = np.roll(z, -k), np.roll(z, -k-1); f = lambda p, q, r: ((q-p).conjugate()*(r-p)).imag
        cnt += np.sum((f(a, b, c)*f(a, b, d) < 0) & (f(c, d, a)*f(c, d, b) < 0))
    return cnt == 0
for lam in [float(t) for t in sys.argv[3:]]:
    def obj(v):
        c = scaled(one, v.astype(complex), lam)
        if c is None: return 1.0
        L, B, P = disc(one, c*v, 1024); return -(abs(B)-2*L)/P**2
    best = (9, None)
    for tr in range(5):
        k = np.arange(1, deg+1); v0 = np.concatenate([[rng.normal()*.3], k*rng.uniform(.4, .95)**k*(-1.0)**(k-1)*(1+.2*rng.normal(size=deg))])
        res = minimize(obj, v0, method="Nelder-Mead", options=dict(maxfev=1500, xatol=1e-6, fatol=1e-10, adaptive=True))
        if res.fun < best[0]: best = (res.fun, res.x)
    g1 = scaled(one, best[1].astype(complex), lam)*best[1]; L, B, P = disc(one, g1, 1 << 16); l, M = direct(g1)
    print("lambda=%.3f: max (|M|/pi-2 lambda)/P^2 = %+.5f, P=%.4f; recomputed: |M|/pi-2 lambda = %+.3e (disc), %+.3e (quadrature, lambda=%.6f); univalent: %s" % (lam, -best[0], P, abs(B)-2*L, abs(M)-2*l, l, univalent(g1)), flush=True)
    if -best[0] > 0: print("     psi coefficients:", np.array2string(g1, precision=8, separator=", ", max_line_width=400), flush=True)
