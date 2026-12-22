# Curated by Paata Ivanisvili
# Remark R2 of audit_hostile_A.md: bodies K other than balls, n = 3.  L(e,t) = average over w in K of log|e+tw|, K in isotropic position (E w w^T = I/3).
# If L(e,t) > 0 for all unit vectors e and t > 0, then f = (1+|x|^2)^(-alpha/2) with small alpha satisfies M_lambda^K f <= (1+C lambda^2) f, so the gain is of the exact order lambda^2 for large p.
# Printed: the minimum over e (300 directions) and t (60 values) of L(e,t)/min(t^2,1).  For the ball the value for small t is E|w|^2 (1/2-1/3) = 1/6.
import numpy as np
rng = np.random.default_rng(3); M = 400000
def iso(w): C = w.T@w/len(w)*3; return w@np.linalg.inv(np.linalg.cholesky(C)).T
def ball(m): d = rng.normal(size=(m, 3)); return d/np.linalg.norm(d, axis=1)[:, None]*rng.random(m)[:, None]**(1/3)
def rej(cond, box, m):
    out = []; k = 0
    while k < m: w = (2*rng.random((2*m, 3))-1)*box; w = w[cond(w)]; out.append(w); k += len(w)
    return np.concatenate(out)[:m]
B = {'ball': ball(M), 'cube': 2*rng.random((M, 3))-1, 'cross-polytope': rej(lambda w: np.abs(w).sum(1) < 1, 1, M), 'double cone': rej(lambda w: np.hypot(w[:, 0], w[:, 1])+np.abs(w[:, 2]) < 1, 1, M),
     'cylinder': rej(lambda w: np.hypot(w[:, 0], w[:, 1]) < 1, 1, M), 'l^{1.2} x interval hull': rej(lambda w: (np.abs(w)**1.2).sum(1) < 1, 1, M)}
E = rng.normal(size=(300, 3)); E[:3] = np.eye(3); E[3] = 1; E /= np.linalg.norm(E, axis=1)[:, None]; T = np.logspace(-.8, 1.3, 60)
for name, w in B.items():
    w = iso(w); w2 = (w**2).sum(1); best = (9,)
    for e in E:
        c2 = (w@e)**2
        for t in T[::3]:
            v = .25*np.mean(np.log(np.maximum((1+t*t*w2)**2-4*t*t*c2, 1e-300)))/min(t*t, 1)
            if v < best[0]: best = (v, t, np.round(e, 2))
    print(f'{name}: min L/min(t^2,1) = {best[0]:.4f} at t = {best[1]:.2f}, e = {best[2]}', flush=True)
