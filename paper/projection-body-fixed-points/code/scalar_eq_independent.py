"""Independent check of Prop. 3.1, Thm 3.2 and Prop. 3.3(a) for zonoids of revolution.

K = Z(g sigma), g(v) = psi(v3^2), h_K(u) = int_{S^2} |<u,v>| g(v) dsigma(v).
Independent ingredients (no Gauss-Jacobi rules, no code from the constructor):
  * h_K(u) by the exact azimuthal average of |<u,v>| and Gauss-Legendre in z = v3, split at the kinks;
  * the boundary point x(u) = grad h_K(u) by the exact azimuthal average of sign(<u,v>) v;
  * h_{Pi K}(u) = area(K|u^perp) by circumscribed polygons (Richardson extrapolated);
  * W, U by the substitution x = sin^2(phi), which gives smooth periodic integrands:
      W(s) = (4/pi) int_0^{pi/2} cos^2(phi) psi(s sin^2 phi) dphi,
      U(s) = (4/pi) int_0^{pi/2} sin^2(phi) psi(s sin^2 phi) dphi.
Claims tested:
  (T1) generating density of Pi K is 2 pi^2 (U W)(1 - v3^2)       [Thm 3.2]
  (T2) distance of x(u) from the axis is 2 pi sqrt(s) W(s), s = sin^2(theta)   [Prop 3.3(a), r^2 = s W^2 for K/2pi]
  (T3) rotational radius 2 pi W, meridional radius h + h'' = 2 pi U           [Prop 3.1]
  (T4) U = W + 2 s W'  and  (s W^2)' = U W                                     [Prop 3.3]
  (T5) ellipsoid density psi_E(t) = ((1-t)/a^2 + t/b^2)^(-2) generates 2 pi a^2 b diag(a,a,b) B
  (T6) linearization of psi -> (UW)(1-.) at psi = 1 on Legendre modes P_{2k}(sqrt t): eigenvalue 2 P_{2k}(0)
"""
import json
import os

import numpy as np
from numpy.polynomial.legendre import leggauss, legval

HERE = os.path.dirname(os.path.abspath(__file__))
XG, WG = leggauss(400)
PHI_N = 4000
PHI = (np.arange(PHI_N) + 0.5) * (np.pi / 2) / PHI_N      # midpoint rule (spectral for periodic)


def gl(f, a, b):
    x = 0.5 * (b - a) * XG + 0.5 * (b + a)
    return 0.5 * (b - a) * np.dot(WG, f(x))


def W_of(psi, s):
    return (4 / np.pi) * np.mean(np.cos(PHI) ** 2 * psi(s * np.sin(PHI) ** 2)) * (np.pi / 2)


def U_of(psi, s):
    return (4 / np.pi) * np.mean(np.sin(PHI) ** 2 * psi(s * np.sin(PHI) ** 2)) * (np.pi / 2)


def h_zonal(psi, th):
    """h_K at the unit vector with polar angle th (azimuth irrelevant)."""
    ct, st = np.cos(th), np.sin(th)

    def avg_abs(z):
        al = z * ct
        be = np.sqrt(np.clip(1 - z * z, 0, None)) * st
        out = np.abs(al).astype(float)
        m = np.abs(al) < be
        out[m] = (2 / np.pi) * (np.sqrt(be[m] ** 2 - al[m] ** 2) + al[m] * np.arcsin(al[m] / be[m]))
        return out

    f = lambda z: 2 * np.pi * avg_abs(z) * psi(z * z)
    k = abs(st)
    pts = sorted(set([-1.0, -k, k, 1.0]))
    return sum(gl(f, a, b) for a, b in zip(pts[:-1], pts[1:]) if b > a)


def x1_zonal(psi, th):
    """horizontal coordinate of grad h_K at polar angle th (point of dK with that normal)."""
    ct, st = np.cos(th), np.sin(th)

    def f(z):
        al = z * ct
        sq = np.sqrt(np.clip(1 - z * z, 0, None))
        be = sq * st
        out = np.zeros_like(z)
        m = np.abs(al) < be
        out[m] = sq[m] * 4 * np.sqrt(1 - (al[m] / be[m]) ** 2)
        return out * psi(z * z)

    k = abs(st)
    pts = sorted(set([-1.0, -k, k, 1.0]))
    return sum(gl(f, a, b) for a, b in zip(pts[:-1], pts[1:]) if b > a)


def polygon_area_from_support(p, th):
    c, s = np.cos(th), np.sin(th)
    c2, s2, p2 = np.roll(c, -1), np.roll(s, -1), np.roll(p, -1)
    det = c * s2 - s * c2
    vx = (p * s2 - s * p2) / det
    vy = (c * p2 - p * c2) / det
    return 0.5 * np.sum(vx * np.roll(vy, -1) - np.roll(vx, -1) * vy)


def proj_area_zonal(psi, th_u, N=512):
    """area of K|u^perp for u at polar angle th_u in the (x1,x3)-plane."""
    u = np.array([np.sin(th_u), 0.0, np.cos(th_u)])
    a = np.array([0.0, 1.0, 0.0])
    b = np.cross(u, a)

    def area(n):
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        X = np.cos(t)[:, None] * a + np.sin(t)[:, None] * b
        pol = np.arccos(np.clip(X[:, 2], -1, 1))
        p = np.array([h_zonal(psi, q) for q in pol])
        return polygon_area_from_support(p, t)

    A1, A2 = area(N), area(2 * N)
    return (4 * A2 - A1) / 3, abs(A2 - A1)


