"""Blind reconstruction E (busemann-petty-5-8), numerical evidence for the planar lemmas R4.

Convention: e(psi) = (sin psi, cos psi), angles measured from the y-axis (the axis of revolution).
For a convex body M with 0 in its interior, rho(psi) = rho_M(e(psi)), and B(psi) is the set of
angles beta in (psi - pi/2, psi + pi/2) of outer normals at q(psi) = rho(psi) e(psi).

Checks (mpmath, 50 digits):
  (A) R4(a), exact form: rho'(psi+) = -rho tan(beta_+ - psi), rho'(psi-) = -rho tan(beta_- - psi),
      on random convex polygons (at vertex directions and at random directions) and on random
      smooth bodies (support function = trigonometric polynomial with h + h'' > 0).
  (B) Lemma 1.3 (monotonicity at a radial normal): if psi0 in B(psi0) and |psi - psi0| < pi/2,
      then (psi - psi0)(beta - psi0) >= 0 for every beta in B(psi).
  (C) Lemma 1.5 (same-angle comparison with the LOCAL Lipschitz constant on the arc between
      gamma and sigma(gamma)): 0 <= h(gamma) - rho(gamma) <= Lip(rho; arc) |sigma - gamma|.
  (D) Convention check of the n = 4 equation H(s) G(s) = Z R^3 s, G(s) = int_0^s rho(arccos z)^3 dz,
      for ellipses E_{R,Z}.
Evidence only; no step of a proof depends on it.
"""
import random
import sys

import mpmath as mp

mp.mp.dps = 50
PI = mp.pi


def e(psi):
    return (mp.sin(psi), mp.cos(psi))


def ang(v):
    """angle psi with v = |v| e(psi)."""
    return mp.atan2(v[0], v[1])


def lift(beta, psi):
    """lift beta to (psi - pi, psi + pi]."""
    while beta - psi > PI:
        beta -= 2 * PI
    while beta - psi <= -PI:
        beta += 2 * PI
    return beta


