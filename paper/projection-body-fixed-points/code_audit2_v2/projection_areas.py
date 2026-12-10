"""Geometric check of Theorem 6.7 and of the solutions S1-S4, by projection areas (no U, W, no Funk transform).

For K = Z(psi(v_3^2) H^2) and u = (sqrt(1-c^2), 0, c):
  h_K(u) = H(c) = int_{-1}^{1} psi(z^2) I(cz, sqrt(1-c^2) sqrt(1-z^2)) dz,   I(a, b) = int_0^{2pi} |a + b cos phi| dphi.
With z* = sqrt(1-c^2) and z = z* sin(tau) on [0, z*] (where |a| < b):  I = 4 c z* sin(tau) arctan(c tan tau) + 4 z* cos(tau),
an analytic integrand in tau; on [z*, 1], I = 2 pi c z.  So
  H(c) = 2 z* int_0^{pi/2} psi(z*^2 sin^2 tau) [4 c z* sin tau arctan(c tan tau) + 4 z* cos tau] cos tau dtau
         + 2 pi c int_{1-c^2}^1 psi(t) dt.
Projection area: the support function of K|u^perp in the direction cos(phi) e_lat + sin(phi) e_mer is
  p(phi) = H(sin(eta) |sin phi|),  c = cos(eta),   and  |K|u^perp| = (1/2) int_0^{2pi} (p^2 - p'^2) dphi
(computed from the FFT of p; valid as a quadratic form also for signed psi, i.e. for generalized zonoids).
Checks:
  (a) S1-S4 (my own solutions, check_S1_S4.py): |K|u^perp| = 2 pi^2 h_K(u), i.e. Pi K = 2 pi^2 K.
  (b) positive non-solutions: |K|u^perp| = 2 pi^2 h_{Z(phi)}(u) with phi(t) = (UW)(1-t)   (Theorem 6.7).
  (c) principal radii from H (derivatives of a Chebyshev interpolant of H in c):
      R_mer = H + (1-c^2) H'' - c H',  R_lat = H - c H'   versus 2 pi U(s), 2 pi W(s), s = 1 - c^2.
"""
import json
import os
import sys

import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from my_scalar_solver import psi_eval, WU_eval  # noqa

GT, GW = leggauss(1600)
TAU = (GT + 1) * np.pi / 4
WTAU = GW * np.pi / 4


def H_of_c(f, F_int, c):
    """support function at u_3 = c (array); f: psi(t) vectorized; F_int(a) = int_a^1 psi"""
    c = np.atleast_1d(np.asarray(c, float))
    zs = np.sqrt(np.clip(1 - c ** 2, 0, None))
    st, ct = np.sin(TAU), np.cos(TAU)
    ang = np.arctan2(c[:, None] * st[None, :], ct[None, :])            # arctan(c tan tau)
    I = 4 * c[:, None] * zs[:, None] * st[None, :] * ang + 4 * zs[:, None] * ct[None, :]
    vals = f((zs[:, None] * st[None, :]) ** 2)
    first = 2 * zs * ((vals * I * ct[None, :]) @ WTAU)
    second = 2 * np.pi * c * F_int(1 - c ** 2)
    return first + second


def projection_area(f, F_int, eta, M=4096):
    phi = 2 * np.pi * np.arange(M) / M
    p = H_of_c(f, F_int, np.sin(eta) * np.abs(np.sin(phi)))
    ph = np.fft.fft(p) / M
    k = np.fft.fftfreq(M, 1.0 / M)
    tail = float(np.max(np.abs(ph[np.abs(k) > M / 3])))
    return float(np.pi * np.sum((1 - k ** 2) * np.abs(ph) ** 2)), tail


def series_tools(c):
    ci = C.chebint(c, lbnd=-1)
    total = 0.5 * C.chebval(1.0, ci)
    f = lambda t: psi_eval(c, t)
    F_int = lambda a: total - 0.5 * C.chebval(2 * np.asarray(a) - 1, ci)
    return f, F_int


def quad_tools(fun):
    """f and its tail integral for a non-polynomial psi (Gauss-Legendre on [a,1])"""
    g, w = leggauss(400)

    def F_int(a):
        a = np.atleast_1d(np.asarray(a, float))
        x = a[:, None] + (1 - a[:, None]) * (g[None, :] + 1) / 2
        return ((1 - a) / 2) * (fun(x) @ w)
    return fun, F_int


