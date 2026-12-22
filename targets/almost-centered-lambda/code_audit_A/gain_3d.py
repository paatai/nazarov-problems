# Curated by Paata Ivanisvili
# Audit A of constructor_A.md (N029 (b)), n = 3, Euclidean balls: pointwise and L^p gain of M_lambda for radial f.
# For radial f in R^3 the average over B(a,r), |a| = d, is (3/(4 d r^3)) int_{|d-r|}^{d+r} s f(s) (r^2-(s-d)^2) ds  (+ the full balls |s| <= r-d if r > d),
# since |{w in B(a,r): |w| = s}| = pi s (r^2-(s-d)^2)/d for |d-r| <= s <= d+r.  All integrals by antiderivatives on fine tables (exact up to interpolation).
import numpy as np
class Rad:
    def __init__(self, f, smax=1e7, n=400001):
        self.f = f; u = np.linspace(np.log(1e-6), np.log(smax), n); s = np.exp(u); s = np.concatenate([[0], s]); self.s = s
        g = lambda k: self._cum(s, k)
        self.I = [g(k) for k in (1, 2, 3)]                 # antiderivatives of s f, s^2 f, s^3 f
    def _cum(self, s, k):
        a, b = s[:-1], s[1:]; m = (a+b)/2; h = b-a; z = h*np.sqrt(.6)/2; F = lambda t: t**k*self.f(t)
        return np.concatenate([[0], np.cumsum(h*(5*F(m-z)+8*F(m)+5*F(m+z))/18)])
    def J(self, k, t): return np.interp(t, self.s, self.I[k-1])
    def avg(self, d, r):
        d = np.maximum(d, 1e-9); lo, hi = np.abs(d-r), d+r
        D = [self.J(k, hi)-self.J(k, lo) for k in (1, 2, 3)]
        v = np.pi/d*((r*r-d*d)*D[0]+2*d*D[1]-D[2])          # int pi s f (r^2-(s-d)^2)/d ds
        v = v+np.where(r > d, 4*np.pi*self.J(2, np.maximum(r-d, 0)), 0)
        return v/(4*np.pi/3*r**3)
    def M(self, x, lam, rel=None):
        """sup over r of the average over B((|x|-lam r)_+ e, r): for radially decreasing f the best centre is the one closest to 0"""
        if rel is None: rel = np.concatenate([np.logspace(-5, 1.7, 700)])
        out = self.f(x).copy(); best = np.zeros_like(x)
        for q in rel:
            r = q*(1+x); v = self.avg(np.maximum(x-lam*r, 0), r); i = v > out; out = np.where(i, v, out); best = np.where(i, q, best)
        return out, best
def Lp(rad, F, x, p):
    w = 4*np.pi*x**2; return np.trapezoid(w*F**p, x)
if __name__ == '__main__':
    one = Rad(lambda s: np.ones_like(s)); print('check f=1:', one.avg(np.array([.5, 2., 7.]), np.array([1., 1., 9.])))
    newt = Rad(lambda s: 1/np.maximum(s, 1.0)); print('check min(1,1/|x|) at d=5, r=3 (harmonic there): %.10f (exact 0.2)' % newt.avg(np.array([5.]), np.array([3.]))[0])
    x = np.concatenate([np.linspace(0, 6, 121), np.logspace(np.log10(6.1), 4, 80)])
    print('\nf=(1+|x|^2)^(-alpha/2): sup_x (M f/f-1)/lambda^2, the maximizing r/(1+|x|) there, and ((||M f||_p^p/||f||_p^p)-1)/lambda^2 for p=1.2*3/alpha')
    for al in (.3, .6, .9):
        R = Rad(lambda s: (1+s*s)**(-al/2)); p = 1.2*3/al; X = np.logspace(-3, 5, 1200)
        for lam in (.3, .1, .03, .01, .003):
            m, b = R.M(x, lam); g = m/R.f(x)-1; i = np.argmax(g); mm, _ = R.M(X, lam, np.logspace(-5, 1.7, 400))
            print(f'alpha={al} lambda={lam}: sup gain/lambda^2={g[i]/lam**2:8.3f} at |x|={x[i]:.2f}, r/(1+|x|)={b[i]:.4f}; L^p gain/lambda^2 (p={p:.1f}) = {(Lp(R, mm, X, p)/Lp(R, R.f(X), X, p)-1)/lam**2:.3f}; far away |x|=1e4: {g[-1]/lam**2:.3f}')
    print('\nthe old test function min(1,1/|x|), p=6: L^p gain/lambda and /lambda^2 (first order does not vanish)')
    X = np.logspace(-3, 5, 1200)
    for lam in (.1, .03, .01, .003):
        mm, _ = newt.M(X, lam, np.logspace(-5, 1.7, 400)); e = Lp(newt, mm, X, 6.)/Lp(newt, newt.f(X), X, 6.)-1; print(f'lambda={lam}: {e/lam:.3f}  {e/lam**2:.2f}')
