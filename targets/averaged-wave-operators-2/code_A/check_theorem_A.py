# Curated by Paata Ivanisvili
"""Numerical check of the building blocks of Theorem A (evidence only, no proof uses it).

Two scales. Field scale s: M intervals J of length s, distances s, each with two clusters (near the ends) that carry masses of very
different sizes (log-normal with a large variance). Jump scale t = s/1000: each cluster B_J is a family of n small intervals K with two
points each; the masses of the K are again log-normal. mu = sum of point masses (atoms of size 0 in the limit; the diagonal is not used).
Checked: norm of T, norm of S and S', norm of Y = T + S + S', |T1|, |Y1|, |Y^t 1| (L^2(mu)), for several random choices.
The measure is normalized to total mass 1; all operators act on L^2(mu).
"""
import numpy as np

rng = np.random.default_rng(5)


def example(M, n, spread, seed):
    rng = np.random.default_rng(seed)
    s = 1.0 / (2 * M)
    t = s / 1000
    pts, mas, kind, J_of, K_of, side = [], [], [], [], [], []
    w = np.exp(spread * rng.standard_normal(M))
    k_id = 0
    for j in range(M):
        left = 2 * j * s
        # cluster A_J: one block of 6 points near the left end
        for q in range(6):
            pts.append(left + 0.1 * s + q * 1e-3 * s); mas.append(0.5 * w[j] / 6); kind.append(0); J_of.append(j); K_of.append(-1); side.append(0)
        v = np.exp(spread * rng.standard_normal(n)); v *= 0.5 * w[j] / v.sum()
        for q in range(n):
            a = left + 0.7 * s + 2 * q * t
            for e in (0, 1):
                pts.append(a + 0.6 * e * t); mas.append(v[q] / 2); kind.append(1); J_of.append(j); K_of.append(k_id); side.append(e)
            k_id += 1
    pts, mas = np.array(pts), np.array(mas)
    kind, J_of, K_of, side = map(np.array, (kind, J_of, K_of, side))
    mas /= mas.sum()
    muJ = np.bincount(J_of, weights=mas)
    inK = kind == 1
    muK = np.bincount(K_of[inK], weights=mas[inK])
    # singular scaling: densities mu(J)/s and mu(K)/t can be taken large; here only the normalized operators matter
    eps = rng.choice([-1, 1], M); eps2 = rng.choice([-1, 1], M)
    alpha = np.where(kind == 0, eps[J_of] * np.sqrt(s / muJ[J_of]), 0.0)
    beta = np.where(kind == 0, eps2[J_of] * np.sqrt(s / muJ[J_of]), 0.0)
    z = np.exp(1j * pts)
    d = z[None, :] - z[:, None]
    np.fill_diagonal(d, np.inf)
    R = 1 / d
    A = R @ (alpha * mas)
    B = (beta * mas) @ R
    dens = np.sqrt(muJ[J_of] / s)
    good = inK & (np.abs(A) > 0.1 * dens) & (np.abs(B) > 0.1 * dens)
    om = rng.choice([-1, 1], k_id); o = rng.choice([0, 1], k_id)
    rho = np.zeros(len(pts)); rho[inK] = np.sqrt(t / muK[K_of[inK]]) * om[K_of[inK]]
    goodK = np.zeros(k_id, bool); goodK[K_of[inK]] = True
    np.logical_and.at(goodK, K_of[inK], good[inK])
    sel = np.zeros(len(pts), bool); sel[inK] = goodK[K_of[inK]]
    isb = np.zeros(len(pts), bool); isb[inK] = side[inK] == o[K_of[inK]]
    b0 = np.where(sel & isb, rho, 0.0); a0 = np.where(sel & ~isb, rho, 0.0)
    sq = np.sqrt(mas)
    op = lambda u, v: (sq * u)[:, None] * R * (sq * v)[None, :]
    T = op(b0, a0)
    h, h1 = b0 * (R @ (a0 * mas)), a0 * ((b0 * mas) @ R)
    b1 = np.where(sel & isb, -h / np.where(A == 0, 1, A), 0.0)
    a2 = np.where(sel & ~isb, -h1 / np.where(B == 0, 1, B), 0.0)
    S, S1 = op(b1, alpha), op(beta, a2)
    Y = T + S + S1
    one = sq
    nrm = lambda Z: np.linalg.norm(Z, 2)
    return (nrm(T), nrm(S), nrm(S1), nrm(Y), np.linalg.norm(T @ one), np.linalg.norm(T.T @ one),
            np.linalg.norm(Y @ one), np.linalg.norm(Y.T @ one), mas[sel].sum(), w.max() / w.min())


print("M  n  spread | norm T, S, S', Y | |T1| |T^t1| |Y1| |Y^t1| | mass of the good small intervals | largest/smallest mass of J")
for M, n, spread in ((8, 20, 0.0), (8, 20, 1.5), (8, 20, 3.0), (12, 40, 1.5), (12, 40, 3.0)):
    r = np.array([example(M, n, spread, sd) for sd in range(3)])
    m = np.median(r, axis=0)
    print(f"{M:2d} {n:3d} {spread:4.1f} | {m[0]:.2f} {m[1]:.2f} {m[2]:.2f} {m[3]:.2f} | {m[4]:.3f} {m[5]:.3f} {m[6]:.3f} {m[7]:.3f} | {m[8]:.2f} | {m[9]:.1e}")
