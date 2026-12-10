"""Hostile audit E, check 2 (evidence only, never proof).

l_e(r) = Lip(rho on [pi/2 - r, pi/2 + r]) near the equatorial point (1, 0) for convex meridians that are NOT
C^{1,1} there, and the equatorial Legendre step of the E2 loop (Lemma L with l_e).  Convention e(g) = (sin g, cos g).

Examples (all with the radius normal at (1,0)):
 (i)   superellipses |x|^p + |y|^p <= 1, p = 1.1, 1.3, 1.6 (C^1, not C^{1,1}): expect l_e ~ r^(p-1);
 (ii)  log-modulus graph x = X(y) = 1 - |y|/log(1/|y|) near y = 0 (C^1, modulus 1/log): expect l_e ~ 1/log(1/r);
 (iii) polygon inscribed in the unit circle with vertices e(pi/2 +- 2^-k), k >= 3 (corners accumulate at (1,0);
       the boundary is not C^1 near the equator, but (1,0) is not a corner): expect l_e(r) -> 0;
 (iv)  facet {1} x [-t, t] (normal at (1,0) unique, but h not differentiable at pi/2): l_e -> 0 but delta_e does not;
 (v)   ridge: the rhombus |x| + |y| <= 1: l_e = 1 for all r (the case excluded by lem:R4).
For (i) and (ii) also tau(eps) = eps + l_e(eps + delta_e(eps)), delta_e(eps) = sup_{|g - pi/2| <= eps} |h'|/h, and
the inequality 0 <= h - rho <= l_e(y + delta_e(y)) |h'|/h at g = pi/2 - y (E2 Step 2).
Single thread, a few seconds.
"""
import numpy as np
from scipy.optimize import brentq

HALF_PI = np.pi / 2


# ---------- (i) superellipses ----------
def drho_se(psi, p):
    s, c = np.sin(psi), np.cos(psi)
    S = np.abs(s) ** p + np.abs(c) ** p
    return -S ** (-1.0 / p - 1) * (np.abs(s) ** (p - 1) * np.sign(s) * c - np.abs(c) ** (p - 1) * np.sign(c) * s)


def rho_se(psi, p):
    return (np.abs(np.sin(psi)) ** p + np.abs(np.cos(psi)) ** p) ** (-1.0 / p)


def h_se(g, p):
    q = p / (p - 1)
    return (np.abs(np.sin(g)) ** q + np.abs(np.cos(g)) ** q) ** (1.0 / q)


def dh_se(g, p):
    q = p / (p - 1)
    s, c = np.sin(g), np.cos(g)
    S = np.abs(s) ** q + np.abs(c) ** q
    return S ** (1.0 / q - 1) * (np.abs(s) ** (q - 1) * np.sign(s) * c - np.abs(c) ** (q - 1) * np.sign(c) * s)


def lip_se(r, p, n=20001):
    # |rho'| is even about pi/2; sample [pi/2 - r, pi/2] with points clustered at both ends
    t = r * (1 - np.cos(np.linspace(0, np.pi, n))) / 2
    return np.max(np.abs(drho_se(HALF_PI - t, p)))


# ---------- (ii) log-modulus graph ----------
def X_log(y):
    y = np.abs(y)
    return np.where(y > 0, 1 - y / np.log(1 / np.maximum(y, 1e-300)), 1.0)


def dX_log(y):
    a = np.abs(y)
    L = np.log(1 / a)
    return -np.sign(y) * (1 / L + 1 / L ** 2)


def drho_dpsi_log(y):
    X, Xp = X_log(y), dX_log(y)
    rho = np.sqrt(X ** 2 + y ** 2)
    return (X * Xp + y) * rho / (Xp * y - X)


def psi_of_y(y):
    return np.arctan2(X_log(y), y)


def lip_log(r):
    # directions within r of pi/2 correspond to |y| <= y_r with psi(y_r) = pi/2 - r
    yr = brentq(lambda y: psi_of_y(y) - (HALF_PI - r), 1e-300, 0.5)
    ys = yr * np.geomspace(1e-12, 1, 4001)
    return np.max(np.abs(drho_dpsi_log(ys)))


def support_log(g):
    """h(g) and h'(g) for the graph near (1,0), g near pi/2 (g < pi/2): maximize X(t) sin g + t cos g."""
    cot = np.cos(g) / np.sin(g)
    # stationarity: X'(t) = -cot g, i.e. 1/L + 1/L^2 = cot g with L = log(1/t)
    L = brentq(lambda L: 1 / L + 1 / L ** 2 - cot, 1e-3, 2.0 / cot + 10.0)
    t = np.exp(-L)          # may underflow to 0 for g very close to pi/2: then x = (1, 0)
    x = np.array([X_log(t), t])
    h = x[0] * np.sin(g) + x[1] * np.cos(g)
    dh = x[0] * np.cos(g) - x[1] * np.sin(g)
    return float(h), float(dh), x


