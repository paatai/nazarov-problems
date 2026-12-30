# Curated by Paata Ivanisvili
# Numerical checks of Proposition 13.18 (rotated map on the disc), Remark 13.16(b) (Borel set) and Remark 13.19 (flat pair).
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
rng = np.random.default_rng(5)
print('--- 13.18: LP over radial densities beta(rho), rho=|w|^2 in (s^2,1); constraints on initial pieces of [x,T_eta x], |x|=r0')
def lp(s, delta, eta, N=400, nr=25, nt=200):
    vp = lambda t: abs((1-t)*s+t*np.exp(1j*eta))**2
    cells = np.linspace(s*s, 1, N+1)
    # inverse of vp on [0,1]
    a = abs(np.exp(1j*eta)-s)**2; b = 2*s*(np.cos(eta)-s)
    inv = lambda y: (-b+np.sqrt(np.maximum(b*b+4*a*(y-s*s), 0)))/(2*a)
    rows = []; rhs = []
    for r0 in np.linspace(s*0.05, s, nr):
        f = (r0/s)**2
        # time spent in the cell [cells_i, cells_{i+1}] : vp(t) in cells/f
        tt = np.clip(np.where(cells/f <= s*s, 0, np.where(cells/f >= 1, 1, inv(np.clip(cells/f, s*s, 1)))), 0, 1)
        for T in np.linspace(0, 1, nt+1)[1:]:
            occ = np.diff(np.minimum(tt, T)); rows.append(occ); rhs.append(delta*T)
    res = linprog(-np.diff(cells), A_ub=np.array(rows), b_ub=np.array(rhs), bounds=(0, 1), method='highs')
    return -res.fun
for s, delta, eta in ((0.5, 0.5, 0.3), (0.8, 0.3, 0.2), (0.3, 0.7, 0.9)):
    v = abs(delta*s+(1-delta)*np.exp(1j*eta))**2
    print('s=%.1f delta=%.1f eta=%.1f  1-LP=%.5f  formula=%.5f  phi-2d(1-d)s(1-cos)=%.5f' % (s, delta, eta, 1-lp(s, delta, eta), v,
          (delta*s+1-delta)**2-2*delta*(1-delta)*s*(1-np.cos(eta))))
print('--- 13.16(b): worst value of mes(B cap [x,z])/|x-z| - delta over |x|<=s, s<r<=|x|/s')
w = -1
for _ in range(200000):
    s, d = rng.uniform(0.01, .99, 2); t0 = max(s, 1-d*(1+s))
    ax = rng.uniform(s*s, s); r = rng.uniform(s, ax/s)
    w = max(w, max(r-t0, 0)/(ax+r)-d)
    assert t0 < 1-d*(1-s)
print('max = %.3e (must be <= 0)' % w)
print('--- 13.19: injectivity, monotonicity of g in lambda, value of the superposition')
for a, d, fac in ((0.7, 0.3, .99), (3.0, 0.8, .99), (0.1, 0.5, .99)):
    e = fac*a/(2*(1+a)); lam = np.linspace(0, 1, 2001); v = np.linspace(-1, 1, 801)[:, None]
    g1 = a*np.exp(-d*a); tau = lam-1+d
    g = g1*np.exp(a*tau)*(1+tau*e*(-2*v))
    y = v+tau*e*(1-v**2)
    ok = np.all(np.diff(g, axis=1) > 0) and np.all(np.diff(y, axis=0) > 0) and np.all(np.abs(y) <= 1+1e-12)
    rest = np.trapezoid(np.trapezoid(.5*np.maximum(g-g1, 0), lam, axis=1), v[:, 0]); val = rest+d*g1
    print('a=%.1f delta=%.1f eps=%.4f  ok=%s value=%.6f  1-exp(-delta a)=%.6f' % (a, d, e, ok, val, 1-np.exp(-d*a)))
