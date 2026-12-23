# Curated by Paata Ivanisvili
"""Paper audit 2 of version 3 (draft 2): numerical tests of three places. Evidence only, no proof.

(1) Lemmas 3.2 and 3.3: the constants stay bounded for h/kappa between 1e-3 and 1e6.
(2) lambda_0 = - int_{y'>0} K_1 Theta_c  for the model Theta = -lam_e sin(ax) sin(y): value a.
(3) the cut-offs of Lemmas 6.2 and 6.4: D_t chi <= 0 for the model velocity
    (sin(ax) cos y, -a cos(ax) sin y) plus the worst perturbation of size b*L.
    Points are given by offsets from the grid, so that distances like e^-150 are exact.
    Here kappa = e^-L with L = 600, b = kappa^(1/3+dl), dl = 0.1, and the speed-up factor 1+eps, eps = 0.05
    (in the paper dl = 10 eps with eps <= 1/500; the logic of the signs is the same).
Usage: python3 fronts_and_cutoffs_audit.py
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(5)


# ---------------------------------------------------------------- (1)
def front(h, kap=1.0):
    """B_y for B = P_kap * f0(./h) with f0(y) = clip(y,-1,1), b_+ = 1, in closed form"""
    # arctan u - arctan v written with arctan2, without cancellation for large y
    return lambda y: np.arctan2(2 * h * kap, kap ** 2 + (y - h) * (y + h)) / (np.pi * h)


worst = dict(a_low=np.inf, a_up=0, a_up2=0, b_low=np.inf, b_up=0, A=0, B=0, C=np.inf, D=0)
xg, wg = np.polynomial.legendre.leggauss(60)
for h in np.geomspace(1e-3, 1e6, 19):
    By = front(h)
    de = h + 1
    y = np.concatenate([[0], np.geomspace(1e-3, 1e8, 200)])
    worst["a_low"] = min(worst["a_low"], (By(y) * (y + de) ** 2).min())
    worst["a_up"] = max(worst["a_up"], (By(y) * (y + de)).max())
    yy = y[y >= 2 * h]
    worst["a_up2"] = max(worst["a_up2"], (By(yy) * yy ** 2).max())
    yy = y[(y >= 2 * de) & (y < 1e5 * max(1, h) ** 0.5 * 10)]
    # 1-B by quadrature of B_y to avoid cancellation
    for v in yy[::6]:
        t = 0.5 * (xg + 1)                       # substitution s = v/t
        oneB = np.sum(0.5 * wg * By(v / t) * v / t ** 2)
        worst["b_low"] = min(worst["b_low"], oneB * v)
        worst["b_up"] = max(worst["b_up"], oneB * v)
    # Lemma 3.3: random y >= 0 and Z
    for _ in range(1500):
        yv = 10 ** rng.uniform(-3, 7)
        Z = rng.choice([-1, 1]) * 10 ** rng.uniform(-3, 7) if rng.random() < .5 else yv * (1 + rng.normal() * 10 ** rng.uniform(-4, 0))
        lo, hi = min(yv, Z), max(yv, Z)
        # nodes adapted to the scales
        br = np.unique(np.clip(np.concatenate([[lo, hi], [s * m for s in (-1, 1) for m in np.geomspace(1e-3, 1e8, 45)], [0, h, -h]]), lo, hi))
        a, b = br[:-1], br[1:]
        s = (0.5 * (b - a))[:, None] * xg[None, :] + (0.5 * (a + b))[:, None]
        q = (0.5 * (b - a))[:, None] * wg[None, :]
        p = np.sum(q * np.abs(s - yv) * By(s))
        w = np.sum(q * By(s))
        ay = yv + de
        if p < 1e-280:
            continue
        worst["A"] = max(worst["A"], w * w * ay / p)
        bound = np.sqrt(p) + 8 * p if yv >= 4 * h else np.sqrt(h * p)
        worst["B"] = max(worst["B"], (w * yv - 8 * p) / np.sqrt(p) if yv >= 4 * h else w * yv / np.sqrt(h * p))
        worst["C"] = min(worst["C"], p / min(1, (Z - yv) ** 2 / ay ** 2))
        if yv >= 20 * de:
            t = 0.5 * (xg + 1)
            oneB = np.sum(0.5 * wg * By(yv / t) * yv / t ** 2)
            if w <= 0.5 * oneB:
                worst["D"] = max(worst["D"], p / (w * w * yv ** 2))
print("(1) Lemma 3.2(a): B_y (|y|+delta)^2/(kappa b_+) >= %.3f, B_y (|y|+delta)/b_+ <= %.3f, B_y y^2/(kappa b_+) <= %.3f for |y| >= 2h" % (worst["a_low"], worst["a_up"], worst["a_up2"]))
print("    Lemma 3.2(b): (b_+-B) y/(kappa b_+) in [%.3f, %.3f]" % (worst["b_low"], worst["b_up"]))
print("    Lemma 3.3: (a) C >= %.3f; (b) C >= %.3f; (c) c <= %.4f; (d) C >= %.3f" % (worst["A"], worst["B"], worst["C"], worst["D"]))

# ---------------------------------------------------------------- (2)
a, lam_e = 0.75, 1.25


def inner(phi):
    c, s = np.cos(phi), np.sin(phi)
    p, q = a * abs(c), s
    # int_0^oo sin(p r) sin(q r) r^-2 dr = pi/2 * min(p,q)
    return 3 * abs(c) * s / np.pi * np.pi / 2 * min(p, q)


val = 2 * quad(inner, 0, np.arctan(a))[0] + 2 * quad(inner, np.arctan(a), np.pi / 2)[0]
print("(2) lam_e * int_{y'>0} K_1 sin(ax) sin(y) = %.10f (a = %.2f)" % (lam_e * val, a))

# ---------------------------------------------------------------- (3)
L, dl, eps = 600.0, 0.1, 0.05
lam0 = a
kap = np.exp(-L)
b = np.exp(-L * (1 / 3 + dl))
Y0, a0 = b * L ** 2, b * L ** 3
r1, C2 = 0.05, 40.0
s0 = 1.0                                   # plays the role of s; psi = e has no plateau, only the geometry is used
lgbk = L * (2 / 3 - dl)                     # log(b/kappa)
T1 = (1 + eps) / lam0 * lgbk
t1 = np.log(0.5 * r1 / Y0) / ((1 + eps) * lam0)


def st(r):                                 # C^2 step: 0 for r<=0, 1 for r>=1
    r = np.clip(r, 0, 1)
    return r ** 3 * (10 - 15 * r + 6 * r * r)


def dst(r):
    r = np.clip(r, 0, 1)
    return 30 * r * r * (1 - r) ** 2


chi1, dchi1 = st, dst
chi0 = lambda r: 1 - st(np.abs(r) - 1)
dchi0 = lambda r: -np.sign(r) * dst(np.abs(r) - 1)


def geometry(n, xc, yc, ximax, etamax):
    """random offsets, log-uniform; returns quantities of the model flow"""
    xi = rng.choice([-1, 1], n) * np.exp(rng.uniform(-L * 0.9, np.log(ximax), n))
    et = rng.choice([-1, 1], n) * np.exp(rng.uniform(-L * 0.9, np.log(etamax), n))
    k = rng.random(n) < 0.3
    xi[k] = rng.uniform(-ximax, ximax, k.sum())
    k = rng.random(n) < 0.3
    et[k] = rng.uniform(-etamax, etamax, k.sum())
    sx, cx = xc[1] * np.sin(a * xi), xc[1] * np.cos(a * xi)      # sin, cos of a x at x = xc + xi, xc in {0, pi/a}
    sy, cy = yc[1] * np.sin(et), yc[1] * np.cos(et)
    return xi, et, sx * sy, sx * cy, -a * cx * sy, a * cx * sy, sx * cy   # psi, u1, u2, psi_x, psi_y


def test_plateau1(n=1500000):
    worst_val, npos = -np.inf, 0
    tot = 0
    for xc in ((0.0, 1.0), (np.pi / a, -1.0)):
        for yc in ((0.0, 1.0), (np.pi, -1.0), (2 * np.pi, 1.0)):
            t = rng.uniform(0, T1, n)
            k = rng.random(n) < 0.25
            t[k] = np.clip(t1 + rng.uniform(-3, 3, k.sum()), 0, T1)
            xi, et, psi, u1, u2, px, py = geometry(n, xc, yc, np.pi / (2 * a), np.pi / 2)
            if yc[0] == 0.0:
                et = np.abs(et)
            if yc[0] > 6:
                et = -np.abs(et)
            sx, cx = xc[1] * np.sin(a * xi), xc[1] * np.cos(a * xi)
            sy, cy = yc[1] * np.sin(et), yc[1] * np.cos(et)
            psi, u1, u2, px, py = sx * sy, sx * cy, -a * cx * sy, a * cx * sy, sx * cy
            near0 = xc[0] == 0.0
            d3 = np.pi / a - np.abs(xi) if near0 else np.abs(xi)
            d3x = -np.sign(xi) if near0 else np.sign(xi)
            if yc[0] == 0.0:
                d2, d2y, yv = et, 1.0, et
            elif yc[0] > 6:
                d2, d2y, yv = -et, -1.0, 2 * np.pi + et
            else:
                d2 = np.pi - np.abs(et)
                d2y, yv = -np.sign(et), np.pi + et
            # cut-offs: value, d/dt, d/dx, d/dy
            a1 = (1 + t / L) * a0
            r = psi / a1
            c1 = (1 - chi0(r), dchi0(r) * r * (a0 / L) / a1, -dchi0(r) * px / a1, -dchi0(r) * py / a1)
            y1 = Y0 * np.exp((1 + eps) * lam0 * t)
            eta, deta = 1 - st(t - t1), -dst(t - t1)
            r = 2 * d2 / y1 - 1
            c2 = (eta * chi1(r), deta * chi1(r) - eta * dchi1(r) * 2 * d2 / y1 * (1 + eps) * lam0, 0 * t, eta * dchi1(r) * 2 * d2y / y1)
            x1 = C2 * a0 / r1 * np.exp((1 + eps) * lam0 * np.maximum(t - t1, 0))
            rx, ry = 2 * d3 / x1 - 1, 2 * d2 / r1 - 1
            dx1 = np.where(t > t1, (1 + eps) * lam0, 0.0)
            c3 = (chi1(rx) * chi1(ry), -dchi1(rx) * 2 * d3 / x1 * dx1 * chi1(ry), dchi1(rx) * 2 * d3x / x1 * chi1(ry), chi1(rx) * dchi1(ry) * 2 * d2y / r1)
            if near0:
                X = xi
                c4 = (chi0(X / r1) * chi1(2 * yv / Y0 - 1) * chi0(yv / r1), 0 * t,
                      dchi0(X / r1) / r1 * chi1(2 * yv / Y0 - 1) * chi0(yv / r1),
                      chi0(X / r1) * (dchi1(2 * yv / Y0 - 1) * 2 / Y0 * chi0(yv / r1) + chi1(2 * yv / Y0 - 1) * dchi0(yv / r1) / r1))
            else:
                c4 = (0 * t, 0 * t, 0 * t, 0 * t)
            cs = [c1, c2, c3, c4]
            a2 = (2 - t / L) * s0 / 64
            r = psi / a2
            co = (chi0(r), dchi0(r) * r * (s0 / 64 / L) / a2, dchi0(r) * px / a2, dchi0(r) * py / a2)
            prod = np.ones(n)
            for c in cs:
                prod = prod * (1 - c[0])
            br = 1 - prod
            dt, gx, gy = br * co[1], br * co[2], br * co[3]
            for i, c in enumerate(cs):
                oth = np.ones(n)
                for j, cc in enumerate(cs):
                    if j != i:
                        oth = oth * (1 - cc[0])
                dt = dt + co[0] * oth * c[1]
                gx = gx + co[0] * oth * c[2]
                gy = gy + co[0] * oth * c[3]
            D = dt + u1 * gx + u2 * gy + b * L * np.hypot(gx, gy)
            size = np.abs(dt) + np.abs(u1 * gx) + np.abs(u2 * gy) + 1e-300
            rel = D / size
            act = size > 1e-12
            tot += act.sum()
            npos += (rel[act] > 1e-9).sum()
            worst_val = max(worst_val, rel[act].max())
    return worst_val, npos, tot


w, npos, tot = test_plateau1()
print("(3) Lemma 6.2: %d active points, %d with D_t chi > 0, largest relative value %.2e" % (tot, npos, w))


def test_plateau2(ye, n=1500000):
    """Lemma 6.4: chi_a chi_X chi_A chi_b for y > 0; V = -a sin y, tau(y) = log cot(y/2)/a; Y = b*kappa^-ye"""
    rho = np.exp(-L / 5)
    Y = b * np.exp(L * ye)
    X, Xp = 2 * rho, 2.5 * rho
    T = lgbk / lam0
    npos, tot, worst_val = 0, 0, -np.inf
    tauf = lambda y, near: (-np.log(np.tan(y / 2)) if near else np.log(np.tan(y / 2))) / a   # y: distance from 0 or pi
    for yc in (0.0, np.pi):
        tt = rng.uniform(0, T, n)
        t = tt * rng.random(n)
        A = (1 + eps) * tt - tauf(4 * Y, True) + 1
        dist = np.exp(rng.uniform(np.log(Y) - 8, np.log(np.pi / 2), n))
        # concentrate on the transition of chi_A
        k = rng.random(n) < 0.6
        target = (1 + eps) * t - A + rng.uniform(-0.5, 1.5, n)
        cand = 2 * np.arctan(np.exp(-a * target)) if yc == 0 else 2 * np.arctan(np.exp(a * target))
        ok = k & (cand < np.pi / 2) & (cand > 0)
        dist[ok] = cand[ok]
        xi = rng.choice([-1, 1], n) * np.exp(rng.uniform(np.log(a0) - 5, np.log(r1), n))
        k = rng.random(n) < 0.4
        xi[k] = np.sign(xi[k]) * np.minimum(rng.uniform(0.5, 5, k.sum()) * a0 / np.sin(dist[k]), r1)
        k = rng.random(n) < 0.3
        xi[k] = rng.uniform(-3 * rho, 3 * rho, k.sum())
        sy, cy = np.sin(dist), np.cos(dist) if yc == 0 else -np.cos(dist)
        sx, cx = np.sin(a * xi), np.cos(a * xi)
        psi, u1, u2, px, py = sx * sy, sx * cy, -a * cx * sy, a * cx * sy, sx * cy
        aa = (2 - t / L) * a0
        r = psi / aa
        ca = (chi0(r), dchi0(r) * r * (a0 / L) / aa, dchi0(r) * px / aa, dchi0(r) * py / aa)
        r = tauf(dist, yc == 0) - (1 + eps) * t + A
        cA = (chi1(r), -dchi1(r) * (1 + eps), 0 * t, -dchi1(r) / (a * sy))
        if yc == 0:
            r = (np.abs(xi) - X) / (Xp - X)
            cX = (1 - st(r), 0 * t, -dst(r) * np.sign(xi) / (Xp - X), 0 * t)
            yb = np.minimum(r1 / 4, 0.5 * Y * np.exp(lam0 * (tt - t) / 2))
            dyb = np.where(yb < r1 / 4, -0.5 * lam0, 0.0)
            r = 2 * dist / yb - 1
            cb = (chi1(r), -dchi1(r) * 2 * dist / yb * dyb, 0 * t, dchi1(r) * 2 / yb)
        else:
            cX = cb = (1 + 0 * t, 0 * t, 0 * t, 0 * t)
        cs = [ca, cA, cX, cb]
        dt = gx = gy = 0
        for i, c in enumerate(cs):
            oth = np.ones(n)
            for j, cc in enumerate(cs):
                if j != i:
                    oth = oth * cc[0]
            dt, gx, gy = dt + oth * c[1], gx + oth * c[2], gy + oth * c[3]
        D = dt + u1 * gx + u2 * gy + b * L * np.hypot(gx, gy)
        size = np.abs(dt) + np.abs(u1 * gx) + np.abs(u2 * gy) + 1e-300
        act = size > 1e-12
        rel = D[act] / size[act]
        tot += act.sum()
        npos += (rel > 1e-9).sum()
        worst_val = max(worst_val, rel.max())
        chi = ca[0] * cA[0] * cX[0] * cb[0]
        if yc > 0:
            print("    near (0,pi): smallest pi-y on supp chi: exponent %.4f of kappa; b has %.4f; largest |x| there: exponent %.4f"
                  % (np.log(dist[chi > 0].min()) / -L, 1 / 3 + dl, np.log(np.abs(xi[chi > 0]).max()) / -L))
    return worst_val, npos, tot


for ye, text in ((0.05, "Y >> b L^2, as in the paper"), (0.01, "control: Y = 400 b < b L^2 violates the hypothesis, so the sign must fail")):
    w, npos, tot = test_plateau2(ye)
    print("    Lemma 6.4 (%s): %d active points, %d with D_t chi > 0, largest relative value %.2e" % (text, tot, npos, w))
