"""Constructor E numerics (evidence only, never proof).

Convention: e(g) = (sin g, cos g), angles from the axis; h(g) = h_M(e(g)), rho(g) = rho_M(e(g));
B(psi) = normal angles at q(psi) = rho(psi) e(psi).

A. Lemma G1 on random convex polygons:
   rho'(psi+) = -rho max_B tan(beta-psi),  rho'(psi-) = -rho min_B tan(beta-psi).
B. Decay of l_e(r) = Lip(rho on [pi/2-r, pi/2+r]) for superellipses |x|^p+|y|^p<=1:
   C^1 but not C^{1,1} at (1,0) for 1<p<2 (expected l_e ~ r^(p-1) -> 0), corner for p=1 (l_e -> 1).
C. Local Lemma L near the equator for the same superellipses:
   0 <= h-rho <= Lip(rho on arc[g, sigma(g)]) |sigma-g| <= l_e(y+delta_e(y)) |h'|/h.
D. One-sided corner: disc cut by a chord ending at e(a): one-sided Lipschitz constants and G1 at psi=a.
Single thread, runs in a few seconds.
"""
import numpy as np

rng = np.random.default_rng(20261210)


def polygon(nfaces):
    beta = np.sort(rng.uniform(0, 2 * np.pi, nfaces))
    gaps = np.diff(np.concatenate([beta, [beta[0] + 2 * np.pi]]))
    if gaps.max() >= np.pi / 2:
        return None
    c = rng.uniform(0.7, 1.3, nfaces)
    return beta, c


def rho_poly(psi, beta, c):
    cs = np.cos(beta[None, :] - np.atleast_1d(psi)[:, None])
    vals = np.where(cs > 1e-14, c[None, :] / np.where(cs > 1e-14, cs, 1.0), np.inf)
    return vals.min(axis=1), vals


def wrap(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


def part_A(ntrials=200):
    t = 1e-7
    err_edge = 0.0
    err_vert = 0.0
    nvert = 0
    for _ in range(ntrials):
        P = None
        while P is None:
            P = polygon(int(rng.integers(5, 12)))
        beta, c = P
        psi = rng.uniform(0, 2 * np.pi, 20)
        r, vals = rho_poly(psi, beta, c)
        j = vals.argmin(axis=1)
        d = wrap(beta[j] - psi)
        pred = -r * np.tan(d)
        fd = (rho_poly(psi + t, beta, c)[0] - rho_poly(psi - t, beta, c)[0]) / (2 * t)
        err_edge = max(err_edge, np.max(np.abs(fd - pred) / (1 + np.abs(pred))))
        grid = np.linspace(0, 2 * np.pi, 20001)
        _, vg = rho_poly(grid, beta, c)
        jg = vg.argmin(axis=1)
        idx = np.nonzero(jg[1:] != jg[:-1])[0]
        for i in idx[:6]:
            lo, hi = grid[i], grid[i + 1]
            j0, j1 = jg[i], jg[i + 1]
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                _, vm = rho_poly(mid, beta, c)
                if vm[0, j0] <= vm[0, j1]:
                    lo = mid
                else:
                    hi = mid
            pv = 0.5 * (lo + hi)
            rv = rho_poly(pv, beta, c)[0][0]
            d0, d1 = wrap(beta[j0] - pv), wrap(beta[j1] - pv)
            dlo, dhi = min(d0, d1), max(d0, d1)
            pred_plus = -rv * np.tan(dhi)
            pred_minus = -rv * np.tan(dlo)
            s = 1e-6
            fd_plus = (rho_poly(pv + s, beta, c)[0][0] - rv) / s
            fd_minus = (rv - rho_poly(pv - s, beta, c)[0][0]) / s
            e = max(abs(fd_plus - pred_plus), abs(fd_minus - pred_minus)) / (1 + abs(pred_plus) + abs(pred_minus))
            err_vert = max(err_vert, e)
            nvert += 1
    print("A. Lemma G1 on random polygons")
    print(f"   edge points : max rel. error of rho' vs -rho tan(beta-psi)          = {err_edge:.2e}")
    print(f"   vertices    : max rel. error of one-sided rho' vs G1 ({nvert} vertices) = {err_vert:.2e}")


def rho_se(psi, p):
    return (np.abs(np.sin(psi)) ** p + np.abs(np.cos(psi)) ** p) ** (-1.0 / p)


def drho_se(psi, p):
    s, c = np.sin(psi), np.cos(psi)
    S = np.abs(s) ** p + np.abs(c) ** p
    return -S ** (-1.0 / p - 1) * (np.abs(s) ** (p - 1) * np.sign(s) * c - np.abs(c) ** (p - 1) * np.sign(c) * s)


def h_se(g, p):
    q = p / (p - 1) if p > 1 else np.inf
    s, c = np.abs(np.sin(g)), np.abs(np.cos(g))
    if np.isinf(q):
        return np.maximum(s, c)
    return (s ** q + c ** q) ** (1.0 / q)


def dh_se(g, p):
    q = p / (p - 1)
    s, c = np.sin(g), np.cos(g)
    S = np.abs(s) ** q + np.abs(c) ** q
    return S ** (1.0 / q - 1) * (np.abs(s) ** (q - 1) * np.sign(s) * c - np.abs(c) ** (q - 1) * np.sign(c) * s)


def lip_rho(lo, hi, p, n=4001):
    x = np.linspace(lo, hi, n)
    return np.max(np.abs(drho_se(x, p)))


def part_B():
    print("B. l_e(r) = Lip(rho on [pi/2-r, pi/2+r]) for |x|^p+|y|^p<=1")
    rs = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5]
    for p in [1.0, 1.2, 1.5, 1.8, 2.0, 3.0]:
        vals = [lip_rho(np.pi / 2 - r, np.pi / 2 + r, p) for r in rs]
        slope = np.polyfit(np.log(rs[1:]), np.log(np.maximum(vals[1:], 1e-300)), 1)[0]
        print(f"   p={p:3.1f}: " + "  ".join(f"{v:.2e}" for v in vals) + f"   log-slope {slope:5.2f}")
    print("   (p=1: equatorial corner, l_e -> 1; 1<p<2: C^1, not C^{1,1}, l_e ~ r^(p-1) -> 0)")


