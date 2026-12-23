"""Curated by Paata Ivanisvili
Tests for the upper bound.  Evidence only.
(1) Lemma 3 for random contact simplices: the norm of sum w_i x_i x_i^T is at most tau = -min <x_i,x_j>, and N >= 1+1/tau.
(2) d(1-gamma) + T/2 >= 4 - C d^{-1/2}, T = d tau, on two families of bodies (limit bodies, one-dimensional quadrature):
    y in (1-beta t) Delta (k vertices), t^2+|y|^2 <= 1, density t^{d-k} from the remaining directions; and joins with a small ball.
(3) the integrated inequality (3.6) and the pointwise inequality (3.7) of the report for the example of Section 1, by sampling."""
import numpy as np
rng = np.random.default_rng(5)
worst = -1; bad = 0
for _ in range(4000):
    m = rng.integers(1, 25); X = rng.normal(size=(m+1, m)); X /= np.linalg.norm(X, axis=1)[:, None]
    w = np.linalg.svd(X.T)[2][-1]; X = X*np.sign(w)[:, None]; w = np.abs(w)/np.abs(w).sum()
    G = X@X.T; tau = -G.min(); M = (X*w[:, None]).T@X
    worst = max(worst, np.linalg.eigvalsh(M)[-1]/tau); bad += (m+1 < 1+1/tau-1e-9)
print(f"(1) max of norm/tau over 4000 random simplices: {worst:.6f} (claim <= 1); violations of N >= 1+1/tau: {bad}")
def family(d, k, beta, N=4000, G=4001):
    lam = rng.dirichlet(np.ones(k), N); y2 = np.sort((k*(lam**2).sum(1)-1)/(k-1)); t = np.linspace(0, 1, G)[1:-1]
    lim = (1-t*t)/(1-beta*t)**2; logw = (d-k)*np.log(t)+(k-1)*np.log(1-beta*t)
    F = np.searchsorted(y2, lim)/N; W = F*np.exp(logw-logw[F > 0].max()); return (W*t).sum()/W.sum()
print("(2)   d    min over k, beta of d(1-gamma)+T/2      (k, beta)      min over joins")
for d in (20, 50, 100, 200, 400):
    best = (9e9,)
    for k in range(3, d-1, max(1, d//50)):
        for beta in (-0.5, -0.1, -0.03, -0.01, 0, 0.01, 0.03, 0.1, 0.5):
            if beta < 0: continue                      # the width may not grow with t beyond Delta: K contains the vertices y_i at t=0
            v = d*(1-family(d, k, beta, 2000, 2001))+d/(k-1)/2
            if v < best[0]: best = (v, k, beta)
    j = min(d*(1-(d-k+1)/(d+1))+d/(k-1)/2 for k in range(2, d))
    print(f"    {d:4d}    {best[0]:.4f}    ({best[1]}, {best[2]})      {j:.3f}")
for d, k in ((100, 51), (400, 201), (400, 101)):
    N = 100000; lam = rng.dirichlet(np.ones(k), N); y2 = (k*(lam**2).sum(1)-1)/(k-1); ry = np.sqrt(1-y2); p = d-k+1
    pick = rng.choice(N, N, p=ry**p/np.sum(ry**p)); lam, y2, ry = lam[pick], y2[pick], ry[pick]
    t = ry*rng.random(N)**(1/p); tau = 1/(k-1); V = lam*k/(k-1); X = (V**2).mean(1); L = V.mean(1)
    r = d*(1-t*t-y2)/2; x = d*X/(2*tau); l = L/tau; h = 4*l/x**2; T = d*tau
    A = np.mean(h*(r*(x-l)-x)); pw = np.min(r+x-h*(r*(x-l)-x)-4*np.sqrt(l))
    print(f"(3) d={d} k={k}: E h[r(x-l)-x] = {A:+.4f} (>= -C/sqrt d);  min of (3.7): {pw:+.2e};  d(1-gamma)+T/2 = {d*(1-t.mean())+T/2:.4f}")
