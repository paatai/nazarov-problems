# Curated by Paata Ivanisvili
# Audit A of constructor_A.md (N029 (b)), n = 3, Euclidean balls: pointwise and L^p gain of M_lambda for radial decreasing f.
# Averages over B(a,r), |a| = d.  Smooth f: A_r f(a) = (3/2) int_0^1 rho^2 int_{-1}^1 f(sqrt(d^2+r^2rho^2+2 d r rho c)) dc d rho by Gauss-Legendre (48 x 48 nodes).
# Piecewise power f: exact antiderivatives in (3/(4 d r^3)) int_{|d-r|}^{d+r} s f(s)(r^2-(s-d)^2) ds + (full balls |s| <= r-d if r > d).
# For radially decreasing f the best centre at given r is the admissible point nearest to the origin.
import numpy as np
xg, wg = np.polynomial.legendre.leggauss(48); rh = (xg+1)/2; RH, CC = np.meshgrid(rh, xg, indexing='ij'); WW = 1.5*np.outer(wg/2*rh**2, wg)
def avg_smooth(f, d, r): return np.tensordot(f(np.sqrt(np.maximum(d[..., None, None]**2+(r[..., None, None]*RH)**2+2*d[..., None, None]*r[..., None, None]*RH*CC, 0))), WW, axes=([-2, -1], [0, 1]))
class Pw:
    """f(s) = s^{-a1} for s < 1 and s^{-a2} for s > 1"""
    def __init__(s, a1, a2): s.a = (a1, a2)
    def f(s, x): return np.where(x < 1, np.maximum(x, 1e-300)**-s.a[0], np.maximum(x, 1e-300)**-s.a[1])
    def J(s, k, t):
        e1, e2 = k+1-s.a[0], k+1-s.a[1]
        return np.where(t < 1, np.minimum(t, 1)**e1/e1, 1/e1+(np.maximum(t, 1)**e2-1)/e2)
    def avg(s, d, r):
        d = np.maximum(d, 1e-7*r); lo, hi = np.abs(d-r), d+r; D = [s.J(k, hi)-s.J(k, lo) for k in (1, 2, 3)]
        v = 3/(4*d*r**3)*((r*r-d*d)*D[0]+2*d*D[1]-D[2]); return v+np.where(r > d, 3/r**3*s.J(2, np.maximum(r-d, 0)), 0)
def ratio(avg, f, x, lam, rels):
    out = np.ones_like(x); best = np.zeros_like(x); fx = f(x)
    for q in rels:
        r = q*np.maximum(x, SC(x)); v = avg(np.maximum(x-lam*r, 0), r)/fx; i = v > out; out = np.where(i, v, out); best = np.where(i, q, best)
    return out, best
SC = lambda x: x
if __name__ == '__main__':
    print('check: A_3 of 1/|x| at distance 5 (harmonic): %.12f' % Pw(1., 1.).avg(np.array([5.]), np.array([3.]))[0], '  f=1: %.12f' % avg_smooth(lambda s: s**0, np.array([2.]), np.array([1.]))[0])
    print('\n(1) f=(1+|x|^2)^(-alpha/2): sup_x(M f/f-1)/lambda^2, |x| and r/(1+|x|^2)^(1/2) there; at |x|=1e4; theory for |x|^(-alpha): 5 alpha/(2(1-alpha))')
    x = np.concatenate([np.linspace(0, 6, 61), np.logspace(np.log10(6.1), 4, 40)])
    for al in (.3, .6, .9):
        f = lambda s: (1+s*s)**(-al/2)
        for lam in (.3, .1, .03, .01, .003):
            SC = lambda x: np.sqrt(1+x*x); rels = np.concatenate([lam*np.logspace(-1.5, np.log10(1.2/lam), 160), np.logspace(np.log10(1.25), 1.5, 25)])
            m, b = ratio(lambda d, r: avg_smooth(f, d, r), f, x, lam, rels); i = np.argmax(m)
            print(f'alpha={al} lambda={lam}: {(m[i]-1)/lam**2:8.3f} at |x|={x[i]:.2f}, r/<x>={b[i]:.4f};  |x|=1e4: {(m[-1]-1)/lam**2:.3f};  theory {5*al/(2*(1-al)):.3f}')
    SC = lambda x: x
    print('\n(2) the old test function min(1,1/|x|), p=6: (||M f||^p/||f||^p-1)/lambda  (the first order does not vanish)')
    X = np.logspace(-2, 5, 1400); P = Pw(0., 1.); u = np.log(X); tr = lambda y: np.sum((y[1:]+y[:-1])/2*np.diff(u))
    for lam in (.1, .03, .01, .003, .001):
        m, _ = ratio(P.avg, P.f, X, lam, np.concatenate([np.logspace(-3, 1, 500), np.logspace(1, 2.5, 60)])); w = X**3*P.f(X)**6; print(f'lambda={lam}: {tr(w*(m**6-1))/tr(w)/lam:.4f}')
    print('\n(3) endpoint p=3: f=|x|^(-1) exp(-h|log|x||), h=c lambda: (||M f||_3^3/||f||_3^3-1)/lambda, and the pointwise gains/lambda for |x|->0 and |x|->infinity')
    for lam in (.1, .03, .01, .003):
        row = []
        for c in (.25, .5, 1., 2., 4., 8.):
            h = c*lam; P = Pw(1-h, 1+h); U = 9.; u = np.linspace(-U, U, 721); X = np.exp(u)                     # for |log|x|| > 9 the ratio is constant up to e^-9-type errors
            m, _ = ratio(P.avg, P.f, X, lam, np.concatenate([np.logspace(-2.5, np.log10(1.2), 260), np.logspace(np.log10(1.21), 2.5, 120)])); w = np.exp(-3*h*np.abs(u)); tail = np.exp(-3*h*U)/(3*h)
            row.append(((tr(w*(m**3-1))+tail*(m[0]**3-1+m[-1]**3-1))/(2/(3*h))/lam, (m[0]-1)/lam, (m[-1]-1)/lam))
        print(f'lambda={lam}: '+'  '.join(f'c={c}: {v[0]:.2f} ({v[1]:.2f}, {v[2]:.2f})' for c, v in zip((.25, .5, 1., 2., 4., 8.), row)))
