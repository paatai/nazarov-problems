"""Axisymmetric s-Riesz fields in R^3 (single-threaded).

R^s mu(x) = int (y-x)/|y-x|^{s+1} dmu(y).  A unit-mass uniform ring of radius rho at height zeta,
evaluated at the point (r, 0, z), has field (F_r, 0, F_z) with
  A = rho^2 + r^2 + (zeta-z)^2, B = 2 rho r, nu = (s+1)/2, k = 2B/(A+B),
  J0 = int_0^{2pi} (A - B cos t)^{-nu} dt        = 2 pi (A+B)^{-nu} 2F1(nu,1/2;1;k)
  J1 = int_0^{2pi} cos t (A - B cos t)^{-nu} dt  = 2 pi (A+B)^{-nu} [2F1(nu,3/2;2;k) - 2F1(nu,1/2;1;k)]
  F_r = (rho J1 - r J0)/(2 pi),  F_z = (zeta - z) J0/(2 pi).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
from scipy.special import hyp2f1


from scipy.special import gamma, rgamma


def _near_one(a, x, nterms=80):
    """For x = 1-k small (x <= 0.2), return F1 = 2F1(a,1/2;1;k) and D = 2*2F1(a,1/2;1;k) - 2F1(a,3/2;2;k),
    via the connection formula (c-a-b = 1/2 - a not an integer for 1 <= s < 2) and an explicit series for the
    cancelling part of D."""
    sq = np.sqrt(np.pi)
    cs = gamma(a - 0.5) / (gamma(a) * sq)            # singular coefficient of F1 (that of F2 is 2*cs)
    cr = gamma(0.5 - a) / sq
    F1 = cr * rgamma(1 - a) * hyp2f1(a, 0.5, a + 0.5, x) + x ** (0.5 - a) * cs * hyp2f1(1 - a, 0.5, 1.5 - a, x)
    reg = cr * (2 * rgamma(1 - a) * hyp2f1(a, 0.5, a + 0.5, x) - rgamma(2 - a) * hyp2f1(a, 1.5, a + 0.5, x))
    S = np.zeros_like(x)
    p1 = 1.0; p2 = 1.0; ph = 1.0; pc = 1.0; fac = 1.0; xn = np.ones_like(x)
    for n in range(1, nterms):
        p1 *= (1 - a) + n - 1
        p2 *= (2 - a) + n - 1
        ph *= 0.5 + n - 1
        pc *= (1.5 - a) + n - 1
        fac *= n
        xn = xn * x
        S = S + (p1 - p2) * ph / (pc * fac) * xn
    D = reg + x ** (0.5 - a) * 2 * cs * S
    return F1, D


def ring_field(rho, zeta, r, z, s):
    rho, zeta, r, z = np.broadcast_arrays(*map(lambda v: np.asarray(v, dtype=float), (rho, zeta, r, z)))
    nu = 0.5 * (s + 1.0)
    dz = zeta - z
    A = rho ** 2 + r ** 2 + dz ** 2
    B = 2.0 * rho * r
    ApB = A + B
    x = ((rho - r) ** 2 + dz ** 2) / ApB              # = 1 - k, computed without cancellation
    k = 1.0 - x
    pref = ApB ** (-nu)
    F1 = np.empty_like(x); D = np.empty_like(x)
    far = x > 0.2
    if far.any():
        f1 = hyp2f1(nu, 0.5, 1.0, k[far]); f2 = hyp2f1(nu, 1.5, 2.0, k[far])
        F1[far] = f1; D[far] = 2 * f1 - f2
    if (~far).any():
        F1[~far], D[~far] = _near_one(nu, x[~far])
    J0 = 2 * np.pi * pref * F1
    # rho*J1 - r*J0 = (rho - r) J0 - rho * int (1 - cos t)(A - B cos t)^{-nu} dt,  the last integral = 2 pi pref D
    Fr = ((rho - r) * J0 - rho * 2 * np.pi * pref * D) / (2 * np.pi)
    Fz = dz * J0 / (2 * np.pi)
    return Fr, Fz


def ring_field_brute(rho, zeta, r, z, s, n=20000):
    t = (np.arange(n) + 0.5) * 2 * np.pi / n
    y = np.stack([rho * np.cos(t), rho * np.sin(t), np.full_like(t, zeta)], 1)
    x = np.array([r, 0.0, z])
    d = y - x
    nd = np.linalg.norm(d, axis=1)
    F = (d / nd[:, None] ** (s + 1)).mean(0)
    return F[0], F[2]


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    worst = 0.0
    for s in (1.0, 1.25, 1.5, 1.75):
        for _ in range(30):
            rho, zeta = rng.uniform(0.2, 2), rng.uniform(-1, 1)
            r, z = rng.uniform(0, 2.5), rng.uniform(-1.5, 1.5)
            if (rho - r) ** 2 + (zeta - z) ** 2 < 0.05:
                continue
            a = np.array(ring_field(rho, zeta, r, z, s))
            b = np.array(ring_field_brute(rho, zeta, r, z, s))
            worst = max(worst, np.abs(a - b).max() / max(1e-12, np.abs(b).max()))
    print("max relative discrepancy hyp2f1 vs brute:", worst)
    # s = 1 elementary check of the in-plane identity: field vanishes inside the ring in its plane
    print("s=1 in-plane inside ring:", ring_field(1.0, 0.0, 0.5, 0.0, 1.0))
    print("s=1 in-plane outside ring (expect -1/r = -0.5):", ring_field(1.0, 0.0, 2.0, 0.0, 1.0))
