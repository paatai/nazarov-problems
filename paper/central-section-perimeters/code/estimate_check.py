"""End-to-end checks of the exact identities and of the main estimate.

(I1) integration by parts: N(f)(u) = int_{C_u} G(f, f_t) dt = int_{C_u} m(f, f_t, f_tt) f dt,
     G(a,b) = sqrt((1+a)^2+b^2) - 1 - a,  m(a,b,c) = (b^2 - (1+a) c) / (S (S+1+a)),  S = sqrt((1+a)^2+b^2).
(I2) first variation: d/ds per_{rho+s h}(u) = int_{C_u} rho kappa h dt, kappa = (rho^2+2rho'^2-rho rho'')/(rho^2+rho'^2)^{3/2}.
(I3) quadratic part: (1/2) int_{C_u} (f_t)^2 dt = C[ |grad f|^2 - det Hess f ](u)   (C = cosine transform, C1 = pi).
(E)  main estimate: ||P_{>=1} N(f)||_{H^{1/2}} <= C ||f||_{C^2} ||f||_{L^2}, uniformly in the frequency of f;
     contrast: the same quantity divided by ||f||_{C^1} ||f||_{L^2} grows with the frequency.
"""
import numpy as np
from sphere_tools import (real_sh_basis, s2_quadrature, circle_points, fft_deriv, funk_multiplier,
                          cosine_multiplier, sh_coeffs, hs_norm)

rng = np.random.default_rng(7)


def G(a, b):
    return np.sqrt((1 + a) ** 2 + b ** 2) - 1 - a


def m_weight(a, b, c):
    S = np.sqrt((1 + a) ** 2 + b ** 2)
    return (b ** 2 - (1 + a) * c) / (S * (S + 1 + a))


def eval_on_circles(coef, degrees, u, M):
    P, T = circle_points(u, M)
    Nu = u.shape[0]
    Yc, _ = real_sh_basis(max(degrees), P.reshape(-1, 3), degrees=degrees)
    f = (Yc @ coef).reshape(Nu, M)
    return f, fft_deriv(f, 1), fft_deriv(f, 2)


def random_even(degrees, weights=None):
    coef = []
    for i, n in enumerate(degrees):
        c = rng.standard_normal(2 * n + 1)
        c /= np.linalg.norm(c)
        coef.append(c * (1.0 if weights is None else weights[i]))
    return np.concatenate(coef)


