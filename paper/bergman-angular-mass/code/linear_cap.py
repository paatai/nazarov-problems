"""Linear-moment cap (constructor_A section 1.4).

M(eps) = max over probability measures nu on J_eps = {eps <= |phi| <= pi} with int e^{i phi} dnu = 0 of
         min over beta of int |cos(phi + beta)| dnu.
If M(eps) >= 1/C, a measure satisfies every constraint available to the linear-moment method with constant C while
giving zero mass to Sigma_eps, so that method cannot prove delta(eps) > 0.
Also M_0(eps) = max int |cos phi| dnu (beta = 0 only) = 2 cos(eps)/(1 + cos(eps)) for eps < pi/2 (closed form, Thm A1 proof).
Discretised LP (phi grid of J_eps, beta grid of [0, pi)); discretisation makes the LP value a slight under/over estimate:
measures are restricted to grid atoms (under-estimate of M) and beta to a grid (over-estimate); both grids are fine (~0.25 deg).
"""
import numpy as np
from scipy.optimize import linprog


def M(eps, nphi=720, nbeta=720):
    phi = np.linspace(eps, 2 * np.pi - eps, nphi)
    beta = np.linspace(0, np.pi, nbeta, endpoint=False)
    A = np.abs(np.cos(phi[None, :] + beta[:, None]))  # nbeta x nphi
    # variables: nu (nphi), t ; maximise t  <=>  minimise -t
    cobj = np.zeros(nphi + 1); cobj[-1] = -1
    A_ub = np.hstack([-A, np.ones((nbeta, 1))])     # t - A nu <= 0
    b_ub = np.zeros(nbeta)
    A_eq = np.vstack([np.concatenate([np.ones(nphi), [0]]),
                      np.concatenate([np.cos(phi), [0]]),
                      np.concatenate([np.sin(phi), [0]])])
    b_eq = np.array([1.0, 0.0, 0.0])
    res = linprog(cobj, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=[(0, None)] * nphi + [(None, None)], method="highs")
    return -res.fun


def main():
    print(" eps(deg)   M(eps)    2c/(1+c)   1/M")
    rows = []
    for deg in [5, 10, 20, 30, 40, 50, 60, 65, 70, 72, 75, 78, 80, 83, 84, 86, 88]:
        e = np.radians(deg)
        m = M(e)
        c = np.cos(e)
        rows.append((deg, m))
        print(f"  {deg:5.1f}   {m:.5f}   {2 * c / (1 + c):.5f}   {1 / m:.4f}")
    # C = pi/2 is an exact tie, M(eps) = 2/pi = 1/C for eps <= 30 deg, so bisection on the discretised LP is meaningless.
    print(f"C = {np.pi / 2:.4f}: linear method cannot go below eps_lin = 30 deg (exact tie M = 2/pi = 1/C for eps <= 30 deg) "
          f"(beta=0 only: {np.degrees(np.arccos(1 / (np.pi - 1))):.3f} deg)")
    # eps_lin(C): smallest eps with M(eps) < 1/C, by bisection
    for C in [1.703, 2.135, 2.5, 3.0, 5.0543]:
        lo, hi = np.radians(1), np.radians(89.9)
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            if M(mid) >= 1 / C:
                lo = mid
            else:
                hi = mid
        print(f"C = {C:.4f}: linear method cannot go below eps_lin ~ {np.degrees(hi):.3f} deg "
              f"(beta=0 only: {np.degrees(np.arccos(1 / (2 * C - 1))):.3f} deg)")


if __name__ == "__main__":
    main()
