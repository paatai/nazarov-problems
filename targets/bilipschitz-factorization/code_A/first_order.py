"""First-order (linearized) distortion of the constant-kappa Teichmueller-type map.

For a polynomial G with simple zeros a_j, nu = conj(G)/G and the p.v. Beurling transform
  B nu(z0) = -(1/pi) p.v. int nu(w) (w - z0)^{-2} dA(w)
equals (residue formula, constructor_A.md, Theorem 4)
  B nu(z0) = sum_j conj(P_{z0}(a_j)) / (G'(a_j) (a_j - z0)^2),   P_{z0}(w) = int_{z0}^w G.
We evaluate this on grids for many zero configurations and report max |B nu|.
Also cross-check the formula against direct quadrature for small examples.
"""
import numpy as np
from numpy.polynomial import polynomial as Pl


def bnu_residue(zeros, z0):
    zeros = np.asarray(zeros, dtype=complex)
    g = Pl.polyfromroots(zeros)            # coefficients low->high
    p = Pl.polyint(g)                      # antiderivative with p(0)=0
    gp = Pl.polyder(g)
    z0 = np.atleast_1d(np.asarray(z0, dtype=complex))
    Pa = Pl.polyval(zeros, p)              # P(a_j)
    Pz = Pl.polyval(z0, p)                 # P(z0)
    Gpa = Pl.polyval(zeros, gp)
    out = np.zeros(z0.shape, dtype=complex)
    for a, pa, gpa in zip(zeros, Pa, Gpa):
        d = a - z0
        mask = np.abs(d) > 1e-12
        out[mask] += np.conj(pa - Pz[mask]) / (gpa * d[mask] ** 2)
    return out


def bnu_quadrature(zeros, z0, R=60.0, n=2400):
    """Direct p.v. quadrature on a polar grid around z0 (crude check)."""
    zeros = np.asarray(zeros, dtype=complex)
    # log-spaced radii, uniform angles; midpoint rule; symmetric p.v. at z0
    t = np.linspace(np.log(1e-4), np.log(R), n)
    dt = t[1] - t[0]
    r = np.exp(t)
    th = np.linspace(0, 2 * np.pi, 2048, endpoint=False)
    dth = th[1] - th[0]
    tot = 0j
    for rr in r:
        w = z0 + rr * np.exp(1j * th)
        G = np.prod(w[:, None] - zeros[None, :], axis=1)
        nu = np.conj(G) / G
        # dA = r dr dth = r^2 dt dth ; (w-z0)^{-2} = r^{-2} e^{-2i th}
        tot += np.sum(nu * np.exp(-2j * th)) * dth * dt
    return -tot / np.pi


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    # 1) cross-check on small examples
    for zeros in ([0.0, 1.0], [0.3 + 0.1j, -0.5j, 0.7], [0.0, 0.0 + 0.2, 0.5j]):
        z0 = 0.13 - 0.07j
        print("check", zeros, bnu_residue(zeros, z0)[0], bnu_quadrature(zeros, z0))