print("== (I1), (I2): exactness of the integration-by-parts and first-variation formulas")
degs = [0, 2, 4, 6]
coef = 0.05 * random_even(degs)
coef[0] = 0.0
hcoef = random_even(degs)
u = rng.standard_normal((40, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
M = 256
f, ft, ftt = eval_on_circles(coef, degs, u, M)
dt = 2 * np.pi / M
N1 = G(f, ft).sum(1) * dt
N2 = (m_weight(f, ft, ftt) * f).sum(1) * dt
print("  max |N - int m f| =", f"{np.max(np.abs(N1 - N2)):.2e}", " (max |N| =", f"{np.max(np.abs(N1)):.2e})")
h, ht, htt = eval_on_circles(hcoef, degs, u, M)
rho, rt, rtt = 1 + f, ft, ftt


def per(r, rt_):
    return np.sqrt(r ** 2 + rt_ ** 2).sum(1) * dt


s = 1e-6
fd = (per(rho + s * h, rt + s * ht) - per(rho - s * h, rt - s * ht)) / (2 * s)
kap = (rho ** 2 + 2 * rt ** 2 - rho * rtt) / (rho ** 2 + rt ** 2) ** 1.5
fv = (rho * kap * h).sum(1) * dt
print("  max |finite-difference first variation - int rho kappa h| =", f"{np.max(np.abs(fd - fv)):.2e}")

print("== (I3): (1/2) int (f_t)^2 = C[|grad f|^2 - det Hess f]")
degs3 = [2, 4, 6, 8]
coef3 = random_even(degs3)
nt, nphi = 30, 60
pts, W = s2_quadrature(nt, nphi)
Mt = 64
th = pts
e1 = np.where(np.abs(th[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
e1 = e1 - np.sum(e1 * th, 1, keepdims=True) * th; e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
e2 = np.cross(th, e1)
tt = 2 * np.pi * np.arange(Mt) / Mt


def derivs_dir(tau):
    P = np.cos(tt)[None, :, None] * th[:, None, :] + np.sin(tt)[None, :, None] * tau[:, None, :]
    Yc, _ = real_sh_basis(8, P.reshape(-1, 3), degrees=degs3)
    vals = (Yc @ coef3).reshape(-1, Mt)
    return fft_deriv(vals, 1)[:, 0], fft_deriv(vals, 2)[:, 0]


d1a, d2a = derivs_dir(e1)
d1b, d2b = derivs_dir(e2)
sig = (e1 + e2) / np.sqrt(2)
_, d2s = derivs_dir(sig)
H11, H22 = d2a, d2b
H12 = d2s - (H11 + H22) / 2
Gfun = d1a ** 2 + d1b ** 2 - (H11 * H22 - H12 ** 2)
Yq, lab = real_sh_basis(16, pts)
cG = sh_coeffs(Gfun, Yq, W)
cmult = np.array([cosine_multiplier(n) for (n, mm) in lab])
pred = cmult * cG
fq, fqt, _ = eval_on_circles(coef3, degs3, pts, 128)
lhs = 0.5 * (fqt ** 2).sum(1) * (2 * np.pi / 128)
clhs = sh_coeffs(lhs, Yq, W)
print("  max coefficient error (degrees <= 16):", f"{np.max(np.abs(clhs - pred)):.2e}",
      " (max coefficient:", f"{np.max(np.abs(clhs)):.2e})")

print("== (E): main estimate, single-degree random even f with ||f||_{C^2} = 0.02")
print("   k   ||f||_C1   ||f||_C2   ratio_C2 = ||P N||_{H^1/2}/(|f|_C2 |f|_L2)   ratio_C1 = .../(|f|_C1 |f|_L2)   ||R^-1 P N||_L2/(|f|_C2|f|_L2)")
rows = []
for k in [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]:
    degs_k = [k]
    c = random_even(degs_k)
    nt, nphi = 2 * k + 8, 4 * k + 16
    pts, W = s2_quadrature(nt, nphi)
    Mk = max(64, 6 * k)
    f, ft, ftt = eval_on_circles(c, degs_k, pts, Mk)
    c1 = np.max(np.abs(f)) + np.max(np.abs(ft))
    c2 = c1 + np.max(np.abs(ftt))
    a = 0.02 / c2
    f, ft, ftt = a * f, a * ft, a * ftt
    Nf = G(f, ft).sum(1) * (2 * np.pi / Mk)
    D = 2 * k + 6
    Yq, lab = real_sh_basis(D, pts)
    cN = sh_coeffs(Nf, Yq, W)
    cN[0] = 0.0
    n_arr = np.array([lb[0] for lb in lab])
    hhalf = hs_norm(cN, lab, 0.5)
    even = (n_arr % 2 == 0)
    Rinv = np.zeros_like(cN)
    Rinv[even] = cN[even] / np.array([funk_multiplier(n) for n in n_arr[even]])
    l2f = a  # ||f||_{L^2(dsigma)} = a since c is normalized
    rows.append((k, a * c1, a * c2, hhalf / (a * c2 * l2f), hhalf / (a * c1 * l2f), np.linalg.norm(Rinv) / (a * c2 * l2f)))
    print(f"  {k:3d}  {a*c1:.2e}  {a*c2:.2e}      {rows[-1][3]:.4f}                                {rows[-1][4]:.4f}                     {rows[-1][5]:.4f}")

print("== (E'): mixed frequencies f = a (Y_2 + Y_k), C^2 norm 0.02 (high-low interactions)")
for k in [6, 10, 14, 18]:
    degs_k = [2, k]
    c = random_even(degs_k)
    nt, nphi = 2 * k + 8, 4 * k + 16
    pts, W = s2_quadrature(nt, nphi)
    Mk = max(64, 6 * k)
    f, ft, ftt = eval_on_circles(c, degs_k, pts, Mk)
    c2 = np.max(np.abs(f)) + np.max(np.abs(ft)) + np.max(np.abs(ftt))
    a = 0.02 / c2
    f, ft = a * f, a * ft
    Nf = G(f, ft).sum(1) * (2 * np.pi / Mk)
    Yq, lab = real_sh_basis(2 * k + 6, pts)
    cN = sh_coeffs(Nf, Yq, W); cN[0] = 0.0
    l2f = a * np.linalg.norm(c)
    print(f"  k={k:3d}: ratio_C2 = {hs_norm(cN, lab, 0.5)/(0.02*l2f):.4f}")
