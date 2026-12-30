# Curated by Paata Ivanisvili
"""Own values (floating point) of (N/(N+1)) max_c int T_c^(N+1)/int T_c^N, N = d-m, for the bodies of Corollary 4, with 5-6 correct digits.
Reduction: by symmetry w_0 = s is the smallest coordinate, w_j = s+(1-(m+1)s)u_j with u uniform on the (m-1)-simplex, volume element ~ (1-(m+1)s)^(m-1) ds du, and q_m depends only on s and b = |u|^2."""
import numpy as np
from scipy.stats import qmc
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import quad
def cd(d): f = lambda g: quad(lambda t: (t-g)*t**(d-2)*np.sqrt(1-t*t), (d+1)/d*g, 1)[0]-((d+1)/d*g)**d/((d-1)*d*(d+1)); return brentq(f, .2, d/(d+1)-1e-6)
gx, gw = np.polynomial.legendre.leggauss(60); gx = (gx+1)/2; gw = gw/2
def setup(m, M=1<<14):
    U = np.sort(qmc.Sobol(m-1, seed=1).random(M), axis=1); u = np.diff(np.c_[np.zeros(M), U, np.ones(M)], axis=1); return (u**2).sum(1)
def ratio(m, N, c, b):
    # for given b the function T_c^2 = min(q, s^2/c^2): one switch point s*(b) (q-s^2/c^2 is decreasing in s along the ray u = const only after q >= s^2/c^2 fails), so split the s-interval there
    S = 1/(m+1.); q = lambda s, b: np.maximum(0, (1-(m+1)*s*s-2*s*(1-(m+1)*s)-(1-(m+1)*s)**2*b)/2)
    lo = np.zeros(len(b)); hi = np.full(len(b), S)
    if c > 0:
        for _ in range(50): mid = (lo+hi)/2; big = q(mid, b) > (mid/c)**2; lo = np.where(big, mid, lo); hi = np.where(big, hi, mid)
        st = lo
    else: st = np.zeros(len(b))
    num = den = 0.
    for x, w in zip(gx, gw):
        for a, l in ((np.zeros(len(b)), st), (st, S-st)):
            s = a+l*x; T = np.sqrt(q(s, b)); T = np.minimum(T, s/c) if c > 0 else T; J = w*l*(1-(m+1)*s)**(m-1); num += (J*T**(N+1)).sum(); den += (J*T**N).sum()
    return N/(N+1)*num/den
B = {m: setup(m) for m in range(2, 9)}
print("check T_0 (N=2, m=2): %.6f"%ratio(2, 2, 0., B[2]), flush=True)
for d in range(4, 17):
    row = []
    for m in range(2, min(9, d)):
        if abs(m-(d-1)/2) > 2.1: continue
        r = minimize_scalar(lambda c: -ratio(m, d-m, c, B[m]), bounds=(1e-3, 1.5), method="bounded", options=dict(xatol=1e-4)); row.append((m, -r.fun, r.x))
    k = max(row, key=lambda t: t[1]); print("d=%2d: c_d/2 = %.5f; "%(d, cd(d)/2)+", ".join("m=%d: %.5f (c=%.3f)"%t for t in row)+"; best m = %d; floor((d-1)/2) = %d; upper bound (c): %.5f"%(k[0], (d-1)//2, max((d-m)/(d-m+1)*np.sqrt(m/(2*(m+1))) for m in range(1, d))), flush=True)
for d in (100, 1000, 10000): f = lambda e: max((d-m)/(d-m+1)*np.sqrt(m/(2*(m+e))) for m in range(1, d)); print("d = %d: d(1-sqrt2 max_m bound): (b) %.4f, (c) %.4f"%(d, d*(1-np.sqrt(2)*f(2)), d*(1-np.sqrt(2)*f(1))))
