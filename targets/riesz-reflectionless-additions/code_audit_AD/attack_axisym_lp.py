# Curated by Paata Ivanisvili
# Search for counterexamples to A1 in R^3 (s = 1) among axisymmetric measures on many scales.
# Unknown: masses >= 0 on cells of a polar-logarithmic grid in the half-plane (r,z).
# Problem 1: maximize mu(B(0,1)) subject to |R mu| <= 1 on the allowed cells (5 test points per cell).
# Problem 2: maximize the vertical field at the origin (a point off the support) under the same constraint.
# Cells that carry no mass are then removed (this drops their constraints) and the problem is solved again,
# so the value increases: a local search for bad supports. A1 says that the values stay below C(3).
# Numerical evidence only.
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog


def ring(rho, zeta, a):
    q = 1 / np.sqrt(((rho - a) ** 2 + zeta ** 2) * ((rho + a) ** 2 + zeta ** 2))
    rs = np.maximum(rho, 1e-12)
    er = np.where(rho < 1e-9, 0.0, (1 + (rho ** 2 - a ** 2 - zeta ** 2) * q) / (2 * rs))
    return er, zeta * q


class Grid:
    def __init__(self, smin, smax, ns, na):
        se = np.linspace(smin, smax, ns + 1)
        ae = np.linspace(0, np.pi, na + 1)
        S0, A0 = np.meshgrid(se[:-1], ae[:-1], indexing='ij')
        self.S0, self.A0 = S0.ravel(), A0.ravel()
        self.ds, self.da = se[1] - se[0], ae[1] - ae[0]
        self.N = len(self.S0)
        self.cr = np.exp(self.S0 + self.ds / 2)
        # test points: centre and four points near the corners
        f = [(0.5, 0.5), (0.03, 0.03), (0.03, 0.97), (0.97, 0.03), (0.97, 0.97)]
        self.P = np.concatenate([np.stack([self.xy(self.S0 + u * self.ds, self.A0 + v * self.da)], 0).reshape(2, -1).T for u, v in f])
        self.owner = np.tile(np.arange(self.N), len(f))
        self.M = self.matrix(self.P)

    @staticmethod
    def xy(s, a):
        return np.stack([np.exp(s) * np.sin(a), np.exp(s) * np.cos(a)])

    def nodes(self, j, n):
        g, w = leggauss(n)
        g = (g + 1) / 2
        w = w / 2
        s = self.S0[j][:, None, None] + self.ds * g[None, :, None]
        a = self.A0[j][:, None, None] + self.da * g[None, None, :]
        s, a = np.broadcast_arrays(s, a)
        r, z = self.xy(s, a)
        wt = r * np.exp(2 * s) * w[None, :, None] * w[None, None, :]      # volume weight
        wt = wt / wt.sum(axis=(1, 2), keepdims=True)
        k = len(j)
        return r.reshape(k, -1), z.reshape(k, -1), wt.reshape(k, -1)

    def matrix(self, P):
        out = np.zeros((2, len(P), self.N))
        all_j = np.arange(self.N)
        r, z, w = self.nodes(all_j, 4)
        for i, (p, q) in enumerate(P):
            er, ez = ring(p, q - z, r)
            out[0, i] = np.sum(er * w, 1)
            out[1, i] = np.sum(ez * w, 1)
            cx, cy = self.xy(self.S0 + self.ds / 2, self.A0 + self.da / 2)
            d = np.hypot(cx - p, cy - q)
            near = np.where(d < 2.2 * np.maximum(self.ds, self.da) * self.cr)[0]
            if len(near):
                rn, zn, wn = self.nodes(near, 14)
                er, ez = ring(p, q - zn, rn)
                out[0, i, near] = np.sum(er * wn, 1)
                out[1, i, near] = np.sum(ez * wn, 1)
        return out


def solve(G, allowed, obj, tol=0.01, verbose=False):
    idx = np.where(allowed)[0]
    rows = np.where(allowed[G.owner])[0]
    Mr, Mz = G.M[0][np.ix_(rows, idx)], G.M[1][np.ix_(rows, idx)]
    c = -obj[idx]
    A, b = [], []
    for th in np.arange(4) * np.pi / 2:
        A.append((np.cos(th) * Mr + np.sin(th) * Mz)[::5])
        b.append(np.ones(len(A[-1])))
    A, b = np.concatenate(A), np.concatenate(b)
    m = None
    for it in range(60):
        res = linprog(c, A_ub=A, b_ub=b, bounds=(0, 1e4), method='highs')
        if res.status != 0:
            return None, None, None
        m = res.x
        fr, fz = Mr @ m, Mz @ m
        n = np.hypot(fr, fz)
        if n.max() < 1 + tol:
            break
        k = np.argsort(-n)[:120]
        k = k[n[k] > 1 + tol / 2]
        A = np.concatenate([A, (fr[k] / n[k])[:, None] * Mr[k] + (fz[k] / n[k])[:, None] * Mz[k]])
        b = np.concatenate([b, np.ones(len(k))])
    full = np.zeros(G.N)
    full[idx] = m
    return obj @ full / n.max(), full, n.max()


def search(G, allowed, obj, label, rounds=8):
    vals = []
    a = allowed.copy()
    for k in range(rounds):
        v, m, viol = solve(G, a, obj)
        if v is None:
            vals.append(np.nan)
            break
        vals.append(v)
        new = a & (m > 1e-6 * m.max())
        if new.sum() == a.sum():
            break
        a = new
    print(f"  {label:42s} cells {allowed.sum():4d} -> {a.sum():4d}   values " + " ".join(f"{v:.3f}" for v in vals), flush=True)
    return vals[-1], a, m


if __name__ == "__main__":
    ns, na = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (18, 14)
    G = Grid(np.log(1 / 16), np.log(32.0), ns, na)
    # make |x| = 1 a grid line: ln(1/16)..ln 32 has length 9 ln 2, so ns must be a multiple of 9
    mid = G.S0 + G.ds / 2
    inside = (mid < 0).astype(float)
    r_c, z_c = G.xy(mid, G.A0 + G.da / 2)
    everything = np.ones(G.N, bool)
    rng = np.random.default_rng(1)
    print("grid", ns, na, "cells", G.N)
    print("Problem 1: max mu(B(0,1)) with |R mu| <= 1 on the support")
    search(G, everything, inside, "all cells")
    search(G, mid < 0.36, inside, "ball of radius sqrt2 or so")
    search(G, np.abs(z_c) < 0.6 * np.exp(mid) * 0 + 1.2 * G.da * np.exp(mid), inside, "near the plane z = 0")
    search(G, r_c < 1.2 * G.da * np.exp(mid), inside, "near the axis (cone)")
    search(G, r_c < 0.35, inside, "tube of radius 0.35")
    for k in range(4):
        a = rng.random(G.N) < [0.3, 0.5, 0.7, 0.5][k]
        search(G, a, inside, f"random subset {k}")
    print("Problem 2: max vertical field at the origin with |R mu| <= 1 on the support")
    # the grid leaves out |x| < 1/16, so the origin is off the support
    M0 = G.matrix(np.array([[0.0, 0.0]]))
    obj = M0[1][0]
    search(G, everything, obj, "all cells")
    search(G, z_c < 0, obj, "lower half-space")
    search(G, (z_c < 0) & (z_c > -0.5), obj, "layer -1/2 < z < 0")
    for k in range(4):
        a = rng.random(G.N) < [0.3, 0.5, 0.7, 0.5][k]
        search(G, a, obj, f"random subset {k}")
