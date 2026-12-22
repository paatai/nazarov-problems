# Curated by Paata Ivanisvili
"""Hostile audit A5, test 1 (Section 2 of constructor_A5.md): law of u = log|(1-lam/4)e + U/4| in dimension n, z(a) = E exp((a-(n-2))u), beta, and the three inequalities for L psi."""
import numpy as np
from scipy.special import betainc
from scipy.optimize import brentq
def law(n, lam, N=4000):
    c, r = 1-lam/4, .25; t = c-r+2*r*(np.arange(N)+.5)/N
    x = (t*t+c*c-r*r)/(2*t*c); x = np.clip(x, -1, 1)                       # part of the sphere |y|=t inside B(c e, r)
    fr = np.where(x >= 0, .5*betainc((n-1)/2, .5, 1-x*x), 1-.5*betainc((n-1)/2, .5, 1-x*x))
    w = n*t**(n-1)/r**n*fr*2*r/N; return np.log(t), w/w.sum(), w.sum()
for n in (3, 4, 5, 6, 8, 12):
    a1 = (n-2)/2; out = []; lam0 = None
    u0, w0, _ = law(n, 0.); c0 = 1-np.sum(w0*np.exp((a1-(n-2))*u0))
    f = lambda l: 1-np.sum(law(n, l)[1]*np.exp((a1-(n-2))*law(n, l)[0]))
    lam_max = brentq(f, 0, 1) if f(1.) < 0 else 1.; lam0 = lam_max/2
    worst1 = worst2 = -9
    for lam in (0., .05*lam0, .3*lam0, lam0):
        u, w, m = law(n, lam); z = lambda a: np.sum(w*np.exp((a-(n-2))*u))
        kap = (1-lam/4)**(2-n)-1; assert abs(z(0)-1-kap) < 2e-6 and abs(z(n-2)-1) < 1e-9 and u.min() > -1 and u.max() < 1
        b = brentq(lambda a: z(a)-1, 0, a1) if lam > 0 else 0.
        out.append(b/lam if lam > 0 else 0)
        for T in (2., 3., 10., 40.):
            psi = lambda t: np.where((t > 0) & (t < T), np.exp(-b*t)-np.exp(-a1*t), 0.)
            t = np.linspace(-1.5, T+1.5, 1201); L = psi(t)-np.array([np.sum(w*np.exp(-(n-2)*u)*psi(s-u)) for s in t])
            A = (t > 0) & (t < T-1); worst1 = max(worst1, (L[A]+(1-z(a1))*np.exp(-a1*t[A])).max())      # must be <= 0
            D = (t >= T-1) & (t < T); E = (t <= 0) | (t >= T)
            worst2 = max(worst2, (L[D]-np.exp(-b*t[D])).max(), L[E].max())                                   # must be <= 0
    print('n=%2d: 1-z(a1) at lambda=0: %.5f; =0 at lambda=%.4f; beta/lambda for three lambda: %s; max of (L psi - bound): %.1e, %.1e' % (n, c0, lam_max, np.round(out[1:], 2), worst1, worst2))
