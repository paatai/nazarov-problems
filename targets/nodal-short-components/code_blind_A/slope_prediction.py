# Finite-n prediction for the regression slope Cov(N_eta,h_n)/Var(h_n) of sphere_slope.py:
# slope/density = int m4(th) sin th dth / (24 int P_n^4 sin th dth),  m4(th) = E_mu :f(th,.)^4:  for the field conditioned on a short oval at the pole.
import numpy as np, sys
from model_b import gibbs, weights, j
from direct_b import oval_length, chi
from sphere_slope import Sphere
def predict(ns, etas, m=8, chains=1500, keep=40, seed=11):
    rng = np.random.default_rng(seed); w = weights(m); Sp = {n: Sphere(n) for n in ns}
    for eta in etas:
        f = 2.5 if eta >= 2 else 2.0 if eta >= 1 else 1.6; acc = {n: [] for n in ns}; W = []; B = []
        for s, p in gibbs(f*eta, m, chains, 60+6*keep, 60, seed)[::6]:
            z = np.sqrt(p/s)*np.exp(2j*np.pi*rng.random(p.shape)); z[0] = 1; z[1] = 0
            h = np.clip((f*eta-(w[:, None]*p).sum(0)/s)/(f*eta/2), 0, 1); L = np.nan_to_num(oval_length(z, m), nan=99.)
            g = (1-np.abs(z[2])**2)*chi(L, eta)/np.maximum(h, 1e-12); a = z*np.sqrt(s); W.append(g.sum())
            i = np.nonzero(g > 0)[0]; g = g[i]; a = a[:, i]
            for n in ns:
                P = Sp[n].P[:m+1, ::4]; V = P[0]**2+2*(P[1:]**2).sum(0); q = 0
                for om in 2*np.pi*(np.arange(9)+rng.random())/9:                 # 9 equally spaced angles with a random offset: unbiased
                    e = 2*np.exp(1j*om*np.arange(m+1)); e[0] = 1; X = np.real((a*e[:, None]).T@P)
                    q = q+(g[:, None]*(X**4-6*X**2*V+3*V*V)).sum(0)/9
                acc[n].append(q)
        for n in ns:
            th = Sp[n].th[::4]; Pn = Sp[n].P[0, ::4]; den = 24*(Pn**4*np.sin(th)).sum(); v = np.array(acc[n])@np.sin(th)/den; Wn = np.array(W)
            G = 10; k = len(v)//G*G; bl = v[:k].reshape(G, -1).sum(1)/Wn[:k].reshape(G, -1).sum(1)
            print('eta=%.1f n=%d predicted slope/density = %.3f(%.3f)' % (eta, n, v.sum()/Wn.sum(), bl.std()/np.sqrt(G)), flush=True)
predict((50, 200), (.5, 1., 2.))
