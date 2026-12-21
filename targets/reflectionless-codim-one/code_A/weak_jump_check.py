"""Numerical sanity check of the pointwise two-sided identity (Lemma A.5(a) of constructor_A.md); evidence only.

d = 3, K(z) = z/|z|^3, omega_3 = H^2(S^2) = 4 pi. For an open set Omega with boundary Gamma, a point y of the
reduced boundary at which the principal value exists, and chi smooth with compact support, Lemma A.5(a) says

    Theta_Omega(y) := int_Omega K(x - y) . grad chi(x) dx
                    = p.v. int_Gamma chi(x) K(x - y) . nu_out(x) dsigma(x) - (omega_3 / 2) chi(y).

Test: Omega = interior / exterior of the ellipsoid x^2/a^2 + y^2/b^2 + z^2/c^2 < 1 (smooth, so the boundary
integral is weakly singular and needs no principal value), chi a Gaussian bump not centred at y, and two
boundary points y. Theta is computed by brute force in polar coordinates around y (K(x-y) dx = omega dr dOmega,
no singularity), the boundary integral by tensor Gauss-Legendre quadrature in a parametrization whose pole is y.
"""
import numpy as np

A_AX, B_AX, C_AX = 1.5, 1.0, 0.7
MAT = np.diag([1 / A_AX**2, 1 / B_AX**2, 1 / C_AX**2])
TAU = 0.6


def make_chi(x0):
    def chi(x):
        return np.exp(-np.sum((x - x0) ** 2, axis=-1) / TAU**2)

    def grad_chi(x):
        return (-2.0 / TAU**2) * (x - x0) * chi(x)[..., None]

    return chi, grad_chi


def gl(n, a, b):
    t, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * t + 0.5 * (b + a), 0.5 * (b - a) * w


def theta_volume(y, grad_chi, n_ang=160, n_r=120, r_far=9.0):
    """Interior and exterior Theta by polar coordinates centred at y."""
    nrm = MAT @ y
    nrm = nrm / np.linalg.norm(nrm)  # outward unit normal at y
    e1 = np.cross(nrm, [0.3, 0.5, 0.8])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(nrm, e1)
    phis = (np.arange(2 * n_ang) + 0.5) * (np.pi / n_ang)
    wphi = np.pi / n_ang
    th_in, wth_in = gl(n_ang, np.pi / 2, np.pi)  # omega . nrm < 0: the ray enters Omega
    th_out, wth_out = gl(n_ang, 0.0, np.pi / 2)
    t01, w01 = np.polynomial.legendre.leggauss(n_r)
    tot_int = 0.0
    tot_ext = 0.0
    for ths, wths, inward in ((th_in, wth_in, True), (th_out, wth_out, False)):
        for th, wt in zip(ths, wths):
            om = (np.cos(th) * nrm[None, :] + np.sin(th) * (np.cos(phis)[:, None] * e1 + np.sin(phis)[:, None] * e2))
            if inward:
                rmax = -2.0 * (om @ (MAT @ y)) / np.einsum("ij,jk,ik->i", om, MAT, om)
            else:
                rmax = np.zeros(len(phis))
            r_in = 0.5 * rmax[:, None] * (t01[None, :] + 1.0)
            w_in = 0.5 * rmax[:, None] * w01[None, :]
            r_ex = rmax[:, None] + 0.5 * r_far * (t01[None, :] + 1.0)
            w_ex = 0.5 * r_far * w01[None, :] * np.ones_like(rmax)[:, None]
            for rr, ww, is_int in ((r_in, w_in, True), (r_ex, w_ex, False)):
                pts = y[None, None, :] + rr[:, :, None] * om[:, None, :]
                val = np.einsum("ijk,ik->ij", grad_chi(pts), om)
                contrib = np.sum(val * ww) * wphi * wt * np.sin(th)
                if is_int:
                    tot_int += contrib
                else:
                    tot_ext += contrib
    return tot_int, tot_ext


def boundary_term(axis, chi, n_th=260, n_ph=260):
    """p.v. int chi(x) K(x - y) . nu_out(x) dsigma(x) for y the pole of the parametrization along `axis`."""
    th, wth = gl(n_th, 0.0, np.pi)
    ph = (np.arange(n_ph) + 0.5) * (2 * np.pi / n_ph)
    wph = 2 * np.pi / n_ph
    TH, PH = np.meshgrid(th, ph, indexing="ij")
    st, ct, sp, cp = np.sin(TH), np.cos(TH), np.sin(PH), np.cos(PH)
    if axis == "z":
        X = np.stack([A_AX * st * cp, B_AX * st * sp, C_AX * ct], -1)
        Xt = np.stack([A_AX * ct * cp, B_AX * ct * sp, -C_AX * st], -1)
        Xp = np.stack([-A_AX * st * sp, B_AX * st * cp, 0 * st], -1)
        y = np.array([0.0, 0.0, C_AX])
    else:
        X = np.stack([A_AX * ct, B_AX * st * cp, C_AX * st * sp], -1)
        Xt = np.stack([-A_AX * st, B_AX * ct * cp, C_AX * ct * sp], -1)
        Xp = np.stack([0 * st, -B_AX * st * sp, C_AX * st * cp], -1)
        y = np.array([A_AX, 0.0, 0.0])
    N = np.cross(Xt, Xp)
    sign = np.sign(np.sum(N * X, axis=-1))  # orient outward
    N = N * sign[..., None]
    D = X - y
    dist = np.linalg.norm(D, axis=-1)
    integrand = chi(X) * np.sum(D * N, axis=-1) / dist**3
    return y, float(np.sum(integrand * wth[:, None]) * wph)


def main():
    omega3 = 4 * np.pi
    for axis, shift in (("z", np.array([0.35, -0.25, -0.2])), ("x", np.array([-0.3, 0.2, 0.25]))):
        y0 = np.array([0.0, 0.0, C_AX]) if axis == "z" else np.array([A_AX, 0.0, 0.0])
        chi, grad_chi = make_chi(y0 + shift)
        y, P = boundary_term(axis, chi)
        th_int, th_ext = theta_volume(y, grad_chi)
        cy = float(chi(y))
        print(f"y = {y}: chi(y) = {cy:.10f}")
        print(f"  Theta_int = {th_int:+.10f}   predicted  P - (omega/2) chi(y) = {P - omega3 / 2 * cy:+.10f}")
        print(f"  Theta_ext = {th_ext:+.10f}   predicted -P - (omega/2) chi(y) = {-P - omega3 / 2 * cy:+.10f}")
        print(f"  Theta_int + Theta_ext = {th_int + th_ext:+.10f}   predicted -omega chi(y) = {-omega3 * cy:+.10f}")
        print(f"  Theta_int - Theta_ext = {th_int - th_ext:+.10f}   predicted 2P = {2 * P:+.10f}")


if __name__ == "__main__":
    main()
