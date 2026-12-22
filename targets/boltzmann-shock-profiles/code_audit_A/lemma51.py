# Curated by Paata Ivanisvili
# Lemma 5.1: sup of p_{w,T}(xi) * s * exp((xi-w)^2/(4 s^2)) (claimed <= 3), for T from far below eps^2 up to Theta,
# and Lemma 5.2: V_N >= V_N^0 and V_N increasing in T; (5.1): mu(|xi|<r) <= 4r.
import numpy as np
rng = np.random.default_rng(5); eps = .02; N = 50; X = (np.arange(-N*N, N*N)+.5)*eps; best = (0,)
for _ in range(20000):
    T = np.exp(rng.uniform(np.log(1e-3*eps**2), np.log(8.))); w = rng.uniform(-5, 5); s = np.sqrt(T+eps**2)
    I = np.abs(X-w) < 12*s+2*eps; x = X[I]; e = -(x-w)**2/(2*T); m = e.max(); lp = e-m-np.log(np.exp(e-m).sum()*eps)
    v = np.exp((lp+np.log(s)+(x-w)**2/(4*s*s)).max()); best = max(best, (v, T/eps**2, w))
print("Lemma 5.1: largest value %.4f (claim 3) at T/eps^2 = %.3f" % best[:2])
bad = 0
for _ in range(3000):
    u = rng.uniform(.01, 4); T = np.sort(np.exp(rng.uniform(np.log(.02*eps**2), np.log(8.), 2))); V = []
    for t in T:
        lo, hi = u-1, u+1
        for _ in range(200):
            w = (lo+hi)/2; e = -(X-w)**2/(2*t); p = np.exp(e-e.max()); p /= p.sum(); m = p@X
            lo, hi = (w, hi) if m < u else (lo, w)
        V.append(p@(X-u)**2)
    z = (np.floor(u/eps-.5)+.5)*eps; V0 = (u-z)*(z+eps-u); bad += (V[1] < V[0]-1e-12) or (V[0] < V0-1e-9)
print("Lemma 5.2: violations of V0 <= V(T1) <= V(T2):", bad)
r = np.linspace(1e-4, 1, 20001); print("(5.1): max of mu(|xi|<r)/(4r) = %.4f" % max((np.abs(X)[:, None] < r[None, i:i+500]).sum(0).max()*0+((np.abs(X)[:, None] < r[None, i:i+500]).sum(0)*eps/(4*r[i:i+500])).max() for i in range(0, 20001, 500)))
