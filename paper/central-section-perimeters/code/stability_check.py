"""Stability form of Theorem A (evidence only): for even rho_1, rho_2 with small scale-free C^2 seminorms,
  ||rho_1 - rho_2||_{L^2} <= C1 / (1 - C1 C_X eta) * ||per_1 - per_2||_{H^{1/2}},  C1 <= 0.2125 (proved), C_X = 14.573,
  eta = ||V||_inf + ||d_psi V||_inf <= 1.5 l1^2 + 3 l2 + 3 l1^2 l2  (l1, l2 = scale-free gradient / Hessian bounds).
Normalized measures throughout. We print the observed ratio ||g||/||per_1 - per_2||_{H^{1/2}} and the proved bound.
"""
import numpy as np
from sphere_tools import real_sh_basis, s2_quadrature, circle_points, fft_deriv, hs_norm

rng = np.random.default_rng(11)
C1, CX = 0.2125, 14.573
Lf = 8
degs = list(range(0, Lf + 1, 2))
nt, nphi = 3 * Lf + 6, 6 * Lf + 12
pts, W = s2_quadrature(nt, nphi)
W = W / W.sum()
Mc = 96
P, T = circle_points(pts, Mc)
Yc, lab = real_sh_basis(Lf, P.reshape(-1, 3), degrees=degs)
Yc *= np.sqrt(4 * np.pi)
Yq, labq = real_sh_basis(2 * Lf + 8, pts)
Yq *= np.sqrt(4 * np.pi)
Yp, _ = real_sh_basis(Lf, pts, degrees=degs)
Yp *= np.sqrt(4 * np.pi)
Nu = pts.shape[0]


def body(c):
    r = (Yc @ c).reshape(Nu, Mc)
    rt, rtt = fft_deriv(r, 1), fft_deriv(r, 2)
    per = np.sqrt(r ** 2 + rt ** 2).sum(1) * (2 * np.pi / Mc)
    mn = np.min(r)
    return per, np.max(np.abs(rt)) / mn, np.max(np.abs(rtt)) / mn, mn


print(" l1      l2      eta_bound   observed ||g||/||dper||_{H^1/2}   proved bound")
for trial in range(12):
    lam = [0.01, 0.03, 0.06, 0.09][trial % 4]
    cs = []
    for i in range(2):
        c = np.concatenate([rng.standard_normal(2 * n + 1) / (1 + n) ** 2 for n in degs])
        c[0] = 0.0
        raw = np.max(np.abs(fft_deriv((Yc @ c).reshape(Nu, Mc), 2)))
        c = c * lam / raw
        c[0] = 1.0 + 0.01 * rng.standard_normal()
        cs.append(c)
    per1, a1, b1, m1 = body(cs[0])
    per2, a2, b2, m2 = body(cs[1])
    m = min(m1, m2)
    l1 = max(a1 * m1, a2 * m2) / m
    l2 = max(b1 * m1, b2 * m2) / m
    eta = 1.5 * l1 ** 2 + 3 * l2 + 3 * l1 ** 2 * l2
    g = Yp @ (cs[0] - cs[1])
    gnorm = np.sqrt(W @ g ** 2)
    dper = Yq.T @ (W * (per1 - per2))
    ratio = gnorm / hs_norm(dper, labq, 0.5)
    bound = C1 / (1 - C1 * CX * eta) if C1 * CX * eta < 1 else np.inf
    print(f" {l1:.3f}   {l2:.3f}   {eta:.3f}       {ratio:.4f}                          {bound:.4f}")