def radii_check(f, F_int, Wfun, nodes=641):
    """Chebyshev interpolant of H(c) on [-1,1] (even), derivatives, radii; compare with 2 pi U, 2 pi W"""
    j = np.arange(nodes)
    cc = np.cos(j * np.pi / (nodes - 1))
    Hv = H_of_c(f, F_int, np.abs(cc))
    co = C.chebfit(cc, Hv, nodes - 1)
    d1, d2 = C.chebder(co), C.chebder(co, 2)
    cg = np.linspace(0.02, 0.98, 49)
    H, H1, H2 = C.chebval(cg, co), C.chebval(cg, d1), C.chebval(cg, d2)
    Rmer = H + (1 - cg ** 2) * H2 - cg * H1
    Rlat = H - cg * H1
    s = 1 - cg ** 2
    W, U = Wfun(s)
    return {"max_rel_err_Rmer_vs_2piU": float(np.max(np.abs(Rmer - 2 * np.pi * U)) / np.max(np.abs(2 * np.pi * U))),
            "max_rel_err_Rlat_vs_2piW": float(np.max(np.abs(Rlat - 2 * np.pi * W)) / np.max(np.abs(2 * np.pi * W))),
            "max_rel_err_Rmer_vs_2piW (wrong pairing)": float(np.max(np.abs(Rmer - 2 * np.pi * W)) /
                                                             np.max(np.abs(2 * np.pi * W))),
            "H_cheb_tail": float(np.max(np.abs(co[-6:])))}


def main():
    out = {}
    etas = np.linspace(0.0, np.pi / 2, 9)
    # ball: psi = 1 -> h = 2 pi, |K|u^perp| = 4 pi^3 = 2 pi^2 * 2 pi
    f1, F1 = quad_tools(lambda t: np.ones_like(t))
    out["ball"] = {"h(c=0.3)": float(H_of_c(f1, F1, [0.3])[0]), "2pi": 2 * np.pi,
                   "area(eta=0.7)": projection_area(f1, F1, 0.7)[0], "4pi^3": 4 * np.pi ** 3}
    # (a) S1-S4
    for lab in ("S1", "S2", "S3", "S4"):
        fn = os.path.join(HERE, f"my_{lab}_cheb.npy")
        if not os.path.exists(fn):
            continue
        c = np.load(fn)
        f, F_int = series_tools(c)
        rows = []
        for eta in etas:
            A, tail = projection_area(f, F_int, eta)
            h = float(H_of_c(f, F_int, [np.cos(eta)])[0])
            rows.append({"eta": float(eta), "area": A, "2pi^2 h": 2 * np.pi ** 2 * h, "fft_tail": tail})
        scale = max(abs(r["2pi^2 h"]) for r in rows)
        out[lab] = {"rows": rows,
                    "max_abs_diff": max(abs(r["area"] - r["2pi^2 h"]) for r in rows),
                    "max_rel_diff (to max |2pi^2 h|)": max(abs(r["area"] - r["2pi^2 h"]) for r in rows) / scale,
                    "radii": radii_check(f, F_int, lambda s: WU_eval(c, s))}
        print(lab, out[lab]["max_rel_diff (to max |2pi^2 h|)"], out[lab]["radii"], flush=True)
    # (b) positive non-solutions
    tests = {"exp(t)(1.3+sin 5t)": lambda t: np.exp(t) * (1.3 + np.sin(5 * t)),
             "1/(0.2+t)": lambda t: 1.0 / (0.2 + t),
             "ellipsoid a=1,b=2": lambda t: 1.0 / (2 * np.pi * 1 * 2 * ((1 - t) / 1 + t / 4) ** 2)}
    gg, ww = leggauss(600)
    th = (gg + 1) * np.pi / 4
    wt = ww * np.pi / 4

    def WU_fun(fun, s):
        s = np.atleast_1d(np.asarray(s, float))
        v = fun(np.outer(s, np.sin(th) ** 2))
        return (4 / np.pi) * v @ (wt * np.cos(th) ** 2), (4 / np.pi) * v @ (wt * np.sin(th) ** 2)

    for name, fun in tests.items():
        f, F_int = quad_tools(fun)

        def phi(t, fun=fun):
            t = np.asarray(t, float)
            W, U = WU_fun(fun, (1 - t).ravel())
            return (U * W).reshape(t.shape)
        fphi, Fphi = quad_tools(phi)
        rows = []
        for eta in etas[::2]:
            A, tail = projection_area(f, F_int, eta, M=1024)
            hphi = float(H_of_c(fphi, Fphi, [np.cos(eta)])[0])
            rows.append({"eta": float(eta), "area": A, "2pi^2 h_Z(UW(1-t))": 2 * np.pi ** 2 * hphi})
        scale = max(abs(r["area"]) for r in rows)
        out[name] = {"rows": rows,
                     "max_rel_diff": max(abs(r["area"] - r["2pi^2 h_Z(UW(1-t))"]) for r in rows) / scale,
                     "radii": radii_check(f, F_int, lambda s, fun=fun: WU_fun(fun, s))}
        print(name, out[name]["max_rel_diff"], out[name]["radii"], flush=True)
    # ellipsoid sanity: E = diag(1,1,2) B^3 has h_E(u) = sqrt(1 - c^2 + 4 c^2)
    f, F_int = quad_tools(tests["ellipsoid a=1,b=2"])
    cg = np.linspace(0, 1, 11)
    out["ellipsoid_h_check_max_err"] = float(np.max(np.abs(H_of_c(f, F_int, cg) - np.sqrt(1 + 3 * cg ** 2))))
    print("ellipsoid h check", out["ellipsoid_h_check_max_err"])
    with open(os.path.join(HERE, "projection_areas.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
