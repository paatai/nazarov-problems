# Curated by Paata Ivanisvili
# Own tests (floating point, no proof) for Theorems 1 and 2.
# (A) Prop. 2.2: K = conv(p_j, q), q = c v - pbar'/n; M(K) >= max_kappa J_kappa + max(A,D), m <= t sqrt(1-y^2); d = 3, 4, 8.
# (B) Lemma 3.1 for random unit vectors p_j and random discrete z; sharpness of sqrt(3): z uniform on a segment, p = +-e.
# (C) n^{4/3} (1-1/n-c_n) -> (9/8)^{1/3} = 1.04004...
import numpy as np, sys
from scipy.optimize import linprog, minimize
rng = np.random.default_rng(11)
ph = (np.arange(4000)+.5)/4000*np.pi/2; C, S = np.cos(ph), np.sin(ph); I = lambda f: .5*f.mean()*np.pi/2
pos = lambda x: np.sqrt(np.maximum(x, 0))
def bound(c, t, th, m, n):
    y = th/t; J = 0
    for ka in np.linspace(0, 1, 11):
        r = max(0, 1-th+ka*th*(y-t)-ka**2*m*m); V = th*(1-ka*y)*(1+ka*t); J = max(J, I(np.maximum(t*C, ka*th*C+pos(r*S*S-V*C*C))))
    A = I(np.maximum(c*C, pos(S*S-th))); D = I(np.maximum(np.maximum(c*C, pos(m*m/th*S*S-th*C*C)), .5*((c+y)*C+(m/t-np.sqrt(1-t*t)/n)*S)))
    return J+max(A, D)
worst = 9; cnt = 0
for d in (3, 4, 8):
    G = rng.normal(size=(200000, d)); G = np.vstack([G, -G])
    for _ in range(170):
        N = int(rng.integers(2, d+2)); P = rng.normal(size=(N, d))*np.exp(rng.normal(size=d)*rng.choice([0, 1])); P /= np.linalg.norm(P, axis=1)[:, None]
        if rng.random() < .35: P[1] = -P[0]
        r = linprog(rng.normal(size=N), A_eq=np.vstack([P.T, np.ones(N)]), b_eq=np.r_[np.zeros(d), 1], bounds=[(0, 1)]*N)
        if r.status: P = np.vstack([P, -P.sum(0)/np.linalg.norm(P.sum(0))]); N += 1; r = linprog(rng.normal(size=N), A_eq=np.vstack([P.T, np.ones(N)]), b_eq=np.r_[np.zeros(d), 1], bounds=[(0, 1)]*N)
        if r.status: continue
        lam = r.x; k = lam > 1e-9; P, lam = P[k], lam[k]
        v = rng.normal(size=d) if rng.random() < .5 else -P[0]+.3*rng.normal(size=d); v /= np.linalg.norm(v); tau = P @ v; t = -tau.min()
        if t < 1e-3: continue
        n = d-1; pb = P[tau.argmin()]; pp = pb+t*v; cmax = np.sqrt(1-(pp @ pp)/n**2); c = cmax*rng.uniform(.5, 1); q = c*v-pp/n
        th = (lam*tau**2).sum(); m1 = (lam*tau) @ (P-np.outer(tau, v)); m = np.linalg.norm(m1); assert m <= t*np.sqrt(1-(th/t)**2)+1e-9
        h = np.maximum((G @ P.T).max(1), G @ q); M = np.sqrt(np.pi/2)*h.mean(); se = np.sqrt(np.pi/2)*h.std()/np.sqrt(len(G)); worst = min(worst, (M-bound(c, t, th, m, n))/se); cnt += 1
print('(A) bodies:', cnt, ' min (M-bound)/standard error:', round(float(worst), 2), flush=True)
def proj(Y, P, c, it=250):              # Dykstra projection onto {<y,p_j> >= -c}
    X = Y.copy(); Q = np.zeros((len(P),)+Y.shape)
    for _ in range(it):
        for j, p in enumerate(P): Z = X+Q[j]; s = np.minimum(Z @ p+c, 0); X = Z-np.outer(s, p); Q[j] = Z-X
    return X
bad = 9; k = 0
for _ in range(40):
    d = int(rng.integers(1, 4)); N = int(rng.integers(1, 5)); P = rng.normal(size=(N, d)); P /= np.linalg.norm(P, axis=1)[:, None]
    z = rng.normal(size=(60, d))*np.exp(rng.normal(size=(60, 1))*rng.choice([0, 1.2])); z -= z.mean(0); s = np.sqrt((z**2).sum(1).mean()); eps = .25; a = np.sqrt(3)*s/np.sqrt(1-4*eps**2); best = -9
    for c in np.linspace(eps*a, a, 14):
        F = lambda x: (lambda W: (.5*((z-x)**2).sum(1)-.5*((z-x-W)**2).sum(1)).mean())(proj(z-x, P, c, 60)); g = lambda x: -proj(z-x, P, c, 60).mean(0)
        x0 = minimize(F, np.zeros(d), jac=g, method='BFGS', options={'maxiter': 60}).x; pr = (((z-x0) @ P.T) >= -c-1e-6).all(1).mean(); best = max(best, pr-c/a)
        assert np.linalg.norm(z-x0, axis=1).mean() <= c+s*s/c+1e-3
    bad = min(bad, best); k += 1
print('(B) cases', k, ' min over cases of max_c (Prob - c/a):', round(float(bad), 4), '(must be >= 0);  uniform on a segment, p = +-e: Prob(|z|<=c) = c/(sqrt3 sigma), so sqrt3 is sharp', flush=True)
from mpmath import mp, mpf, quad, sqrt
mp.dps = 40
for n in (10**2, 10**3, 10**4, 10**6, 10**8):
    f = lambda w: (lambda e: quad(lambda u: 2*u*(1-u*u-mpf(n)/(n+1)*e)*(1-u*u)**(n-2)*u*sqrt(2-u*u), [0, sqrt(1-e)])-e**n/(mpf(n-1)*n*(n+1)))(1-w*mpf(n)**(-mpf(4)/3))
    lo, hi = mpf('.3'), mpf(3)
    for _ in range(60): mid = (lo+hi)/2; (lo, hi) = (lo, mid) if f(mid) > 0 else (mid, hi)
    g = mpf(n)/(n+1)*(1-lo*mpf(n)**(-mpf(4)/3)); print('(C) n = %g:' % n, mp.nstr((1-mpf(1)/n-g)*mpf(n)**(mpf(4)/3), 8), end='  ')
print(' limit', mp.nstr((mpf(9)/8)**(mpf(1)/3), 8))
