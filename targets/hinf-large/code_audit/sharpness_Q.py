"""Hostile audit, hinf-large (evidence only; single-threaded).

Sharpness of the weighted step behind Lemmas 3.5-3.7 of constructor_A.md:
    Q(psi, V) := min_{kappa in K} int |psi + kappa|^2 / (1 + V^2) dm  =  sup_{tau in H^2} |<psi,tau>|^2 / int |tau|^2 (1+V^2) dm.
The constructor's chain proves Q >= beta^4 / K0 whenever V^2 = u1^2 + u2^2 with A(u_i) <= c2.
Test case: psi = normalized Szego kernel at r in (0,1), so <tau,psi> = (1-r^2)^{1/2} tau(r) and beta = ||psi||_* = (1-r^2)^{1/2};
V = sqrt(2) * u with u = H * 1_I, I the arc centred at 1 with m(I) = ell and H = c2/ell (so A(u) = c2 exactly).
For the weighted Hardy space with weight W = 1 + V^2 the point evaluation gives the exact formula
    Q = exp( - int log(1 + V^2) P_r dm ) = (1 + 2 H^2)^(-omega),  omega = harmonic measure of I at r
      = (2/pi) arctan( (1+r)/(1-r) * tan(pi*ell/2) ).
Part 1 minimizes Q/beta^4 over ell (exact formula). Part 2 checks the duality formula against a direct discrete weighted
least-squares computation on an M-point grid.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize_scalar

c1 = np.pi / 4 - 0.5 * np.log(2)
c2 = 1 / (2 * c1)
K0 = 4 * (1 + 32 * np.sqrt(2) * c2 ** 2 / np.e)


def Q_exact(r, ell):
    H = c2 / ell
    omega = (2 / np.pi) * np.arctan((1 + r) / (1 - r) * np.tan(np.pi * ell / 2))
    return (1 + 2 * H ** 2) ** (-omega)


def part1():
    print("Part 1: exact formula, psi = normalized Szego kernel, V = sqrt2*(c2/ell)*1_I")
    print("   1-r      beta     min_ell Q/beta^4   argmin ell/(1-r)   Q/beta^2 there   Q/(beta^4 log^2(1/beta))   1/K0")
    for d in [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-8]:
        r = 1 - d
        beta = np.sqrt(1 - r * r)
        f = lambda le: np.log(Q_exact(r, np.exp(le))) - 4 * np.log(beta)
        res = minimize_scalar(f, bounds=(np.log(d * 1e-3), np.log(min(c2, 0.99))), method="bounded",
                              options={"xatol": 1e-10})
        ell = np.exp(res.x)
        q = Q_exact(r, ell)
        print(f"  {d:8.1e}  {beta:8.2e}   {q / beta ** 4:12.4f}      {ell / d:12.3f}      {q / beta ** 2:10.3e}"
              f"        {q / (beta ** 4 * np.log(1 / beta) ** 2):10.4f}         {1 / K0:.4f}")


def part2(M=2048, r=0.97, ell_list=(0.02, 0.05, 0.1)):
    print(f"\nPart 2: discrete weighted least squares vs exact formula (M={M}, r={r})")
    zeta = np.exp(2j * np.pi * np.arange(M) / M)
    theta = 2 * np.pi * np.arange(M) / M
    theta = np.where(theta > np.pi, theta - 2 * np.pi, theta)
    psi = np.sqrt(1 - r * r) / (1 - r * zeta)
    # anti-analytic basis: frequencies -1..-(M/2-1)
    B = zeta[:, None] ** (-np.arange(1, M // 2)[None, :])
    for ell in ell_list:
        H = c2 / ell
        u = np.where(np.abs(theta) <= np.pi * ell, H, 0.0)
        A_u = np.mean(np.where(u >= 1, u, u ** 2))
        V2 = 2 * u ** 2
        w = 1 / (1 + V2)
        A = (B.conj().T * w) @ B / M
        rhs = -(B.conj().T * w) @ psi / M
        c = np.linalg.solve(A, rhs)
        res = psi + B @ c
        q_disc = np.mean(w * np.abs(res) ** 2)
        omega_disc = np.mean(np.log(1 + V2) * (1 - r * r) / np.abs(zeta - r) ** 2)
        q_formula_disc = np.exp(-omega_disc)
        print(f"  ell={ell:5.3f}  A(u)={A_u:.4f} (c2={c2:.4f})  Q_discrete={q_disc:.5e}  "
              f"exp(-sum log W P_r)={q_formula_disc:.5e}  Q_exact(cont.)={Q_exact(r, ell):.5e}  beta^4/K0={(1-r*r)**2/K0:.3e}")


def Phi0(x):
    return x * np.arctan(x) - 0.5 * np.log1p(x * x)


def part3():
    """Same test, but with the constraint actually available in the proof: I(u) = int Phi0(u) = 1/2 (stronger than A(u) <= c2)."""
    from scipy.optimize import brentq
    print("\nPart 3: as Part 1 but H fixed by ell*Phi0(H) = 1/2, i.e. I(|g|) = I(|g'|) = 1/2 exactly")
    print("   1-r      beta     min_ell Q/beta^4   argmin ell/(1-r)   H at argmin   Q/beta^2 there   Q/(beta^4 log^2(1/beta))")
    for d in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-8]:
        r = 1 - d
        beta = np.sqrt(1 - r * r)

        def Qi(ell):
            H = brentq(lambda h: ell * Phi0(h) - 0.5, 0.0, 1e12)
            omega = (2 / np.pi) * np.arctan((1 + r) / (1 - r) * np.tan(np.pi * ell / 2))
            return (1 + 2 * H ** 2) ** (-omega), H

        f = lambda le: np.log(Qi(np.exp(le))[0]) - 4 * np.log(beta)
        res = minimize_scalar(f, bounds=(np.log(d * 1e-3), np.log(0.9)), method="bounded", options={"xatol": 1e-10})
        ell = np.exp(res.x)
        q, H = Qi(ell)
        print(f"  {d:8.1e}  {beta:8.2e}   {q / beta ** 4:12.4f}      {ell / d:12.3f}   {H:11.3e}   {q / beta ** 2:10.3e}"
              f"        {q / (beta ** 4 * np.log(1 / beta) ** 2):10.4f}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
