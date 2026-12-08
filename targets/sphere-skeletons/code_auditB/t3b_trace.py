"""Audit B, test 3b: trace the descending separatrices of s5 for given (w_c, rho) with small tolerances,
reporting the endpoint and the closest approach to the other critical points. Evidence only.
Usage: python3 t3b_trace.py Re(w_c) Im(w_c) rho"""
import sys
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
from t3_wplane import crit_w, hess_w, region, LBL
from alib import ZW


def trace(wc, rho, stol=1e-5, ztol=1e-4):
    cps = crit_w(wc, rho)
    rec = [("max" if hd > 0 else "sad", complex(w), float(res)) for w, hd, res in cps]
    for t, w, res in rec:
        print("  crit", t, region(w), "w = %.12f%+.12fj" % (w.real, w.imag), "residual %.1e" % res)
    c = complex(wc); r2 = rho * rho

    def gradf(w):
        F1 = 3 * w ** 2 / (w ** 3 - 1)
        v = w - c
        s = abs(v) ** 2 + r2
        return np.array([F1.real - 3 * v.real / s, -F1.imag - 3 * v.imag / s])

    def U(w):
        return np.log(abs(w ** 3 - 1)) - 1.5 * np.log(abs(w - c) ** 2 + r2)

    for t, s, _ in rec:
        if t != "sad":
            continue
        others = [y for tt, y, _ in rec if abs(y - s) > 1e-12]
        hxx, hxy, hyy = [float(x) for x in hess_w(mp.mpc(s.real, s.imag), mp.mpc(c.real, c.imag), mp.mpf(r2))]
        lam, V = np.linalg.eigh(np.array([[hxx, hxy], [hxy, hyy]]))
        print(" saddle", region(s), "Hessian eigenvalues", lam, "U(s) = %.6f" % U(s))
        for sgn in (1, -1):
            x0 = np.array([s.real, s.imag]) + sgn * V[:, 0] * 1e-8

            def rhs(tt, x):
                g = -gradf(complex(x[0], x[1]))
                return g / np.linalg.norm(g)
            evs = []
            for z in ZW:
                def ev(tt, x, z=z):
                    return abs(complex(x[0], x[1]) - z) - ztol
                ev.terminal = True
                evs.append(ev)
            sol = solve_ivp(rhs, (0, 60.0), x0, method="DOP853", events=evs, rtol=1e-12, atol=1e-14, max_step=0.005,
                            dense_output=False)
            path = sol.y[0] + 1j * sol.y[1]
            end = "none"
            for k in range(3):
                if len(sol.t_events[k]) > 0:
                    end = LBL[k]
            appr = [(np.min(abs(path - y)), region(y)) for y in others]
            Upath = np.array([U(w) for w in path])
            print("   branch %+d: end %s, length %.4f, closest approach to other critical points %s, "
                  "U monotone: %s" % (sgn, end, sol.t[-1], [("%.2e" % d, r) for d, r in appr],
                                     bool(np.all(np.diff(Upath) < 1e-12))))


if __name__ == "__main__":
    wc = complex(float(sys.argv[1]), float(sys.argv[2]))
    rho = float(sys.argv[3])
    print("w_c =", wc, "rho =", rho)
    trace(wc, rho)
