# Evidence only: exact two-point test of the decoupling inequality (interpolation step of the proof of Proposition 4.1).
# Two one-point blocks z_1, z_2 with rho = |K(z_1,z_2)|.  (|V_1|^2, |V_2|^2) has the Kibble bivariate exponential law:
#   density (1-rho^2)^{-1} exp(-(x+y)/(1-rho^2)) I_0(2 rho sqrt(xy)/(1-rho^2)),  x, y > 0.
# With exponents al_j = mu w_j / 2, that step gives
#   |log E[(X+e^2)^al1 (Y+e^2)^al2] - log E(X+e^2)^al1 - log E(Y+e^2)^al2| <= |al1 al2| rho / (2 e^2).
# The script prints the largest ratio (left side)/(right side) over a grid; weights far outside the range used in the paper
# are included as a stress test.  Single-threaded; run:  python3 decoupling_two_point.py   (needs numpy, scipy)
import math
import numpy as np
from scipy.special import ive


def gap(rho, eps, al, be, h=0.02, lo=-34.0, hi=4.3):
    u = np.arange(lo, hi, h)
    x = np.exp(u)
    X, Y = np.meshgrid(x, x, indexing="ij")
    s = 1.0 - rho * rho
    arg = 2 * rho * np.sqrt(X * Y) / s
    dens = np.exp(-(X + Y) / s + arg) * ive(0, arg) / s * X * Y
    gx, gy = (x + eps * eps) ** al, (x + eps * eps) ** be
    joint = np.einsum("i,ij,j->", gx, dens, gy) / dens.sum()
    m1 = np.sum(gx * np.exp(-x) * x) / np.sum(np.exp(-x) * x)
    m2 = np.sum(gy * np.exp(-x) * x) / np.sum(np.exp(-x) * x)
    return math.log(joint) - math.log(m1) - math.log(m2)


if __name__ == "__main__":
    worst, arg = 0.0, None
    for rho in [0.05, 0.3, 0.6, 0.9, 0.99]:
        for eps in [2.0, 1.0, 0.5, 0.3, 0.1, 0.01]:
            for al, be in [(1 / 32, 1 / 32), (1 / 32, -1 / 32), (0.5, 0.5), (0.5, -0.5), (2.0, 2.0), (-0.9, -0.9), (2.0, -0.5)]:
                g = gap(rho, eps, al, be)
                ratio = abs(g) / (abs(al * be) * rho / (2 * eps * eps))
                if ratio > worst:
                    worst, arg = ratio, (rho, eps, al, be, g)
    print("largest ratio (left side)/(right side) = %.3f at rho=%g, eps=%g, exponents=(%g, %g), gap=%.3e" % ((worst,) + arg))
