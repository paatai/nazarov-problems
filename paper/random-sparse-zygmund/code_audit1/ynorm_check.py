"""Referee-1 check (evidence only): the window matrix Y of (8.3),
Y_{nu',nu} = (|nu'-nu|/W) * phihat(nu'-nu), phi = Fejer mean of order L of chi_F,
satisfies ||Y|| <= 2L/W (shift-averaging bound), compared with the paper's Schur bound
(2k/(pi W)) * (number of points of Lambda' within distance L on each side)."""
import numpy as np

rng = np.random.default_rng(12345)


def chi_hat(arcs, r):
    out = np.zeros(r.shape, dtype=complex)
    for a, b in arcs:
        nz = r != 0
        out[nz] += (np.exp(-2j * np.pi * r[nz] * a) - np.exp(-2j * np.pi * r[nz] * b)) / (2j * np.pi * r[nz])
        out[~nz] += b - a
    return out


def random_arcs(k):
    pts = np.sort(rng.random(2 * k))
    return [(pts[2 * i], pts[2 * i + 1]) for i in range(k)]


def check(Lam, W, L, k):
    arcs = random_arcs(k)
    d = Lam[None, :] - Lam[:, None]
    r = np.arange(-L, L + 1)
    ph = (1 - np.abs(r) / (L + 1)) * chi_hat(arcs, r)
    Y = np.zeros(d.shape, dtype=complex)
    mask = np.abs(d) <= L
    Y[mask] = (np.abs(d[mask]) / W) * ph[d[mask] + L]
    ev = np.linalg.eigvalsh(Y)
    norm = np.abs(ev).max()
    cnt = max(np.sum((d[i] > 0) & (d[i] <= L)) + np.sum((d[i] < 0) & (d[i] >= -L)) for i in range(len(Lam)))
    schur = k / (np.pi * W) * cnt
    return norm, 2 * L / W, schur


print("dense Lambda' = interval (worst case for counts), and random Lambda' of density 0.2")
for (n, dens, W, L, k) in [(600, 1.0, 200, 40, 5), (600, 1.0, 200, 40, 40), (600, 1.0, 300, 100, 60),
                           (1500, 0.2, 300, 120, 50), (1500, 0.2, 400, 150, 120), (1500, 1.0, 400, 150, 120)]:
    Lam = np.arange(n) if dens == 1.0 else np.sort(rng.choice(n, int(dens * n), replace=False))
    worst = 0
    for trial in range(5):
        norm, bnd, schur = check(Lam, W, L, k)
        worst = max(worst, norm / bnd)
    print(f"n={n} dens={dens} W={W} L={L} k={k}: max ||Y||/(2L/W) over 5 F = {worst:.3f}; "
          f"last: ||Y||={norm:.4f}, 2L/W={bnd:.4f}, Schur={schur:.4f}")
