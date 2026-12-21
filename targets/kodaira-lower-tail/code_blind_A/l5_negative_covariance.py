"""Numerical check of claim L5 (evidence only).

CP^1, L = O(1), affine coordinate z = Z1/Z0, real structure z -> conj(z).
Metric h_t = h_FS * exp(-t psi), psi(z) = Re(z^d) chi(|z|^2), chi a smooth bump >= 0
supported in (0.25, 2.25).  Sections of O(d) <-> polynomials P(z) = sum_k c_k z^k, and

    <P, Q>_t = int P conj(Q) (1+|z|^2)^(-d) exp(-d t psi) dvol_t,
    dvol_t = (1/pi) [ (1+|z|^2)^(-2) + (t/4) Laplacian(psi) ] dA        (omega_t, m = 1).

G_t[j,k] = <z^j, z^k>_t is real symmetric (psi is invariant under z -> conj z), the real
coefficient vector of a standard Gaussian section has covariance G_t^{-1}, and for even d the
covariance of s_d at x = [1:0] and y = [0:1] in the canonical positive real frames has the sign
of (G_t^{-1})[0, d].

Closed form derived in the report (first variation at t = 0):
    dG_t[0,d]/dt |_{t=0} = -d (d+2) I_chi,   I_chi = int_0^inf r^(2d+1) chi(r^2) (1+r^2)^(-d-2) dr,
so (G_t^{-1})[0,d] = t d (d+2) (d+1)^2 I_chi + O(t^2) < 0 for small t < 0.
"""

import numpy as np

S_LO, S_HI = 0.25, 2.25
S_MID, S_HALF = 0.5 * (S_LO + S_HI), 0.5 * (S_HI - S_LO)


def chi_and_derivs(s):
    """Bump chi(s) = exp(1 - 1/(1-x^2)), x = (s - S_MID)/S_HALF, and its first two s-derivatives."""
    s = np.asarray(s, dtype=float)
    x = (s - S_MID) / S_HALF
    inside = np.abs(x) < 1.0
    c0 = np.zeros_like(s)
    c1 = np.zeros_like(s)
    c2 = np.zeros_like(s)
    xi = x[inside]
    q = 1.0 - xi**2
    f = np.exp(1.0 - 1.0 / q)
    g1 = -2.0 * xi / q**2                      # d/dx of (-1/q)
    g2 = -2.0 / q**2 - 8.0 * xi**2 / q**3       # d^2/dx^2 of (-1/q)
    c0[inside] = f
    c1[inside] = f * g1 / S_HALF
    c2[inside] = f * (g1**2 + g2) / S_HALF**2
    return c0, c1, c2


def laplacian_psi_radial(r, d):
    """Laplacian of psi = r^d cos(d theta) chi(r^2) equals A(r) cos(d theta) with
    A(r) = 4[(d+1) r^d chi'(r^2) + r^(d+2) chi''(r^2)]  (r^d cos(d theta) is harmonic)."""
    _, c1, c2 = chi_and_derivs(r**2)
    return 4.0 * ((d + 1) * r**d * c1 + r ** (d + 2) * c2)


def radial_nodes(n_per_piece=1500):
    """Gauss-Legendre nodes in alpha = arctan(r) on [0, pi/2], split at the support edges of chi(r^2)."""
    cuts = [0.0, np.arctan(np.sqrt(S_LO)), np.arctan(np.sqrt(S_HI)), 0.5 * np.pi]
    xg, wg = np.polynomial.legendre.leggauss(n_per_piece)
    al, wa = [], []
    for a, b in zip(cuts[:-1], cuts[1:]):
        al.append(0.5 * (b - a) * xg + 0.5 * (b + a))
        wa.append(0.5 * (b - a) * wg)
    al = np.concatenate(al)
    wa = np.concatenate(wa)
    r = np.tan(al)
    wr = wa / np.cos(al) ** 2                   # dr = sec^2(alpha) d alpha
    return r, wr


