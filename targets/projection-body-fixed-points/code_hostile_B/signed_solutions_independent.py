"""Independent solver for psi(1-s) = U(s) W(s) (Thm 3.2), used to re-derive S1, S2, S3 of Section 7.3.

Discretization (different from the constructor's): psi is represented by its values at M Chebyshev
points of the second kind on [0,1]; psi(s x) is evaluated by barycentric interpolation; W and U use the
substitution x = sin^2(phi) and Gauss-Legendre in phi:
    W(s) = (4/pi) int_0^{pi/2} cos^2 phi  psi(s sin^2 phi) dphi,
    U(s) = (4/pi) int_0^{pi/2} sin^2 phi  psi(s sin^2 phi) dphi.
Collocation at the same nodes (the node set is symmetric under t -> 1-t).
Searches: (a) from the constructor's recorded start for S1 (Chebyshev coefficients on 2t-1);
(b) 150 random low-degree starts (seeded) to see which solutions occur.
For each distinct solution: refinement M = 80, 120, 160; psi(0), psi(1), psi(1)-psi(0)^2, jets,
sign changes of psi, U, W, min, int psi, integral of log|.| not needed.
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss

HERE = os.path.dirname(os.path.abspath(__file__))


def cheb2_nodes(M):
    k = np.arange(M)
    t = 0.5 * (1 - np.cos(np.pi * k / (M - 1)))
    w = np.ones(M); w[0] = w[-1] = 0.5
    w *= (-1.0) ** k
    return t, w


def bary_matrix(nodes, w, x):
    x = np.atleast_1d(x)
    d = x[:, None] - nodes[None, :]
    exact = np.isclose(d, 0.0, atol=1e-15)
    d[exact] = 1.0
    A = w[None, :] / d
    A /= A.sum(axis=1, keepdims=True)
    rows = np.where(exact.any(axis=1))[0]
    for r in rows:
        A[r] = 0.0
        A[r, np.where(exact[r])[0][0]] = 1.0
    return A


def diff_matrix(nodes, w):
    M = len(nodes)
    D = np.zeros((M, M))
    for i in range(M):
        for j in range(M):
            if i != j:
                D[i, j] = (w[j] / w[i]) / (nodes[i] - nodes[j])
        D[i, i] = -np.sum(D[i])
    return D


class Disc:
    def __init__(self, M, nphi=240):
        self.M = M
        self.t, self.w = cheb2_nodes(M)
        xg, wg = leggauss(nphi)
        phi = (np.pi / 4) * (xg + 1)
        wphi = (np.pi / 4) * wg
        s = self.t                        # collocation in s at the nodes
        X = s[:, None] * np.sin(phi)[None, :] ** 2
        B = bary_matrix(self.t, self.w, X.ravel()).reshape(M, nphi, M)
        self.AW = (4 / np.pi) * np.einsum("q,iqk->ik", wphi * np.cos(phi) ** 2, B)
        self.AU = (4 / np.pi) * np.einsum("q,iqk->ik", wphi * np.sin(phi) ** 2, B)
        self.Rev = np.eye(M)[::-1]        # psi(1 - s_i) = psi at node M-1-i
        self.D1 = diff_matrix(self.t, self.w)

    def F(self, v):
        W, U = self.AW @ v, self.AU @ v
        return self.Rev @ v - U * W, W, U

    def newton(self, v, maxit=100, tol=1e-12):
        r, W, U = self.F(v)
        nr = np.max(np.abs(r))
        for it in range(maxit):
            if nr < tol * max(1.0, np.max(np.abs(v))):
                return v, nr, True
            J = self.Rev - (U[:, None] * self.AW + W[:, None] * self.AU)
            try:
                d = np.linalg.solve(J, -r)
            except np.linalg.LinAlgError:
                return v, nr, False
            lam = 1.0
            while lam > 1e-4:
                v2 = v + lam * d
                r2, W2, U2 = self.F(v2)
                n2 = np.max(np.abs(r2))
                if np.isfinite(n2) and n2 < (1 - 0.3 * lam) * nr:
                    break
                lam *= 0.5
            else:
                return v, nr, False
            v, r, W, U, nr = v2, r2, W2, U2, n2
        return v, nr, nr < tol * max(1.0, np.max(np.abs(v)))

    def interp(self, v, x):
        return bary_matrix(self.t, self.w, x) @ v


def transfer(D_from, v, D_to):
    return D_from.interp(v, D_to.t)


def describe(D, v):
    tt = np.linspace(0, 1, 20001)
    p = D.interp(v, tt)
    W = D.AW @ v; U = D.AU @ v
    Wf = D.interp(W, tt); Uf = D.interp(U, tt)       # W, U as functions of s on the node grid
    sc = lambda f: [float(round(tt[i], 4)) for i in np.where(np.sign(f[:-1]) * np.sign(f[1:]) < 0)[0]]
    d1 = D.D1 @ v
    d2 = D.D1 @ d1
    p0, p1 = v[0], v[-1]
    xg, wg = leggauss(200)
    integ = 0.5 * np.dot(wg, D.interp(v, 0.5 * (xg + 1)))
    return {"psi(0)": float(p0), "psi(1)": float(p1), "psi(1)-psi(0)^2": float(p1 - p0 ** 2),
            "psi'(0)": float(d1[0]), "psi'(1)+psi(0)psi'(0)": float(d1[-1] + p0 * d1[0]),
            "psi''(1)": float(d2[-1]),
            "psi''(1)-(3/4)psi(0)psi''(0)-(3/8)psi'(0)^2": float(d2[-1] - 0.75 * p0 * d2[0] - 0.375 * d1[0] ** 2),
            "min": float(p.min()), "argmin": float(tt[np.argmin(p)]), "max": float(p.max()),
            "sign_changes_psi": sc(p), "sign_changes_W(s)": sc(Wf), "sign_changes_U(s)": sc(Uf),
            "int_psi": float(integ)}


def main():
    out = {"runs": {}, "search": {}}
    D80 = Disc(80)
    # (a) the constructor's recorded start for S1 (Chebyshev coefficients in 2t-1)
    c0 = np.array([0.9053558666731177, 0.4463745723640113])
    v0 = C.chebval(2 * D80.t - 1, c0)
    v, nr, ok = D80.newton(v0)
    out["runs"]["from_constructor_S1_start"] = {"converged": bool(ok), "residual": float(nr),
                                               **(describe(D80, v) if ok else {})}
    # (b) random starts
    rng = np.random.default_rng(2026)
    sols = []
    counts = {"ball": 0, "zero": 0, "nonconstant": 0, "failed": 0}
    for i in range(150):
        deg = rng.integers(1, 5)
        c = rng.normal(size=deg + 1) * rng.choice([0.5, 1.0, 2.0])
        v0 = C.chebval(2 * D80.t - 1, c)
        v, nr, ok = D80.newton(v0)
        if not ok:
            counts["failed"] += 1
            continue
        if np.max(np.abs(v - 1)) < 1e-8:
            counts["ball"] += 1
        elif np.max(np.abs(v)) < 1e-8:
            counts["zero"] += 1
        else:
            counts["nonconstant"] += 1
            if not any(np.max(np.abs(v - s)) < 1e-6 * max(1, np.max(np.abs(s))) for s in sols):
                sols.append(v)
    out["search"]["counts"] = counts
    # refine and test resolution stability of each distinct nonconstant solution
    distinct = []
    for v in sols:
        rec = {"M=80": describe(D80, v)}
        prev, Dprev = v, D80
        stable = True
        for M in (120, 160):
            DM = Disc(M)
            vM, nrM, okM = DM.newton(transfer(Dprev, prev, DM))
            if not okM:
                stable = False
                rec[f"M={M}"] = {"converged": False, "residual": float(nrM)}
                break
            rec[f"M={M}"] = describe(DM, vM)
            tt = np.linspace(0, 1, 2001)
            rec[f"max_diff_M{Dprev.M}_vs_M{M}"] = float(np.max(np.abs(Dprev.interp(prev, tt) - DM.interp(vM, tt))))
            prev, Dprev = vM, DM
        rec["resolution_stable"] = stable and rec.get("max_diff_M120_vs_M160", 1.0) < 1e-6 * max(
            1.0, abs(rec["M=160"]["max"]) if "M=160" in rec and "max" in rec["M=160"] else 1.0)
        distinct.append(rec)
    out["search"]["distinct_nonconstant"] = distinct
    return out


if __name__ == "__main__":
    res = main()
    with open(os.path.join(HERE, "signed_solutions_independent.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("from constructor S1 start:", res["runs"]["from_constructor_S1_start"])
    print("counts:", res["search"]["counts"])
    for r in res["search"]["distinct_nonconstant"]:
        last = r.get("M=160", r["M=80"])
        print("solution: stable", r["resolution_stable"], "psi(0)", last.get("psi(0)"), "psi(1)", last.get("psi(1)"),
              "min", last.get("min"), "int", last.get("int_psi"), "sign changes", last.get("sign_changes_psi"),
              "diff120/160", r.get("max_diff_M120_vs_M160"))
