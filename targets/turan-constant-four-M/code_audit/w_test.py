# Curated by Paata Ivanisvili
# Hostile test of Theorem W: random data and direct maximisation of the ratio
#   R = |det f_i(x_j)| * prod_{j<k} j! / ( |Delta(x)| prod_s max_l |x_l - t_s| ),  claim R <= 1.
# Own code (independent of the constructor's code). Double precision with a check in 40 digits for R > 1-1e-9.
import numpy as np, sys, math
import mpmath as mp
from numpy.polynomial import polynomial as P

def wron_poly(mu, polys):
    """coefficients (ascending) of w, Wr(P_j e^{i mu_j z}) = e^{i sum mu z} w(z)"""
    k = len(mu)
    rows = []
    cur = [np.array(p, dtype=complex) for p in polys]
    for r in range(k):
        rows.append(cur)
        nxt = []
        for j in range(k):
            dp = P.polyder(cur[j]) if len(cur[j]) > 1 else np.array([0j])
            nxt.append(P.polyadd(dp, 1j*mu[j]*cur[j]))
        cur = nxt
    def det(idx_rows, cols):
        if len(cols) == 1:
            return rows[idx_rows[0]][cols[0]]
        s = np.array([0j])
        for a, c in enumerate(cols):
            m = det(idx_rows[1:], cols[:a]+cols[a+1:])
            s = P.polyadd(s, (-1)**a * P.polymul(rows[idx_rows[0]][c], m))
        return s
    return det(list(range(k)), list(range(k)))

def ratio(mu, polys, x):
    k = len(mu)
    d = sum(len(p)-1 for p in polys)
    w = wron_poly(mu, polys)
    w = w[:d+1]
    c = w[d]
    t = P.polyroots(w) if d > 0 else np.array([])
    A = np.array([[P.polyval(xx, polys[j])*np.exp(1j*mu[j]*xx) for j in range(k)] for xx in x])
    D = abs(np.linalg.det(A)/c)
    V = 1.0
    for i in range(k):
        for j in range(i+1, k):
            V *= abs(x[j]-x[i])
    f = 1.0
    for j in range(k):
        f *= math.factorial(j)
    m = 1.0
    for s in t:
        m *= max(abs(xx-s) for xx in x)
    return D*f/(V*m), t

def ratio_mp(mu, polys, x, dps=50):
    mp.mp.dps = dps
    k = len(mu); d = sum(len(p)-1 for p in polys)
    mu = [mp.mpf(float(m)) for m in mu]; x = [mp.mpf(float(a)) for a in x]
    pol = [[mp.mpc(complex(c)) for c in p] for p in polys]
    def der(p): return [ (i*p[i]) for i in range(1, len(p))] or [mp.mpc(0)]
    def add(a, b):
        n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]
    def mul(a, b):
        r = [mp.mpc(0)]*(len(a)+len(b)-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b): r[i+j] += u*v
        return r
    rows = []; cur = pol
    for r in range(k):
        rows.append(cur)
        cur = [add(der(cur[j]), [1j*mu[j]*c for c in cur[j]]) for j in range(k)]
    def det(ir, cols):
        if len(cols) == 1: return rows[ir[0]][cols[0]]
        s = [mp.mpc(0)]
        for a, c in enumerate(cols):
            m = det(ir[1:], cols[:a]+cols[a+1:])
            s = add(s, [(-1)**a*z for z in mul(rows[ir[0]][c], m)])
        return s
    w = det(list(range(k)), list(range(k)))[:d+1]
    c = w[d]
    t = mp.polyroots(list(reversed(w)), maxsteps=500, extraprec=400) if d > 0 else []
    A = mp.matrix(k, k)
    for a in range(k):
        for j in range(k):
            A[a, j] = mp.polyval(list(reversed(pol[j])), x[a])*mp.expj(mu[j]*x[a])
    D = abs(mp.det(A)/c)
    V = mp.mpf(1)
    for i in range(k):
        for j in range(i+1, k): V *= abs(x[j]-x[i])
    f = mp.mpf(1)
    for j in range(k): f *= mp.factorial(j)
    m = mp.mpf(1)
    for s in t: m *= max(abs(xx-s) for xx in x)
    return D*f/(V*m), t

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    for k in (2, 3, 4):
        worst = 0; cnt = 0; flag = 0
        for it in range(N):
            degs = rng.integers(0, 4 if k < 4 else 3, size=k)
            mu = rng.normal(size=k)*10**rng.uniform(-1, 1)
            polys = []
            for dd in degs:
                p = (rng.normal(size=dd+1)+1j*rng.normal(size=dd+1))*10**rng.uniform(-1, 1, size=dd+1)
                polys.append(p)
            x = rng.normal(size=k)*10**rng.uniform(-1, 1)
            if min(abs(mu[i]-mu[j]) for i in range(k) for j in range(i)) < 1e-2*max(abs(mu)): continue
            if min(abs(x[i]-x[j]) for i in range(k) for j in range(i)) < 1e-2*max(abs(x)): continue
            R, t = ratio(mu, polys, x); cnt += 1
            if R > 1-1e-6:
                R = float(ratio_mp(mu, polys, x)[0]); flag += 1
            worst = max(worst, R)
        print("k", k, "cases", cnt, "rechecked", flag, "largest ratio", worst, flush=True)
