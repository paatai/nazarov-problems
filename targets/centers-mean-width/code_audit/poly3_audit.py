"""Independent audit code (hostile auditor), polytopes in R^3.

Exact Steiner point from normal-cone solid angles, centroid, boundary centroid, width in e_1,
exact largest peak time T (difference-body containment test at vertex levels), and the
right-hand side of the cross-section formula (Theorem B1 of constructor_A.md) computed slab by
slab with Gauss-Legendre quadrature on each normal-cone arc of the section polygon.
Single-threaded numpy/scipy.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull

GL_X, GL_W = np.polynomial.legendre.leggauss(64)


def phi3(a):
    return 0.5 * (1.0 + a / np.sqrt(1.0 + a * a))


def normalize_e1(P):
    """Translate/scale so that the projection on e_1 is [0,1]."""
    P = np.asarray(P, float)
    lo, hi = P[:, 0].min(), P[:, 0].max()
    return (P - np.array([lo, 0, 0])) / (hi - lo)


class Poly3:
    def __init__(self, pts):
        hull = ConvexHull(pts)
        self.hull = hull
        self.V = pts[hull.vertices]
        self.pts = pts
        self.simp = hull.simplices
        self.eq = hull.equations  # outward normals n, offset b: n.x + b <= 0
        edges = set()
        for tri in self.simp:
            for i in range(3):
                a, b = tri[i], tri[(i + 1) % 3]
                edges.add((min(a, b), max(a, b)))
        self.edges = np.array(sorted(edges))

    def steiner(self):
        pts = self.pts
        inc = {}
        for f, tri in enumerate(self.simp):
            for v in tri:
                inc.setdefault(v, []).append(self.eq[f, :3])
        s = np.zeros(3)
        tot = 0.0
        for v, ns in inc.items():
            ns = np.array(ns)
            # merge (almost) coplanar triangle normals
            uniq = []
            for n in ns:
                if not any(np.dot(n, u) > 1 - 1e-12 for u in uniq):
                    uniq.append(n / np.linalg.norm(n))
            uniq = np.array(uniq)
            m = uniq.sum(0)
            m /= np.linalg.norm(m)
            e1 = np.cross(m, [1.0, 0, 0])
            if np.linalg.norm(e1) < 1e-6:
                e1 = np.cross(m, [0, 1.0, 0])
            e1 /= np.linalg.norm(e1)
            e2 = np.cross(m, e1)
            ang = np.arctan2(uniq @ e2, uniq @ e1)
            uniq = uniq[np.argsort(ang)]
            om = 0.0
            n0 = uniq[0]
            for i in range(1, len(uniq) - 1):
                a, b = uniq[i], uniq[i + 1]
                num = abs(np.dot(n0, np.cross(a, b)))
                den = 1 + n0 @ a + a @ b + b @ n0
                om += 2 * np.arctan2(num, den)
            alpha = om / (4 * np.pi)
            tot += alpha
            s += alpha * pts[v]
        return s, tot

    def centroid(self):
        pts = self.pts
        p0 = pts[self.hull.vertices].mean(0)
        vol = 0.0
        c = np.zeros(3)
        for tri in self.simp:
            a, b, d = pts[tri]
            v = abs(np.dot(a - p0, np.cross(b - p0, d - p0))) / 6
            vol += v
            c += v * (a + b + d + p0) / 4
        return c / vol, vol

    def bcentroid(self):
        pts = self.pts
        A = 0.0
        c = np.zeros(3)
        for tri in self.simp:
            a, b, d = pts[tri]
            ar = 0.5 * np.linalg.norm(np.cross(b - a, d - a))
            A += ar
            c += ar * (a + b + d) / 3
        return c / A, A

    def section(self, t, with_vel=False):
        """Points (y,z) of the section x_1 = t (and their d/dt velocities for strict crossings)."""
        P = self.pts
        out, vel = [], []
        for i, j in self.edges:
            a, b = P[i], P[j]
            if a[0] > b[0]:
                a, b = b, a
            if b[0] - a[0] < 1e-14:
                continue
            if a[0] - 1e-13 <= t <= b[0] + 1e-13:
                lam = (t - a[0]) / (b[0] - a[0])
                q = a + lam * (b - a)
                out.append(q[1:])
                vel.append((b - a)[1:] / (b[0] - a[0]))
        for v in self.hull.vertices:
            if abs(P[v, 0] - t) < 1e-13:
                out.append(P[v, 1:])
                vel.append(np.array([np.nan, np.nan]))
        out = np.array(out)
        if with_vel:
            return out, np.array(vel)
        return out

    def levels(self):
        return np.unique(np.round(self.pts[self.hull.vertices, 0], 13))

    def cross_section_rhs(self):
        """RHS of Theorem B1: sum over slabs of (dt) * int_{S^1} Phi_3(G'_omega) dsigma_1."""
        lev = self.levels()
        total = 0.0
        for k in range(len(lev) - 1):
            t0, t1 = lev[k], lev[k + 1]
            tm = 0.5 * (t0 + t1)
            Q, Vv = self.section(tm, with_vel=True)
            ok = ~np.isnan(Vv[:, 0])
            Q, Vv = Q[ok], Vv[ok]
            h2 = ConvexHull(Q)
            idx = h2.vertices  # counterclockwise
            m = len(idx)
            integ = 0.0
            for r in range(m):
                prev, cur, nxt = Q[idx[r - 1]], Q[idx[r]], Q[idx[(r + 1) % m]]
                e_in = cur - prev
                e_out = nxt - cur
                n_in = np.array([e_in[1], -e_in[0]])
                n_out = np.array([e_out[1], -e_out[0]])
                th_a = np.arctan2(n_in[1], n_in[0])
                th_b = np.arctan2(n_out[1], n_out[0])
                while th_b < th_a:
                    th_b += 2 * np.pi
                th = 0.5 * (th_b - th_a) * GL_X + 0.5 * (th_b + th_a)
                wts = 0.5 * (th_b - th_a) * GL_W
                vv = Vv[idx[r]]
                g = vv[0] * np.cos(th) + vv[1] * np.sin(th)
                integ += np.sum(wts * phi3(g)) / (2 * np.pi)
            total += (t1 - t0) * integ
        return total

    def cross_section_rhs_exact(self):
        """Same as cross_section_rhs, with the arc integrals in closed form:
        int (1 + g/sqrt(1+g^2))/2 dth, g = r cos(th - th_v), has antiderivative th/2 + asin(r sin(th - th_v)/sqrt(1+r^2))/2."""
        lev = self.levels()
        total = 0.0
        for k in range(len(lev) - 1):
            t0, t1 = lev[k], lev[k + 1]
            Q, Vv = self.section(0.5 * (t0 + t1), with_vel=True)
            ok = ~np.isnan(Vv[:, 0])
            Q, Vv = Q[ok], Vv[ok]
            idx = ConvexHull(Q).vertices
            m = len(idx)
            integ = 0.0
            for r in range(m):
                prev, cur, nxt = Q[idx[r - 1]], Q[idx[r]], Q[idx[(r + 1) % m]]
                e_in, e_out = cur - prev, nxt - cur
                th_a = np.arctan2(-e_in[0], e_in[1])
                th_b = np.arctan2(-e_out[0], e_out[1])
                while th_b < th_a:
                    th_b += 2 * np.pi
                vv = Vv[idx[r]]
                rr = np.hypot(vv[0], vv[1])
                th_v = np.arctan2(vv[1], vv[0])
                q = rr / np.sqrt(1 + rr * rr)
                F = lambda th: th / 2 + np.arcsin(np.clip(q * np.sin(th - th_v), -1, 1)) / 2
                integ += (F(th_b) - F(th_a)) / (2 * np.pi)
            total += (t1 - t0) * integ
        return total

    def peak_time(self):
        """Exact largest peak time T for the direction e_1 (projection must be [0,1])."""
        lev = self.levels()
        T = 0.0
        prevD = None
        for k, t in enumerate(lev):
            Q = self.section(t)
            D = (Q[:, None, :] - Q[None, :, :]).reshape(-1, 2)
            if prevD is not None and k >= 1:
                if not contained(D, prevD):
                    T = t
            prevD = D
        return T


def contained(D, E, tol=1e-9):
    """Is conv(D) contained in conv(E)? Planar point sets; affine-invariant test (E is whitened first)."""
    mu = E.mean(0)
    U, S, Vt = np.linalg.svd(E - mu, full_matrices=False)
    scale = S.max() if S.max() > 0 else 1.0
    if S.min() <= 1e-13 * scale:
        # E degenerate (point or segment): its difference body has empty interior,
        # treat D as not contained unless D is (numerically) inside the same segment
        Dm = (D - mu) @ Vt.T / scale
        Em = (E - mu) @ Vt.T / scale
        if np.abs(Dm[:, 1]).max() > tol:
            return False
        return Dm[:, 0].min() >= Em[:, 0].min() - tol and Dm[:, 0].max() <= Em[:, 0].max() + tol
    M = Vt.T / S
    Ew = (E - mu) @ M
    Dw = (D - mu) @ M
    h = ConvexHull(Ew)
    A = h.equations
    vals = Dw @ A[:, :2].T + A[:, 2]
    return np.all(vals <= tol)


def all_quantities(P):
    P = normalize_e1(P)
    K = Poly3(P)
    s, tot = K.steiner()
    c, vol = K.centroid()
    cb, area = K.bcentroid()
    return K, s, tot, c, cb
