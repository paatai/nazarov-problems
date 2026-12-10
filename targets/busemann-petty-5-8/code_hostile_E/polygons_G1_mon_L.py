"""Hostile audit E, check 1 (evidence only, never proof).

Independent implementation (vertex representation, ray-edge intersection; not the half-plane code of code_E/).
Convention of constructor E: e(g) = (sin g, cos g), so the angle of a point (x, y) is atan2(x, y) (from the axis,
clockwise).  B(psi) = normal angles at q(psi) = rho(psi) e(psi), lifted into (psi - pi/2, psi + pi/2).

Tests on random convex polygons containing 0 in the interior:
 (a) Lemma G1(a) at vertex directions: one-sided difference quotients of rho (step 1e-7 and 1e-9) against
     rho'(psi+) = -rho * tan(max B - psi) and rho'(psi-) = -rho * tan(min B - psi).
 (b) (Mon): psi0 < psi1 < psi0 + pi, beta_i in B(psi_i)  =>  beta0 <= beta1 (generic points and vertices).
 (c) E1 Step 5 mechanism: if beta_a in B(a) and beta_a < g < beta_a + pi/2, then sigma(g) >= a.
 (d) Lemma L, local form: 0 <= h(g) - rho(g) <= Lip(rho on arc[g, sigma(g)]) |sigma - g| <= Lip_arc |h'|/h,
     with the exact arc Lipschitz constant of the polygon (max of |rho'| at sub-arc ends, by monotonicity on edges).
Single thread, a few seconds.
"""
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(777)
TWO_PI = 2 * np.pi


def lift(x, center):
    """Representative of the angle x in (center - pi, center + pi]."""
    return center + ((x - center + np.pi) % TWO_PI) - np.pi


def make_polygon():
    while True:
        n = int(rng.integers(5, 16))
        t = rng.uniform(0, TWO_PI, n)
        r = rng.uniform(0.5, 1.5, n)
        pts = np.c_[r * np.cos(t), r * np.sin(t)] + rng.normal(0, 0.05, 2)
        hull = ConvexHull(pts)
        V = pts[hull.vertices]          # counterclockwise in standard orientation
        # 0 must be interior: all offsets positive
        d = np.roll(V, -1, axis=0) - V
        nrm = np.c_[d[:, 1], -d[:, 0]]
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        c = np.einsum('ij,ij->i', nrm, V)
        if c.min() > 0.05:
            return V, nrm, c


def ang(p):
    return np.arctan2(p[..., 0], p[..., 1])       # e-convention angle of a vector


def e(g):
    return np.array([np.sin(g), np.cos(g)])


def rho_poly(psi, V, nrm, c):
    """Ray-edge intersection: find edge whose endpoints' angles bracket psi."""
    u = e(psi)
    best = np.inf
    m = len(V)
    for i in range(m):
        a, b = V[i], V[(i + 1) % m]
        # solve s*u = a + t (b - a), t in [0,1], s > 0
        M = np.array([[u[0], a[0] - b[0]], [u[1], a[1] - b[1]]])
        det = np.linalg.det(M)
        if abs(det) < 1e-15:
            continue
        s, t = np.linalg.solve(M, a)
        if s > 0 and -1e-12 <= t <= 1 + 1e-12:
            best = min(best, s)
    return best


def normals_at_vertex(i, V, nrm):
    """Normal angles at vertex i: edges i-1 (ending at i) and i (starting at i)."""
    m = len(V)
    psi = ang(V[i])
    b1 = lift(ang(nrm[(i - 1) % m]), psi)
    b2 = lift(ang(nrm[i]), psi)
    return psi, min(b1, b2), max(b1, b2)


def support(g, V):
    vals = V @ e(g)
    j = int(np.argmax(vals))
    return vals[j], V[j]


def edge_of(psi, V, nrm):
    """Index of the edge hit by the ray at psi (generic psi)."""
    u = e(psi)
    m = len(V)
    for i in range(m):
        a, b = V[i], V[(i + 1) % m]
        M = np.array([[u[0], a[0] - b[0]], [u[1], a[1] - b[1]]])
        if abs(np.linalg.det(M)) < 1e-15:
            continue
        s, t = np.linalg.solve(M, a)
        if s > 0 and 0 <= t <= 1:
            return i
    return None


def abs_drho(psi, V, nrm, c, side):
    """|rho'(psi +/-)| from the edge on the given side (side=+1 right, -1 left)."""
    i = edge_of(psi + side * 1e-10, V, nrm)
    beta = lift(ang(nrm[i]), psi)
    return rho_poly(psi, V, nrm, c) * abs(np.tan(beta - psi))


