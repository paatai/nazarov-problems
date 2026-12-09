"""Exact evaluation (closed-form formulas, 30-digit arithmetic) of the optimal variable-time (VT) bound in the example of §5.3:
mu with density proportional to exp(-lam x) on (0,1), kappa = 0, B = four intervals, core C = [0,x0] (right boundary gap).
Optimal tau (pointwise minimal admissible): a step function, constant until Z = (1-tau)T + tau x reaches the right end r of a
B-interval (Z decreases as x decreases), then tau jumps so that Z = l (left end).  Bound = sum_j mu_C(step_j) s^{tau_j}."""
import mpmath as mp
import numpy as np
mp.mp.dps = 30
lam = mp.mpf('3.835734831176888') * mp.mpf('1.2010911045230035')
delta = mp.mpf('0.24551885394125328')
Bm = [(0.17100484, 0.20540484), (0.53220000, 0.59360000), (0.71150000, 0.74940000), (0.82600000, 0.87510000)]
from configs import config
mu, Bc, d2, k2, info = config(0, 19, ngrid=1001)
Bm = [(mp.mpf(repr(float(l))), mp.mpf(repr(float(r)))) for (l, r) in Bc]
assert abs(float(delta) - d2) < 1e-15
F = lambda x: (1 - mp.e**(-lam * x)) / (1 - mp.e**(-lam))
Finv = lambda u: -mp.log(1 - u * (1 - mp.e**(-lam))) / lam
# core: x in [0,x0] iff |B cap (x,y)| <= delta (y-x) for all y; binding at right ends r_j
cum = mp.mpf(0); x0 = mp.mpf(1)
for (l, r) in Bm:
    cum += r - l; x0 = min(x0, r - cum / delta)
s = F(x0)
T = lambda x: Finv(F(x) / s)
# sanity: core is exactly [0,x0] -- check the delta-property on a fine grid just right of x0 fails and holds on [0,x0]
def ok(x):
    # |B cap (x,y)| - delta (y-x) maximized at y = right ends > x, and |B cap (w,x)| - delta(x-w) at w = left ends < x
    worst = -1
    for j, (l, r) in enumerate(Bm):
        if r > x:
            Bxy = sum(max(0, min(rr, r) - max(ll, x)) for (ll, rr) in Bm)
            worst = max(worst, Bxy - delta * (r - x))
        if l < x:
            Bwx = sum(max(0, min(rr, x) - max(ll, l)) for (ll, rr) in Bm)
            worst = max(worst, Bwx - delta * (x - l))
    return worst <= 0
grid = np.linspace(0, 1, 20001)
core_pts = [g for g in grid if ok(mp.mpf(g))]
print('x0 =', mp.nstr(x0, 12), ' grid core range:', min(core_pts), max(core_pts), ' n=', len(core_pts), ' expected n=', int(float(x0) * 20000) + 1)
print('s =', mp.nstr(s, 15), ' phi(s) = s^delta =', mp.nstr(s**delta, 15), ' mu(A) =', mp.nstr(1 - sum(F(r) - F(l) for (l, r) in Bm), 15))
# greedy, right to left
tau = mp.mpf(0); xr = x0; bound = mp.mpf(0); steps = []
for (l, r) in reversed(Bm):
    Z = lambda x: (1 - tau) * T(x) + tau * x
    # find x in (0, xr) with Z(x) = r (Z increasing in x)
    if Z(xr) <= r:   # already below this interval
        if Z(xr) > l:
            raise RuntimeError('Z inside B')
        continue
    xj = mp.findroot(lambda x: Z(x) - r, (mp.mpf('1e-30'), xr), solver='bisect' if False else 'anderson')
    bound += (F(xr) - F(xj)) / s * s**tau
    steps.append((mp.nstr(xj, 10), mp.nstr(tau, 10)))
    tau = (T(xj) - l) / (T(xj) - xj)
    xr = xj
bound += F(xr) / s * s**tau
steps.append(('0', mp.nstr(tau, 10)))
print('steps (left end of step, tau on step):', steps)
print('optimal VT bound =', mp.nstr(bound, 15), ' vs phi(s) =', mp.nstr(s**delta, 15), ' deficit =', mp.nstr(s**delta - bound, 6))
