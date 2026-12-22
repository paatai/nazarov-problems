"""Curated by Paata Ivanisvili

Numerical checks for Sections 2 and 8 of the blind reconstruction A (not part of any proof).
 1. The model F_0 = chi(theta) G(phi): for random x with |theta_x - pi/2| >= 2 eta_1 and random levels c the number of points of
    C_x on {F_0 = c} (must be 4: two on Gamma_c, two on -Gamma_c) and the ratio of |dF_0/ds| (must be >= 16).
 2. Formula (8.1): density of the projection of the invariant measure of T_c^0, tested for F = z1^2 + 0.3 z2 z3 + 0.5 z3^2.
 3. Section 8.3: number of components of {psi != 0} in a parallelogram, psi = A1 cos t1 + A2 cos t2 (A1 > A2, and A1 = A2).
"""
import math
import random
import numpy as np


def G(phi, k):
    phi = phi % math.pi
    return -1 + 2 * phi / (math.pi - k) if phi <= math.pi - k else 1 - 2 * (phi - math.pi + k) / k


def part1(eta, rng):
    k = math.sin(2 * eta) ** 2 / 8
    counts, worst = set(), 1e9
    for _ in range(400):
        tx = rng.choice((rng.uniform(0.02, math.pi / 2 - 2 * eta), rng.uniform(math.pi / 2 + 2 * eta, math.pi - 0.02)))
        px = rng.uniform(0, 2 * math.pi)
        c = rng.choice((-1, 1)) * rng.uniform(eta, 1 - eta)
        ph = np.concatenate([np.linspace(0, 2 * math.pi, 20001), np.linspace(math.pi - k, math.pi, 4001),
                             np.linspace(2 * math.pi - k, 2 * math.pi, 4001)])
        ph = np.unique(ph)
        theta = np.arctan2(1.0, -math.tan(tx) * np.cos(ph - px))     # cot(theta) = -tan(theta_x) cos(phi - phi_x)
        assert theta.min() > 2 * eta - 1e-9 and theta.max() < math.pi - 2 * eta + 1e-9
        v = np.array([G(a, k) for a in ph]) - c
        idx = np.nonzero(v[:-1] * v[1:] < 0)[0]
        counts.add(len(idx))
        der = []
        for i in idx:
            slope = 2 / (math.pi - k) if ph[i] % math.pi < math.pi - k else 2 / k
            der.append((slope, slope / math.sin(theta[i]) ** 2))
        slow = max(d for s, d in der if s < 1)
        fast = min(d for s, d in der if s > 1)
        worst = min(worst, fast / slow)
    return counts, worst


