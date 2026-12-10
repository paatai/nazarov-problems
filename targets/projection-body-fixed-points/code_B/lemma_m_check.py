"""Numerical check of the projection identities used for Lemma M (configuration [col_2]).

K = Z + C + D + s1[-e1,e1] + s2[-e2,e2], Z = r B^3, C = disc of radius Rc in E3 = span(e1,e2),
D = disc of radius Rd in E2 = span(e1,e3).  For u = (u1,0,u3) in E2 the proof uses
  |K|u^perp| - h_{G1}(u) - a3 |u3| = |Z|u^perp| + 2V(Z|u^perp, C|u^perp) + 4 H2 h_D(J2 u) + 4 s2 h_Z(J2 u),
with h_{G1}(u) = 4 s1 eta2 |u3|, eta2 = h_Z(e2), a3 = |C + s1 I1 + s2 I2|, H2 = h_K(e2) = eta2 + h_C(e2) + s2.
Also for u = (u1,u2,0) in E3:
  |K|u^perp| - h_{G1}(u) - h_{G2}(u) - a2|u2| = |Z|u^perp| + 2V(Z|u^perp, D|u^perp) + 4 H3 h_C(J3 u)
with h_{G1}(u) = 4 s1 eta3 |u2|, h_{G2}(u) = 4 s2 (eta3 + h_D(e3)) |u1|, a2 = |D + s1 I1|, H3 = eta3 + h_D(e3).
Areas of planar projections are computed from support functions: |P| = (1/2) int (h^2 - h'^2) dtheta.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TH = np.linspace(0, 2 * np.pi, int(os.environ.get("NTH", "40000")), endpoint=False)
DT = TH[1] - TH[0]


def area_from_h(h):
    dh = (np.roll(h, -1) - np.roll(h, 1)) / (2 * DT)
    return 0.5 * np.sum(h ** 2 - dh ** 2) * DT


def proj_area(hfun, a, b):
    """area of the projection of the body with support function hfun onto span(a,b) (orthonormal)."""
    X = np.cos(TH)[:, None] * a[None, :] + np.sin(TH)[:, None] * b[None, :]
    return area_from_h(hfun(X))


def ellipse_perimeter(p, q):
    t = np.linspace(0, 2 * np.pi, 200001)
    return np.trapezoid(np.sqrt((p * np.sin(t)) ** 2 + (q * np.cos(t)) ** 2), t)


def run(r=0.7, Rc=0.9, Rd=0.6, s1=0.5, s2=0.8):
    hZ = lambda X: r * np.linalg.norm(X, axis=1)
    hC = lambda X: Rc * np.hypot(X[:, 0], X[:, 1])
    hD = lambda X: Rd * np.hypot(X[:, 0], X[:, 2])
    hK = lambda X: hZ(X) + hC(X) + hD(X) + s1 * np.abs(X[:, 0]) + s2 * np.abs(X[:, 1])
    e1, e2, e3 = np.eye(3)
    out = {"params": dict(r=r, Rc=Rc, Rd=Rd, s1=s1, s2=s2), "E2": [], "E3": []}
    eta = r
    a3 = np.pi * Rc ** 2 + 4 * s1 * Rc + 4 * s2 * Rc + 4 * s1 * s2
    a2 = np.pi * Rd ** 2 + 4 * s1 * Rd
    H2 = eta + Rc + s2
    H3 = eta + Rd
    for phi in np.linspace(0.1, 1.4, 6):
        u = np.array([np.cos(phi), 0.0, np.sin(phi)])
        J2u = np.array([-u[2], 0.0, u[0]])
        lhs = proj_area(hK, J2u, e2) - 4 * s1 * eta * abs(u[2]) - a3 * abs(u[2])
        # 2V(disc_r, ellipse(Rc|u3|, Rc)) = r * perimeter
        rhs = np.pi * r ** 2 + r * ellipse_perimeter(Rc * abs(u[2]), Rc) + 4 * H2 * Rd + 4 * s2 * r
        out["E2"].append({"phi": float(phi), "lhs": float(lhs), "rhs": float(rhs), "diff": float(lhs - rhs)})
    for phi in np.linspace(0.1, 1.4, 6):
        u = np.array([np.cos(phi), np.sin(phi), 0.0])
        J3u = np.array([-u[1], u[0], 0.0])
        lhs = (proj_area(hK, J3u, e3) - 4 * s1 * eta * abs(u[1]) - 4 * s2 * (eta + Rd) * abs(u[0])
               - a2 * abs(u[1]))
        rhs = np.pi * r ** 2 + r * ellipse_perimeter(Rd * abs(u[1]), Rd) + 4 * H3 * Rc
        out["E3"].append({"phi": float(phi), "lhs": float(lhs), "rhs": float(rhs), "diff": float(lhs - rhs)})
    out["max_abs_diff"] = float(max(abs(d["diff"]) for d in out["E2"] + out["E3"]))
    return out


if __name__ == "__main__":
    res = [run(), run(r=0.3, Rc=0.4, Rd=1.1, s1=1.2, s2=0.25)]
    with open(os.path.join(HERE, "lemma_m_check.json"), "w") as f:
        json.dump(res, f, indent=1)
    for r in res:
        print(r["params"], "max |lhs-rhs| =", r["max_abs_diff"])
