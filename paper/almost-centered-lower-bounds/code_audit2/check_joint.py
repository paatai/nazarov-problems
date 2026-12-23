# Curated by Paata Ivanisvili
"""Paper audit 2: test of Lemma 9.2 and of the inradii in Section 2.2 (evidence only, no part of a proof).
(1) moment bound of the proof: int exp(z zeta) d sigma <= exp(z^2/(2n)), zeta = first coordinate on the unit sphere of R^n;
(2) sup of (A_R(u^alpha)(a)/u^alpha(x)-1)/(n lam^2) over balls B(a,R), |x-a| <= lam R, for the superharmonic functions
    u(y) = (1+|y|^2)^{-(n-2)/2} and u(y) = max(|y|,.02)^{2-n}; the average over B(a,R) is a one-dimensional integral over |y|;
    heuristics for small lam: the sup is alpha/(2(1-alpha)) (+ lower order terms), at R = lam|x|/(1-alpha);
(3) squared inradius of the cross-polytope in normal position."""
import numpy as np
from scipy.special import betainc, betaln, gammaln, hyp2f1
from scipy.integrate import quad
def mean_exp(n, z):
    c = np.exp(gammaln(n/2)-gammaln((n-1)/2))/np.sqrt(np.pi)
    return quad(lambda s: c*(1-s*s)**((n-3)/2)*np.cosh(z*s)*2, 0, 1, limit=400)[0]
w = max(np.log(mean_exp(n, z))/(z*z/(2*n)) for n in (3, 4, 5, 8, 20, 100) for z in (.1, 1., 5., 20.))
print('(1) max of log(int e^{z zeta})/(z^2/2n) = %.6f (must be <= 1)' % w)
N = 2400; S = (np.arange(N)+.5)/N
def logcap(n, c):
    """log of the normalized measure of the cap {zeta >= c}"""
    a, b = (n-1)/2, .5; x = np.minimum(1-c*c, 1); I = betainc(a, b, x)
    with np.errstate(divide='ignore', invalid='ignore'):
        small = a*np.log(x)+b*np.log1p(-x)-np.log(a)-betaln(a, b)+np.log(hyp2f1(a+b, 1, a+1, np.minimum(x, .9)))
        return np.where(c >= 0, np.where(I > 1e-150, np.log(np.maximum(.5*I, 1e-300)), small-np.log(2)), np.log1p(-.5*I))
def avg(n, h, aa, R):
    """average of exp(h(|y|)) over B(a,R), |a| = aa"""
    v = 0.
    if aa > 1e-14:
        lo, hi = abs(aa-R), aa+R; t = lo+(hi-lo)*S; c = np.clip((t*t+aa*aa-R*R)/(2*t*aa), -1, 1)
        v = np.sum(n*np.exp(h(t)+logcap(n, c)+(n-1)*np.log(t/R)))*(hi-lo)/N/R
    if R > aa: t = (R-aa)*S; v += np.sum(n*np.exp(h(t)+(n-1)*np.log(t/R)))*(R-aa)/N/R
    return v
for alpha in (.7, 5/6, .95):
    row = []; err = 0
    for n in (3, 5, 10, 40, 160):
        worst = 0
        for nl2 in (.001, .01, .05):
            lam = np.sqrt(nl2/n)
            for kind in (0, 1):
                for x in (.3, 1., 3., 10.):
                    g = (lambda t: -(n-2)/2*np.log1p(t*t)) if kind == 0 else (lambda t: -(n-2)*np.log(np.maximum(t, .02)))
                    h = lambda t: alpha*(g(t)-g(np.float64(x)))
                    for R in np.r_[lam*x/(1-alpha)*np.array([.5, 1., 2.]), x*np.geomspace(.1, 8, 26)]:
                        for s in (1., -1., .5):
                            aa = abs(x-s*lam*R); one = avg(n, lambda t: 0*t, aa, R); q = (avg(n, h, aa, R)/one-1)/nl2
                            assert np.isfinite(q); err = max(err, abs(one-1)); worst = max(worst, q)
        row.append(worst)
    print('(2) alpha=%.3f, n=3,5,10,40,160: sup = %s; alpha/(2(1-alpha)) = %.2f; quadrature error of the volume %.1e' % (alpha, np.round(row, 2), alpha/2/(1-alpha), err))
rng = np.random.default_rng(0)
for n in (3, 10):
    G = rng.exponential(size=(400000, n+1)); y = G[:, :n]/G.sum(1)[:, None]; m2 = (y**2).mean()
    print('(3) cross-polytope n=%d: rho^2 = %.3f, formula %.3f' % (n, 1/n/m2, (n+1)*(n+2)/(2*n)))
