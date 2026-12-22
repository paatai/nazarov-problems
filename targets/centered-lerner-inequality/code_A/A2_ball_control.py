# Curated by Paata Ivanisvili
# N023, second question (constructor_A2.md, Section 9).  Control experiment for A2_alpha_cylinder.py: the same method for K = ball in R^n.
# For the ball no choice of radii helps, alpha(B) = n-2 exactly, so n-2-alpha measures the discretisation error (including the bias of max over c).
import numpy as np, sys
from scipy import special
from A2_alpha_cylinder import tail
def solve_ball(d, cs, nW=64, nr=64, ns=24, wmax=25.0, bis=12):
    L = np.linspace(0, np.log(1+wmax), nW); dl = L[1]; W = (np.exp(L)-1)/np.sqrt(d)
    gx, gw = np.polynomial.legendre.leggauss(nr); sx, sw = special.roots_gegenbauer(ns, d/2+0.5); sw = sw/sw.sum()
    data = []
    for c in cs:
        parts = []
        for s, ps in zip(sx, sw):
            cs_ = c*np.sqrt(1-s*s); lo, hi = max(1-cs_, 0.0), 1+cs_
            cut = min(hi, max(lo+1e-3, np.sqrt(max(1-cs_**2, 0))+6*cs_/np.sqrt(d)))
            rho = lo+(cut-lo)*(gx+1)/2; wr = gw*(cut-lo)/2
            dens = np.exp(np.log(d)-d*np.log(cs_)+np.log(rho)+np.log(np.maximum(tail((rho**2+1-cs_**2)/(2*rho), d), 1e-300)))*wr
            T2 = W[:, None]+c*s
            T = np.abs(T2)/rho[None, :]; l = np.log(1+T*np.sqrt(d))/dl; out = l > nW-1
            i0 = np.clip(np.floor(l).astype(int)-1, 0, nW-4); u = l-i0
            co = [(-(u-1)*(u-2)*(u-3)/6), (u*(u-2)*(u-3)/2), (-u*(u-1)*(u-3)/2), (u*(u-1)*(u-2)/6)]
            parts.append((ps*dens*rho**(d-2), i0, co, out, T2**2+rho[None, :]**2))
        data.append(parts)
    rows = np.repeat(np.arange(nW), nr)
    def growth(al, it=1500):
        Ms = []
        for parts in data:
            M = np.zeros((nW, nW))
            for (b, i0, co, out, R2) in parts:
                wgt = b[None, :]*R2**(-al/2)*(1+W[:, None]**2)**(al/2)*np.where(out, 0.0, 1.0)
                for q in range(4): np.add.at(M, (rows, (i0+q).ravel()), (wgt*co[q]).ravel())
            Ms.append(M)
        Ms = np.array(Ms); chi = np.ones(nW)
        for k in range(it):
            new = np.maximum((Ms @ chi).max(0), 1e-12); g = new.max(); new = new/g
            if np.max(abs(new-chi)) < 1e-9: break
            chi = new
        return g
    lo, hi = d-1-0.4, d-1+0.1
    for _ in range(bis):
        mid = (lo+hi)/2
        if growth(mid) > 1: hi = mid
        else: lo = mid
    return hi
if __name__ == '__main__':
    base = [0.15, 0.2, 0.25] + list(np.concatenate([np.linspace(0.3, 0.9, 7), np.linspace(0.94, 1.0, 4)]))
    for n in [int(a) for a in sys.argv[1:]]:
        al = solve_ball(n-1, base)
        print('ball, n=%2d: alpha <= %.4f, exact value %d, error %.4f' % (n, al, n-2, n-2-al), flush=True)
