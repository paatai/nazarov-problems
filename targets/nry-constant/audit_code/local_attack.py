"""Hostile audit: targeted local attacks around the claimed extremal configuration (evidence only).

(a) Polygons in the class Q with N pieces (N = 2..5), finite ell (log10 ell in [0, 6]), free strip slope, value computed
    DIRECTLY from the vertices (shoelace + edge lengths, mpmath 30 digits).  Starts: the optimal sheared pentagon
    (s*, t*) and random perturbations of it (extra kinks, finite ell, changed slopes).  We report the best value and
    whether it ever exceeds kappa.
(b) Class C directly: step functions with K free breakpoints (K = 2..4), h nondecreasing, w+h nonincreasing,
    w >= 0, int w <= 1, value J0 computed exactly for step functions.  Starts: the claimed optimum and perturbations.
"""
import random
import numpy as np
import mpmath as mp
from scipy.optimize import minimize

mp.mp.dps = 30
KAPPA = mp.mpf('0.090286582958070280889014091047957348799')
TS, SS = 0.22282105163041863839, 1.0500151073625272798
rng = np.random.default_rng(99)


def poly_value(V):
    n = len(V)
    A2 = Mx = P = Mp = mp.mpf(0)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        cr = x0 * y1 - x1 * y0
        A2 += cr
        Mx += (x0 + x1) * cr
        L = mp.sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
        P += L
        Mp += L * (x0 + x1) / 2
    return Mp / P - Mx / (3 * A2)


def polygon(params, N):
    """params: z (N-1 breakpoint logits), log10 ell, kappa_rel (strip slope / ell), bu (N), bl (N) excess slopes."""
    z = params[:N - 1]
    xs = [mp.mpf(-1)] + sorted(mp.mpf(-1) + 1 / (1 + mp.exp(-mp.mpf(float(v)))) for v in z) + [mp.mpf(0)]
    lg = min(max(float(params[N - 1]), 0.0), 6.0)
    ell = mp.mpf(10) ** lg
    k = mp.mpf(float(params[N])) * ell
    bu = [mp.mpf(float(v)) ** 2 * ell for v in params[N + 1:2 * N + 1]]
    bl = [mp.mpf(float(v)) ** 2 * ell for v in params[2 * N + 1:3 * N + 1]]
    su = [k + sum(bu[i:]) for i in range(N)]  # nonincreasing, >= k
    sl = [k - sum(bl[i:]) for i in range(N)]  # nondecreasing, <= k
    tot = sum((su[i] - sl[i]) * (xs[i + 1] - xs[i]) for i in range(N))
    if tot > ell:
        f = ell / tot
        su = [k + (v - k) * f for v in su]
        sl = [k + (v - k) * f for v in sl]
    up, lo = [ell], [mp.mpf(0)]
    for i in reversed(range(N)):
        up.insert(0, up[0] - su[i] * (xs[i + 1] - xs[i]))
        lo.insert(0, lo[0] - sl[i] * (xs[i + 1] - xs[i]))
    V = [(xs[i], lo[i]) for i in range(N + 1)] + [(xs[i], up[i]) for i in reversed(range(N + 1))]
    W = []
    for p in V:
        if not W or abs(p[0] - W[-1][0]) + abs(p[1] - W[-1][1]) > 0:
            W.append(p)
    if abs(W[0][0] - W[-1][0]) + abs(W[0][1] - W[-1][1]) == 0:
        W.pop()
    return W, ell


def start_optimal(N, lg):
    """optimal sheared pentagon embedded in N pieces: kink at -t*, U slope = k = s* ell, L slopes 0 | s* ell."""
    xk = -TS
    others = list(np.sort(rng.uniform(-1, 0, N - 2)))
    bps = sorted([xk] + others)
    z = [np.log((b + 1) / (-b)) for b in bps]
    bu = [0.0] * N
    bl = [0.0] * N
    # L slope on piece i: k - sum_{j>=i} bl_j ; want 0 on pieces left of the kink, k on pieces right of it
    ik = bps.index(xk)  # pieces 0..ik are left of the kink
    bl[ik] = np.sqrt(SS)
    return np.array(z + [lg, SS] + bu + bl)