def random_polygon(rng, nv):
    """convex polygon with 0 in its interior, vertices near a random ellipse, CCW in the standard plane."""
    a = mp.mpf(rng.uniform(0.6, 1.6))
    b = mp.mpf(rng.uniform(0.6, 1.6))
    th = sorted(rng.uniform(0, 2 * 3.141592653589793) for _ in range(nv))
    pts = [(a * mp.cos(t) * mp.mpf(rng.uniform(0.85, 1.15)), b * mp.sin(t) * mp.mpf(rng.uniform(0.85, 1.15)))
           for t in th]
    # convex hull (monotone chain)
    pts = sorted(pts)

    def cross(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    edges = []
    for i in range(len(hull)):
        p, q = hull[i], hull[(i + 1) % len(hull)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = mp.sqrt(dx * dx + dy * dy)
        n = (dy / L, -dx / L)  # outward normal for CCW order
        d = n[0] * p[0] + n[1] * p[1]
        edges.append((n, d, p, q))
    if min(ed[1] for ed in edges) <= mp.mpf('0.05'):
        return None
    return hull, edges


def poly_rho(edges, psi):
    w = e(psi)
    g = max((ed[0][0] * w[0] + ed[0][1] * w[1]) / ed[1] for ed in edges)
    return 1 / g


def poly_B(edges, psi, tol=mp.mpf(10) ** (-40)):
    """normal angles (lifted near psi) of the edges active at the boundary point in direction psi."""
    w = e(psi)
    vals = [(ed[0][0] * w[0] + ed[0][1] * w[1]) / ed[1] for ed in edges]
    g = max(vals)
    act = [i for i, v in enumerate(vals) if g - v <= tol * abs(g)]
    betas = [lift(ang(edges[i][0]), psi) for i in act]
    return min(betas), max(betas)


def poly_h(hull, beta):
    v = e(beta)
    return max(p[0] * v[0] + p[1] * v[1] for p in hull)


def check_A_B_C_polygons(rng, npoly=300):
    errA = mp.mpf(0)
    nA = 0
    viol_B = 0
    nB = 0
    worst_C = mp.mpf(0)
    viol_C = 0
    nC = 0
    for _ in range(npoly):
        out = random_polygon(rng, rng.randint(5, 25))
        if out is None:
            continue
        hull, edges = out
        dirs = [ang(p) for p in hull] + [mp.mpf(rng.uniform(-3.14, 3.14)) for _ in range(8)]
        step = mp.mpf(10) ** (-22)
        for psi in dirs:
            r0 = poly_rho(edges, psi)
            bm, bp = poly_B(edges, psi)
            dplus = (poly_rho(edges, psi + step) - r0) / step
            dminus = (r0 - poly_rho(edges, psi - step)) / step
            pred_p = -r0 * mp.tan(bp - psi)
            pred_m = -r0 * mp.tan(bm - psi)
            errA = max(errA, abs(dplus - pred_p), abs(dminus - pred_m))
            nA += 2
        # (B) radial-normal points: feet of perpendiculars inside edges, and vertices whose cone contains their angle
        radial = []
        for (n, d, p, q) in edges:
            foot = (d * n[0], d * n[1])
            t = ((foot[0] - p[0]) * (q[0] - p[0]) + (foot[1] - p[1]) * (q[1] - p[1])) / \
                ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)
            if 0 < t < 1:
                radial.append(ang(foot))
        for p in hull:
            psi0 = ang(p)
            bm, bp = poly_B(edges, psi0)
            if bm <= psi0 <= bp:
                radial.append(psi0)
        for psi0 in radial:
            samples = [psi0 + s * mp.mpf(rng.uniform(1e-6, 1.5707)) for s in (1, -1) for _ in range(40)]
            samples += [lift(ang(p), psi0) for p in hull]
            for psi in samples:
                if not (0 < abs(psi - psi0) < PI / 2):
                    continue
                bm, bp = poly_B(edges, psi)
                for beta in (bm, bp):
                    nB += 1
                    if (psi - psi0) * (beta - psi0) < -mp.mpf(10) ** (-35):
                        viol_B += 1
        # (C) same-angle comparison with the local Lipschitz constant of rho on the arc [gamma, sigma]
        for _k in range(10):
            gam = mp.mpf(rng.uniform(-3.14, 3.14))
            v = e(gam)
            vals = [p[0] * v[0] + p[1] * v[1] for p in hull]
            hv = max(vals)
            imax = vals.index(hv)
            x = hull[imax]  # support point (generic gamma: unique)
            sig = lift(ang(x), gam)
            rho_g = poly_rho(edges, gam)
            lo, hi = (gam, sig) if gam <= sig else (sig, gam)
            # exact local Lipschitz constant on [lo, hi]: max of |rho'| = rho |tan(beta - psi)| over edge pieces
            # sample densely plus breakpoints (vertex directions) in [lo, hi]
            pts = [lo + (hi - lo) * j / 400 for j in range(401)]
            pts += [lift(ang(p), gam) for p in hull if lo <= lift(ang(p), gam) <= hi]
            lip = mp.mpf(0)
            for psi in pts:
                r = poly_rho(edges, psi)
                bm, bp = poly_B(edges, psi)
                lip = max(lip, r * abs(mp.tan(bm - psi)), r * abs(mp.tan(bp - psi)))
            lhs = hv - rho_g
            rhs = lip * abs(sig - gam)
            nC += 1
            if lhs < -mp.mpf(10) ** (-40) or lhs > rhs * (1 + mp.mpf(10) ** (-30)) + mp.mpf(10) ** (-40):
                viol_C += 1
            if rhs > 0:
                worst_C = max(worst_C, lhs / rhs)
    return errA, nA, viol_B, nB, viol_C, nC, worst_C


def smooth_body(rng):
    while True:
        coef = [(j, mp.mpf(rng.uniform(-1, 1)) * mp.mpf(0.6) / j ** 3, mp.mpf(rng.uniform(-1, 1)) * mp.mpf(0.6) / j ** 3)
                for j in range(2, 7)]

        def h(b, coef=coef):
            return 1 + sum(a * mp.cos(j * b) + c * mp.sin(j * b) for j, a, c in coef)

        def h1(b, coef=coef):
            return sum(-j * a * mp.sin(j * b) + j * c * mp.cos(j * b) for j, a, c in coef)

        def h2(b, coef=coef):
            return sum(-j * j * a * mp.cos(j * b) - j * j * c * mp.sin(j * b) for j, a, c in coef)

        if min(h(mp.mpf(k) / 50) + h2(mp.mpf(k) / 50) for k in range(315)) > mp.mpf('0.05'):
            return h, h1, h2


def check_A_smooth(rng, nbody=40):
    err = mp.mpf(0)
    n = 0
    for _ in range(nbody):
        h, h1, h2 = smooth_body(rng)

        def sigma(b):
            return b + mp.atan(h1(b) / h(b))

        def rho_at(psi):
            b = mp.findroot(lambda bb: sigma(bb) - psi, psi)
            return mp.sqrt(h(b) ** 2 + h1(b) ** 2), b

        for _k in range(6):
            psi = mp.mpf(rng.uniform(-3.1, 3.1))
            r0, b0 = rho_at(psi)
            step = mp.mpf(10) ** (-20)
            rp, _ = rho_at(psi + step)
            rm, _ = rho_at(psi - step)
            dq = (rp - rm) / (2 * step)
            pred = -r0 * mp.tan(b0 - psi)
            err = max(err, abs(dq - pred))
            n += 1
    return err, n


def check_D():
    worst = mp.mpf(0)
    for (R, Z) in [(mp.mpf('1.3'), mp.mpf('0.7')), (mp.mpf('0.6'), mp.mpf('2.2')), (mp.mpf(1), mp.mpf(1))]:
        def g(z):
            return ((1 - z * z) / R ** 2 + z * z / Z ** 2) ** (-mp.mpf(3) / 2)

        for s in [mp.mpf('0.1'), mp.mpf('0.45'), mp.mpf('0.8'), mp.mpf(1)]:
            G = mp.quad(g, [0, s])
            H = mp.sqrt(R ** 2 * s ** 2 + Z ** 2 * (1 - s ** 2))
            worst = max(worst, abs(H * G / (Z * R ** 3 * s) - 1))
    return worst


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(seed)
    errA, nA, vB, nB, vC, nC, wC = check_A_B_C_polygons(rng)
    print(f"seed {seed}")
    print(f"(A) polygons: {nA} one-sided derivatives, max |difference quotient - (-rho tan(beta_pm - psi))| = {mp.nstr(errA, 3)}")
    print(f"(B) Lemma 1.3: {nB} checks at radial-normal points, violations = {vB}")
    print(f"(C) Lemma 1.5 (local Lipschitz constant on the arc): {nC} checks, violations = {vC}, max ratio = {mp.nstr(wC, 6)}")
    errS, nS = check_A_smooth(rng)
    print(f"(A) smooth bodies: {nS} derivatives, max |central difference - (-rho tan(beta - psi))| = {mp.nstr(errS, 3)}")
    print(f"(D) ellipses, n = 4 equation H G = Z R^3 s: max relative error = {mp.nstr(check_D(), 3)}")
