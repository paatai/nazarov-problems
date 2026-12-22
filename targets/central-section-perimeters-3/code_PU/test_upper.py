# Curated by Paata Ivanisvili
"""Sanity tests in floating point for PLANAR_UPPER.md (no part of the proof).
1. Sigma (series in planar_upper.py) against numerical integration of the definition (1.1).
2. The extremal curve of Remark 2.4 (arcs, segment, reflection), discretized: perimeter 2 pi at the optimal lambda, a(S) = bound.
3. Random origin-symmetric convex polygons of perimeter 2 pi: a(S) - (T(rho0,x)+0.00115) for every vertex/edge point and support slope."""
import numpy as np, os
from scipy.integrate import quad
from flint import arb
import planar_upper as P
T = np.loadtxt(os.path.join(P.HERE, 'upper_table.txt'))
def Tb(r, x):
    a = (r - .56) * 100; i = min(int(a), 65); b = abs(x) * 40; k = min(int(b), 79); s = a - i; t = b - k
    return (1 - s) * ((1 - t) * T[i, k] + t * T[i, k + 1]) + s * ((1 - t) * T[i + 1, k] + t * T[i + 1, k + 1])
rng = np.random.default_rng(1); e = 0
for _ in range(30):
    l, x = rng.uniform(.5, 2.4), rng.uniform(0, 1.9)
    q = l * quad(lambda m: np.exp(l * np.sin(m)) * np.sin(m), 0, np.pi, epsabs=1e-13)[0] + 2 * quad(lambda t: np.sinh(l * t / np.hypot(1, t)), 0, x, epsabs=1e-13)[0]
    e = max(e, abs(q - float(P.sigma(arb(l), arb(x)))) / q)
print("1. largest relative difference of Sigma: %.1e" % e)

def halfint(V, r0):
    """int_0^(pi/2) (rho-r0) dr/sin r for the polygonal arc V[0]=(0,r0),...,V[-1]=(z,0); exact formula of Section 6.3"""
    z, s = V[:, 0], V[:, 1]; tot = r0 * np.log(z[1] / (2 * r0))
    for j in range(1, len(z) - 1):
        if abs(z[j + 1] - z[j]) < 1e-13: tot += (s[j] - s[j + 1]) / z[j] * 1.0; continue      # vertical edge: limit of sigma*log
        sg = (s[j] * z[j + 1] - s[j + 1] * z[j]) / (z[j + 1] - z[j]); tot += sg * np.log(z[j + 1] / z[j])
    return tot
def length(V): return np.sqrt((np.diff(V, axis=0) ** 2).sum(1)).sum()

w = 0; per = 0
for r0, x in [(.58, .1), (.7, .5), (.9, 0.), (.9, .9), (1., 1.2), (1.1, 1.5), (1.2, .3), (1.2, 1.8)]:
    l, U = P.best(r0, x); al = np.arctan(x); E = lambda m: np.exp(l * np.sin(m)); S = P.sigf(l, x)
    from scipy.optimize import brentq
    I = lambda a, b: quad(lambda m: E(m) * np.sin(m), a, b, epsabs=1e-13)[0]
    mp = brentq(lambda m: l * I(-al, m) - x * E(-al) - S / 2, 0, np.pi - al); arcs = []
    for sgn, ms, me in ((1, -al, mp), (-1, al, np.pi - mp)):
        z0 = r0 / (E(-ms) * S / 2); m = np.linspace(ms, me, 4001); z = z0 * E(m) / E(ms)
        f = l * z * np.sin(m); s = np.concatenate(([0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(m)))); s = s[-1] - s
        arcs.append(np.vstack(([0, r0], np.c_[z, s])))
    L = sum(length(V) for V in arcs); a = sum(halfint(V, r0) for V in arcs)
    per = max(per, abs(L - np.pi)); w = max(w, abs(a - U))
print("2. extremal curves: |half perimeter - pi| <= %.1e, |a(S)-bound| <= %.1e" % (per, w))

best = -9; cnt = 0
for _ in range(4000):
    n = rng.integers(2, 7); ph = np.sort(rng.uniform(0, np.pi, n)); rr = rng.uniform(.5, 1.6, n)
    pts = np.c_[rr * np.cos(ph), rr * np.sin(ph)]; pts = np.vstack((pts, -pts))
    from scipy.spatial import ConvexHull
    try: h = ConvexHull(pts)
    except Exception: continue
    V = pts[h.vertices]; V = V * 2 * np.pi / np.sqrt(((np.roll(V, -1, 0) - V) ** 2).sum(1)).sum(); m = len(V)
    for j in range(m // 2):
        for t in (0., rng.uniform(.05, .95)):
            A = (1 - t) * V[j] + t * V[(j + 1) % m]; r0 = np.hypot(*A)
            ref = np.arctan2(A[1], A[0]); W = V[np.newaxis, :, :][0]; ang = (np.arctan2(W[:, 1], W[:, 0]) - ref + np.pi) % (2 * np.pi) - np.pi
            c, s_ = A / r0; loc = np.c_[W @ np.array([-s_, c]), W @ np.array([c, s_])]       # (tangential, along A)
            sides = []
            for sg in (1, -1):
                Z = loc * [sg, 1]; a_ = sg * ang; idx = [i for i in np.argsort(a_) if 1e-9 < a_[i]]
                arc = [[0, r0]]
                for i in idx:
                    arc.append(list(Z[i]))
                    if Z[i][1] <= 0: break
                arc = np.array(arc)
                if arc[-1][1] < 0:
                    p, q = arc[-2], arc[-1]; arc[-1] = p + (q - p) * p[1] / (p[1] - q[1])
                sides.append(arc)
            sl = [(S_[1][1] - r0) / S_[1][0] for S_ in sides]                                      # slopes of the two edges at A
            aS = sum(halfint(S_, r0) for S_ in sides)
            lo, hi = sl[0], -sl[1]                                                            # support slopes x in [lo, hi]
            for x in (lo, hi):
                if .56 <= r0 <= 1.2113 and x * x <= r0 * r0 / .56 ** 2 - 1: cnt += 1; best = max(best, aS - Tb(r0, x) - .00115)
print("3. random polygons: %d admissible (point, slope) pairs, largest a(S)-(T+0.00115) = %.4f" % (cnt, best))