# ---------- (iii) inscribed polygon with vertices accumulating at (1,0) ----------
def lip_inscribed(r, kmax=60):
    # vertices at angles pi/2 - 2^-k (k >= 3) and their mirror images; on the chord between pi/2 - 2^-k and
    # pi/2 - 2^-(k+1) the normal angle is the midpoint m_k and |rho'| = rho |tan(m_k - psi)|, maximal at the chord ends
    best = 0.0
    for k in range(3, kmax):
        a0, a1 = HALF_PI - 2.0 ** -k, HALF_PI - 2.0 ** -(k + 1)
        if HALF_PI - a1 > r:
            continue
        mk = 0.5 * (a0 + a1)
        for psi in (max(a0, HALF_PI - r), a1):
            rho = np.cos(0.5 * (a1 - a0)) / np.cos(psi - mk)
            best = max(best, rho * abs(np.tan(mk - psi)))
    return best


def main():
    rs = [1e-1, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8]
    print("l_e(r) for r =", ", ".join("%.0e" % r for r in rs))
    for p in (1.1, 1.3, 1.6):
        v = [lip_se(r, p) for r in rs]
        sl = np.polyfit(np.log(rs[2:]), np.log(v[2:]), 1)[0]
        print("  (i)   superellipse p=%.1f : " % p + "  ".join("%.2e" % x for x in v) + "   log-slope %.2f (p-1 = %.1f)" % (sl, p - 1))
    v = [lip_log(r) for r in rs]
    print("  (ii)  log modulus        : " + "  ".join("%.2e" % x for x in v)
          + "   l_e*log(1/r): " + " ".join("%.2f" % (x * np.log(1 / r)) for x, r in zip(v, rs)))
    v = [lip_inscribed(r) for r in rs]
    print("  (iii) inscribed polygon  : " + "  ".join("%.2e" % x for x in v) + "   (corners accumulate at (1,0))")
    t = 0.2
    v = [np.cos(HALF_PI - r) / np.sin(HALF_PI - r) ** 2 if r <= np.arctan(t) else np.nan for r in rs]
    print("  (iv)  facet {1}x[-t,t]   : " + "  ".join("%.2e" % x for x in v) + "   (but h'(pi/2+-) = +-t: delta_e(0+) = t)")
    print("  (v)   rhombus (ridge)    : " + "  ".join("%.2e" % 1.0 for _ in rs) + "   (rho = 1/(sin+cos): |rho'| -> 1 at pi/2)")

    print("\ntau(eps) = eps + l_e(eps + delta_e(eps)):")
    for p in (1.1, 1.3, 1.6):
        out = []
        for eps in (1e-1, 1e-2, 1e-3, 1e-4):
            gs = HALF_PI - eps * np.linspace(0, 1, 2001)
            de = np.max(np.abs(dh_se(gs, p)) / h_se(gs, p))
            out.append(eps + lip_se(eps + de, p))
        print("  superellipse p=%.1f : " % p + "  ".join("%.2e" % x for x in out))
    out = []
    for eps in (1e-1, 1e-2, 1e-3, 1e-4):
        de = max(abs(support_log(HALF_PI - y)[1]) / support_log(HALF_PI - y)[0]
                 for y in eps * np.linspace(1e-3, 1, 400))
        out.append(eps + lip_log(eps + de))
    print("  log modulus        : " + "  ".join("%.2e" % x for x in out) + "   (slow, but -> 0)")

    print("\nE2 Step 2 (Lemma L at g = pi/2 - y with l_e(y + delta_e(y))):")
    for p in (1.1, 1.3, 1.6):
        worst, viol = 0.0, 0
        for y in np.geomspace(1e-6, 0.5, 60):
            g = HALF_PI - y
            h, dh, r = h_se(g, p), dh_se(g, p), rho_se(g, p)
            gs = HALF_PI - y * np.linspace(0, 1, 801)
            de = np.max(np.abs(dh_se(gs, p)) / h_se(gs, p))
            bound = lip_se(y + de, p) * abs(dh) / h
            if h - r < -1e-14 or h - r > bound * (1 + 1e-9) + 1e-15:
                viol += 1
            if bound > 0:
                worst = max(worst, (h - r) / bound)
        print("  superellipse p=%.1f : violations %d, max (h-rho)/bound = %.3f" % (p, viol, worst))
    worst, viol = 0.0, 0
    for y in np.geomspace(1e-4, 0.05, 40):
        g = HALF_PI - y
        h, dh, x = support_log(g)
        # rho at the direction g: intersect the ray e(g) with the graph
        tt = brentq(lambda t: psi_of_y(t) - g, 1e-300, 0.5)
        r = np.hypot(X_log(tt), tt)
        de = max(abs(support_log(HALF_PI - z)[1]) / support_log(HALF_PI - z)[0] for z in y * np.linspace(1e-3, 1, 200))
        bound = lip_log(y + de) * abs(dh) / h
        if h - r < -1e-14 or h - r > bound * (1 + 1e-9) + 1e-15:
            viol += 1
        if bound > 0:
            worst = max(worst, (h - r) / bound)
    print("  log modulus        : violations %d, max (h-rho)/bound = %.3f" % (viol, worst))


if __name__ == "__main__":
    main()