def attack_polygons():
    best_overall = mp.mpf(-1)
    for N in (2, 3, 4, 5):
        best = mp.mpf(-1)
        for trial in range(12):
            lg = rng.uniform(1, 6)
            p0 = start_optimal(N, lg) + (rng.normal(0, 0.05, 3 * N + 1) if trial else 0)
            f = lambda p: -float(poly_value(polygon(p, N)[0]))
            r = minimize(f, p0, method='Nelder-Mead', options={'maxiter': 4000 * N, 'xatol': 1e-12, 'fatol': 1e-17})
            V, ell = polygon(r.x, N)
            v = poly_value(V)
            if v > best:
                best, bell = v, ell
        print("(a) N=%d: best direct c_p - c_a = %s at ell = %.3g;  kappa - best = %s;  exceeds kappa: %s"
              % (N, mp.nstr(best, 15), float(bell), mp.nstr(KAPPA - best, 5), best > KAPPA))
        best_overall = max(best_overall, best)
    return best_overall


def J0_steps(bps, h, w):
    """bps: -1 = b0 < ... < bK = 0 ; h, w constant on pieces"""
    xs = [mp.mpf(b) for b in bps]
    K = len(xs) - 1
    Wr = [mp.mpf(1)]
    for i in reversed(range(K)):
        Wr.insert(0, Wr[0] - w[i] * (xs[i + 1] - xs[i]))
    A = sum((Wr[i] + Wr[i + 1]) / 2 * (xs[i + 1] - xs[i]) for i in range(K))
    Ma = sum((xs[i + 1] - xs[i]) * (xs[i] * (2 * Wr[i] + Wr[i + 1]) + xs[i + 1] * (Wr[i] + 2 * Wr[i + 1])) / 6 for i in range(K))
    H = sum(h[i] * (xs[i + 1] - xs[i]) for i in range(K))
    X = sum(h[i] * (xs[i + 1] ** 2 - xs[i] ** 2) / 2 for i in range(K))
    return (-A + 2 * X) / (2 + 2 * H) - Ma / A


def classC(p, K):
    z = p[:K - 1]
    bps = [-1.0] + sorted(-1 + 1 / (1 + np.exp(-v)) for v in z) + [0.0]
    dh = np.array(p[K - 1:2 * K - 1]) ** 2          # increments of h (h nondecreasing)
    h = np.cumsum(dh)
    dg = np.array(p[2 * K - 1:3 * K - 1]) ** 2      # g = w + h nonincreasing, g_K = h_K + dg_K
    g = h[-1] + np.cumsum(dg[::-1])[::-1]
    w = g - h
    tot = float(np.sum(w * np.diff(bps)))
    if tot > 1:
        w, h = w / tot, h / tot
    return bps, [mp.mpf(float(v)) for v in h], [mp.mpf(float(v)) for v in w]


def attack_classC():
    best_overall = mp.mpf(-1)
    for K in (2, 3, 4):
        best = mp.mpf(-1)
        for trial in range(15):
            # start: optimum h = s* 1[-t*,0), w = s* 1(-1,-t*), embedded with K pieces
            bps = sorted([-TS] + list(rng.uniform(-1, 0, K - 2)))
            z = [np.log((b + 1) / (-b)) for b in bps]
            ik = bps.index(-TS)
            dh = [0.0] * K
            dh[ik + 1] = np.sqrt(SS)
            dg = [0.0] * K
            dg[-1] = 0.0
            hh = np.cumsum(np.array(dh) ** 2)
            # g = w + h = s* everywhere: g_K = h_K + dg_K^2 = s*  (dg_K = 0), other dg = 0
            p0 = np.array(z + dh + dg) + (rng.normal(0, 0.05, 3 * K - 1) if trial else 0)
            f = lambda p: -float(J0_steps(*classC(p, K)))
            r = minimize(f, p0, method='Nelder-Mead', options={'maxiter': 6000 * K, 'xatol': 1e-13, 'fatol': 1e-18})
            v = J0_steps(*classC(r.x, K))
            best = max(best, v)
        print("(b) class C, K=%d pieces: best J0 = %s;  kappa - best = %s;  exceeds kappa (beyond 1e-25): %s"
              % (K, mp.nstr(best, 20), mp.nstr(KAPPA - best, 5), best > KAPPA + mp.mpf('1e-25')))
        best_overall = max(best_overall, best)
    return best_overall


if __name__ == "__main__":
    a = attack_polygons()
    b = attack_classC()
    print("overall: polygons best %s, class C best %s, kappa %s" % (mp.nstr(a, 15), mp.nstr(b, 20), mp.nstr(KAPPA, 20)))
