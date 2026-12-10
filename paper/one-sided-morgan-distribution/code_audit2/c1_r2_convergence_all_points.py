"""Audit 2, confirmation round, check C1: convergence of the quadrature of r2_extremal.py at every point it prints.

For f (inverse Fourier transform of E, mu = 1) and f_1 (of E/(zeta - i)), at q = 1.25, 1.5, 2 and the x of r2's
checks (c) and (d), this program
  - recomputes r2's value with r2's integrand, subdivision and call (mp.quad over all points, maxdegree 10, dps 40),
    to confirm that it reproduces r2's printed output;
  - integrates the same ten subintervals one at a time with error=True and reports the largest error estimate of
    mp.quad, relative to |value|;
  - reports the actual error of r2's log|.| against the steepest-descent value of a1b_threshold_steepest_descent.py.
"""
import importlib.util
import os

import mpmath as mp

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("a1b", os.path.join(here, "a1b_threshold_steepest_descent.py"))
a1b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a1b)


def r2_pieces(x, q, with_pole):
    mp.mp.dps = 40
    q = mp.mpf(q)
    mu = mp.mpf(1)
    x = mp.mpf(x)
    kappa = -1j * mu * mp.e ** (1j * mp.pi / q)
    rho = (2 * mp.pi * (-x) / (mu * q)) ** (1 / (q - 1))
    zs = -rho * mp.e ** (1j * mp.pi / q)
    eta = -zs.imag

    def integrand(xi):
        z = xi - 1j * eta
        w = -z
        val = -kappa * (abs(w) ** q) * mp.e ** (1j * q * mp.arg(w)) + 2j * mp.pi * x * z
        val = mp.e ** val
        return val / (z - 1j) if with_pole else val

    c = zs.real
    width = max(mp.mpf(1), rho)
    pts = [c - 60 * width, c - 8 * width, c - 2 * width, c - width / 2, c, c + width / 2, c + 2 * width,
           c + 8 * width, c + 60 * width]
    allp = [-mp.inf] + pts + [mp.inf]
    whole = mp.quad(integrand, allp, maxdegree=10)
    tot, worst = mp.mpf(0), mp.mpf(0)
    for a, b in zip(allp[:-1], allp[1:]):
        v, e = mp.quad(integrand, [a, b], maxdegree=10, error=True)
        tot += v
        worst = max(worst, e)
    phi_s = (q - 1) * kappa * (rho ** q) * mp.e ** (1j * mp.pi)
    d2 = abs(kappa) * q * (q - 1) * rho ** (q - 2)
    pred = mp.sqrt(2 * mp.pi / d2) * mp.e ** (phi_s.real)
    return whole, worst / abs(tot), abs(whole) / pred


def main():
    print("C1. r2_extremal.py quadrature (horizontal line through the saddle) at every printed point, mu = 1")
    print("    r2 value = r2's own call; est = largest per-interval error estimate of mp.quad / |value|;")
    print("    actual = r2's log|.| minus the steepest-descent log|.| (a1b)")
    for with_pole, xs, label in [(False, [-0.5, -1.0, -1.5, -2.0, -3.0], "f   (check (c))"),
                                 (True, [-0.5, -1.0, -2.0, -3.0], "f_1 (check (d))")]:
        print(f"  {label}")
        for q in [1.25, 1.5, 2.0]:
            qq = mp.mpf(q)
            p = qq / (qq - 1)
            Hs = mp.sin(mp.pi / qq) ** (1 - qq)
            Bs = (2 * mp.pi) ** p / (p * (qq * Hs) ** (p / qq))
            for x in xs:
                whole, est, ratio = r2_pieces(x, q, with_pole)
                lr2 = mp.log(abs(whole))
                mp.mp.dps = 30
                lacc, _, _ = a1b.contour_integral(x, q, 1, with_pole)
                if with_pole:
                    shown = f"log|f_1|+B_*|x|^p: r2 {float(lr2 + Bs * abs(mp.mpf(x)) ** p):+.4f}"
                else:
                    shown = (f"-log|f|/|x|^p: r2 {float(-lr2 / abs(mp.mpf(x)) ** p):.5f}, "
                             f"|f|/saddle {float(ratio):.5f}")
                print(f"    q={q:<4} x={x:5.2f}: {shown}; est {float(est):.1e}; actual {float(lr2 - lacc):+.2e}")


if __name__ == "__main__":
    main()
