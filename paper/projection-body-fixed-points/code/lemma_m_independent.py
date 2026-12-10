"""Independent check of the bookkeeping in Theorem 9.1 ([col_3]) and Proposition 9.3 ([np_3]).

Every planar area is computed directly as the area of the projection K|u^perp, using a
circumscribed polygon built from sampled support values (edge normals of the projection are
added to the sample so that flat edges are captured exactly), with Richardson extrapolation.
Mixed terms 2V(P|u^perp, Q|u^perp) are obtained by polarization |P+Q| - |P| - |Q|.
Nothing here uses generating measures, so the check is independent of the measure calculus.

Test bodies (all pieces non-round, generic positions):
  [col_3]  K = Z + C + D + D3 + s1 I1 + s2 I2 + s3 I_{p3},
           Z ellipsoid, C ellipse in E3 = span(e1,e2), D ellipse in E2 = span(e1,e3),
           D3 ellipse in l3 = span(e1, w3), w3 = (0, cos f3, sin f3), p3 unit in E3.
  claim:   for u in E2,  |K|u^perp| = 4 H2 h_D(J2 u) + h_{A2}(u) + X |u3|,
           A2 = Pi Z + 2Pi(Z,C) + 2Pi(Z,D3) + 2Pi(C,D3) + 2Pi(s2 I2, Z+D3) + 2Pi(s3 I_{p3}, Z+D3),
           X  = |A'| + 4 s1 H2 + |cos f3| |D3|,  A' = C + s2 I2 + s3 I_{p3},  H2 = h_K(e2).
  [np_3]   K = Z + C + D + D' + s1 I1 + s2 I2 + sq I3,  D' ellipse in E1 = span(e2,e3).
  claim:   for u in E2,  |K|u^perp| = 4 H2 h_D(J2 u) + h_{A2}(u) + X3 |u3| + X1 |u1|,
           A2 = Pi Z + 2Pi(Z, C+D') + 2Pi(C,D') + 2Pi(s2 I2, Z),
           X3 = |C + s2 I2| + 4 s1 H2,  X1 = |D'| + 4 s2 h_{D'}(e3) + 4 sq H2.
Also checked: the area formula |k J2 D + X I3 (+ Y I1)| and the two final identities with
random numbers (independent of the symbolic script).
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
E = np.eye(3)
e1, e2, e3 = E


class Piece:
    """Zonoid piece: 'ell' (ellipsoid / planar ellipse  {Q x : |x|<=1}) or 'seg' (s[-p,p])."""

    def __init__(self, kind, Q=None, p=None, s=None, plane_normal=None):
        self.kind, self.Q, self.p, self.s, self.n = kind, Q, p, s, plane_normal

    def h(self, X):
        if self.kind == "ell":
            return np.linalg.norm(X @ self.Q, axis=1)
        return self.s * np.abs(X @ self.p)

    def edge_normals(self, u):
        """normals (in u^perp) of flat edges of the projection of this piece onto u^perp."""
        if self.kind == "seg":
            v = np.cross(u, self.p)
            return [v / np.linalg.norm(v)] if np.linalg.norm(v) > 1e-14 else []
        if self.n is not None and abs(np.dot(self.n, u)) < 1e-14:
            return [self.n / np.linalg.norm(self.n)]
        return []


def basis_perp(u):
    u = u / np.linalg.norm(u)
    a = np.cross(u, e2 if abs(u[1]) < 0.9 else e1)
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    return a, b


def polygon_area(pieces, a, b, N, extra_angles):
    grid = np.linspace(0, 2 * np.pi, N, endpoint=False)
    extra = np.unique(np.mod(np.asarray(extra_angles, dtype=float), 2 * np.pi))
    if extra.size:
        d = np.abs(np.angle(np.exp(1j * (grid[:, None] - extra[None, :]))))
        grid = grid[np.min(d, axis=1) > 1e-7]
    th = np.sort(np.concatenate([grid, extra]))
    X = np.cos(th)[:, None] * a[None, :] + np.sin(th)[:, None] * b[None, :]
    p = sum(P.h(X) for P in pieces)
    c, s = np.cos(th), np.sin(th)
    c2, s2, p2 = np.roll(c, -1), np.roll(s, -1), np.roll(p, -1)
    det = c * s2 - s * c2
    vx = (p * s2 - s * p2) / det
    vy = (c * p2 - p * c2) / det
    return 0.5 * np.sum(vx * np.roll(vy, -1) - np.roll(vx, -1) * vy)


def proj_area(pieces, u, N=4096):
    """area of (sum of pieces)|u^perp, Richardson-extrapolated circumscribed polygons."""
    u = u / np.linalg.norm(u)
    if not pieces:
        return 0.0
    a, b = basis_perp(u)
    ang = []
    for P in pieces:
        for n in P.edge_normals(u):
            t = np.arctan2(np.dot(n, b), np.dot(n, a))
            ang += [t, t + np.pi]
    ang = np.array(ang)
    A1 = polygon_area(pieces, a, b, N, ang)
    A2 = polygon_area(pieces, a, b, 2 * N, ang)
    return (4 * A2 - A1) / 3, abs(A2 - A1)


def pa(pieces, u):
    return proj_area(pieces, u)[0]


def mixed2(P, Q, u):
    """2V(P|u^perp, Q|u^perp) for (lists of) pieces P, Q."""
    return pa(P + Q, u) - pa(P, u) - pa(Q, u)


def planar_ellipse(f1, f2, M2):
    """ellipse {x1 f1 + x2 f2 : x = M2 y, |y|<=1} in span(f1,f2); returns piece and its area."""
    Q = np.stack([f1, f2], axis=1) @ M2
    n = np.cross(f1, f2)
    return Piece("ell", Q=Q, plane_normal=n), np.pi * abs(np.linalg.det(M2))


def unit(v):
    return v / np.linalg.norm(v)


def col3_check(seed):
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(3, 3))
    Mz = 0.5 * (A @ A.T) + 0.4 * np.eye(3)
    Z = Piece("ell", Q=Mz)
    C, areaC = planar_ellipse(e1, e2, rng.normal(size=(2, 2)) * 0.6 + np.diag([0.5, 0.3]))
    D, areaD = planar_ellipse(e1, e3, rng.normal(size=(2, 2)) * 0.6 + np.diag([0.4, 0.5]))
    f3 = rng.uniform(0.3, 1.2)
    w3 = np.array([0.0, np.cos(f3), np.sin(f3)])
    D3, areaD3 = planar_ellipse(e1, w3, rng.normal(size=(2, 2)) * 0.5 + np.diag([0.3, 0.4]))
    t3 = rng.uniform(0.4, 1.2)
    p3 = np.array([np.cos(t3), np.sin(t3), 0.0])
    s1, s2, s3 = rng.uniform(0.2, 1.0, size=3)
    S1, S2, S3 = Piece("seg", p=e1, s=s1), Piece("seg", p=e2, s=s2), Piece("seg", p=p3, s=s3)
    K = [Z, C, D, D3, S1, S2, S3]
    H2 = sum(P.h(e2[None, :])[0] for P in K)
    Aprime_area = pa([C, S2, S3], e3)
    X = Aprime_area + 4 * s1 * H2 + abs(np.cos(f3)) * areaD3
    rows = []
    for phi in np.linspace(0.05, np.pi - 0.05, 9):
        if abs(phi - np.pi / 2) < 1e-9:
            continue
        u = np.array([np.cos(phi), 0.0, np.sin(phi)])
        J2u = np.array([u[2], 0.0, -u[0]])
        lhs, err = proj_area(K, u)
        hA2 = (pa([Z], u) + mixed2([Z], [C], u) + mixed2([Z], [D3], u) + mixed2([C], [D3], u)
               + mixed2([S2], [Z, D3], u) + mixed2([S3], [Z, D3], u))
        rhs = 4 * H2 * D.h(J2u[None, :])[0] + hA2 + X * abs(u[2])
        rows.append({"phi": float(phi), "lhs": float(lhs), "rhs": float(rhs), "diff": float(lhs - rhs),
                     "richardson_step": float(err)})
    # wrong variants, to show the check is sensitive
    u = np.array([np.cos(0.7), 0.0, np.sin(0.7)])
    J2u = np.array([u[2], 0.0, -u[0]])
    lhs = pa(K, u)
    hA2 = (pa([Z], u) + mixed2([Z], [C], u) + mixed2([Z], [D3], u) + mixed2([C], [D3], u)
           + mixed2([S2], [Z, D3], u) + mixed2([S3], [Z, D3], u))
    X_wrong = Aprime_area + 4 * s1 * H2 + areaD3     # without the |cos f3| factor
    sens = {"diff_without_cos_factor": float(lhs - (4 * H2 * D.h(J2u[None, :])[0] + hA2 + X_wrong * abs(u[2]))),
            "diff_with_eta2_instead_of_H2": float(lhs - (4 * H2 * D.h(J2u[None, :])[0] + hA2
                                                         + (Aprime_area + 4 * s1 * Z.h(e2[None, :])[0]
                                                            + abs(np.cos(f3)) * areaD3) * abs(u[2])))}
    # area formula |k J2 D + X I3| = k^2 |D| + 4 X k delta3, with D non-round
    k = 1.7
    delta3 = D.h(e3[None, :])[0]
    JD = Piece("ell", Q=np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]) @ D.Q * k, plane_normal=e2)
    area_direct = pa([JD, Piece("seg", p=e3, s=X)], e2)
    area_formula = k ** 2 * areaD + 4 * X * k * delta3
    return {"seed": seed, "max_abs_diff": max(abs(r["diff"]) for r in rows), "rows": rows,
            "sensitivity": sens,
            "area_formula": {"direct": float(area_direct), "formula": float(area_formula),
                             "diff": float(area_direct - area_formula)}}


def np3_check(seed):
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(3, 3))
    Z = Piece("ell", Q=0.5 * (A @ A.T) + 0.4 * np.eye(3))
    C, _ = planar_ellipse(e1, e2, rng.normal(size=(2, 2)) * 0.6 + np.diag([0.5, 0.3]))
    D, areaD = planar_ellipse(e1, e3, rng.normal(size=(2, 2)) * 0.6 + np.diag([0.4, 0.5]))
    Dp, areaDp = planar_ellipse(e2, e3, rng.normal(size=(2, 2)) * 0.5 + np.diag([0.3, 0.4]))
    s1, s2, sq = rng.uniform(0.2, 1.0, size=3)
    S1, S2, Sq = Piece("seg", p=e1, s=s1), Piece("seg", p=e2, s=s2), Piece("seg", p=e3, s=sq)
    K = [Z, C, D, Dp, S1, S2, Sq]
    H2 = sum(P.h(e2[None, :])[0] for P in K)
    X3 = pa([C, S2], e3) + 4 * s1 * H2
    X1 = areaDp + 4 * s2 * Dp.h(e3[None, :])[0] + 4 * sq * H2
    rows = []
    for phi in np.linspace(0.05, np.pi - 0.05, 9):
        if abs(phi - np.pi / 2) < 1e-9:
            continue
        u = np.array([np.cos(phi), 0.0, np.sin(phi)])
        J2u = np.array([u[2], 0.0, -u[0]])
        lhs, err = proj_area(K, u)
        hA2 = pa([Z], u) + mixed2([Z], [C, Dp], u) + mixed2([C], [Dp], u) + mixed2([S2], [Z], u)
        rhs = 4 * H2 * D.h(J2u[None, :])[0] + hA2 + X3 * abs(u[2]) + X1 * abs(u[0])
        rows.append({"phi": float(phi), "lhs": float(lhs), "rhs": float(rhs), "diff": float(lhs - rhs),
                     "richardson_step": float(err)})
    k = 2.3
    d1, d3 = D.h(e1[None, :])[0], D.h(e3[None, :])[0]
    JD = Piece("ell", Q=np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]) @ D.Q * k, plane_normal=e2)
    area_direct = pa([JD, Piece("seg", p=e3, s=X3), Piece("seg", p=e1, s=X1)], e2)
    area_formula = k ** 2 * areaD + 4 * X3 * k * d3 + 4 * X1 * k * d1 + 4 * X1 * X3
    a2_direct = pa([D, S1, Sq], e2)
    a2_formula = areaD + 4 * s1 * d3 + 4 * sq * d1 + 4 * s1 * sq
    return {"seed": seed, "max_abs_diff": max(abs(r["diff"]) for r in rows), "rows": rows,
            "area_formula": {"direct": float(area_direct), "formula": float(area_formula),
                             "diff": float(area_direct - area_formula)},
            "a2": {"direct": float(a2_direct), "formula": float(a2_formula), "diff": float(a2_direct - a2_formula)}}


def final_identities(trials=2000, seed=7):
    rng = np.random.default_rng(seed)
    m1 = m2 = 0.0
    for _ in range(trials):
        k, D, d1, d3, s1, sq, H2, Ap, Sig, X1p = rng.uniform(0.1, 3.0, size=10)
        # [col_n]
        a2 = D + 4 * s1 * d3
        c = 4 * a2 * k
        X = Ap + 4 * s1 * H2 + Sig
        lhs = c * H2 - (k ** 2 * D + 4 * X * k * d3)
        rhs = -k * ((k - 4 * H2) * D + 4 * d3 * (Ap + Sig))
        m1 = max(m1, abs(lhs - rhs) / (1 + abs(lhs)))
        # [np_n]
        a2 = D + 4 * s1 * d3 + 4 * sq * d1 + 4 * s1 * sq
        c = 4 * a2 * k
        X3, X1 = Ap + 4 * s1 * H2, X1p + 4 * sq * H2
        lhs = c * H2 - (k ** 2 * D + 4 * X3 * k * d3 + 4 * X1 * k * d1 + 4 * X1 * X3)
        rhs = (-(k - 4 * H2) * (k * D - 16 * s1 * sq * H2)
               - (4 * k * d3 * Ap + 4 * k * d1 * X1p + 4 * X1p * Ap + 16 * s1 * H2 * X1p + 16 * sq * H2 * Ap))
        m2 = max(m2, abs(lhs - rhs) / (1 + abs(lhs)))
    return {"col_n_max_rel_residual": m1, "np_n_max_rel_residual": m2, "trials": trials}


def sanity():
    """polygon areas against closed forms."""
    out = {}
    disc = Piece("ell", Q=0.8 * np.eye(3))
    out["ball_r0.8_projection"] = pa([disc], unit(np.array([0.3, 0.2, 0.9]))) - np.pi * 0.64
    Ez = Piece("ell", Q=np.diag([1.0, 0.5, 2.0]))
    out["ellipsoid_projection_e3"] = pa([Ez], e3) - np.pi * 0.5
    seg = Piece("seg", p=e1, s=0.7)
    out["disc_plus_segment"] = pa([disc, seg], e3) - (np.pi * 0.64 + 4 * 0.7 * 0.8)
    out["two_segments"] = pa([Piece("seg", p=e1, s=0.3), Piece("seg", p=unit(np.array([1, 1, 0.0])), s=0.5)], e3) \
        - 4 * 0.3 * 0.5 * np.sin(np.pi / 4)
    return {k: float(v) for k, v in out.items()}


if __name__ == "__main__":
    res = {"sanity": sanity(),
           "col3": [col3_check(s) for s in (1, 2, 3)],
           "np3": [np3_check(s) for s in (11, 12, 13)],
           "final_identities": final_identities()}
    with open(os.path.join(HERE, "lemma_m_independent.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("sanity", res["sanity"])
    for r in res["col3"]:
        print("col3 seed", r["seed"], "max|lhs-rhs| =", r["max_abs_diff"], "sensitivity", r["sensitivity"],
              "area formula diff", r["area_formula"]["diff"])
    for r in res["np3"]:
        print("np3 seed", r["seed"], "max|lhs-rhs| =", r["max_abs_diff"], "area formula diff",
              r["area_formula"]["diff"], "a2 diff", r["a2"]["diff"])
    print(res["final_identities"])
