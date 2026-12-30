# Curated by Paata Ivanisvili
"""Isoperimetry for EVEN subsets of the sphere (SYSTEM.md 13.2, external fact F7: isoperimetric regions of the real projective space RP^{n-1} are tubes about projective subspaces).
C_k(rho)=sigma{theta: distance to a great k-sphere <=rho}=I_{sin^2 rho}((n-1-k)/2,(k+1)/2), k=0,...,n-2; k=0 is a pair of antipodal caps.
even_range(n) proves: for every volume v with C_0(.8)<=v<=v_1 and every k=1,...,n-2 the tube about a k-sphere of volume v has a boundary measure >= that of the pair of caps of volume v."""
import math, functools
import numpy as np
from flint import arb, fmpq
from scipy.special import betainc, betaincinv

def Ck(n, k, rho):
    return (rho.sin()**2).beta_lower(arb(n-1-k)/2, arb(k+1)/2, regularized=True)
def lnB(n, k):
    a, b = arb(n-1-k)/2, arb(k+1)/2; return a.lgamma()+b.lgamma()-(a+b).lgamma()
def dCk(n, k, rho, lb):
    """derivative of C_k: 2 sin^{n-2-k} cos^k / B"""
    return 2*((n-2-k)*rho.sin().log()+(k*rho.cos().log() if k else 0)-lb).exp()

@ functools.lru_cache(maxsize=None)
def even_range(n, v1s=(22, 20, 18, 15, 12, 10), rho0=.8, dbg=False):
    """largest v_1 of the list (in percent) for which the comparison is proved; 0 if none"""
    lb0 = lnB(n, 0)
    # grid of radii of the pair of caps; the ratio of consecutive boundary measures is about the square root of the margin for k=1 (floats, only a choice of the grid)
    l1 = float(lnB(n, 1).mid()); l0 = float(lb0.mid())
    def margin(x):
        r = math.asin(math.sqrt(betaincinv((n-2)/2, 1., betainc((n-1)/2, .5, math.sin(x)**2)))); return (n-3)*math.log(math.sin(r))+math.log(math.cos(r))-l1-(n-2)*math.log(math.sin(x))+l0
    for v1 in v1s:
        top = math.asin(math.sqrt(betaincinv((n-1)/2, .5, v1/100))); g = [rho0]
        while g[-1] < top: g.append(min(top+1e-9, g[-1]+max(5e-3, .5*margin(g[-1]))*math.tan(g[-1])/(n-2)))
        V = [Ck(n, 0, arb(x)) for x in g]; B = [dCk(n, 0, arb(x), lb0) for x in g]; assert bool(V[-1] >= arb(v1)/100) and g[-1] < 1.57 and all(x < y for x, y in zip(g, g[1:]))
        Vf = np.array([float(x.mid()) for x in V]); Bf = np.array([float(x.mid()) for x in B]); ok = True
        for k in range(1, n-1):
            lb = lnB(n, k); a, b = (n-1-k)/2, (k+1)/2; lf = float(lb.mid())
            r = np.arcsin(np.sqrt(betaincinv(a, b, Vf))); dl, dh = r*(1-1e-9), r*(1+1e-9)
            bd = lambda x: 2*np.exp((n-2-k)*np.log(np.sin(x))+k*np.log(np.cos(x))-lf)
            lo_, hi_ = bd(dl), bd(np.minimum(dh, 1.5707)); i = 0; N = len(g)
            while i < N-1:
                # largest j with min(b_k(r_i),b_k(R_j))>=b_0(g_j): b_k is unimodal in rho, b_0 increases on (0,pi/2)
                w = np.minimum(lo_[i], hi_[i+1:]) >= Bf[i+1:]*(1+1e-9); j = i+int(np.argmin(w)) if not w.all() else N-1
                if j <= i:
                    ok = False
                    if dbg: print('fails', n, v1, k, i, N, lo_[i]/Bf[i+1], hi_[i+1]/Bf[i+1])
                    break
                x, y = arb(float(dl[i])), arb(float(min(dh[j], 1.5707)))
                if not (bool(Ck(n, k, x) <= V[i]) and bool(Ck(n, k, y) >= V[j]) and bool(dCk(n, k, x, lb) >= B[j]) and bool(dCk(n, k, y, lb) >= B[j])):
                    ok = False
                    if dbg: print('ball test fails', n, v1, k, i, j)
                    break
                i = j
            if not ok: break
        if ok: return arb(v1)/100
    return arb(0)
if __name__ == '__main__':
    import sys, time
    for n in map(int, sys.argv[1:]):
        t = time.process_time(); print(n, even_range(n, dbg=True), '%.1f s' % (time.process_time()-t), flush=True)