def part_C():
    print("C. local Lemma L at g = pi/2 - y (superellipses, 1<p<2 and p>=2)")
    worst = 0.0
    viol = 0
    for p in [1.2, 1.5, 1.8, 2.5, 4.0]:
        for y in np.geomspace(1e-5, 0.5, 40):
            g = np.pi / 2 - y
            h = h_se(g, p)
            dh = dh_se(g, p)
            sig = g + np.arctan(dh / h)
            r = rho_se(g, p)
            lo, hi = min(g, sig), max(g, sig)
            lip_arc = lip_rho(lo, hi, p, 2001)
            ys = np.linspace(0, y, 200)
            delta_e = np.max(np.abs(dh_se(np.concatenate([np.pi / 2 - ys, np.pi / 2 + ys]), p))
                             / h_se(np.concatenate([np.pi / 2 - ys, np.pi / 2 + ys]), p))
            l_e = lip_rho(np.pi / 2 - y - delta_e, np.pi / 2 + y + delta_e, p, 4001)
            gap = h - r
            b1 = lip_arc * abs(sig - g)
            b2 = l_e * abs(dh) / h
            if gap < -1e-13 or gap > b1 * (1 + 1e-6) + 1e-14 or b1 > b2 * (1 + 1e-6) + 1e-14:
                viol += 1
            if b2 > 0:
                worst = max(worst, gap / b2)
    print(f"   violations: {viol};  max (h-rho)/(l_e(y+delta_e)|h'|/h) = {worst:.3f}")


def part_D():
    a, a1 = 0.6, 0.4
    cut = np.cos(a - a1)

    def rho_cut(psi):
        cs = np.cos(a1 - psi)
        return np.minimum(1.0, np.where(cs > 0, cut / np.where(cs > 0, cs, 1.0), np.inf))

    s = 1e-7
    right = (rho_cut(a + s) - rho_cut(a)) / s
    left = (rho_cut(a) - rho_cut(a - s)) / s
    print("D. one-sided corner at e(a) (disc cut by the chord with normal a1 < a); B(a) = [a1, a]")
    print(f"   rho'(a+) = {right:+.6f}  (G1: -rho*max tan(beta-a) = {0.0:+.6f})")
    print(f"   rho'(a-) = {left:+.6f}  (G1: -rho*min tan(beta-a) = {np.tan(a - a1):+.6f})")
    for r in [1e-1, 1e-2, 1e-3]:
        xr = np.linspace(a, a + r, 2001)
        xl = np.linspace(a - r, a, 2001)
        lr = np.max(np.abs(np.diff(rho_cut(xr)) / np.diff(xr)))
        ll = np.max(np.abs(np.diff(rho_cut(xl)) / np.diff(xl)))
        print(f"   r={r:.0e}: Lip right = {lr:.2e}, Lip left = {ll:.2e}")
    g = np.linspace(a, a + 0.2, 5)
    print("   h - 1 on the right of a (circle side): ", np.round(np.ones_like(g) - 1, 12))
    g = np.linspace(a1, a, 5)
    print("   h - 1 on [a1, a] (corner side, = cos(g-a)-1 < 0):", np.round(np.cos(g - a) - 1, 6))


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
