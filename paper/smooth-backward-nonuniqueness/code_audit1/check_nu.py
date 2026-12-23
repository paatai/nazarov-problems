"""Lemmas 4.2 and 4.3 for several strongly log-convex, non-quasi-analytic sequences.
lambda_l is replaced by min(lambda_l, lambda_1 l^{3/2}) as in Subsection 4.3."""
import numpy as np
from math import lgamma, log, exp, ceil
rng = np.random.default_rng(2)
LMAX = 200000
l = np.arange(1, LMAX+1, dtype=float)
SEQ = {
 "l^1.2":              l**1.2,
 "l^2, cut to l^1.5":  l**2,
 "l(1+log(l)/4)^2":    l*(1+np.log(l)/4)**2,                              # close to quasi-analytic
 "steps":              l*8.0**(0.4*np.floor(np.log2(l)/3+1e-9)),          # lambda_l/l jumps at the powers of 8
}
for name, lam in SEQ.items():                                            # name: the ratios lambda_l=M_l/M_{l-1}
    lam = np.minimum(lam, lam[0]*l**1.5)
    assert np.all(np.diff(lam/l) >= -1e-12*lam[1:]/l[1:])
    logM = np.concatenate([[0], np.cumsum(np.log(lam))])            # log M_l, l=0..LMAX
    cl = np.concatenate([[0], np.cumsum(np.log(lam))])
    def n(mu): return np.searchsorted(lam, mu, side="right")
    def om(mu):
        k = n(mu); return k*np.log(mu)-cl[k]
    # omega = sup log(mu^l/M_l)
    for mu in rng.uniform(0, np.log(lam[-1])*0.9, 200):
        mu = np.exp(mu); s = (np.arange(LMAX+1)*np.log(mu)-logM).max()
        assert abs(s-om(mu)) < 1e-6*(1+s)
    # (a): int_0^X omega/mu^2 <= sum 1/lambda_l, equality in the limit
    g = np.exp(np.linspace(np.log(lam[0]), np.log(lam[-1]*0.99), 400001))
    w = om(g)/g; I = np.sum(0.5*(w[1:]+w[:-1])*np.diff(np.log(g)))
    k = n(g[-1]); exact = np.sum(1/lam[:k])-k/g[-1]-om(g[-1])/g[-1]
    # (b)
    lgam = np.array([lgamma(i+1) for i in range(0, 3001)])
    worst = -np.inf; cnt = 0
    for _ in range(4000):
        th = 10**rng.uniform(-3, 1); G = 10**rng.uniform(0, 3)
        lo, hi = -50.0, np.log(lam[-1]*0.9)                         # mu with omega(mu)=<th*G
        for _ in range(60):
            mid = (lo+hi)/2
            if om(np.exp(mid)) <= th*G: lo = mid
            else: hi = mid
        lm = lo-(rng.uniform(0, 2) if rng.random() < .5 else 0)
        i = np.arange(0, 3001)
        val = lgam+i*(lm-np.log(G))-th*G-i*(np.log(2)+th)-logM[:3001]
        worst = max(worst, val[1:].max()); cnt += 1
        assert val.max() <= 1e-7
    # Lemma 4.3 with kappa
    out = []
    for kap in (0.1, 0.9):
        def L(sig):
            sig = np.atleast_1d(sig); lo = np.zeros_like(sig); hi = np.full_like(sig, np.log(lam[-1]*0.98))
            for _ in range(60):
                mid = (lo+hi)/2; ok = om(np.exp(mid)) <= kap*sig/6
                lo = np.where(ok, mid, lo); hi = np.where(ok, hi, mid)
            return np.exp(lo)
        umax = 2*(6/kap*om(lam[-1]*0.5))**2
        u = np.exp(np.linspace(np.log(2), np.log(umax), 200001)); du = np.diff(np.log(u))
        dens = 9*u**0.5/L(np.sqrt(u/2))*u
        cum = lambda f: np.sum(0.5*(f[1:]+f[:-1])*du)
        I1 = cum(dens/u); bound = 9*2*np.sqrt(2)*6/kap*np.sum(1/lam)   # u=2s^2: 9 sqrt(2) s *4s ds/(2s^2 L)=18 sqrt2 ds/L
        r = np.exp(np.linspace(np.log(2), np.log(umax/50), 60))
        V = np.array([cum(dens*(x/(x+u))**2) for x in r])
        ratio = (V/(r**1.5/L(np.sqrt(r)))).min()
        nu = np.concatenate([[0], np.cumsum(0.5*(dens[1:]+dens[:-1])*du)])
        gr = nu[1:]/np.sqrt(u[1:]); m = len(gr)
        out.append((kap, I1 <= bound, ratio, gr[m//4], gr[m//2], gr[-1]))
    print(f"{name:20s} (a) integral/exact={I/exact:.6f}  (b) {cnt} samples, max log(lhs/rhs)={worst:.3f}")
    for o in out:
        print("      kappa=%.1f  (i) bound ok: %s  (iii) min V(r)L(sqrt r)/r^1.5=%.3f  (ii) nu([2,v])/sqrt v at 3 growing v: %.3g %.3g %.3g" % o)