def gram(d, t, n_theta=512, n_r=1500):
    r, wr = radial_nodes(n_r)
    th = 2.0 * np.pi * np.arange(n_theta) / n_theta
    wth = 2.0 * np.pi / n_theta
    R, TH = np.meshgrid(r, th, indexing="ij")
    c0, _, _ = chi_and_derivs(R**2)
    psi = R**d * np.cos(d * TH) * c0
    lap = laplacian_psi_radial(R, d) * np.cos(d * TH)
    dens = (1.0 / np.pi) * ((1.0 + R**2) ** (-2) + 0.25 * t * lap)
    w = (1.0 + R**2) ** (-d) * np.exp(-d * t * psi) * dens * R      # includes polar Jacobian r
    W = w * wr[:, None] * wth
    G = np.zeros((d + 1, d + 1))
    for j in range(d + 1):
        for k in range(j, d + 1):
            val = np.sum(W * R ** (j + k) * np.cos((j - k) * TH))
            G[j, k] = G[k, j] = val
    min_ratio_to_fs = (1.0 + 0.25 * t * lap * (1.0 + R**2) ** 2).min()   # omega_t / omega_FS
    return G, min_ratio_to_fs


def I_chi(d, n_r=1500):
    r, wr = radial_nodes(n_r)
    c0, _, _ = chi_and_derivs(r**2)
    return np.sum(wr * r ** (2 * d + 1) * c0 * (1.0 + r**2) ** (-d - 2))


def real_kernel(G, a_vals):
    """Covariance K(a,b) of the real section in the canonical positive frame, for real affine
    points a (|a| <= 1 in chart z) and a -> 1/a in the chart at infinity (even d)."""
    Ginv = np.linalg.inv(G)
    d = G.shape[0] - 1
    # parametrize RP^1 by phi in (-pi/2, pi/2]: point [cos phi : sin phi]; frame value
    # s/(unit frame) proportional to sum_k c_k sin^k(phi) cos^(d-k)(phi) with a positive factor
    phis = a_vals
    V = np.stack([np.sin(phis) ** k * np.cos(phis) ** (d - k) for k in range(d + 1)], axis=1)
    K = V @ Ginv @ V.T
    return K


def positivity_threshold(d):
    """t_0 = inf over the support of (1+r^2)^(-2) / (|A(r)|/4): for |t| < t_0 the curvature density
    (1/pi)[(1+r^2)^(-2) + (t/4) A(r) cos(d theta)] is positive everywhere."""
    r = np.linspace(np.sqrt(S_LO), np.sqrt(S_HI), 200001)[1:-1]
    A = np.abs(laplacian_psi_radial(r, d))
    keep = A > 0
    with np.errstate(over="ignore"):
        return np.min((1.0 + r[keep] ** 2) ** (-2) / (0.25 * A[keep]))


def main():
    print("L5 check: Gram-matrix quadrature on CP^1 with h_t = h_FS exp(-t psi), psi = Re(z^d) chi(|z|^2)")
    print("t_0 = curvature-positivity threshold; t = -t_0/2 and -t_0/10 (both give positively curved real metrics)")
    print("d   t_0        t           min omega_t/omega_FS    dG0d/dt (num)   -d(d+2)I_chi    (G_t^-1)[0,d]   first-order pred.   corr(x,y)   min corr on RP^1")
    for d in (2, 4, 6, 8):
        I = I_chi(d)
        G0, _ = gram(d, 0.0)
        h = 1e-6
        Gp, _ = gram(d, h)
        Gm, _ = gram(d, -h)
        dG = (Gp[0, d] - Gm[0, d]) / (2 * h)
        g0, gd = G0[0, 0], G0[d, d]
        t0 = positivity_threshold(d)
        for t in (-0.5 * t0, -0.1 * t0):
            Gt, mind = gram(d, t)
            Ginv = np.linalg.inv(Gt)
            pred = t * d * (d + 2) * I / (g0 * gd)
            corr = Ginv[0, d] / np.sqrt(Ginv[0, 0] * Ginv[d, d])
            phis = np.linspace(-0.5 * np.pi, 0.5 * np.pi, 721)[1:]
            K = real_kernel(Gt, phis)
            dg = np.sqrt(np.diag(K))
            C = K / np.outer(dg, dg)
            print(f"{d:<3d} {t0:<10.3e} {t:<11.3e} {mind:>12.4e}            {dG:>12.6e}   {-d*(d+2)*I:>12.6e}   {Ginv[0,d]:>12.6e}   {pred:>12.6e}   {corr:>10.3e}   {C.min():>10.3e}")
        print(f"    check g_0 = g_d = 1/(d+1): {g0:.10f} {gd:.10f} vs {1.0/(d+1):.10f}")


if __name__ == "__main__":
    main()
