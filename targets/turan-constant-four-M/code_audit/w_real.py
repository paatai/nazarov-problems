# Curated by Paata Ivanisvili
# Theorem W with PRESCRIBED zeros t_s: real, clustered, repeated, or complex; points x_l very close to the t_s.
# The space V is found by Newton's method (minpack) for the inverse Wronski problem, several random starts, i.e. several V for the same t.
import numpy as np, sys
from scipy.optimize import fsolve
from numpy.polynomial import polynomial as P
from w_test import wron_poly, ratio_mp
import math

def solve(mu, degs, t, rng, tries=40):
    """find monic P_j with Wr proportional to prod(z-t_s); returns the list of different solutions"""
    k = len(mu); d = sum(degs); target = P.polyfromroots(t).astype(complex); sols = []
    def build(v):
        pos = 0; pol = []
        for dd in degs:
            pol.append(np.concatenate([v[pos:pos+dd]+1j*v[pos+dd:pos+2*dd], [1.0]])); pos += 2*dd
        return pol
    def F(v):
        w = wron_poly(mu, build(v))[:d+1]; w = w/w[d]
        r = (w-target)[:d]; return np.concatenate([r.real, r.imag])
    for _ in range(tries):
        v0 = rng.normal(size=2*d)*10**rng.uniform(-1, 1.2)
        v, info, ier, msg = fsolve(F, v0, full_output=True, xtol=1e-13)
        if ier == 1 and np.max(abs(F(v))) < 1e-9:
            if all(np.max(abs(v-u)) > 1e-4 for u in sols): sols.append(v)
    return [build(v) for v in sols]

def value(mu, pol, t, x):
    """|det| prod j! / (|Delta| prod max|x_l-t_s|) with the prescribed t"""
    import mpmath as mp
    mp.mp.dps = 40
    k = len(mu); d = len(t)
    w = wron_poly(mu, pol)[:d+1]; c = w[d]
    A = mp.matrix(k, k)
    for a in range(k):
        for j in range(k):
            A[a, j] = mp.polyval([mp.mpc(complex(z)) for z in reversed(pol[j])], mp.mpf(float(x[a])))*mp.expj(mp.mpf(float(mu[j]))*mp.mpf(float(x[a])))
    D = abs(mp.det(A)/mp.mpc(complex(c))); V = mp.mpf(1)
    for i in range(k):
        for j in range(i+1, k): V *= abs(mp.mpf(float(x[j]))-mp.mpf(float(x[i])))
    f = 1
    for j in range(k): f *= math.factorial(j)
    m = mp.mpf(1)
    for s in t: m *= max(abs(mp.mpf(float(xx))-mp.mpc(complex(s))) for xx in x)
    return float(D*f/(V*m))

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]))
    cases = [(2, (1, 1)), (2, (2, 1)), (2, (2, 2)), (2, (0, 3)), (3, (1, 1, 0)), (3, (1, 1, 1)), (3, (2, 1, 0)), (4, (1, 1, 0, 0)), (4, (1, 1, 1, 0))]
    for k, degs in cases:
        d = sum(degs); worst = {}; ns = 0
        for kind in ("real", "real double", "real all equal", "real cluster", "complex"):
            wmax = 0
            for rep in range(6):
                if kind == "real": t = np.sort(rng.normal(size=d))*3
                elif kind == "real double": t = np.sort(rng.normal(size=d))*3; t[1] = t[0]
                elif kind == "real all equal": t = np.ones(d)*rng.normal()
                elif kind == "real cluster": t = rng.normal()+1e-2*np.sort(rng.normal(size=d))
                else: t = (rng.normal(size=d)+1j*rng.normal(size=d))*2
                mu = np.sort(rng.normal(size=k))*10**rng.uniform(-0.5, 0.8); mu = mu-mu.mean(); mu = mu+np.arange(k)*0.3
                sols = solve(mu, degs, t, rng, 12); ns += len(sols)
                for pol in sols:
                    for q in range(60):
                        base = np.real(t[rng.integers(0, d)])
                        x = np.where(rng.random(k) < 0.6, np.real(t[rng.integers(0, d, size=k)])+10**rng.uniform(-3, 0)*rng.normal(size=k), base+10**rng.uniform(-2, 1)*rng.normal(size=k))
                        if min(abs(x[i]-x[j]) for i in range(k) for j in range(i)) < 1e-4: continue
                        wmax = max(wmax, value(mu, pol, t, x))
            worst[kind] = round(wmax, 8)
        print("k", k, "degs", degs, "solutions V", ns, "largest ratio by kind of zeros", worst, flush=True)
