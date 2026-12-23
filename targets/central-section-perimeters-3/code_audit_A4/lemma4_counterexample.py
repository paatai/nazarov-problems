# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, 6.3: explicit counterexample to "then P is allowed as one more vertex", checked without a grid:
# all chains A0, (V1), (P), (V2), (V3), E with V_i on the boundary of R are optimized by continuous local optimization from many starts.
import numpy as np, sys
from scipy.optimize import minimize
from lemma4_example import I, M1
def chainval(pts, r0, lam):   # pts: vertices after A0, last one is E
    v = -r0 * np.log(pts[0][0] / (2 * r0)) + lam * np.hypot(pts[0][0], pts[0][1] - r0)
    for a, b in zip(pts[:-1], pts[1:]): v += -I(*a, *b) + lam * np.hypot(b[0] - a[0], b[1] - a[1])
    return v
def bd(th, r0, re, t0, te, R):
    S, C = np.sin(th), np.cos(th); A, B = C - t0 * S, S - te * C; r = R
    if A > 1e-14: r = min(r, r0 / A)
    if B > 1e-14: r = min(r, re / B)
    return np.array([r * S, r * C])
def withP(pts, P, r0):        # insert P if the chain passes below P
    full = [np.array([0., r0])] + pts; aP = np.arctan2(P[0], P[1]); out = [pts[0]] if np.arctan2(*full[1]) <= aP else []
    for a, b in zip(full[:-1], full[1:]):
        if np.arctan2(a[0], a[1]) < aP < np.arctan2(b[0], b[1]):
            cr = (P[0] - a[0]) * (b[1] - a[1]) - (P[1] - a[1]) * (b[0] - a[0])   # >0: P below the edge
            new = [b] if cr >= -1e-15 else [P, b]; k = [i for i, q in enumerate(pts) if q is b][0]; return pts[:k] + new + pts[k + 1:]
    return pts
def best_boundary(par, lam, P, rng, starts=60):
    r0, re, t0, te, R = par; E = np.array([re, 0.]); best = (-9, None)
    for nv in (0, 1, 2, 3, 4):
        def f(q):
            th = np.sort(np.abs(q)); 
            if len(th) and (th[-1] >= np.pi / 2 - 1e-7 or th[0] < 1e-7): return 9.
            return -chainval(withP([bd(t, *par) for t in th] + [E], P, r0), r0, lam)
        if nv == 0: v = -f(np.zeros(0)); best = max(best, (v, ()), key=lambda u: u[0]); continue
        for _ in range(starts):
            q0 = np.sort(np.exp(rng.uniform(np.log(1e-4), np.log(np.pi / 2 - .01), nv))); r = minimize(f, q0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13, maxiter=4000))
            if -r.fun > best[0]: best = (-r.fun, tuple(np.sort(np.abs(r.x))))
    return best
if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for lab, par, lam, P in (('general region', (1.0142, .6968, np.tan(np.radians(77.7)), -.3, 1.2017), 1.377, (.1233, 1.0411)), ('slope bound of the note', (1.1343, .6431, min(np.sqrt(1.1343 ** 2 / .56 ** 2 - 1), 1.1343 / .6431), 0., 1.1994), 1.047, (.0517, 1.1763))):
        r0, re, t0, te, R = par; P = np.array(P); d = P - np.array([re, 0]); b = np.arctan(P[1] / (re - P[0])); sig = re * np.tan(b)
        a = np.linspace(.5, min(np.arctan(t0), np.pi - b - 1e-3), 400001); g = lam * np.cos(a) * np.tan((a + b) / 2) - 1; k = np.where((g[:-1] > 0) & (g[1:] <= 0))[0][-1]; a = a[k]
        z = (sig - r0) / (np.tan(a) + np.tan(b)); V = np.array([z, r0 + z * np.tan(a)]); m2 = chainval([V, np.array([re, 0.])], r0, lam)
        bb = best_boundary(par, lam, P, rng); m1, _ = M1(r0, re, t0, te, R, lam, P, 400, True)
        print(lab, ': rho0 %.4f rho_e %.4f slope bound %.4f R %.4f lambda %.4f P (%.4f, %.4f) |P| %.4f' % (r0, re, t0, R, lam, *P, np.hypot(*P)))
        print('   V = (%.6f, %.6f), |V| = %.4f < R, slope of A0V %.4f < bound; value with V: %.6f' % (*V, np.hypot(*V), np.tan(a), m2))
        print('   best chain with vertices on dR + {P}: continuous optimization %.6f (angles %s), dynamic program %.6f;  EXCESS %.6f' % (bb[0], np.round(bb[1], 5), m1, m2 - max(bb[0], m1)))
