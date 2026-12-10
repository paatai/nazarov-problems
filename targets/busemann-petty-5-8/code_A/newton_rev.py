"""[numerical] Least-squares (Levenberg-Marquardt) search for (BP5) bodies of revolution that need not be attracting for
K -> (IK)^o.  Unknown: support function h(alpha) = 1 + sum_{j=1..J} c_j cos(2 j alpha)  (even about alpha=0 and alpha=pi/2).
Residual: h(alpha_i) A(sin alpha_i) / mean - 1 on a grid, plus a penalty if h'' + h < 0 (non-convex), plus the GL normalisation
h(0) = h(pi/2) (Z = R), which leaves the ball as the only ellipsoid in the search space.
For each converged solution report the residual and the distance to the best ellipse
E(R,Z) with R = h(pi/2), Z = h(0):  max |h - sqrt(R^2 sin^2 + Z^2 cos^2)| / R.
Run:  nice -n 10 python3 newton_rev.py  ->  newton_rev.txt, newton_rev.json
"""
import json
import numpy as np
from scipy.optimize import least_squares
from rev_tools import RevBody, section_function, jacobi_rule

J = 8
NA = 2401
alpha_full = np.linspace(-np.pi / 2, np.pi, NA)
psi = np.linspace(0, np.pi / 2, 801)
alphas = np.linspace(0, np.pi / 2, 61)
COS = np.cos(alpha_full[None, :] - psi[:, None])
MASK = COS > 1e-3


def h_of(c, a):
    j = np.arange(1, J + 1)
    return 1 + (c[None, :] * np.cos(2 * np.outer(a, j))).sum(1)


def body_of(c):
    h = h_of(c, alpha_full)
    with np.errstate(divide="ignore"):
        q = np.where(MASK, h[None, :] / np.where(MASK, COS, 1), np.inf)
    i = q.argmin(1)
    rho = q[np.arange(len(psi)), i]
    full = np.interp(np.linspace(0, np.pi / 2, 4001), psi, rho)
    return RevBody(full)


def residual(c, n, rule):
    K = body_of(c)
    A = section_function(K, n, np.sin(alphas), rule)
    P = h_of(c, alphas) * A
    j = np.arange(1, J + 1)
    a2 = np.linspace(0, np.pi / 2, 400)
    curv = h_of(c, a2) - (c[None, :] * 4 * j ** 2 * np.cos(2 * np.outer(a2, j))).sum(1)
    pen = 10 * np.minimum(curv, 0)
    gl = 10 * (h_of(c, np.array([0.0])) - h_of(c, np.array([np.pi / 2])))
    return np.concatenate([P / P.mean() - 1, pen, gl])


def ellipse_dist(c):
    R, Z = h_of(c, np.array([np.pi / 2]))[0], h_of(c, np.array([0.0]))[0]
    a = np.linspace(0, np.pi / 2, 400)
    return float(np.max(np.abs(h_of(c, a) - np.sqrt(R ** 2 * np.sin(a) ** 2 + Z ** 2 * np.cos(a) ** 2))) / R), float(Z / R)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    out, lines = {}, []
    for n in (3.0, 4.0):
        rule = jacobi_rule(n, 200)
        for trial in range(15):
            amp = [0.03, 0.08, 0.15][trial % 3]
            c0 = amp * rng.normal(size=J) / np.arange(1, J + 1) ** 1.5
            r0 = np.max(np.abs(residual(c0, n, rule)))
            sol = least_squares(residual, c0, args=(n, rule), method="lm", xtol=1e-12, ftol=1e-12, max_nfev=600)
            res = float(np.max(np.abs(sol.fun[:len(alphas)])))
            d, ar = ellipse_dist(sol.x)
            d0, _ = ellipse_dist(c0)
            out[f"n={n} trial={trial}"] = dict(amp=amp, start_res=float(r0), start_ell_dist=d0, res=res, ell_dist=d,
                                               aspect=ar, c=sol.x.tolist(), nfev=int(sol.nfev))
            line = (f"n={n} trial={trial:2d} amp={amp:.2f} start: res={r0:.2e} ell_dist={d0:.2e} -> res={res:.2e} "
                    f"ell_dist={d:.2e} Z/R={ar:.4f} nfev={sol.nfev}")
            print(line, flush=True)
            lines.append(line)
            json.dump(out, open("newton_rev.json", "w"), indent=1)
            open("newton_rev.txt", "w").write("\n".join(lines) + "\n")
