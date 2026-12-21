# Curated by Paata Ivanisvili
"""Numerical illustration (evidence only, not part of any proof) of Theorem 1 of constructor_A.md.

Lattice analogue in d = 3: u_{n+1}(y) = exp(beta*w_{n+1}(y) - beta^2/2) * sum_{|e|<=1} u_n(y+e)/7, w i.i.d. N(0,1)
(lazy simple random walk).  For data f_1, f_2 with the same velocity b and the same noise we record
   D_n(y) = | ln(u_1(y,n)/u_1(0,n)) - ln(u_2(y,n)/u_2(0,n)) |,
averaged over noise realisations and over a few points y.  Theorem 1 (continuous space) says that
D_n -> 0 in probability when f_1, f_2 have the same velocity; for different velocities it should not.
The box has side 2*N+2 > 2*n, so by finite propagation speed the boundary has no influence at y near 0.
"""
import sys

import numpy as np


def step(u, xi):
    v = u.copy()
    for ax in range(3):
        v += np.roll(u, 1, ax)
        v += np.roll(u, -1, ax)
    v *= xi / 7.0
    return v


def main(N=36, samples=12, beta=0.7, seed=3):
    rng = np.random.default_rng(seed)
    side = 2 * N + 8
    ax = (np.arange(side) - side // 2).astype(float)
    X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij")
    r = np.sqrt(X * X + Y * Y + Z * Z)
    psi = 1.5 * np.sqrt(r) * np.cos(3 * np.log1p(r)) + 1.0 * np.sin(1.7 * X + 0.9 * Y)
    b = 0.35
    data = {
        "b=0: f=1 vs exp(-Psi)": (np.ones_like(r), np.exp(-psi)),
        "b=0: f=1 vs indicator of |x|<=2": (np.ones_like(r), (r <= 2).astype(float)),
        "b=0.35e1: exp(-b.x) vs exp(-b.x-Psi)": (np.exp(-b * X), np.exp(-b * X - psi)),
        "different velocities: f=1 vs exp(-b.x) (tilt removed)": (np.ones_like(r), np.exp(-b * X)),
    }
    c = side // 2
    ys = [(1, 0, 0), (0, 2, 0), (2, 1, 1), (-3, 0, 1)]
    times = [n for n in (3, 6, 9, 12, 18, 24, 30, 36) if n <= N]
    keys = list(data)
    acc = {k: {n: [] for n in times} for k in keys}
    for _ in range(samples):
        us = {k: [v[0].copy(), v[1].copy()] for k, v in data.items()}
        for n in range(1, N + 1):
            xi = np.exp(beta * rng.standard_normal(r.shape) - beta * beta / 2)
            for k in keys:
                us[k] = [step(us[k][0], xi), step(us[k][1], xi)]
                if n in times:
                    for y in ys:
                        p = (c + y[0], c + y[1], c + y[2])
                        o = (c, c, c)
                        l1 = np.log(us[k][0][p] / us[k][0][o])
                        l2 = np.log(us[k][1][p] / us[k][1][o])
                        if k.startswith("different"):
                            l2 += b * y[0]
                        acc[k][n].append(abs(l1 - l2))
    print(f"lattice d=3, beta={beta}, {samples} noise samples, mean of D_n(y) over y in {ys}")
    print("n:".ljust(58) + "".join(f"{n:8d}" for n in times))
    for k in keys:
        print(k.ljust(58) + "".join(f"{np.mean(acc[k][n]):8.3f}" for n in times))


if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:3]))
