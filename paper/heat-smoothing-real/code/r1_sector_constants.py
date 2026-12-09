"""R1: sector angles and contour constants.

theta_p = pi*min(1/p,1/p')            (Stein interpolation angle; claimed in R1)
phi_p   = pi/2 - arctan(|p-2|/(2 sqrt(p-1))) = (pi/2)(2 - alpha_p)   (Liskevich-Perelmuter angle; sharp, dimension-free)

Contour bound (derivation in blind_reconstruction_A.md, R1): for any sector angle psi in (0, pi/2] on which e^{-z Delta} is
L^p-contractive, any eta in (0,1) and any omega' in (pi/2 - psi, pi/2]:
    ||e^{-tA}|| <= min{1, e^{-x} * A1 + E_1(x)/(pi*s)},   x = kappa*a*t,  kappa = eta*cos(omega'),
    A1 = omega'*eta/(pi*(1-eta)),  s = sin(omega' - (pi/2 - psi)).
Claimed choice: psi = theta_p, eta = 1/2, omega' = pi/2 - theta_p/2, and E_1(x) <= e^{-x} for x >= 1, giving
    kappa = sin(theta_p/2)/2,  C = max{e, 1/2 + 1/(pi sin(theta_p/2))}   (A1 = 1/2 - theta_p/(2 pi) is rounded up to 1/2).
Also: numerical check of the Liskevich-Perelmuter two-point inequality |Im z| <= c(p) Re z,
    z = (u - v)(conj(u)|u|^{p-2} - conj(v)|v|^{p-2}),  c(p) = |p-2|/(2 sqrt(p-1)).
Run: OMP_NUM_THREADS=1 nice -n 10 python3 r1_sector_constants.py > r1_sector_constants.txt
"""
import numpy as np
from scipy.special import exp1
from scipy.optimize import minimize


def theta_stein(p):
    return np.pi * min(1 / p, 1 - 1 / p)


def phi_lp(p):
    return np.pi / 2 - np.arctan(abs(p - 2) / (2 * np.sqrt(p - 1)))


def claimed(p):
    th = theta_stein(p)
    return 0.5 * np.sin(th / 2), max(np.e, 0.5 + 1 / (np.pi * np.sin(th / 2)))


def contour_C(psi, eta, omp, xs=np.logspace(-6, 2.5, 4000)):
    """Exact sup_x e^{x} min{1, e^{-x} A1 + E1(x)/(pi s)} for the contour family (best C for this kappa)."""
    om = np.pi / 2 - psi
    A1 = omp * eta / (np.pi * (1 - eta))
    s = np.sin(omp - om)
    val = np.minimum(np.exp(xs), A1 + np.exp(xs) * exp1(xs) / (np.pi * s))
    return float(val.max())


def main():
    print("p  theta_Stein  phi_LP  | claimed kappa, C | same recipe with phi_LP: kappa, C | exact-sup C (claimed recipe)")
    for p in [1.05, 1.1, 1.25, 1.5, 4/3, 2.0, 3.0, 4.0, 6.0, 10.0, 20.0, 100.0]:
        th, ph = theta_stein(p), phi_lp(p)
        k1, C1 = claimed(p)
        k2, C2 = 0.5 * np.sin(ph / 2), max(np.e, 0.5 + 1 / (np.pi * np.sin(ph / 2)))
        C1x = contour_C(th, 0.5, np.pi / 2 - th / 2)
        print(f"{p:7.3f} {th:9.5f} {ph:9.5f} | {k1:.5f} {C1:8.4f} | {k2:.5f} {C2:8.4f} | {C1x:8.4f}")
    # phi_p >= theta_p on a fine grid
    ps = np.concatenate([1 + np.logspace(-6, 0, 2000), np.linspace(2, 1e4, 20000)])
    gap = min(phi_lp(p) - theta_stein(p) for p in ps)
    print(f"\nmin over grid of phi_LP - theta_Stein = {gap:.3e} (attained at p=2 where both are pi/2)")
    # LP two-point inequality: maximize |Im z|/Re z over u, v in C (by homogeneity v = 1, u free)
    rng = np.random.default_rng(1)
    print("\nTwo-point inequality |Im z| <= c(p) Re z: max ratio found by random search + local optimization")
    for p in [1.1, 1.5, 3.0, 6.0]:
        cp = abs(p - 2) / (2 * np.sqrt(p - 1))

        def neg_ratio(v):
            u = v[0] + 1j * v[1]
            w = 1.0 + 0j
            z = (u - w) * (np.conj(u) * abs(u) ** (p - 2) - np.conj(w) * abs(w) ** (p - 2))
            if z.real <= 1e-14:
                return 0.0
            return -abs(z.imag) / z.real

        best = 0.0
        for _ in range(400):
            x0 = rng.normal(size=2) * rng.choice([0.1, 1, 10])
            r = minimize(neg_ratio, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 4000})
            best = max(best, -r.fun)
        print(f"p={p:4.2f}  c(p)={cp:.8f}  max |Im z|/Re z found = {best:.8f}")
    # small-time constant needed in R1 for p=2 sanity
    print("\nE_1(x) <= e^{-x}/x check at x=1,2,5:", [float(exp1(x) * np.exp(x) * x) for x in (1, 2, 5)])


if __name__ == "__main__":
    main()
