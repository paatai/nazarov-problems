"""Polygonal barriers Gamma = P -> Q_1 -> ... -> P' (floating point search; numerical only).
Segment [a, b]: inner normal n = -i (b - a) (R lies to the right of the counterclockwise path), line Re(w conj(n)) = r_seg,
crossing quantity  G = (r_seg - Re(conj(n) wc)) |w^3 - 1|^2 - D Re(n w^2 (conj(w)^3 - 1))  (> 0 required)."""
import numpy as np
from scipy.optimize import minimize
from clib import field, best_chord, chord_ok


def path_ok(verts):
    """Lemma C1 (a), (b) for a polygon: arg P in (300,360), arg P' in (120,180), |P| = |P'| = 1, interior vertices in
    the open disc, lifted arguments strictly increasing with steps < 180 deg, no vertex on a ray."""
    a = np.degrees(np.angle(np.asarray(verts)))
    a = np.where(a < 0, a + 360, a)
    if not (300 < a[0] < 360 and 120 < a[-1] < 180):
        return False
    if any(abs(v) >= 1 for v in verts[1:-1]):
        return False
    lift = [a[0]]
    for x in a[1:]:
        y = x
        while y <= lift[-1]:
            y += 360
        if y - lift[-1] >= 180:
            return False
        lift.append(y)
    if lift[-1] - 360 != a[-1] and not (480 < lift[-1] < 540):
        return False
    if any(abs((x % 60)) < 1e-9 for x in a[1:-1]):
        return False
    return 480 < lift[-1] < 540


def seg_margin(a, b, wc, rho, ns=600, normalized=True):
    s = np.linspace(0, 1, ns)
    w = a + s * (b - a)
    n = -1j * (b - a)
    n = n / abs(n)
    D = np.abs(w - wc) ** 2 + rho ** 2
    g = (((w - wc) * np.conj(n)).real) / D - (n * w ** 2 / (w ** 3 - 1)).real
    if not normalized:
        return g.min()
    return (3 * g / np.abs(field(w, wc, rho))).min()


def poly_margin(verts, wc, rho, ns=600):
    return min(seg_margin(verts[i], verts[i + 1], wc, rho, ns) for i in range(len(verts) - 1))


def unpack(p, m):
    P = np.exp(1j * np.radians(p[0])); Pp = np.exp(1j * np.radians(p[1]))
    Q = [p[2 + 2 * j] + 1j * p[3 + 2 * j] for j in range(m)]
    return [P] + Q + [Pp]


def best_poly(wc, rho, m=1, starts=None, ns=300):
    """maximise the normalised margin over polygons with m interior vertices, starting from the best chord."""
    mc, th, r = best_chord(wc, rho)
    e = np.exp(1j * th); h = np.sqrt(1 - r * r)
    P0 = e * (r - 1j * h); P1 = e * (r + 1j * h)
    a0 = np.degrees(np.angle(P0)) % 360; a1 = np.degrees(np.angle(P1)) % 360
    x0 = [a0, a1]
    for j in range(m):
        q = P0 + (j + 1) / (m + 1) * (P1 - P0)
        x0 += [q.real, q.imag]
    def f(p):
        v = unpack(p, m)
        if not path_ok(v):
            return 10.0
        return -poly_margin(v, wc, rho, ns)
    best = (-f(np.array(x0)), np.array(x0))
    for trial in range(3 if starts is None else starts):
        xs = np.array(x0) + (0 if trial == 0 else np.random.default_rng(trial).normal(0, 0.05, len(x0)) * np.r_[[20, 20], [1] * (2 * m)])
        res = minimize(f, xs, method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-8, maxiter=3000, adaptive=True))
        if -res.fun > best[0]:
            best = (-res.fun, res.x)
    v = unpack(best[1], m)
    return poly_margin(v, wc, rho, 3000), v, (mc, th, r)