def part2(rng):
    F = lambda z: z[..., 0] ** 2 + 0.3 * z[..., 1] * z[..., 2] + 0.5 * z[..., 2] ** 2
    dF = lambda z: np.stack([2 * z[..., 0], 0.3 * z[..., 2], 0.3 * z[..., 1] + z[..., 2]], -1)
    z = np.array([0.8, 0.5, math.sqrt(1 - 0.89)])
    c = F(z)
    dt, pts = 2e-4, []
    vel = lambda q: np.cross(q, dF(q))
    start = z.copy()
    for i in range(200000):                                          # flow of F on the sphere: dz/dt = z x grad F, one period
        a = vel(z); b = vel(z + dt / 2 * a); d = vel(z + dt / 2 * b); e = vel(z + dt * d)
        pts.append(z)
        z = z + dt / 6 * (a + 2 * b + 2 * d + e)
        z /= np.linalg.norm(z)
        if i > 100 and np.linalg.norm(z - start) < 0.6 * dt * np.linalg.norm(vel(start)):
            break
    pts = np.array(pts)
    period = len(pts) * dt
    r = np.random.default_rng(1)
    n = 6000000
    q = pts[r.integers(0, len(pts), n)]
    u = np.cross(q, np.array([0.0, 0.0, 1.0])); u /= np.linalg.norm(u, axis=1)[:, None]
    w = np.cross(q, u)
    s = r.uniform(0, 2 * math.pi, n)[:, None]
    x = np.cos(s) * u + np.sin(s) * w
    def rho_at(x0):
        """formula (8.1) at x0, and the smallest |dF/ds| at the points of C_x0 on Gamma_c (small near a caustic)"""
        ang = np.linspace(0, 2 * math.pi, 40001)
        e1 = np.cross(x0, [0.0, 0.0, 1.0]); e1 /= np.linalg.norm(e1)
        circ = np.cos(ang)[:, None] * e1 + np.sin(ang)[:, None] * np.cross(x0, e1)
        val = F(circ) - c
        rho, small = 0.0, 9.9
        for i in np.nonzero(val[:-1] * val[1:] < 0)[0]:
            if np.min(np.linalg.norm(pts - circ[i], axis=1)) < 1e-2:  # on Gamma_c, not on another component
                d = abs((val[i + 1] - val[i]) / (ang[1] - ang[0]))
                rho += 1 / (2 * math.pi * period * d); small = min(small, d)
        return rho, small

    out = []
    while len(out) < 8:
        zeta = pts[rng.randrange(len(pts))]
        uu = np.cross(zeta, [0.0, 0.0, 1.0]); uu /= np.linalg.norm(uu)
        al = rng.uniform(0, 2 * math.pi)
        x0 = math.cos(al) * uu + math.sin(al) * np.cross(zeta, uu)
        rho, small = rho_at(x0)
        rad = 0.03
        mc = np.count_nonzero(x @ x0 > math.cos(rad)) / n / (2 * math.pi * (1 - math.cos(rad)))
        e = np.cross(x0, [0.0, 0.0, 1.0]); e /= np.linalg.norm(e); g = np.cross(x0, e)
        mean = []                                                    # mean of (8.1) over the same disc
        for _ in range(60):
            rr, b = rad * math.sqrt(rng.random()), rng.uniform(0, 2 * math.pi)
            mean.append(rho_at(math.cos(rr) * x0 + math.sin(rr) * (math.cos(b) * e + math.sin(b) * g))[0])
        out.append((float(np.mean(mean)), mc, small))
    return out


def comps(A1, A2, m, h=0.05):
    from collections import deque
    t1 = np.arange(0, m * math.pi, h); t2 = np.arange(0, m * math.pi, h) + 0.7
    v = A1 * np.cos(t1)[:, None] + A2 * np.cos(t2)[None, :]
    s = np.where(np.abs(v) < 0.03, 0, np.sign(v))                    # the strip |psi| < 0.03 separates the components
    lab = -np.ones(s.shape, int); k = 0
    for i in range(s.shape[0]):
        for j in range(s.shape[1]):
            if lab[i, j] < 0 and s[i, j] != 0:
                lab[i, j] = k; dq = deque([(i, j)])
                while dq:
                    a, b = dq.popleft()
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u, v = a + da, b + db
                        if 0 <= u < s.shape[0] and 0 <= v < s.shape[1] and lab[u, v] < 0 and s[u, v] == s[a, b]:
                            lab[u, v] = k; dq.append((u, v))
                k += 1
    return k


if __name__ == "__main__":
    rng = random.Random(3)
    for eta in (0.1, 0.05):
        cnt, worst = part1(eta, rng)
        print(f"1. eta_1 = {eta}: numbers of points of C_x on the level set: {cnt}; smallest ratio of the derivatives: {worst:.1f} (>= 16)")
    print("2. density (8.1), mean over a disc of radius 0.03 / Monte Carlo density of the disc (smallest |dF/ds|):",
          "  ".join(f"{a:.4f}/{b:.4f} ({d:.2f})" for a, b, d in part2(rng)))
    print("3. components for A1/A2 = 1.2:", [comps(1.2, 1.0, m) for m in (4, 8, 16)], "  for A1 = A2:", [comps(1.0, 1.0, m) for m in (4, 8, 16)],
          "  (boxes with side 4 pi, 8 pi, 16 pi)")
