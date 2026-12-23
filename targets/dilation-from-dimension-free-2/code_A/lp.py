# Curated by Paata Ivanisvili
# Evidence for constructor_A.md, section 8, item (1). K=(0,1), D=(0,u), gap (u,1). Find beta in [0,1] on the gap with
#   int_u^z beta e^{sr} dr <= P(z)-P(u)^d P(z)^(1-d),  P(x)=int_0^x e^{sr}dr,  for z in (u,1], s in R   [= (3.1) for log-affine measures on (0,z)]
# and maximize int beta. Theorem 1 predicts 1-u^d. The sharp inequality (1.3) for n=1 would give d(1-u).
# The right side is computed as P(z)(1-(1-g/P(z))^d), g=int_u^z e^{sr}dr, with expm1 and log1p. (The plain difference loses all digits
# for steep negative s and large u; an earlier version of this script failed there.)
import numpy as np
from scipy.optimize import linprog
from scipy.special import roots_jacobi, betainc

def seg(a, b, s):
    """returns (int_a^b e^{s(r-z0)} dr, s*z0), where z0 = b for s > 0 and z0 = a for s < 0"""
    if abs(s) < 1e-9: return b-a, 0.0
    return -np.expm1(-abs(s)*(b-a))/abs(s), s*(b if s > 0 else a)

def system(d, u, n=120):
    e = np.linspace(u, 1, n+1); rows = []; rhs = []
    S = np.concatenate((-np.geomspace(.2, 150, 26), [0], np.geomspace(.2, 150, 26)))
    for s in S:
        for k in range(4, n+1, 4):
            z = e[k]; g, eg = seg(u, z, s); P, eP = seg(0, z, s)
            w = np.zeros(n)
            for i in range(k):
                c, ec = seg(e[i], e[i+1], s); w[i] = c*np.exp(ec-eg)/g            # weights relative to g, sum = 1
            q = g/P*np.exp(eg-eP)                                                  # g/P(z) in (0,1)
            rows.append(w); rhs.append(-np.expm1(d*np.log1p(-q))/q if q < 1 else 1.0)   # (1-(1-q)^d)/q
    A = np.array(rows); A[A < 1e-14] = 0
    return e, A, np.array(rhs)

def extremal(e, d, u):
    """cell averages of beta = 1-alpha_d, alpha_d(r) = u^d E[1/X; X>r], X = Tu+1-T; int_a^b alpha dr = u^d E[(min(X,b)-a)_+/X]"""
    m = 200000; p = (np.arange(m)+.5)/m
    from scipy.stats import beta as Be
    X = 1-(1-u)*Be.ppf(p, d, 1-d); al = np.array([u**d*np.mean(np.clip(np.minimum(X, b)-a, 0, None)/X) for a, b in zip(e[:-1], e[1:])])
    return 1-al/np.diff(e)

for d in (.3, .5, .7):
    for u in (.05, .2, .5, .8):
        e, A, b = system(d, u); h = np.diff(e)
        r = linprog(-h/h.sum(), A_ub=A, b_ub=b, bounds=[(0, 1)]*len(h), method='highs')
        val = h@r.x if r.status == 0 else float('nan')
        be = extremal(e, d, u)
        print("delta=%.1f |D|=%.2f: status %d, max|B| = %.5f, violation of the solution %.1e | predicted 1-|D|^d = %.5f | extremal density: |B| = %.5f, largest violation %.1e | (1.3), n=1: %.5f"
              % (d, u, r.status, val, (A@r.x-b).max() if r.status == 0 else np.nan, 1-u**d, h@be, (A@be-b).max(), d*(1-u)), flush=True)
