# Curated by Paata Ivanisvili
# Audit: numerical test of the derivative formulas in the proof of Lemma 4' and of its conclusion.
# (i) first and second derivative of Phi along the line through P (cases (2), (3)) against finite differences;
# (ii) random local maximization over ALL polygons with 1..4 free vertices in the region above P: every final vertex off dR and different from P must be of type (E).
import numpy as np, time
T0 = time.time()
from scipy.optimize import minimize
from lemma4_example import I
rng = np.random.default_rng(1)
def chain(pts, r0, lam):
    v = -r0 * np.log(pts[0][0] / (2 * r0)) + lam * np.hypot(pts[0][0], pts[0][1] - r0)
    for a, b in zip(pts[:-1], pts[1:]): v += -I(*a, *b) + lam * np.hypot(b[0] - a[0], b[1] - a[1])
    return v
e2 = lambda a, b, lam: -I(*a, *b) + lam * np.hypot(*(b - a)); gx, gw = np.polynomial.legendre.leggauss(40); gx = (gx + 1) / 2; gw = gw / 2; err = 0
for _ in range(20000):
    A = np.array([rng.uniform(.02, 1), rng.uniform(.1, 1.1)]); m = np.sort(rng.uniform(-1.2, 2.6, 2)); l = rng.uniform(.05, .8, 2); t1, t2 = (np.array([np.cos(q), -np.sin(q)]) for q in m); V = A + l[0] * t1; B = V + l[1] * t2
    if min(V[0], B[0]) < .02 or m[1] - m[0] > 1.5 or m[1] - m[0] < .05: continue
    lam = rng.uniform(.4, 2.4); eps = m[1] - m[0]
    for case in (3, 2):
        d, Fx, L, cosf, z0 = (-t2, A, l[0], np.cos(m[1]) / np.cos(m[0]), A[0]) if case == 3 else (t1, B, l[1], None, B[0])
        f = lambda t: e2(A, V + t * d, lam) + e2(V + t * d, B, lam); h = 1e-4; d1 = (f(h) - f(-h)) / (2 * h); d2 = (f(h) - 2 * f(0) + f(-h)) / h ** 2; z = z0 + gx * (V[0] - z0); J1, J2 = (gw * gx / z).sum(), (gw * gx ** 2 / z ** 2).sum()
        a1 = lam * (1 - np.cos(eps)) - L * np.sin(eps) * J1
        a2 = lam * np.sin(eps) ** 2 / L + d[0] * L * np.sin(eps) * J2; err = max(err, abs(d1 - a1), abs(d2 - a2) * 1e-1)
