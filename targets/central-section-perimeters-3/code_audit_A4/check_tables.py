# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md / PLANAR_INTERFACE.md: (1) existence of the extremal in 6.2 and the closed form a(S) <= lam*pi - 2 rho0 ln Sigma; (2) new table of L against explicit curves;
# (3) the a priori bound (1.4) of constructor_A2.md; (4) (6.1) at the ends.
import numpy as np, os, re
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from upper import U, bound, exists, MU, MS
from search_lower import beta
here = os.path.dirname(os.path.abspath(__file__))
def Sigma(l, x): return l * quad(lambda m: np.exp(l * np.sin(m)) * np.sin(m), 0, np.pi, epsabs=1e-13)[0] + 2 * quad(lambda t: np.sinh(l * t / np.sqrt(1 + t * t)), 0, abs(x), epsabs=1e-13)[0]
def A(l, x): return abs(x) * np.exp(l * abs(x) / np.sqrt(1 + x * x))
def UT(r0, x):
    f = lambda l: l * np.pi - 2 * r0 * np.log(Sigma(l, x)); R = minimize_scalar(f, bounds=(.2, 4), method='bounded', options=dict(xatol=1e-9)); return R.fun, R.x, Sigma(R.x, x) - 2 * A(R.x, x)
print('(1) closed form against the minimum of the two-parameter bound of 6.2 (own code); Sigma-2A>0 means that the extremal exists')
mx = 0; mg = 9
for r0 in (.5601, .63, .7, .8, .9, 1., 1.1, 1.15, 1.19, MS):
    for x in np.linspace(0, np.sqrt(r0 ** 2 / MU ** 2 - 1), 7):
        u, l, g = UT(r0, x); v = U(r0, x); mg = min(mg, g); 
        if np.isfinite(v): mx = max(mx, abs(u - v))
print('   largest difference %.1e; smallest Sigma-2A at the optimal lambda, over the whole region |x|<=sqrt(rho0^2/0.56^2-1): %.3f' % (mx, mg))
L = [l.split() for l in open(os.path.join(here, '../code_A4/planar_tables.txt')) if l[0] != '#']; t = np.array(L[0], float); B = np.array(L[1:], float); rn, LT, UTb = B[:, 0], B[:, 1], B[:, 2:]
d = np.array([[UTb[i, j] - UT(rn[i], np.sqrt(t[j]))[0] for j in range(len(t))] for i in range(len(rn))]); print('   U_table - exact minimum of the bound at the nodes: min %.4f max %.4f (safety in PLANAR_INTERFACE: +0.01)' % (d.min(), d.max()))
print('(2) explicit curves (search_lower.py) against L = L_table - 0.02 of PLANAR_INTERFACE; first with mu_*=0.56, then with mu_*=0.63 (the class of PLANAR_INTERFACE)')
for fn in ('/tmp/searchL.txt', '/tmp/searchL2.txt', '/tmp/searchL63a.txt', '/tmp/searchL63b.txt'):
    print('  ', 'mu_* = 0.63' if '63' in fn else 'mu_* = 0.56')
    if not os.path.exists(fn): continue
    for ln in open(fn):
        m = re.match(r'rho0 (\S+)\s+smallest a\(S\) found (\S+)', ln)
        if m and float(m[1]) >= .63 and m[2] != 'inf': r, a = float(m[1]), float(m[2]); q = np.interp(r, rn, LT) - .02; print('   rho0 %.3f  a(S) found %.4f  L %.4f  room %.4f%s' % (r, a, q, a - q, '   VIOLATION' if a < q else ''))
print('(3) (1.4) of constructor_A2: largest half perimeter of {|s|<=.56, |a-cs|<=1, a^2+s^2<=M^2} over c>=0')
def halfper(c, mu=.56):
    th = np.linspace(0, 2 * np.pi, 200001); C, S = np.cos(th), np.sin(th); r = np.minimum(MS, np.minimum(mu / np.maximum(abs(S), 1e-15), 1 / np.maximum(abs(C - c * S), 1e-15))); P = np.c_[r * C, r * S]; return np.hypot(*np.diff(P, axis=0).T).sum() / 2
v = [(halfper(c), c) for c in np.linspace(0, 6, 601)]; print('   %.5f at c = %.2f, pi = %.5f' % (*max(v), np.pi), '; for mu = 0.57: %.5f' % max(halfper(c, .57) for c in np.linspace(0, 3, 121)))
print('(4) beta(1.1), beta(1.15), beta(1.2), beta(M_*):', [round(beta(x), 4) for x in (1.1, 1.15, 1.2, MS)])
