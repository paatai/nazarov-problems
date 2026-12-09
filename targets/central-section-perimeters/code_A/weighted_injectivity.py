"""Evidence for (ML-X): injectivity of weighted Funk transforms with the weights of corrugated convex bodies near the ball.

K: rho = 1 + a Z, Z a random real harmonic of even degree k, a chosen so that the section-curvature weight w = rho*kappa
deviates from 1 by `dev` (sup over sampled (point, direction)); w > 0 (K convex) for dev < 1. Hausdorff distance to B is <= a,
and a ~ dev / k^2, but Theorem A does not apply (|w - 1| is O(1)).
Operators on even h of degree <= Lp, measured from L^2(sigma-bar) to H^{1/2}:
  R h   = int_{C_u} h dt                       (Funk transform; linearization at the ball)
  L_K h = int_{C_u} w h dt                     (linearization at K)
  T_K h = int_{C_u} Wt h dt, Wt = int_0^1 rho_s^3 kappa_s ds / rho_K   (gauge path 1/rho_s = 1 - s + s/rho_K; the weight of (ML-X))
Prints smallest singular values. A ratio s_min(T_K)/s_min(R) bounded away from 0 uniformly in k, dev and Lp is evidence for the
uniform version of (ML-X).
Usage: python3 weighted_injectivity.py Lp k1,k2,.. dev1,dev2,..
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from sphere_tools import real_sh_basis, s2_quadrature, circle_points, fft_deriv

rng = np.random.default_rng(5)
Lp = int(sys.argv[1]) if len(sys.argv) > 1 else 12
ks = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4, 8]
devs = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.3, 0.6, 0.9]
xs, ws = leggauss(8)
ss, wss = (xs + 1) / 2, ws / 2


def section_weight(rho):
    rt, rtt = fft_deriv(rho, 1), fft_deriv(rho, 2)
    return rho * (rho ** 2 + 2 * rt ** 2 - rho * rtt) / (rho ** 2 + rt ** 2) ** 1.5


degs_h = list(range(0, Lp + 1, 2))
for k in ks:
    D = Lp + 3 * k + 4
    nt, nphi = D + 4, 2 * D + 8
    upts, uw = s2_quadrature(nt, nphi)
    uw = uw / uw.sum()
    M = 2 * D + 24
    P, _ = circle_points(upts, M)
    Nu = upts.shape[0]
    flatP = P.reshape(-1, 3)
    Zb, _ = real_sh_basis(k, flatP, degrees=[k])
    Z = (Zb @ rng.standard_normal(2 * k + 1)).reshape(Nu, M)
    del Zb
    Z /= np.max(np.abs(Z))
    Hb, _ = real_sh_basis(Lp, flatP, degrees=degs_h)
    Hb = (Hb * np.sqrt(4 * np.pi)).reshape(Nu, M, -1)
    Yq, labq = real_sh_basis(D, upts)
    Yq *= np.sqrt(4 * np.pi)
    lq = np.array([lb[0] for lb in labq])
    proj = (Yq.T * uw[None, :]) * ((1 + lq * (lq + 1)) ** 0.25)[:, None]

    def smin(weight):
        A = proj @ (np.einsum('umj,um->uj', Hb, weight) * (2 * np.pi / M))
        return np.linalg.svd(A, compute_uv=False)[-1]

    sR = smin(np.ones((Nu, M)))
    print(f"k={k} Lp={Lp} D={D} circles={Nu} M={M}: s_min(R)={sR:.4f}", flush=True)
    for dev in devs:
        lo, hi = 0.0, 1.0
        for _ in range(50):
            a = (lo + hi) / 2
            if np.max(np.abs(section_weight(1 + a * Z) - 1)) > dev:
                hi = a
            else:
                lo = a
        a = lo
        rho = 1 + a * Z
        w = section_weight(rho)
        Wt = np.zeros_like(rho)
        for s, wq in zip(ss, wss):
            rs = 1.0 / (1 - s + s / rho)
            Wt += wq * rs ** 2 * section_weight(rs)
        Wt /= rho
        sL, sT = smin(w), smin(Wt)
        print(f"  dev={dev:.2f} a={a:.5f} w in [{w.min():.3f},{w.max():.3f}] Wt in [{Wt.min():.3f},{Wt.max():.3f}] | "
              f"s_min(L_K)/s_min(R)={sL / sR:.4f}  s_min(T_K)/s_min(R)={sT / sR:.4f}", flush=True)
