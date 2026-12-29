# Curated by Paata Ivanisvili
"""(A) the single certificate row printed in the paper (n = 23), verified with matrix_verify.q_check (rigorous).
(B) Monte Carlo attack on the spectral restrictions (7.4) [entropy], (7.6) [dispersion], (7.8) [quantile] of Section 7:
T = cube, cross-polytope, ball, product of balls in covariance position, group label I_1 a function of the direction only (several adversarial choices)."""
import numpy as np
from math import log, exp
from matrix_verify import *
r = dict(n=23, near=False, di='0', do='.004', beta='.0813', w0='.94854760', R='1.07460484', l='.009',
         q=[dict(p='.94854760', pp='1', x=['.052356845', '-1.064588046', '.729980418', '.607548589'])])
import sys
print("(A) printed row, n=23, 0<=1-gamma<=.004: certified,", row_check(r, check_eps(23))); sys.stdout.flush()
rng = np.random.default_rng(11)
def cubes(n, N): return rng.uniform(-1, 1, (N, n))*3**.5
def cross(n, N):
    g = rng.exponential(1, (N, n+1)); y = g[:, :n]/g.sum(1)[:, None]*rng.choice([-1, 1], (N, n)); return y*((n+1)*(n+2)/2)**.5
def ball(n, N): g = rng.normal(size=(N, n)); return g/np.linalg.norm(g, axis=1)[:, None]*rng.uniform(size=N)[:, None]**(1/n)*(n+2)**.5
def prod(n, N): m = n//2; return np.hstack([ball(m, N), ball(n-m, N)])
def f(t): return t-1+exp(-t)
def H(q): return 0. if q in (0, 1) else -q*log(q)-(1-q)*log(1-q)
worst = {'(7.4)': -9, '(7.6)': -9, '(7.8)': -9}
for n in (23, 57):
    L0 = 8*(n+1)/((n+2)*(n+3)); D0 = (4*n+2)/((n+2)*(n+3)); rho = (n+2)**2/(n*(n+4)); C = 1-(rho*(1+D0)-1)/(rho*L0)
    for nm, S in (('cube', cubes), ('cross', cross), ('ball', ball), ('product', prod)):
        Y = S(n, 40000); dr = Y/np.linalg.norm(Y, axis=1)[:, None]
        for lab in ('few', 'half', 'one', 'quartic'):
            for qt in (.05, .5, .9):
                s = {'few': (dr[:, :3]**2).sum(1), 'half': (dr[:, :n//2]**2).sum(1), 'one': dr[:, 0]**2, 'quartic': (dr**4).sum(1)}[lab]
                I = s <= np.quantile(s, qt); q = I.mean(); x = (Y[I]**2).sum(0)/len(Y); m = x.mean()   # G is diagonal by symmetry
                K = q*np.log(q/x)+(1-q)*np.log((1-q)/(1-x)); a = np.maximum(K-.37868, 0).mean()-2*H(q)/n
                b = ((x-m)**2).mean()-L0*(q*(1-q)-(m-q)**2/D0); worst['(7.4)'] = max(worst['(7.4)'], a); worst['(7.6)'] = max(worst['(7.6)'], b)
                best = None
                for t in np.linspace(-log(q)+1e-6, 6, 200):
                    if f(t) < (1-q)*t and (t-2+(t+2)*exp(-t))/f(t) <= 1+q*log(q)/(1-q):
                        e = (1-q)**2*((t*t-2*f(t))/f(t)**2-1); best = e if best is None else min(best, e)
                if best is not None:
                    for u in (.05, .13, .25, .4): worst['(7.8)'] = max(worst['(7.8)'], (np.maximum(q+C*u-x, 0)**2).mean()-rho*L0*best-C*u*u)
print("(B) largest value of (left - right) over all tests (must be <= 0 up to sampling error ~1e-3):", {k: float('%.4f' % v) for k, v in worst.items()})
