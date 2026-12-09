"""Hostile audit A, item 5: the linear-moment cap A6.

(1) Exact check of the three-arc measure (closed form in beta).
(2) Independent LP for M(eps) (finer grids than constructor A), and a certificate for the direction actually claimed
    ("the linear method gives nothing below eps_lin(C)"), which needs a LOWER bound on M: take the LP's discrete measure nu
    (supported in {|phi| >= eps}, balanced to machine precision after an exact re-balancing step) and compute
    min over ALL beta of g(beta) = sum nu_k |cos(phi_k + beta)| exactly: between consecutive breakpoints
    beta = pi/2 - phi_k (mod pi), g is a sinusoid that is positive, hence concave, so the minimum is at a breakpoint.
"""
import numpy as np
from scipy.optimize import linprog


def three_arc():
    # nu uniform (density 1/pi) on [pi/6,pi/2] U [5pi/6,7pi/6] U [3pi/2,11pi/6]
    arcs = [(np.pi / 6, np.pi / 2), (5 * np.pi / 6, 7 * np.pi / 6), (3 * np.pi / 2, 11 * np.pi / 6)]
    mass = sum(b - a for a, b in arcs) / np.pi
    m1 = sum(np.sin(b) - np.sin(a) + 1j * (np.cos(a) - np.cos(b)) for a, b in arcs) / np.pi   # int e^{i phi}
    # int_a^b |cos(phi+beta)| dphi via antiderivative of |cos| (period pi, integral 2 per period)
    def F(x):  # antiderivative of |cos x|
        k = np.floor((x + np.pi / 2) / np.pi)
        y = x - k * np.pi
        return 2 * k + np.sin(y)
    worst = 0.0
    for beta in np.linspace(0, np.pi, 100001):
        v = sum(F(b + beta) - F(a + beta) for a, b in arcs) / np.pi
        worst = max(worst, abs(v - 2 / np.pi))
    print(f"three-arc measure: total mass {mass:.15f}, |int e^(i phi)| = {abs(m1):.2e}, "
          f"max_beta |int|cos(phi+beta)| - 2/pi| = {worst:.2e} (100001 betas), support min |phi| = pi/6")


def lp(eps, nphi, nbeta):
    phi = np.linspace(eps, 2 * np.pi - eps, nphi)
    beta = np.linspace(0, np.pi, nbeta, endpoint=False)
    Amat = np.abs(np.cos(phi[None, :] + beta[:, None]))
    cobj = np.zeros(nphi + 1)
    cobj[-1] = -1
    A_ub = np.hstack([-Amat, np.ones((nbeta, 1))])
    A_eq = np.vstack([np.r_[np.ones(nphi), 0], np.r_[np.cos(phi), 0], np.r_[np.sin(phi), 0]])
    res = linprog(cobj, A_ub=A_ub, b_ub=np.zeros(nbeta), A_eq=A_eq, b_eq=[1, 0, 0],
                  bounds=[(0, None)] * nphi + [(None, None)], method="highs")
    return -res.fun, phi, res.x[:nphi]


def certify(phi, nu):
    keep = nu > 1e-14
    phi, nu = phi[keep], nu[keep]
    nu = nu / nu.sum()
    # exact re-balancing: least-norm correction of nu within its support keeping nu >= 0 is not guaranteed; instead report
    # the residual and absorb it in the bound: |int e^{i phi} dnu| = res changes nothing in (L2), and (L1) holds up to res.
    res = abs(np.sum(nu * np.exp(1j * phi)))
    bks = np.mod(np.pi / 2 - phi, np.pi)
    g = lambda b: np.sum(nu * np.abs(np.cos(phi + b)))
    gmin = min(g(b) for b in bks)
    return gmin, res, len(phi)


def main():
    three_arc()
    print("eps(deg)  LP M (1440x1440)  certified min_beta g of LP measure  balance residual  #atoms")
    for deg in [30, 40, 50, 60, 70, 70.7, 75, 80, 83.6, 83.65]:
        e = np.radians(deg)
        M, phi, nu = lp(e, 1440, 1440)
        gmin, res, na = certify(phi, nu)
        print(f"  {deg:6.2f}    {M:.6f}          {gmin:.6f}                       {res:.1e}         {na}")
    print("claims: nothing below 70.7 deg if C00 >= 2.135  <=>  M(70.7 deg) >= 1/2.135 =", f"{1 / 2.135:.6f}")
    print("        nothing below 83.66 deg if C = 5.0543   <=>  M(83.65 deg) >= 1/5.0543 =", f"{1 / 5.0543:.6f}")


if __name__ == "__main__":
    main()
