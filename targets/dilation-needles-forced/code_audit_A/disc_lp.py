# Curated by Paata Ivanisvili
"""Linear program on the disc: finite family of chords, beta constant on polar cells.

K unit disc, C={|w|<=s}, chords from s*exp(i a_i) to rho_k*exp(i a_j), a_i = centres of the angular cells,
|a_i-a_j| <= 60 degrees, rho_k = all radial grid points (initial pieces of other chords are chords too).
(1) full family; (2) without the chords near ONE radial needle; (3) only the chords rotated by +-1 cell.
Prints 1 - (optimal value); primal = dual is checked, and the mass of the optimal m on radial chords.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

s, delta, NT, NR = 0.5, 0.4, 36, 10
rd = delta * s + 1 - delta
k1 = int(round(NR * (1 - delta)))
rho = np.r_[np.linspace(s, rd, k1 + 1), np.linspace(rd, 1, NR - k1 + 1)[1:]]
ang = 2 * np.pi * np.arange(NT) / NT
mass = np.tile((rho[1:] ** 2 - rho[:-1] ** 2) / NT, NT)
T = (np.arange(3000) + 0.5) / 3000


def row(i, dj, k):
    x = s * np.exp(1j * ang[i])
    z = rho[k] * np.exp(1j * (ang[i] + 2 * np.pi * dj / NT))
    w = x + T * (z - x)
    r = np.abs(w)
    a = np.mod(np.rint((np.angle(w * np.exp(-1j * ang[i])) + 1e-9) / (2 * np.pi / NT)).astype(int), NT)
    kk = np.clip(np.searchsorted(rho, r, side="right") - 1, 0, NR - 1)
    ok = r > s
    out = np.zeros((NT, NR))
    np.add.at(out, (a[ok], kk[ok]), 1 / T.size)
    return out


base = {(dj, k): row(0, dj, k) for dj in range(-6, 7) for k in range(1, NR + 1)}


def solve(keep):
    rows, lab = [], []
    for i in range(NT):
        for (dj, k), R in base.items():
            if keep(i, dj, k):
                rows.append(np.roll(R, i, axis=0).ravel()); lab.append((i, dj, k))
    A = csr_matrix(np.array(rows))
    res = linprog(-mass, A_ub=A, b_ub=np.full(len(rows), delta), bounds=(0, 1))
    m = -res.ineqlin.marginals
    nu0 = -res.upper.marginals
    return -res.fun, nu0.sum() + delta * m.sum(), m, lab, res.x.reshape(NT, NR)


phi = (delta * s + 1 - delta) ** 2
print(f"disc, s={s}, delta={delta}, grid {NT}x{NR}: phi(mu(C)) = {phi:.6f}")
P, D, m, lab, _ = solve(lambda i, dj, k: True)
rad = sum(mm for mm, (i, dj, k) in zip(m, lab) if dj == 0 and k == NR)
print(f"full family:            1-P = {1-P:.6f}, 1-dual = {1-D:.6f}, part of m on the radial needles = {rad/m.sum():.6f}")
P, D, m, lab, B = solve(lambda i, dj, k: not (min(i, NT - i) <= 0 and abs(dj) <= 1 and k >= NR - 1))
print(f"without one needle:     1-P = {1-P:.6f} < phi, 1-dual = {1-D:.6f}")
P, D, m, lab, B = solve(lambda i, dj, k: not (min(i, NT - i) <= 1 and abs(dj) <= 1 and k >= NR - 1))
print(f"without three needles:  1-P = {1-P:.6f} < phi, 1-dual = {1-D:.6f}")
P, D, m, lab, B = solve(lambda i, dj, k: dj == 1)
e = 2 * np.pi / NT
print(f"only chords rotated by {360/NT:.0f} degrees: 1-P = {1-P:.6f}, exact value for the continuous family = "
      f"{abs(delta*s+(1-delta)*np.exp(1j*e))**2:.6f}")
