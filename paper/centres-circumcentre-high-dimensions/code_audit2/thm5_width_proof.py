# Curated by Paata Ivanisvili
# Own second proof of h_{1,d} = c_d/2 (report, Section 3): l(y) = length of {F >= y} is concave on [0,h], l(0) = 2, l(y) <= 2 sqrt(1-y^2).
# (1) h > eta: int_0^eta (y-g) y^{d-2} l dy <= 2 int_0^eta (y-g) y^{d-2} dy = -2 eta^d/((d-1)d(d+1)), because (l(y)-2)/y does not increase
#     and int_0^eta (y-g) y^{d-1} dy = 0.   (2) h <= eta: int_0^h (y-g) y^{d-2} l dy <= 0, because l(y)/y does not increase.
# Test of both inequalities for random concave l; then the same relaxation for m = 2 (V(tau)^{1/2} concave, V(0) = |W_2|,
# V <= |{q_2 >= tau^2}|): value of the best "chord + full section" function, compared with c_4/2 = .34482.
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
def cd(d):
    f = lambda g: quad(lambda t: (t-g)*t**(d-2)*np.sqrt(1-t*t), (d+1)*g/d, 1, epsabs=1e-13)[0]-((d+1)*g/d)**d/((d-1)*d*(d+1))
    return brentq(f, .2, d/(d+1)-1e-9)
rng = np.random.default_rng(0); w1 = w2 = -9; tot = -9
for d in (2, 3, 4, 7, 12):
    g = cd(d); eta = (d+1)*g/d
    for _ in range(3000):
        h = rng.uniform(.05, 1); y = np.linspace(0, h, 4001); k = rng.integers(1, 6)
        l = np.minimum.reduce([2+rng.normal()*2*y]+[2*rng.uniform(1, 2)+rng.normal()*3*y for _ in range(k)]+[2*np.sqrt(np.maximum(1-y*y, 0))])
        if l.min() < 0: y = y[:max(5, int(np.argmax(l < 0)))]; l = l[:len(y)]; h = y[-1]
        z = (y-g)*y**(d-2); I = lambda s: np.trapezoid((z*l)[s], y[s])
        tot = max(tot, I(slice(None)))
        if h > eta: s = y <= eta; w1 = max(w1, I(s)+2*eta**d/((d-1)*d*(d+1)))
        else: w2 = max(w2, I(slice(None)))
print('largest value of (1) lhs-rhs: %.1e, of (2): %.1e, of J(F): %.1e (all must be <= 0 up to the grid error)' % (w1, w2, tot))
# m = 2: triangle inscribed in the unit circle; section at height t (T = t/D, D = sqrt 3): {x in P : |x|^2 <= 1-t^2}
def area(rho):                                              # area of disc(rho) n triangle (inradius 1/2)
    if rho <= .5: return np.pi*rho*rho
    a = np.arccos(.5/rho); return np.pi*rho*rho-3*rho*rho*(a-np.sin(a)*np.cos(a))
P = 3*np.sqrt(3)/4
for d in (4, 5, 6):
    k = d-2; t = np.linspace(0, 1, 6001); rp = np.sqrt([area(np.sqrt(1-x*x)) for x in t]); best = (0, 0)
    for i in range(1500, 6000, 10):
        r = np.where(t < t[i], np.sqrt(P)+(rp[i]-np.sqrt(P))*t/t[i], rp); V = r*r
        best = max(best, (np.trapezoid(t**k*V, t)/np.trapezoid(t**(k-1)*V, t)/np.sqrt(3), t[i]))
    print('m = 2, d = %d: value of the relaxation %.5f (cut at %.3f), c_d/2 = %.5f' % (d, *best, cd(d)/2))
