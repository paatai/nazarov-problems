# Curated by Paata Ivanisvili
# Theorem W for LARGE degrees (the regime used in Theorem M1): k=2, degrees (15,15),(20,8),(19,19); k=3, (8,8,8); k=4, (5,5,5,5).
# P_j with real roots in I, complex roots near I, or spread roots; frequencies of size s*d; the zeros t_s are computed once for each space V.
import numpy as np, mpmath as mp, sys
from numpy.polynomial import polynomial as P

def setup(mu, pol, dps):
    mp.mp.dps = dps
    k = len(mu); d = sum(len(p)-1 for p in pol)
    def der(p): return [i*p[i] for i in range(1, len(p))] or [mp.mpc(0)]
    def add(a, b):
        n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]
    def mul(a, b):
        r = [mp.mpc(0)]*(len(a)+len(b)-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b): r[i+j] += u*v
        return r
    rows = []; cur = pol
    for r in range(k):
        rows.append(cur); cur = [add(der(cur[j]), [1j*mu[j]*c for c in cur[j]]) for j in range(k)]
    def det(ir, cols):
        if len(cols) == 1: return rows[ir[0]][cols[0]]
        s = [mp.mpc(0)]
        for a, c in enumerate(cols):
            m = det(ir[1:], cols[:a]+cols[a+1:]); s = add(s, [(-1)**a*z for z in mul(rows[ir[0]][c], m)])
        return s
    w = det(list(range(k)), list(range(k)))[:d+1]
    t = mp.polyroots([z/w[d] for z in reversed(w)], maxsteps=2000, extraprec=2*mp.mp.prec, error=False)
    return w[d], t

def R(mu, pol, c, t, x):
    k = len(mu); A = mp.matrix(k, k)
    for a in range(k):
        for j in range(k): A[a, j] = mp.polyval(list(reversed(pol[j])), x[a])*mp.expj(mu[j]*x[a])
    V = mp.mpf(1)
    for i in range(k):
        for j in range(i+1, k): V *= abs(x[j]-x[i])
    f = mp.mpf(1)
    for j in range(k): f *= mp.factorial(j)
    m = mp.mpf(1)
    for s in t: m *= max(abs(xx-s) for xx in x)
    return abs(mp.det(A)/c)*f/(V*m)

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]))
    for k, degs in ((2, (15, 15)), (2, (20, 8)), (2, (19, 19)), (3, (8, 8, 8)), (4, (5, 5, 5, 5))):
        worst = 0; mean = []; d = sum(degs)
        for rep in range(10):
            s = 10**rng.uniform(-1.5, 0.7)
            mu = [mp.mpf(float(v)) for v in np.sort(rng.normal(size=k))*s*d+0.01*np.arange(k)]; pol = []
            for dd in degs:
                kind = rng.integers(0, 3)
                if kind == 0: r = rng.random(dd)
                elif kind == 1: r = rng.random(dd)+1j*rng.normal(size=dd)*0.3
                else: r = 0.5+rng.normal(size=dd)+1j*rng.normal(size=dd)
                pol.append([mp.mpc(complex(z)) for z in P.polyfromroots(r).astype(complex)*10**rng.uniform(-3, 3)])
            c, t = setup(mu, pol, 60)
            for q in range(60):
                x = rng.random(k)
                if q % 3 == 1: x = np.real(complex(t[rng.integers(0, d)]))+10**rng.uniform(-2, 0)*rng.normal(size=k)
                if min(abs(x[i]-x[j]) for i in range(k) for j in range(i)) < 1e-3: continue
                v = R(mu, pol, c, t, [mp.mpf(float(u)) for u in x]); worst = max(worst, float(v)); mean.append(float(mp.log(v))/d)
        print("k", k, "degs", degs, "largest ratio %.6f" % worst, "range of (1/d)log ratio: %.3f .. %.4f" % (min(mean), max(mean)), "cases", len(mean), flush=True)
