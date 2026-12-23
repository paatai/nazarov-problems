# Curated by Paata Ivanisvili
# Paper audit 3: test of the approximation in optional_2_polynomials.diff: u - theta <= v <= u outside D(a,s), v = (1/n) log|P|.
import numpy as np
from scipy.optimize import brentq
def setup(eps, d):
    f = lambda a: (lambda m: np.exp(-d/m)*(1-a*a)/(1-np.exp(-2*d/m)*a*a))((1-a)/(1+a)) - eps
    return brentq(f, 0, 1-1e-9)
for eps, d, c in [(.05,.5,.5),(.01,.5,.4),(.1,1.,.3),(.02,.2,.6)]:
    a = setup(eps, d); m = (1-a)/(1+a); capA = lambda t: np.exp(-t/m)*(1-a*a)/(1-np.exp(-2*t/m)*a*a)
    th = c*d*.05
    while capA(c*d-th) > 2*capA(c*d): th /= 2
    s = eps/6*(1-a)/(1-a+eps)
    ang = np.linspace(-np.pi, np.pi, 400001); dens = 1-m*(1-a*a)/np.abs(np.exp(1j*ang)-a)**2; F = np.r_[0, np.cumsum((dens[1:]+dens[:-1])/2)*np.diff(ang)/(2*np.pi)]
    ok = False
    for tau in (.02, .01, .005, .002):
        for n in (500, 2000, 8000):
            j = int(m*n); N = n-j; xi = (1+tau)*np.exp(1j*np.interp((np.arange(N)+.5)/N*F[-1], F, ang))
            R = np.r_[np.linspace(0, 1, 60), 1-np.geomspace(1e-4, .3, 25), 1.]; z = (R[:, None]*np.exp(1j*np.r_[np.linspace(-np.pi, np.pi, 241), np.linspace(-.2, .2, 101)])[None]).ravel(); z = np.r_[z, a+s*np.exp(1j*np.linspace(0, 6.3, 200))]; z = z[np.abs(z-a) >= s*(1-1e-9)]
            v = j/n*np.log(np.abs(z-a)) + np.array([np.log(np.abs(q-xi)).sum() for q in z])/n - th/2; u = m*np.log(np.abs(z-a)) - m*np.log(np.abs(1-a*z))
            if (v-u).max() <= 0 and (v-u).min() >= -th: ok = True; break
        if ok: break
    print('eps %.2f delta %.1f c %.1f: a %.4f m %.4f theta %.4f s %.4f; sandwich reached: %s with tau %.3f, n = %d; range of v-u: %.4f %.4f' % (eps, d, c, a, m, th, s, ok, tau, n, (v-u).min(), (v-u).max()))
