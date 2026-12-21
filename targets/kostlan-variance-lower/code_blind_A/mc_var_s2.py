#!/usr/bin/env python3
"""Evidence only (not proof): Monte Carlo estimate of Var N(f_n)/n for Kostlan's ensemble on S^2.

f(x) = sum_{a+b+c=n} sqrt(n!/(a!b!c!)) xi_{abc} x^a y^b z^c on the unit sphere, xi i.i.d. N(0,1).
With x = sin(t)cos(p), y = sin(t)sin(p), z = cos(t):
  f = sum_c A_c(t) P_c(p),  A_c(t) = sqrt(C(n,c)) cos^c t sin^(n-c) t,
  P_c(p) = sum_{a=0}^{k} sqrt(C(k,a)) xi_{a,k-a,c} cos^a p sin^(k-a) p,  k = n - c.
N is computed as (number of nodal domains) - 1 (claim L2). Nodal domains are counted on the grid
t_i = (i+1/2) pi/Nt, p_j = 2 pi (j+1/2)/Np (Nt even, Np = 2 Nt), with 4-neighbour adjacency, periodic in p,
and each pole joined to the pixels of its first/last row that have the sign of f at the pole.
Grid spacing in rescaled units (sphere of radius sqrt n): pi sqrt(n)/Nt, about 0.1.
"""
import sys
import time
import numpy as np
from scipy import ndimage
from scipy.special import gammaln


def logbinom(n, k):
    return gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)


def signed_power_table(base, exps_a, exps_b, base_b, logc):
    """rows: sqrt(C) * base^a * base_b^b for (a, b) pairs; computed in log form with signs."""
    la, lb = np.log(np.abs(base)), np.log(np.abs(base_b))
    sa, sb = np.sign(base), np.sign(base_b)
    out = np.exp(0.5 * logc[:, None] + exps_a[:, None] * la[None, :] + exps_b[:, None] * lb[None, :])
    out *= sa[None, :] ** exps_a[:, None] * sb[None, :] ** exps_b[:, None]
    return out


class KostlanS2:
    def __init__(self, n, Nt):
        self.n, self.Nt, self.Np = n, Nt, 2 * Nt
        t = (np.arange(Nt) + 0.5) * np.pi / Nt
        p = 2 * np.pi * (np.arange(self.Np) + 0.5) / self.Np
        c = np.arange(n + 1)
        self.A = signed_power_table(np.cos(t), c.astype(float), (n - c).astype(float), np.sin(t),
                                    logbinom(n, c)).T                      # Nt x (n+1)
        self.B = []
        for cc in range(n + 1):
            k = n - cc
            a = np.arange(k + 1)
            self.B.append(signed_power_table(np.cos(p), a.astype(float), (k - a).astype(float), np.sin(p),
                                             logbinom(k, a)))             # (k+1) x Np

    def sample(self, rng):
        n = self.n
        P = np.empty((n + 1, self.Np))
        xi_pole = None
        for cc in range(n + 1):
            xi = rng.standard_normal(n - cc + 1)
            if cc == n:
                xi_pole = xi[0]
            P[cc] = xi @ self.B[cc]
        F = self.A @ P
        fN = xi_pole                     # f(0,0,1)
        fS = xi_pole * (-1) ** n         # f(0,0,-1)
        return F, fN, fS


def count_domains(F, fN, fS):
    pos = F > 0
    lab_p, npos = ndimage.label(pos)
    lab_n, nneg = ndimage.label(~pos)
    lab = np.where(pos, lab_p, lab_n + npos)          # labels 1..npos+nneg
    tot = npos + nneg
    parent = np.arange(tot + 3)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    same = pos[:, 0] == pos[:, -1]
    for i in np.nonzero(same)[0]:
        union(lab[i, 0], lab[i, -1])
    north, south = tot + 1, tot + 2
    for j in np.nonzero(pos[0] == (fN > 0))[0]:
        union(north, lab[0, j])
    for j in np.nonzero(pos[-1] == (fS > 0))[0]:
        union(south, lab[-1, j])
    roots = {find(x) for x in range(1, tot + 1)}
    return len(roots)


def main():
    seed = 20261221
    rng = np.random.default_rng(seed)
    ns = [int(v) for v in sys.argv[1].split(",")] if len(sys.argv) > 1 else [8, 16, 32, 64, 128]
    S = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    gf = float(sys.argv[3]) if len(sys.argv) > 3 else 16.0
    lines = [f"Kostlan on S^2, N = #domains - 1, seed {seed}, {S} samples per n, Nt = 2*ceil({gf:g}*sqrt(n))",
             f"{'n':>5} {'Nt':>5} {'mean N':>10} {'Var N':>10} {'Var/n':>8} {'s.e.(Var/n)':>12} {'mean/n':>8} {'sec':>6}"]
    print(lines[0]); print(lines[1]); sys.stdout.flush()
    for n in ns:
        Nt = 2 * int(np.ceil(gf * np.sqrt(n)))
        model = KostlanS2(n, Nt)
        t0 = time.time()
        vals = np.empty(S)
        for s in range(S):
            F, fN, fS = model.sample(rng)
            vals[s] = count_domains(F, fN, fS) - 1
        mu = vals.mean()
        var = vals.var(ddof=1)
        m4 = np.mean((vals - mu) ** 4)
        se = np.sqrt(max(m4 - var ** 2, 0.0) / S)
        line = f"{n:5d} {Nt:5d} {mu:10.3f} {var:10.3f} {var / n:8.4f} {se / n:12.4f} {mu / n:8.4f} {time.time() - t0:6.0f}"
        lines.append(line)
        print(line); sys.stdout.flush()
    with open(__file__.replace(".py", "_output.txt"), "a") as fh:
        fh.write("\n".join(lines) + "\n\n")


if __name__ == "__main__":
    main()
