"""Cube basis, f = 1_E with E = {||x||_1 <= 1} (constructor_A §4.4).

For x on the sphere ||x||_1 = rho take the cube Q = x - (c rho / n) sgn(x) [0,1]^n (corner at x, pointing to the origin).
Heuristic limit: E||y||_1 -> rho (1 + phi(c)) for y uniform in Q, with
phi(c) = -(c/2) e^{-c} + (1/(2c)) int_0^c (2a^2 - 4ac + c^2) e^{-a} da, so |Q cap E|/|Q| -> 1 iff rho < 1/(1 + min phi).
Monte Carlo: x uniform on the sphere (exact representation via exponentials), y uniform in Q; density = P(||y||_1 <= 1).
Output: crosspolytope_cube.json.
"""
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar


def phi(c):
    return -0.5 * c * math.exp(-c) + quad(lambda a: (2 * a * a - 4 * a * c + c * c) * math.exp(-a), 0, c)[0] / (2 * c)


def density(n, rho, c, rng, nx=20, ny=4000):
    vals = []
    for _ in range(nx):
        g = rng.exponential(size=n)
        ax = rho * g / g.sum()
        u = rng.random((ny, n))
        y = np.abs(ax[None, :] - (c * rho / n) * u)
        vals.append(float(np.mean(y.sum(1) <= 1.0)))
    return float(np.mean(vals)), float(np.min(vals))


if __name__ == "__main__":
    res = minimize_scalar(phi, bounds=(0.2, 3.0), method="bounded", options={"xatol": 1e-10})
    cstar, phimin = float(res.x), float(res.fun)
    rho_star = 1.0 / (1.0 + phimin)
    out = {"c_star": cstar, "phi_min": phimin, "rho_star = 1/(1+phi_min)": rho_star, "monte_carlo": []}
    print(out)
    rng = np.random.default_rng(7)
    for n in [100, 400, 1600]:
        for rho in [1.20, 1.25, 1.28, 1.30, 1.33, 1.36]:
            m, lo = density(n, rho, cstar, rng)
            row = {"n": n, "rho": rho, "mean_density": m, "min_density_over_x": lo}
            print(row)
            out["monte_carlo"].append(row)
    json.dump(out, open("crosspolytope_cube.json", "w"), indent=1)
