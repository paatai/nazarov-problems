"""Sample check of the Kostlan comparison K1/K2 on S^2 -> RP^2 (evidence only).

Curated by Paata Ivanisvili.

For a Kostlan polynomial P_n on S^2 (covariance (x.y)^n) we label the nodal domains on an
antipodally symmetric latitude-longitude grid (4-neighbour adjacency, wrap in longitude, and the
rings next to the poles joined across the pole), merge labels with a union-find, and build the
domain adjacency graph (vertices: nodal domains; edges: pairs of adjacent domains of opposite
sign). On S^2 this graph is a tree whose edges are the components of Z(P_n) (Jordan curve
theorem), which we check (#edges = #domains - 1) as a resolution test.

The antipodal map (i, j) -> (M-1-i, j+M mod 2M) acts on domains and edges. We record
  N_S       = #edges = #components of Z(P_n) on S^2,
  self_E    = #self-antipodal components,  self_D = #self-antipodal domains,
  N_P       = (N_S + self_E) / 2 = #components of Z(P_n) on RP^2,
  Omega_P   = (Omega_S + self_D) / 2 = #nodal domains on RP^2,
and test  K2: self_E == 1{n odd}   (equivalently N_S = 2 N_P - 1{n odd}),
          K1: Omega_P == N_P + 1 - 1{n odd}  (Corollary D on RP^2, b_0 = 1, b_1(RP^2; Z/2) = 1).

Usage: python3 k2_samples.py [nsamples] [M] [seed] [outfile]
"""

import math
import sys

import numpy as np
from scipy import ndimage


def monomials(n):
    return [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]


def grid(M):
    th = (np.arange(M) + 0.5) * np.pi / M
    ph = np.arange(2 * M) * np.pi / M
    T, P = np.meshgrid(th, ph, indexing="ij")
    return np.sin(T) * np.cos(P), np.sin(T) * np.sin(P), np.cos(T)


class UF:
    def __init__(self, n):
        self.p = np.arange(n)

    def find(self, a):
        p = self.p
        r = a
        while p[r] != r:
            r = p[r]
        while p[a] != r:
            p[a], a = r, p[a]
        return r

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[max(ra, rb)] = min(ra, rb)


def analyse(F):
    """F: (M, 2M) values on the grid. Returns dict of counts."""
    M = F.shape[0]
    pos = F > 0
    lp, np_ = ndimage.label(pos)
    ln, nn = ndimage.label(~pos)
    lab = np.where(pos, lp, ln + np_)  # labels 1..np_+nn
    ntot = np_ + nn
    uf = UF(ntot + 1)
    # wrap in longitude
    a, b = lab[:, 0], lab[:, -1]
    same = pos[:, 0] == pos[:, -1]
    for x, y in zip(a[same], b[same]):
        uf.union(int(x), int(y))
    # across the poles: (0, j) ~ (0, j+M) and (M-1, j) ~ (M-1, j+M)
    for row in (0, M - 1):
        x = lab[row, :M]
        y = lab[row, M:]
        s = pos[row, :M] == pos[row, M:]
        for u, v in zip(x[s], y[s]):
            uf.union(int(u), int(v))
    root = np.array([uf.find(k) for k in range(ntot + 1)])
    R = root[lab]
    doms = np.unique(R)
    # adjacency pairs of opposite sign
    pairs = []
    pairs.append((R[:, :-1], R[:, 1:], pos[:, :-1] != pos[:, 1:]))
    pairs.append((R[:, -1], R[:, 0], pos[:, -1] != pos[:, 0]))
    pairs.append((R[:-1, :], R[1:, :], pos[:-1, :] != pos[1:, :]))
    for row in (0, M - 1):
        pairs.append((R[row, :M], R[row, M:], pos[row, :M] != pos[row, M:]))
    E = set()
    for x, y, s in pairs:
        xs, ys = x[s].ravel(), y[s].ravel()
        for u, v in zip(xs, ys):
            E.add((min(u, v), max(u, v)))
    # antipodal map on grid points
    ii = np.arange(M)[:, None]
    jj = np.arange(2 * M)[None, :]
    Ra = R[M - 1 - ii, (jj + M) % (2 * M)]
    dmap = {}
    consistent = True
    for u, v in zip(R.ravel(), Ra.ravel()):
        if u in dmap:
            if dmap[u] != v:
                consistent = False
        else:
            dmap[u] = v
    self_D = sum(1 for u in doms if dmap.get(u) == u)
    self_E = 0
    for (u, v) in E:
        au, av = dmap[u], dmap[v]
        if (min(au, av), max(au, av)) == (u, v):
            self_E += 1
    return dict(Omega_S=len(doms), N_S=len(E), self_D=self_D, self_E=self_E, tree=(len(E) == len(doms) - 1),
                consistent=consistent)


def main():
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 240
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 20261221
    outfile = sys.argv[4] if len(sys.argv) > 4 else None
    rng = np.random.default_rng(seed)
    X, Y, Z = grid(M)
    lines = ["Kostlan on S^2, lat-long grid M=%d (%d x %d points), %d samples per n, seed %d"
             % (M, M, 2 * M, nsamp, seed)]
    lines.append("n   samples  tree_fail  incons  K2_fail  K1_fail  mean N_P  var N_P   mean self_E  mean self_D")
    for n in [4, 5, 8, 9, 14, 15, 24, 25]:
        mons = monomials(n)
        coef = np.array([math.sqrt(math.factorial(n) / (math.factorial(a) * math.factorial(b) * math.factorial(c)))
                         for (a, b, c) in mons])
        Xp = [X ** k for k in range(n + 1)]
        Yp = [Y ** k for k in range(n + 1)]
        Zp = [Z ** k for k in range(n + 1)]
        tree_fail = incons = k2_fail = k1_fail = 0
        NP = []
        sE = []
        sD = []
        for _ in range(nsamp):
            a = rng.standard_normal(len(mons)) * coef
            F = np.zeros_like(X)
            for c, (p, q, r) in zip(a, mons):
                F += c * Xp[p] * Yp[q] * Zp[r]
            res = analyse(F)
            odd = n % 2
            tree_fail += (not res["tree"])
            incons += (not res["consistent"])
            k2_fail += (res["self_E"] != odd)
            N_P = (res["N_S"] + res["self_E"]) / 2
            Om_P = (res["Omega_S"] + res["self_D"]) / 2
            k1_fail += (Om_P != N_P + 1 - odd)
            NP.append(N_P)
            sE.append(res["self_E"])
            sD.append(res["self_D"])
        NP = np.array(NP)
        lines.append("%-3d %-8d %-10d %-7d %-8d %-8d %-9.3f %-9.3f %-12.3f %-.3f"
                     % (n, nsamp, tree_fail, incons, k2_fail, k1_fail, NP.mean(), NP.var(ddof=1),
                        np.mean(sE), np.mean(sD)))
        print(lines[-1], flush=True)
    text = "\n".join(lines)
    if outfile:
        with open(outfile, "w") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