def run_T1_T4(name, psi):
    out = {"name": name, "T1": [], "T2_T3": [], "T4": []}
    G = lambda t: 2 * np.pi ** 2 * np.array([U_of(psi, 1 - ti) * W_of(psi, 1 - ti) for ti in np.atleast_1d(t)])
    for th in [0.0, 0.4, 0.9, 1.3, np.pi / 2]:
        lhs, step = proj_area_zonal(psi, th)
        rhs = h_zonal(G, th)
        out["T1"].append({"theta": th, "area_K_proj": lhs, "h_pred": rhs, "rel_diff": (lhs - rhs) / rhs,
                          "richardson_step": step})
    for th in [0.2, 0.6, 1.0, 1.4]:
        s = np.sin(th) ** 2
        x1 = x1_zonal(psi, th)
        Wv, Uv = W_of(psi, s), U_of(psi, s)
        dth = 1e-3
        hs = [h_zonal(psi, th + k * dth) for k in (-2, -1, 0, 1, 2)]
        hpp = (-hs[0] + 16 * hs[1] - 30 * hs[2] + 16 * hs[3] - hs[4]) / (12 * dth ** 2)
        out["T2_T3"].append({"theta": th, "x1": x1, "2pi sqrt(s) W": 2 * np.pi * np.sqrt(s) * Wv,
                             "rot_radius x1/sin": x1 / np.sin(th), "2piW": 2 * np.pi * Wv,
                             "h+h''": hs[2] + hpp, "2piU": 2 * np.pi * Uv})
    for s in [0.1, 0.35, 0.6, 0.85, 1.0]:
        ds = 1e-4
        Wm, W0, Wp = W_of(psi, s - ds), W_of(psi, s), W_of(psi, s + ds) if s < 1 else None
        if s < 1:
            Wd = (Wp - Wm) / (2 * ds)
            d_sW2 = ((s + ds) * Wp ** 2 - (s - ds) * Wm ** 2) / (2 * ds)
        else:
            W2, W3 = W_of(psi, s - 2 * ds), W_of(psi, s - 3 * ds)
            Wd = (11 * W0 - 18 * Wm + 9 * W2 - 2 * W3) / (6 * ds)
            f = lambda q: q * W_of(psi, q) ** 2
            d_sW2 = (11 * f(s) - 18 * f(s - ds) + 9 * f(s - 2 * ds) - 2 * f(s - 3 * ds)) / (6 * ds)
        U0 = U_of(psi, s)
        out["T4"].append({"s": s, "U-(W+2sW')": U0 - (W0 + 2 * s * Wd), "(sW^2)'-UW": d_sW2 - U0 * W0})
    return out


def run_T5():
    res = []
    for a, b in [(1.0, 0.5), (0.7, 1.6)]:
        psi = lambda t, a=a, b=b: ((1 - t) / a ** 2 + t / b ** 2) ** -2
        errs = []
        for th in np.linspace(0, np.pi / 2, 7):
            h = h_zonal(psi, th)
            hE = 2 * np.pi * a ** 2 * b * np.sqrt(a ** 2 * np.sin(th) ** 2 + b ** 2 * np.cos(th) ** 2)
            errs.append(abs(h - hE) / hE)
        res.append({"alpha": a, "beta": b, "max_rel_err": max(errs)})
    one = lambda t: np.ones_like(t)
    res.append({"ball_h": h_zonal(one, 0.7), "2pi": 2 * np.pi,
                "ball_proj_area": proj_area_zonal(one, 0.7)[0], "2pi^2*2pi": 4 * np.pi ** 3})
    return res


def run_T6():
    out = []
    eps = 1e-6
    for k in range(0, 5):
        c = np.zeros(2 * k + 1); c[2 * k] = 1.0
        mode = lambda t, c=c: legval(np.sqrt(np.clip(t, 0, 1)), c)
        psi = lambda t, mode=mode: 1 + eps * mode(t)
        ratios = []
        for t in [0.05, 0.3, 0.55, 0.8]:
            s = 1 - t
            val = (U_of(psi, s) * W_of(psi, s) - 1) / eps
            if abs(mode(np.array([t]))[0]) > 1e-3:
                ratios.append(val / mode(np.array([t]))[0])
        out.append({"k": k, "ratios": ratios, "2P_2k(0)": 2 * legval(0.0, c)})
    return out


if __name__ == "__main__":
    tests = {
        "psi1 = 1 + 0.6t - 0.5t^2 + 0.3 sin(5t)": lambda t: 1 + 0.6 * t - 0.5 * t ** 2 + 0.3 * np.sin(5 * t),
        "psi2 = exp(cos 3t)/2": lambda t: 0.5 * np.exp(np.cos(3 * t)),
    }
    res = {"T1_T4": [run_T1_T4(k, f) for k, f in tests.items()], "T5": run_T5(), "T6": run_T6()}
    with open(os.path.join(HERE, "scalar_eq_independent.json"), "w") as f:
        json.dump(res, f, indent=1, default=float)
    for r in res["T1_T4"]:
        print(r["name"])
        print("  T1 max rel diff:", max(abs(x["rel_diff"]) for x in r["T1"]))
        print("  T2 max |x1 - 2pi sqrt(s) W|:", max(abs(x["x1"] - x["2pi sqrt(s) W"]) for x in r["T2_T3"]))
        print("  T3 max |rot - 2piW|, |mer - 2piU|:",
              max(abs(x["rot_radius x1/sin"] - x["2piW"]) for x in r["T2_T3"]),
              max(abs(x["h+h''"] - x["2piU"]) for x in r["T2_T3"]))
        print("  T4 max:", max(abs(x["U-(W+2sW')"]) for x in r["T4"]), max(abs(x["(sW^2)'-UW"]) for x in r["T4"]))
    print("T5", res["T5"])
    print("T6", res["T6"])
