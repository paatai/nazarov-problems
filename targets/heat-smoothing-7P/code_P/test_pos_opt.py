# Curated by Paata Ivanisvili
# Targeted minimisation of the normalised second derivative of M+(s) (alpha = 1, u >= 0, exact cone maximum by enumeration) over chains and f; K = 3, 4.  q = M''/(M'^2+small).
import numpy as np, time, sys
from scipy.optimize import minimize
from test_pos1 import mplus
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=5, suppress=True, linewidth=170)
def build(z, K):
    m = K*(K-1)//2; A = np.zeros((K, K)); iu = np.triu_indices(K, 1); A[iu] = np.exp(np.clip(z[:m], -9, 3)); A = A+A.T; L = np.diag(A.sum(1))-A; w, V = np.linalg.eigh(L); L = L/w[-1]; w, V = np.linalg.eigh(L); f = z[m:m+K]; return L, w, V, f/np.abs(f).max(), np.exp(np.clip(z[-1], -3, 1.6))
def q(z, K, h=.01):
    L, w, V, f, s = build(z, K); d = h*s; r0 = mplus(L, w, V, f, s); m0 = r0[0]; act = m0 < np.log(r0[2])-1e-7; m1, m2 = mplus(L, w, V, f, s-d)[0], mplus(L, w, V, f, s+d)[0]; return (m1+m2-2*m0)/d**2/(((m2-m1)/(2*d))**2+1e-3), act, r0[1]
t0 = time.time(); best = {3: (9,), 4: (9,)}; n = {3: 0, 4: 0}
while time.time()-t0 < 270:
    K = 3 if rng.random() < .5 else 4; m = K*(K-1)//2; z0 = np.concatenate([rng.normal(size=m)*2, rng.normal(size=K), [rng.uniform(-1.5, 1.2)]])
    try:
        if not q(z0, K)[1]: continue
        o = minimize(lambda z: (lambda r: r[0] if r[1] else 5+r[0])(q(z, K)), z0, method='Nelder-Mead', options=dict(maxiter=250, maxfev=350))
    except Exception: continue
    n[K] += 1
    if o.fun < best[K][0]: best[K] = (o.fun, o.x)
for K in (3, 4):
    L, w, V, f, s = build(best[K][1], K); r = [q(best[K][1], K, h) for h in (.03, .01, .003)]; print(f'K={K}: runs {n[K]}, min M\'\'/M\'^2 = {best[K][0]:+.6f}; with steps .03,.01,.003: {[round(float(x[0]), 6) for x in r]}; u {r[1][2]}, f {f}, s {s:.4f}, L {L.tolist()}', flush=True)