def lip_arc(lo, hi, V, nrm, c):
    """Exact Lipschitz constant of rho on [lo, hi] for a polygon."""
    pts = [lo, hi]
    for v in V:
        a = lift(ang(v), 0.5 * (lo + hi))
        if lo < a < hi:
            pts.append(a)
    best = 0.0
    for p in pts:
        for side in (+1, -1):
            if (side == +1 and p < hi) or (side == -1 and p > lo):
                best = max(best, abs_drho(p, V, nrm, c, side))
    return best


def main():
    err_a, n_a = 0.0, 0
    viol_b, n_b = 0, 0
    viol_c, n_c = 0, 0
    viol_d, n_d, worst_d = 0, 0, 0.0
    for _ in range(150):
        V, nrm, c = make_polygon()
        m = len(V)
        # (a) G1 at vertex directions
        for i in range(m):
            psi, bmin, bmax = normals_at_vertex(i, V, nrm)
            r0 = rho_poly(psi, V, nrm, c)
            for step in (1e-7, 1e-9):
                dp = (rho_poly(psi + step, V, nrm, c) - r0) / step
                dm = (r0 - rho_poly(psi - step, V, nrm, c)) / step
                pp = -r0 * np.tan(bmax - psi)
                pm = -r0 * np.tan(bmin - psi)
                tol = 1.0 + abs(pp) + abs(pm)
                err_a = max(err_a, abs(dp - pp) / tol, abs(dm - pm) / tol)
            n_a += 1
        # (b) (Mon) at generic points and vertices
        cand = list(rng.uniform(0, TWO_PI, 30)) + [ang(v) for v in V]
        Bs = []
        for psi in cand:
            # normals at q(psi): vertex if psi is a vertex angle, else the hit edge
            hit = None
            for i in range(m):
                if abs(lift(ang(V[i]), psi) - psi) < 1e-13:
                    hit = i
            if hit is not None:
                _, bmin, bmax = normals_at_vertex(hit, V, nrm)
                Bs.append((psi, bmin, bmax))
            else:
                bi = lift(ang(nrm[edge_of(psi, V, nrm)]), psi)
                Bs.append((psi, bi, bi))
        for (p0, lo0, hi0) in Bs:
            for (p1, lo1, hi1) in Bs:
                q1 = lift(p1, p0 + np.pi / 2)      # put psi1 in (psi0 - pi/2, psi0 + 3pi/2]
                # strict gap: a point compared with itself can give q1 - p0 ~ 1e-16 after lifting
                if p0 + 1e-12 < q1 < p0 + np.pi:
                    shift = q1 - p1
                    n_b += 1
                    if hi0 > lo1 + shift + 1e-12:
                        viol_b += 1
        # (c) E1 Step 5 mechanism with an arbitrary normal beta_a at q(a)
        for (pa, loa, hia) in Bs[:20]:
            for beta_a in (loa, hia):
                for g in beta_a + rng.uniform(1e-6, np.pi / 2 - 1e-6, 10):
                    hval, x = support(g, V)
                    sig = lift(ang(x), g)
                    n_c += 1
                    if sig < pa - 1e-12:
                        viol_c += 1
        # (d) Lemma L local form
        for g in rng.uniform(0, TWO_PI, 40):
            hval, x = support(g, V)
            dh = x @ np.array([np.cos(g), -np.sin(g)])
            sig = lift(ang(x), g)
            r = rho_poly(g, V, nrm, c)
            lo, hi = min(g, sig), max(g, sig)
            L = lip_arc(lo, hi, V, nrm, c) if hi > lo else 0.0
            gap = hval - r
            b1 = L * abs(sig - g)
            b2 = L * abs(dh) / hval
            n_d += 1
            if gap < -1e-12 or gap > b1 + 1e-12 or b1 > b2 + 1e-12:
                viol_d += 1
            if b1 > 1e-12:
                worst_d = max(worst_d, gap / b1)
    print("(a) G1 one-sided derivatives at %d vertex directions: max scaled error %.2e" % (n_a, err_a))
    print("(b) (Mon) pairs tested: %d, violations: %d" % (n_b, viol_b))
    print("(c) E1 Step 5 mechanism (sigma(g) >= a when g > beta_a in B(a)): %d tests, violations: %d" % (n_c, viol_c))
    print("(d) Lemma L local form: %d tests, violations: %d, max (h-rho)/(Lip_arc |sigma-g|) = %.4f"
          % (n_d, viol_d, worst_d))


if __name__ == "__main__":
    main()
