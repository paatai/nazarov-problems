# Curated by Paata Ivanisvili
# A9, Proposition 9.2: tests with accurate values of M.  The proof uses n only through q' = -pbar'/n, so n is a free parameter and the proposition can be
# tested in the plane, where M = perimeter/4 exactly.  Random configurations and local minimisation of M-(max_k J_k + max(A,D)).
import numpy as np, sys
from math import pi, sqrt
from scipy.optimize import minimize
N = 4000; ph = (np.arange(N) + .5)/N*pi/2; S, C = np.sin(ph), np.cos(ph); KA = np.linspace(0, 1, 21)
def lower(c, t, y, m, n, full=False):
    th = t*y; k = KA[:, None]; R2 = 1 - th + k*th*(y - t) - k*k*m*m; V = th - k*th*(y - t) - k*k*th*th
    J = .5*np.maximum(t*C, k*th*C + np.sqrt(np.maximum(0, R2*S*S - V*C*C))).mean(1)*pi/2; A = .5*np.maximum(c*C, np.sqrt(np.maximum(0, S*S - th))).mean()*pi/2
    D = .5*np.maximum(np.maximum(c*C, np.sqrt(np.maximum(0, m*m/th*S*S - th*C*C))), .5*((c + y)*C + (m/t - sqrt(max(0, 1 - t*t))/n)*S)).mean()*pi/2 if th > 0 else 0
    return (J, A, D) if full else J.max() + max(A, D)
def per(P):          # perimeter of the convex hull of a few points in the plane via support function: exact by angles
    from scipy.spatial import ConvexHull
    try: return ConvexHull(P).area
    except Exception: d = P[:, None] - P[None]; return 2*np.sqrt((d**2).sum(-1)).max()
def conf(an, lw, va, c, n):
    """contact points at the angles an; weights from softmax lw projected to sum l p = 0 (3 points: unique; more: split into triangles)"""
    P = np.c_[np.cos(an), np.sin(an)]; k = len(an); lam = np.zeros(k); tot = 0
    for i in range(k):
        for j in range(i):
            for l in range(j):
                M = np.array([[P[i, 0], P[j, 0], P[l, 0]], [P[i, 1], P[j, 1], P[l, 1]], [1, 1, 1]])
                if abs(np.linalg.det(M)) < 1e-12: continue
                x = np.linalg.solve(M, [0, 0, 1])
                if x.min() >= 0: w = np.exp(lw[(i*7 + j*3 + l) % len(lw)]); lam[[i, j, l]] += w*x; tot += w
    if tot == 0: return None
    lam /= tot; v = np.array([np.cos(va), np.sin(va)]); tau = P @ v; t = -tau[lam > 0].min(); return P, lam, v, tau, t
def diff(x, k, n, det=False):
    r = conf(x[:k], x[k:k + 3], x[k + 3], 0, n)
    if r is None: return 9
    P, lam, v, tau, t = r; c = max(t, min(1, x[k + 4]))
    if not 1e-9 < t <= 1: return 9
    th = lam @ tau**2; m = np.linalg.norm((lam*tau) @ (P - tau[:, None]*v)); y = th/t; i = np.where((tau < -t + 1e-12) & (lam > 0))[0][0]; q = c*v - (P[i] + t*v)/n
    if np.linalg.norm(q) > 1: return 9
    use = np.vstack([P[lam > 0], q]); M = per(use)/4; b = lower(c, t, y, m, n); assert y <= 1 + 1e-9 and m <= t*sqrt(max(0, 1 - y*y)) + 1e-9
    return (M - b, M, b, c, t, y, m, tau, lam) if det else M - b
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
for n in (2, 7, 1000):
    best = (9, None, 0); cnt = 0; vals = []
    for it in range(400):
        k = int(rng.integers(3, 6)); x0 = np.r_[rng.uniform(0, 2*pi, k), rng.normal(size=3), rng.uniform(0, 2*pi), rng.uniform(.6, 1)]; f = diff(x0, k, n)
        if f > 5: continue
        cnt += 1; vals.append(f)
        if it % 8 == 0:
            r = minimize(diff, x0, args=(k, n), method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-6, fatol=1e-9)); f = r.fun; x0 = r.x
        if f < best[0]: best = (f, x0, k)
    d = diff(best[1], best[2], n, True); print('n=%d: %d random planar configurations, min over random %.5f; after local minimisation %.6f at c=%.3f t=%.3f y=%.3f m=%.3f (M=%.5f), tau=%s, lam=%s' % (n, cnt, min(vals), best[0], d[3], d[4], d[5], d[6], d[1], np.round(d[7], 3), np.round(d[8], 3)), flush=True)
