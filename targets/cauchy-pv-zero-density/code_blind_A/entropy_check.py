# Curated by Paata Ivanisvili
"""Numerical sanity check (evidence only, not a proof) of Lemma 1 of blind_reconstruction_A.md.

For a positive measure mu with smooth density, total mass m, U = log * mu, f = C(mu) = 2 dU/dz:
    int log|f| dmu = m log m - m + int_{min U}^{inf} (N(t) - 1) dt - min U,
where N(t) = number of connected components of {U < t}; hence  LHS >= m log m - m - min U.

mu = finite mixture of Gaussians (closed formulas for f and U).  N(t) is obtained from the 0-dimensional
persistence of the sublevel sets of U on a grid (union-find): int (N(t)-1) dt = sum over finite bars of
(death - birth).
"""
import sys
import numpy as np
from scipy.special import exp1

EULER = 0.5772156649015329


def fields(Z, c, s, m):
    f = np.zeros_like(Z, dtype=complex)
    U = np.zeros(Z.shape)
    dens = np.zeros(Z.shape)
    for cj, sj, mj in zip(c, s, m):
        d = Z - cj
        r2 = np.abs(d) ** 2 / (2 * sj ** 2)
        small = r2 < 1e-12
        d_safe = np.where(small, 1.0, d)
        f += np.where(small, np.conj(d) * mj / (2 * sj ** 2), -mj * np.expm1(-r2) / d_safe)
        r2s = np.where(small, 1.0, r2)
        u = 0.5 * np.log(r2s * 2 * sj ** 2) + 0.5 * exp1(r2s)
        u0 = 0.5 * (np.log(2 * sj ** 2) - EULER)
        U += mj * np.where(small, u0, u)
        dens += mj * np.exp(-r2) / (2 * np.pi * sj ** 2)
    return f, U, dens


def persistence_sum(U):
    """sum of (death-birth) over finite bars of 0-dim sublevel persistence on the 8-neighbour grid"""
    n1, n2 = U.shape
    flat = U.ravel()
    order = np.argsort(flat, kind="stable")
    rank = np.empty_like(order)
    rank[order] = np.arange(order.size)
    parent = -np.ones(order.size, dtype=np.int64)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    total = 0.0
    nbars = 0
    for idx in order:
        i, j = divmod(int(idx), n2)
        parent[idx] = idx
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if di == 0 and dj == 0:
                    continue
                a, b = i + di, j + dj
                if 0 <= a < n1 and 0 <= b < n2:
                    k = a * n2 + b
                    if parent[k] >= 0:
                        r1, r2 = find(int(idx)), find(k)
                        if r1 != r2:
                            if rank[r1] > rank[r2]:
                                r1, r2 = r2, r1
                            # r2 is the younger component, dies now
                            bar = flat[idx] - flat[r2]
                            if bar > 0:
                                total += bar
                                nbars += bar > 1e-9
                            parent[r2] = r1
    return total, nbars


def trial(rng, J, L=6.0, n=2400, npers=500):
    c = rng.uniform(-1, 1, J) + 1j * rng.uniform(-1, 1, J)
    s = 10 ** rng.uniform(-1.2, -0.4, J)
    m = rng.dirichlet(np.ones(J)) * rng.uniform(0.3, 3)
    M = m.sum()
    # quadrature grid (midpoint) on [-3.5,3.5]^2
    a = 3.5
    h = 2 * a / n
    x = -a + h * (np.arange(n) + 0.5)
    X, Y = np.meshgrid(x, x)
    f, U, dens = fields(X + 1j * Y, c, s, m)
    mass = dens.sum() * h * h
    lhs = (np.log(np.abs(f)) * dens).sum() * h * h
    minU = U.min()
    hp = 2 * a / npers
    xp = -a + hp * (np.arange(npers) + 0.5)
    XP, YP = np.meshgrid(xp, xp)
    _, UP, _ = fields(XP + 1j * YP, c, s, m)
    pers, nb = persistence_sum(UP)
    rhs = M * np.log(M) - M - minU
    return M, mass, lhs, rhs, pers, nb


if __name__ == "__main__":
    rng = np.random.default_rng(20261221)
    ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    print("  J   mass   quad.mass    LHS        RHS=mlogm-m-minU   sum(death-birth)  bars   LHS-RHS-sum")
    for k in range(ntr):
        J = int(rng.integers(1, 12))
        M, mass, lhs, rhs, pers, nb = trial(rng, J)
        print(f"{J:3d} {M:7.4f} {mass:9.5f} {lhs:11.6f} {rhs:14.6f} {pers:18.6f} {nb:8d} {lhs-rhs-pers:14.6f}")
