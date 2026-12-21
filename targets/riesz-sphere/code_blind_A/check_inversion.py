"""Numerical check of the inversion identities used in blind_reconstruction_A.md (evidence only).

Setting: S = unit m-sphere in R^{m+1} = span(e_1..e_{m+1}) inside R^d, p in S, iota(x) = p + 4(x-p)/|x-p|^2.
For mu = sum c_i delta_{y_i} (y_i in S) put nu = sum c_i |iota(y_i)-p|^{s-1} delta_{iota(y_i)} (a measure on the
tangent plane L of S at -p).  Checked identities, for x' not in {p} and not on supp nu:
  (U)    U_mu(iota x') = 4^{1-s} |x'-p|^{s-1} U_nu(x')
  (star) (I - 2 n n^T) R mu(iota x') = 4^{-s} |x'-p|^{s+1} [ R nu(x') + |x'-p|^{-2} (x'-p) U_nu(x') ],  n = (x'-p)/|x'-p|
  (T)    on L: F_nu(z) = 4^s |z-p|^{-1-s} [ Q T_mu(iota z) - U_mu(iota z) (z - x0)/4 ],  x0 = -p,
         checked in the norm form |F_nu(z) + U_mu(iota z)(z-x0)|z-p|^{-1-s} 4^{s-1}| = 4^s|z-p|^{-1-s}|T_mu(iota z)|.
Here R mu(x) = sum c (y-x)|y-x|^{-s-1}, U_mu(x) = sum c |x-y|^{1-s}.
"""
import numpy as np

rng = np.random.default_rng(12345)


def field(pts, w, x, s):
    d = pts - x
    r = np.linalg.norm(d, axis=1)
    return (w[:, None] * d / r[:, None] ** (s + 1)).sum(0)


def pot(pts, w, x, s):
    r = np.linalg.norm(pts - x, axis=1)
    return (w * r ** (1 - s)).sum()


def iota(x, p):
    v = x - p
    return p + 4 * v / (v @ v)


def run(m, d, s, natoms=40, ntest=200):
    D = d
    Y = rng.normal(size=(natoms, m + 1))
    Y /= np.linalg.norm(Y, axis=1)[:, None]
    Y = np.hstack([Y, np.zeros((natoms, D - m - 1))])
    c = rng.uniform(0.1, 1.0, size=natoms)
    p = rng.normal(size=m + 1)
    p /= np.linalg.norm(p)
    p = np.concatenate([p, np.zeros(D - m - 1)])
    Z = np.array([iota(y, p) for y in Y])
    cnu = c * np.linalg.norm(Z - p, axis=1) ** (s - 1)
    # supp nu lies on L = {z : z.(-p) = 1}
    errL = np.abs(Z @ (-p) - 1).max()
    eU = eS = 0.0
    for _ in range(ntest):
        xp = rng.normal(size=D) * 1.5
        x = iota(xp, p)
        lhsU = pot(Y, c, x, s)
        rhsU = 4 ** (1 - s) * np.linalg.norm(xp - p) ** (s - 1) * pot(Z, cnu, xp, s)
        eU = max(eU, abs(lhsU - rhsU) / abs(lhsU))
        n = (xp - p) / np.linalg.norm(xp - p)
        Rmu = field(Y, c, x, s)
        lhs = Rmu - 2 * n * (n @ Rmu)
        q = np.linalg.norm(xp - p)
        rhs = 4.0 ** (-s) * q ** (s + 1) * (field(Z, cnu, xp, s) + (xp - p) / q ** 2 * pot(Z, cnu, xp, s))
        eS = max(eS, np.linalg.norm(lhs - rhs) / np.linalg.norm(lhs))
    # tangential identity on L
    x0 = -p
    eT = 0.0
    for _ in range(ntest):
        t = rng.normal(size=m + 1)
        t -= (t @ x0[: m + 1]) * x0[: m + 1]
        z = x0 + np.concatenate([t, np.zeros(D - m - 1)]) * rng.uniform(0.1, 3)
        y = iota(z, p)  # point of S
        Rmu = field(Y, c, y, s)
        ny = y.copy()
        Tmu = Rmu - ny * (ny @ Rmu)
        Umu = pot(Y, c, y, s)
        Fnu = field(Z, cnu, z, s)
        q = np.linalg.norm(z - p)
        lhs = np.linalg.norm(Fnu + Umu * (z - x0) * q ** (-1 - s) * 4 ** (s - 1))
        rhs = 4 ** s * q ** (-1 - s) * np.linalg.norm(Tmu)
        eT = max(eT, abs(lhs - rhs) / rhs)
        # normal component on S equals -U/2
        eT = max(eT, abs(ny @ Rmu + Umu / 2) / Umu)
    return errL, eU, eS, eT


if __name__ == "__main__":
    print("max relative errors: [on-plane check, (U), (star), (T)+normal component]")
    for (m, d, s) in [(2, 3, 1.3), (2, 3, 1.7), (2, 4, 1.5), (3, 4, 2.0), (3, 5, 2.6), (4, 6, 1.4), (3, 4, 1.2)]:
        print(f"m={m} d={d} s={s}: " + " ".join(f"{e:.2e}" for e in run(m, d, s)))
