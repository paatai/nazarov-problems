# Curated by Paata Ivanisvili
# (DISC) for structured f: +-1, {1,-c}, few values; exact cone maxima; plus optimisation of the ratio  Lambda_2 |f|_inf / Lambda_1^2.
import numpy as np, time
from scipy.optimize import minimize
from test_disc2_core import conemax, chain
rng = np.random.default_rng(3); np.set_printoptions(precision=5, suppress=True, linewidth=170)
def ratio(P, f): D = np.diag(f); T = P @ D @ P; l2, u = conemax(T @ T); P2 = P @ P; B = P2 @ D @ P2; m2, w = conemax(B @ B); return .5*np.log(m2)+np.log(np.abs(f).max())-np.log(l2), u, w, l2/np.linalg.eigvalsh(T @ T)[-1]
for kind in ('pm1', '1,-c', 'random'):
    t0 = time.time(); w0 = (9,); c = neg = 0
    while time.time()-t0 < 40:
        P, K = chain(rng); 
        if P is None: continue
        f = rng.normal(size=K); f /= np.abs(f).max(); f = np.sign(f) if kind == 'pm1' else (np.where(f > 0, 1., -rng.random()) if kind == '1,-c' else f)
        r = ratio(P, f)
        if r[3] > 1-1e-7: continue
        c += 1; neg += r[0] < -1e-9
        if r[0] < w0[0]: w0 = (r[0], P, f, r[1], r[2])
    print(kind, 'active', c, 'violations', neg, 'min log ratio', w0[0], '\n f', w0[2], 'u', w0[3], 'w', w0[4], '\n P', w0[1].tolist(), flush=True)
def par(z, K): iu = np.triu_indices(K, 1); A = np.zeros((K, K)); A[iu] = np.exp(np.clip(z[:len(iu[0])], -12, 0)); A = A+A.T; return np.eye(K)*0+A
best = (9,)
t0 = time.time()
while time.time()-t0 < 100:
    K = int(rng.integers(3, 6)); m = K*(K-1)//2; sg = np.where(rng.random(K) < .5, 1., -1.)
    def fun(z):
        A = par(z, K); d = 1-A.sum(1)
        if d.min() < 0: return 5-d.min()
        P = A+np.diag(d); f = sg*np.exp(-np.abs(z[m:])); f = f/np.abs(f).max(); r = ratio(P, f); return r[0] if r[3] < 1-1e-7 else 1+r[0]
    o = minimize(fun, np.concatenate([rng.normal(size=m)-2, np.abs(rng.normal(size=K))*.3]), method='Nelder-Mead', options=dict(maxiter=600))
    if o.fun < best[0]: best = (o.fun, o.x, K, sg)
z, K, sg = best[1:]; m = K*(K-1)//2; A = par(z, K); P = A+np.diag(1-A.sum(1)); f = sg*np.exp(-np.abs(z[m:])); print('optimised min', best[0], 'K', K, 'f', f/np.abs(f).max(), '\n P', P.tolist())