print('(i) derivative formulas along the line (first: lam(1-cos e)-L sin e J1; second: lam sin^2 e/L + d_z L sin e J2, d = outward direction): largest error %.1e' % err)
MU, MS = .56, np.sqrt(np.pi ** 2 / 4 - 1); cnt = exc = other = art = 0
for trial in range(4000):
    if time.time() - T0 > 230: break
    steep = trial % 2; r0 = rng.uniform(.8, 1.2); re = rng.uniform(.56, min(1.2, np.sqrt(np.pi ** 2 / 4 - r0 ** 2))); R = rng.uniform(max(r0, re), 1.2114); t0 = rng.uniform(1, 4) if steep else rng.uniform(.1, 1.); te = rng.uniform(-.5, .5); lam = rng.uniform(.6, 2.4); aP = rng.uniform(.03, 1.4); k = rng.integers(1, 5)
    reg = lambda th: min(R, r0 / (np.cos(th) - t0 * np.sin(th)) if np.cos(th) > t0 * np.sin(th) else 9, re / (np.sin(th) - te * np.cos(th)) if np.sin(th) > te * np.cos(th) else 9)
    lo = r0 * re / (re * np.cos(aP) + r0 * np.sin(aP)); hi = reg(aP)
    if hi < lo + .01: continue
    P = rng.uniform(lo + .2 * (hi - lo), hi - .02 * (hi - lo)) * np.array([np.sin(aP), np.cos(aP)]); E = np.array([re, 0.]); A0 = np.array([0., r0])
    cr = lambda a, b, c: -((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]))
    def cons(q):
        V = q.reshape(k, 2); F = [A0] + list(V) + [E]; c = [cr(F[i], F[i + 1], F[i + 2]) for i in range(k)]; c += [r0 + t0 * V[0, 0] - V[0, 1]] + [r0 + t0 * v[0] - v[1] for v in V] + [re + te * v[1] - v[0] for v in V] + [R - np.hypot(*v) for v in V] + [F[i][1] * F[i + 1][0] - F[i][0] * F[i + 1][1] - 1e-6 for i in range(k + 1)]
        # P below every edge line (convex arc above P)
        c += [-((F[i + 1][0] - F[i][0]) * (P[1] - F[i][1]) - (F[i + 1][1] - F[i][1]) * (P[0] - F[i][0])) for i in range(k + 1)]; return np.array(c)
    th = np.sort(rng.uniform(.02, 1.5, k)); q0 = np.concatenate([[.97 * reg(t) * np.sin(t), .97 * reg(t) * np.cos(t)] for t in th])
    try: S = minimize(lambda q: -chain(list(q.reshape(k, 2)) + [E], r0, lam), q0, method='SLSQP', bounds=[(1e-5, 1.3)] * (2 * k), constraints=dict(type='ineq', fun=cons), options=dict(maxiter=400, ftol=1e-13))
    except Exception: continue
    if not S.success or cons(S.x).min() < -1e-7: continue
    def improve(x, tries=4000):
        v0 = chain(list(x.reshape(k, 2)) + [E], r0, lam); g = 0
        for sc in (1e-2, 3e-3, 1e-3, 3e-4):
            for _ in range(tries):
                y = x + sc * rng.normal(size=2 * k) * (rng.random(2 * k) < .6)
                if cons(y).min() > -1e-12: g = max(g, chain(list(y.reshape(k, 2)) + [E], r0, lam) - v0)
        for i in range(k):            # structured moves: vertex i together with coincident vertices, along the adjacent edges and vertically
            W = x.reshape(k, 2); F_ = [A0] + list(W) + [E]; same = np.hypot(*(W - W[i]).T) < 1e-4
            for q in range(k + 2):
                d = F_[q] - W[i]
                if np.hypot(*d) < 1e-3: continue
                d = d / np.hypot(*d)
                for t in (1e-2, 1e-3, 1e-4, -1e-4, -1e-3):
                    y = (W + t * d * same[:, None]).ravel()
                    if cons(y).min() > -1e-8: g = max(g, chain(list(y.reshape(k, 2)) + [E], r0, lam) - v0)
        return g
    V = S.x.reshape(k, 2); F = [A0] + list(V) + [E]; cnt += 1
    for i in range(1, k + 1):
        v = F[i]; bdry = min(r0 + t0 * v[0] - v[1], re + te * v[1] - v[0], R - np.hypot(*v)); flat = cr(F[i - 1], v, F[i + 1]) / (np.hypot(*(v - F[i - 1])) * np.hypot(*(F[i + 1] - v)) + 1e-12)
        if bdry > 1e-4 and np.hypot(*(v - P)) > 1e-3 and flat > 1e-3:
            a = np.arctan2(v[1] - F[i - 1][1], v[0] - F[i - 1][0]); b = -np.arctan2(F[i + 1][1] - v[1], F[i + 1][0] - v[0]); onP = abs((F[i + 1][0] - v[0]) * (P[1] - v[1]) - (F[i + 1][1] - v[1]) * (P[0] - v[0])) < 1e-4
            typeE = i == 1 and onP and abs(lam * np.cos(a) * np.tan((a + b) / 2) - 1) < 2e-2 and np.tan(a) * np.sin(a + b) > .98
            gain = 0. if typeE else improve(S.x); exc += typeE; other += (not typeE and gain < 1e-9); art += (not typeE and gain >= 1e-9)
            if not typeE: print('   gain by small admissible moves %.2e;' % gain, '   other interior vertex: i=%d of %d, V=(%.4f,%.4f), P=(%.4f,%.4f), P on next edge: %s, lam*cos a*tan((a+b)/2)=%.4f, tan a sin(a+b)=%.4f, flat %.1e, message: %s' % (i, k, *v, *P, onP, lam * np.cos(a) * np.tan((a + b) / 2), np.tan(a) * np.sin(a + b), flat, S.message))
print('(ii) converged runs: %d ; interior vertices of type (E): %d ; other interior vertices at which small moves increase the value (not a local maximum): %d ; other interior vertices without such a move: %d' % (cnt, exc, art, other))
