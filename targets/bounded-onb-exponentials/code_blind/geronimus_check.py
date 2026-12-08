"""Sanity checks (evidence only) for the Geronimus measure with Verblunsky coefficients alpha_n = -a.

Claimed (derived in blind_reconstruction.md, section 3):
  mu_a = W(theta) dtheta/(2 pi) on theta in [theta_a, 2pi - theta_a], theta_a = 2 arcsin a,
  W(theta) = sqrt(sin^2(theta/2) - a^2) / ((1 - a) sin(theta/2)), and no other mass.
  phi_n = Phi_n / rho^n, rho = sqrt(1 - a^2), Szego recursion Phi_{n+1} = z Phi_n + a Phi_n^*,
  closed form phi_n(e^{i theta}) = e^{i n theta/2} [cos n psi + sin n psi/sin psi (a cos psi + i kappa sin(theta/2))],
  cos psi = cos(theta/2)/rho, kappa = sqrt((1-a)/(1+a)),
  sup_n |phi_n|^2 <= (1 - a) s/(s - a), s = sin(theta/2).
"""
import numpy as np
import mpmath as mp
from numpy.polynomial.legendre import leggauss


def nodes_psi(a, nq=3000):
    rho = np.sqrt(1 - a * a)
    x, wq = leggauss(nq)
    psi = (x + 1) * np.pi / 2
    wpsi = wq * np.pi / 2
    theta = 2 * np.arccos(rho * np.cos(psi))
    dens = (1 + a) * np.sin(psi) ** 2 / (np.pi * (1 - rho ** 2 * np.cos(psi) ** 2))
    return theta, wpsi * dens


def W(theta, a):
    s = np.sin(theta / 2)
    return np.sqrt(np.maximum(s * s - a * a, 0)) / ((1 - a) * s)


def phis(z, a, nmax):
    """phi_0..phi_{nmax-1} at points z via the Szego recursion with alpha = -a."""
    rho = np.sqrt(1 - a * a)
    P = np.ones_like(z)
    Ps = np.ones_like(z)
    out = [P.copy()]
    for _ in range(nmax - 1):
        P, Ps = (z * P + a * Ps) / rho, (Ps + a * z * P) / rho
        out.append(P.copy())
    return np.array(out)


def main():
    # Orthonormality of the recursion polynomials (degree n, leading coeff 1/rho^n > 0) w.r.t. mu_a identifies them as
    # the orthonormal polynomials of mu_a, hence alpha_n = -conj(Phi_{n+1}(0)) = -a: this is the Gram check below.
    mp.mp.dps = 30
    print("total mass by direct theta-integration (mpmath, tanh-sinh), should be 1:")
    for a in [0.1, 0.5, 0.9, 0.99]:
        ta = 2 * mp.asin(a)
        f = lambda t: mp.sqrt(mp.sin(t / 2) ** 2 - a ** 2) / ((1 - a) * mp.sin(t / 2)) / (2 * mp.pi)
        print(f"  a={a}: {mp.nstr(mp.quad(f, [ta, mp.pi, 2 * mp.pi - ta]), 15)}")

    for a in [0.1, 0.5, 0.9, 0.99, 0.999]:
        th, wt = nodes_psi(a, 4000)
        z = np.exp(1j * th)
        nmax = 120
        F = phis(z, a, nmax)
        G = (F * wt) @ F.conj().T
        err = np.max(np.abs(G - np.eye(nmax)))
        # closed form
        rho = np.sqrt(1 - a * a)
        kap = np.sqrt((1 - a) / (1 + a))
        psi = np.arccos(np.cos(th / 2) / rho)
        n = np.arange(nmax)[:, None]
        CF = np.exp(1j * n * th / 2) * (np.cos(n * psi) + np.sin(n * psi) / np.sin(psi)
                                         * (a * np.cos(psi) + 1j * kap * np.sin(th / 2)))
        cf_err = np.max(np.abs(CF - F))
        print(f"a={a}: mass={wt.sum():.15f}  "
              f"max|Gram - I| (n<{nmax})={err:.2e}  max|closed form - recursion|={cf_err:.2e}")

        # sup bound check on a theta grid inside the band
        ta = 2 * np.arcsin(a)
        tg = np.linspace(ta, 2 * np.pi - ta, 2003)[1:-1]
        Fg = phis(np.exp(1j * tg), a, 3000)
        sup = np.max(np.abs(Fg) ** 2, axis=0)
        s = np.sin(tg / 2)
        bound = (1 - a) * s / (s - a)
        print(f"   sup_(n<3000)|phi_n|^2 / bound: max-1={np.max(sup / bound) - 1:.2e}  (must be <= 0 up to rounding)")


if __name__ == "__main__":
    main()
