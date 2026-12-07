"""Numerical sanity checks (evidence only) for constructor B.
(1) -grad_S U(x) is a positive multiple of the initial velocity of the shorter geodesic from x to h(x),
    h(z) = z - N p(z)/p'(z), with spherical norm (N/2) cot(d(x,h(x))/2).
(2) N = 3: h = phi o h0 o phi^{-1}, h0(w) = 1/w^2, phi Moebius with phi(1,w,w^2) = (a1,a2,a3).
(3) N = 3: on the circumcircle and on the three circles phi(omega^k R), the descending field points into the small cap.
"""
import numpy as np
rng = np.random.default_rng(1)

def istereo(z):
    r2 = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, r2 - 1]) / (1 + r2)

def stereo(x):
    return (x[0] + 1j * x[1]) / (1 - x[2])

def sgrad(x, A):  # spherical gradient of U = sum log|x - a|
    d = x - A
    g = np.sum(d / np.sum(d * d, 1)[:, None], 0)
    return g - x * (x @ g)

def hmap(z, alpha):
    p = np.poly(alpha)
    return z - len(alpha) * np.polyval(p, z) / np.polyval(np.polyder(p), z)

def geo_dir(x, y):  # unit initial velocity of the shorter geodesic from x to y
    v = y - x * (x @ y)
    return v / np.linalg.norm(v)

worst = 0
for N in (3, 4, 5, 7):
    for trial in range(200):
        alpha = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        A = np.array([istereo(a) for a in alpha])
        z = rng.standard_normal() + 1j * rng.standard_normal()
        x = istereo(z)
        y = istereo(hmap(z, alpha))
        g = -sgrad(x, A)
        d = np.arccos(np.clip(x @ y, -1, 1))
        pred = 0.5 * N / np.tan(d / 2) * geo_dir(x, y)
        worst = max(worst, np.linalg.norm(g - pred) / np.linalg.norm(g))
print("(1) max relative error of -grad U vs (N/2)cot(d/2) * dir(x->h(x)):", worst)

def moebius_from3(z1, z2, z3, w1, w2, w3):
    # matrix sending w_k -> z_k
    def to01inf(a, b, c):  # matrix sending a->0, b->1, c->inf
        return np.array([[b - c, -a * (b - c)], [b - a, -c * (b - a)]], complex)
    Mw = to01inf(w1, w2, w3); Mz = to01inf(z1, z2, z3)
    return np.linalg.inv(Mz) @ Mw

def mob(M, w):
    return (M[0, 0] * w + M[0, 1]) / (M[1, 0] * w + M[1, 1])

om = np.exp(2j * np.pi / 3)
worst = 0
for trial in range(500):
    alpha = rng.standard_normal(3) + 1j * rng.standard_normal(3)
    M = moebius_from3(*alpha, 1, om, om ** 2)
    w = rng.standard_normal() + 1j * rng.standard_normal()
    lhs = hmap(mob(M, w), alpha)
    rhs = mob(M, 1 / w ** 2)
    worst = max(worst, np.linalg.norm(istereo(lhs) - istereo(rhs)))
print("(2) max chordal |h(phi(w)) - phi(1/w^2)|:", worst)

# (3) barrier circles
bad = 0; tot = 0; minmargin = 1e9
for trial in range(300):
    alpha = rng.standard_normal(3) + 1j * rng.standard_normal(3)
    A = np.array([istereo(a) for a in alpha])
    M = moebius_from3(*alpha, 1, om, om ** 2)
    circles = [np.exp(1j * t) for t in np.linspace(0, 2 * np.pi, 400, endpoint=False)]
    lines = [[om ** k * s for s in np.concatenate([np.tan(np.linspace(-1.55, 1.55, 300))])] for k in range(3)]
    for curve in [circles] + lines:
        P = np.array([istereo(mob(M, w)) for w in curve])
        # plane of the circle: n.x = c  (fit through 3 points)
        n = np.cross(P[50] - P[0], P[100] - P[0]); n /= np.linalg.norm(n)
        cval = n @ P[0]
        if cval < 0:
            n, cval = -n, -cval           # small cap = {n.x > cval}
        for x in P:
            if np.min(np.linalg.norm(A - x, axis=1)) < 1e-3:
                continue
            g = -sgrad(x, A)
            tot += 1
            m = (n @ g) / np.linalg.norm(g)
            minmargin = min(minmargin, m)
            if m <= 0:
                bad += 1
print("(3) points tested:", tot, " with descending field not pointing into small cap:", bad, " min normalised margin:", minmargin)
