"""Numerical lower bound C00 >= 2.135 (evidence only): store the best degree-16 polynomial found with its phases.

Runs the optimiser of c00_lower.py for f(0) = 0, degree <= 16, writes the complex coefficients c_1..c_16 to
c00_lower_deg16_coeffs.txt (one line "k Re(c_k) Im(c_k)"), and re-evaluates ||p||_1 / ||Re p||_1 for the stored
coefficients on two grids that differ from the optimisation grid (polar Gauss-Legendre x shifted trapezoid, and
equal-area rings with an irrational angular offset). Quadrature of |Re p| has kinks, so the values are evidence, not proof.
Run:  nice -n 10 python3 c00_lower_deg16.py > c00_lower_deg16.txt
"""
import numpy as np
from c00_lower import optimise, ratio
from quad import disk_grid, powers


def ring_grid(nr, nt, offset=np.sqrt(2) - 1):
    r_edges = np.sqrt(np.linspace(0.0, 1.0, nr + 1))
    r = np.sqrt(0.5 * (r_edges[:-1] ** 2 + r_edges[1:] ** 2))
    t = (np.arange(nt) + offset) * (2 * np.pi / nt)
    R, T = np.meshgrid(r, t, indexing="ij")
    w = np.full(R.size, np.pi / (nr * nt))
    return (R * np.exp(1j * T)).ravel(), w


def main():
    n = 16
    rng = np.random.default_rng(16)
    z, w = disk_grid(160, 640)
    r, c = optimise(n, z, w, start=8, rng=rng)
    c = c / np.abs(c).max()
    with open("c00_lower_deg16_coeffs.txt", "w") as fh:
        fh.write("# k  Re(c_k)  Im(c_k)   p(z) = sum_k c_k z^k, f(0) = 0, degree 16\n")
        for k, ck in enumerate(c, start=1):
            fh.write(f"{k:2d} {ck.real:+.15e} {ck.imag:+.15e}\n")
    print(f"degree {n}: ratio on the optimisation grid (160 x 640)        {r:.6f}")
    for name, (zz, ww) in {"Gauss-Legendre 500 x 3000": disk_grid(500, 3000),
                           "equal-area rings 1500 x 6000": ring_grid(1500, 6000)}.items():
        print(f"degree {n}: ratio of the stored polynomial, {name:28s} {ratio(powers(zz, n) @ c, ww):.6f}")
    print("coefficients written to c00_lower_deg16_coeffs.txt")


if __name__ == "__main__":
    main()
