"""Monte Carlo evidence for Theorem M(b)/(d): index densities p_k(u) of the Bargmann-Fock field.

Field: K(x) = exp(-|x|^2/2) on R^d, so sigma^2 = 1, Lambda = I, and Z = Hess F(0) + F(0) I is a
Gaussian symmetric matrix with independent entries, Var Z_ii = 2, Var Z_ij = 1 (i < j).
p_k(u) = (2 pi)^{-d/2} phi(u) E[|det(Z - uI)| 1{ind(Z - uI) = k}], ind = number of negative eigenvalues.

Output: for d = 2, 3, 4, the last sign change on [0, 8] of
  D_ES  = p_d - p_{d-1},  D_LS = p_d - p_{d-1} - p_0,  D_all = p_d - sum_{k<d} p_k,
with a 3-standard-error band, the explicit threshold ell_* of Proposition 6.1, and the check
sum_k (-1)^k E_k(u) = (-1)^d He_d(u) (expected Euler-characteristic identity).
Run: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B index_densities_mc.py
"""

import math

import numpy as np

N_SAMPLES = 400_000
U_GRID = np.round(np.arange(0.0, 8.0 + 1e-9, 0.01), 2)
SEED = 20261221


def sample_eigs(d, n, rng):
    a = rng.standard_normal((n, d, d))
    z = (a + np.transpose(a, (0, 2, 1))) / math.sqrt(2.0)
    return np.linalg.eigvalsh(z)


def hermite_he(d, u):
    h0, h1 = np.ones_like(u), u
    if d == 0:
        return h0
    for m in range(1, d):
        h0, h1 = h1, u * h1 - m * h0
    return h1


def ell_star_iso(d):
    kp, kpp = -0.5, 0.25
    s_over_mu = math.sqrt(d * (d + 2) * kpp - d * kp**2) / abs(kp)
    dfact = math.prod(range(2 * d - 1, 0, -2))
    return s_over_mu * max(2 * math.sqrt(2), (2 ** (d + 1) * 2**d * dfact) ** (1 / (2 * d)))


def last_sign_change(u, mean, se):
    out = []
    for vals in (mean, mean - 3 * se, mean + 3 * se):
        bad = np.nonzero(vals <= 0)[0]
        out.append(float(u[bad[-1] + 1]) if bad.size and bad[-1] + 1 < u.size else (float(u[0]) if not bad.size else math.inf))
    return out


def run(d, rng):
    lam = sample_eigs(d, N_SAMPLES, rng)
    n = lam.shape[0]
    pref = (2 * math.pi) ** (-d / 2)
    phi = np.exp(-U_GRID**2 / 2) / math.sqrt(2 * math.pi)
    stats = {key: np.zeros((U_GRID.size, 2)) for key in ("ES", "LS", "all")}
    euler = np.zeros(U_GRID.size)
    for j, u in enumerate(U_GRID):
        shifted = lam - u
        det = np.prod(shifted, axis=1)
        ind = np.count_nonzero(shifted < 0, axis=1)
        w = np.abs(det)
        top = w * (ind == d)
        contrib = {
            "ES": top - w * (ind == d - 1),
            "LS": top - w * (ind == d - 1) - w * (ind == 0),
            "all": top - w * (ind < d),
        }
        for key, c in contrib.items():
            stats[key][j] = (c.mean(), c.std(ddof=1) / math.sqrt(n))
        euler[j] = det.mean()
    he = (-1) ** d * hermite_he(d, U_GRID)
    euler_err = float(np.max(np.abs(euler - he) / (1 + np.abs(he))))
    lines = [f"d = {d}: N = {n}, ell_* (Prop 6.1, isotropic formula) = {ell_star_iso(d):.2f}",
             f"  Euler check max_u |E det(Z-uI) - (-1)^d He_d(u)| / (1 + |He_d|) = {euler_err:.3f}"]
    for key in ("ES", "LS", "all"):
        m, s = stats[key][:, 0] * pref * phi, stats[key][:, 1] * pref * phi
        point, lo_band, hi_band = last_sign_change(U_GRID, m, s)
        lines.append(f"  D_{key}: last sign change at u = {point:.2f} (band [{hi_band:.2f}, {lo_band:.2f}])")
    return lines


def main():
    rng = np.random.default_rng(SEED)
    out = []
    for d in (2, 3, 4):
        out.extend(run(d, rng))
    print("\n".join(out))


if __name__ == "__main__":
    main()
