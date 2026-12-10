"""Newton/collocation search for solutions of  psi(1-s) = U[psi](s) W[psi](s),  0 <= s <= 1.

psi is expanded in Chebyshev polynomials T_k(2t-1), k < n, and the equation is collocated at n
Chebyshev points.  The ball is psi = 1; psi = 0 is the trivial solution.  Random smooth starts
psi_0 = exp(sum_k a_k T_k(2t-1)); damped Newton.  A converged nonconstant solution would be a
counterexample to Lemma S (after checking stability in n).
"""
import json
import os
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.special import roots_jacobi

HERE = os.path.dirname(os.path.abspath(__file__))


class Disc:
    def __init__(self, n=48, nq=160):
        self.n = n
        xw, ww = roots_jacobi(nq, 0.5, -0.5)
        xu, wu = roots_jacobi(nq, -0.5, 0.5)
        XW, WW = 0.5 * (1 + xw), ww / np.pi
        XU, WU = 0.5 * (1 + xu), wu / np.pi
        k = np.arange(n)
        self.t = 0.5 * (1 - np.cos(np.pi * (k + 0.5) / n))   # collocation points in (0,1)
        s = 1 - self.t
        # coefficient -> value maps
        self.Vt = C.chebvander(2 * self.t - 1, n - 1)                       # psi(t_i)
        self.MW = np.einsum('q,iqk->ik', WW, C.chebvander(2 * s[:, None] * XW[None, :] - 1, n - 1))
        self.MU = np.einsum('q,iqk->ik', WU, C.chebvander(2 * s[:, None] * XU[None, :] - 1, n - 1))

    def F(self, c):
        W = self.MW @ c; U = self.MU @ c
        return self.Vt @ c - U * W, W, U

    def J(self, c, W, U):
        return self.Vt - (U[:, None] * self.MW + W[:, None] * self.MU)

    def newton(self, c, maxit=80, tol=1e-12):
        r, W, U = self.F(c)
        nr = np.linalg.norm(r, np.inf)
        for it in range(maxit):
            if nr < tol:
                return c, nr, it, True
            Jm = self.J(c, W, U)
            try:
                d = np.linalg.solve(Jm, -r)
            except np.linalg.LinAlgError:
                return c, nr, it, False
            lam = 1.0
            while lam > 1e-4:
                c2 = c + lam * d
                r2, W2, U2 = self.F(c2)
                n2 = np.linalg.norm(r2, np.inf)
                if np.isfinite(n2) and n2 < (1 - 0.3 * lam) * nr:
                    break
                lam *= 0.5
            else:
                return c, nr, it, False
            c, r, W, U, nr = c2, r2, W2, U2, n2
        return c, nr, maxit, nr < tol


def fit(n, f):
    k = np.arange(4 * n)
    t = 0.5 * (1 - np.cos(np.pi * (k + 0.5) / (4 * n)))
    return C.chebfit(2 * t - 1, f(t), n - 1)


def main(nstarts=300, n=48, seed=1):
    rng = np.random.default_rng(seed)
    D = Disc(n=n)
    tt = np.linspace(0, 1, 401)
    results = {"n": n, "nstarts": nstarts, "classes": {}, "nonconstant": []}
    cnt = {"ball": 0, "zero": 0, "other_converged": 0, "not_converged": 0}
    t0 = time.time()
    for i in range(nstarts):
        amp = [0.2, 0.5, 1.0, 2.0][i % 4]
        deg = 1 + (i // 4) % 6
        a = rng.normal(0, amp, deg + 1)
        f = lambda t: np.exp(C.chebval(2 * t - 1, a))
        c0 = fit(n, f)
        c, nr, it, ok = D.newton(c0)
        if not ok:
            cnt["not_converged"] += 1
            continue
        vals = C.chebval(2 * tt - 1, c)
        if np.max(np.abs(vals - 1)) < 1e-8:
            cnt["ball"] += 1
        elif np.max(np.abs(vals)) < 1e-8:
            cnt["zero"] += 1
        else:
            cnt["other_converged"] += 1
            # re-solve at higher resolution to test whether the solution persists
            D2 = Disc(n=2 * n)
            c2 = np.zeros(2 * n); c2[:n] = c
            c2, nr2, it2, ok2 = D2.newton(c2)
            vals2 = C.chebval(2 * tt - 1, c2)
            results["nonconstant"].append({
                "start": a.tolist(), "res": nr, "min": float(vals.min()), "max": float(vals.max()),
                "coef_tail": float(np.max(np.abs(c[-6:]))),
                "persists_at_2n": bool(ok2), "res_2n": float(nr2),
                "diff_n_2n": float(np.max(np.abs(vals2 - vals))) if ok2 else None,
                "values_0_.25_.5_.75_1": [float(C.chebval(2 * x - 1, c)) for x in (0, .25, .5, .75, 1)]})
    results["classes"] = cnt
    results["seconds"] = time.time() - t0
    return results


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    ns = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    D = Disc(n=n)
    # sanity: ball residual and linearisation spectrum at psi = 1
    c1 = np.zeros(n); c1[0] = 1
    r, W, U = D.F(c1)
    Jm = D.J(c1, W, U)
    # generalized eigenproblem: L v = lambda v with L = Vt^{-1}(MW+MU)  (psi -> 2 A psi(1-.))
    L = np.linalg.solve(D.Vt, D.MW + D.MU)
    ev = np.linalg.eigvals(L)
    ev = ev[np.argsort(-np.abs(ev))][:8]
    out = {"ball_residual": float(np.max(np.abs(r))),
           "linearisation_top_eigs": [[float(e.real), float(e.imag)] for e in ev],
           "predicted_2P_k(0)": [2.0, -1.0, 0.75, -0.625, 0.546875, -0.4921875, 0.451171875, -0.4189453125]}
    out["search"] = main(nstarts=ns, n=n)
    with open(os.path.join(HERE, f"newton_search_n{n}.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "search"}, indent=1))
    print(json.dumps(out["search"]["classes"]), "nonconstant:", len(out["search"]["nonconstant"]))
    for s in out["search"]["nonconstant"][:10]:
        print(s)
