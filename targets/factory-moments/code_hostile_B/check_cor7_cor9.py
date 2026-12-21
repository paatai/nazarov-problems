"""Corollary 7 (cusps, kink) and Corollary 9 (comparison of local errors) of constructor_B.md.

e(f;x0;sigma) = inf_a sup_v |G(v) - a v| / (1 + v^2/sigma^2),  G(v) = f(x_v) - f(x0)  (logistic coordinate);
e_n(f;p) = min_{deg P <= q} sup_y |f(y) - P(y)| (1 + |y-p|/Delta_n(p))^(-M),  Delta_n = max(sqrt(p(1-p)/n), 1/n).
Both are computed as small linear programs on grids; a grid sup is a lower bound for the true sup, so the
lower bounds reported for Corollary 7 are rigorous in direction (e_grid <= e_true).
"""
import numpy as np
from scipy.optimize import linprog, minimize_scalar
from tilt_common import logistic_point


def kappa(alpha, ngrid=4001):
    s = np.linspace(-2, 2, ngrid)
    g = np.abs(s) ** (2 * alpha) * np.sign(s)
    obj = lambda b: float(np.max(np.abs(g - b * s) / (1 + s * s)))
    res = minimize_scalar(obj, bracket=(0.0, 1.0), tol=1e-12)
    return res.fun, res.x


def minimax_lp(values, basis, weights):
    """min_c max_i |values_i - sum_j c_j basis_ij| * weights_i  via LP in (c, t); rows and columns are rescaled
    so that the solver tolerances are relative to the size of the problem."""
    nb = basis.shape[1]
    vs = float(np.max(np.abs(values * weights)))
    if vs == 0.0:
        return 0.0, np.zeros(nb)
    cs = np.max(np.abs(basis * weights[:, None]), axis=0)
    cs[cs == 0] = 1.0
    Bw = basis * weights[:, None] / cs
    vw = values * weights / vs
    A = np.vstack([np.hstack([-Bw, -np.ones((len(values), 1))]), np.hstack([Bw, -np.ones((len(values), 1))])])
    b = np.concatenate([-vw, vw])
    cost = np.zeros(nb + 1)
    cost[-1] = 1.0
    res = linprog(cost, A_ub=A, b_ub=b, bounds=[(None, None)] * nb + [(0, None)], method="highs",
                  options={"primal_feasibility_tolerance": 1e-10, "dual_feasibility_tolerance": 1e-10})
    return res.x[-1] * vs, res.x[:nb] * vs / cs


def e_logistic(f, x0, sigma):
    v = np.unique(np.concatenate([sigma * np.linspace(-60, 60, 6001), np.linspace(-40, 40, 4001)]))
    G = f(logistic_point(x0, v)) - f(np.array([x0]))[0]
    w = 1.0 / (1.0 + v ** 2 / sigma ** 2)
    val, coef = minimax_lp(G, v[:, None], w)
    return val, coef[0]


def Delta(n, p):
    return max(np.sqrt(p * (1 - p) / n), 1.0 / n)


def e_sheet(f, p, n, q=1, M=4):
    D = Delta(n, p)
    y = np.unique(np.clip(np.concatenate([p + D * np.linspace(-80, 80, 6001), np.linspace(0, 1, 4001)]), 0, 1))
    w = (1 + np.abs(y - p) / D) ** (-M)
    basis = np.vstack([((y - p) / D) ** j for j in range(q + 1)]).T
    fp = f(np.array([p]))[0]
    val, _ = minimax_lp(f(y) - fp, basis, w)
    return val


def main():
    print("Corollary 7, odd cusp: kappa(alpha) = inf_b max_{|s|<=2} |g(s) - b s|/(1+s^2), g(s) = |s|^{2 alpha} sign s")
    for alpha in [0.05, 0.1, 0.25, 0.4, 0.45, 0.49, 0.499, 0.501, 0.51, 0.55, 0.75, 0.9, 0.99]:
        k, b = kappa(alpha)
        print(f"  alpha = {alpha:5.3f}: kappa = {k:.5f} (argmin b = {b:.4f})")
    print()

    print("Corollary 7: e(f;x0;sigma)/sigma^{2 alpha} for sigma = 2^{-j/2} (bounded below => sum_j 2^{j alpha} e diverges)")
    cases = []
    for alpha in [0.3, 0.7]:
        c = 0.9 * 2 ** (2 * alpha - 1)
        cases.append((f"even cusp f0 = 1/2 + {c:.3f}|x-1/2|^{2*alpha:.1f}, x0 = 1/2", alpha, 0.5,
                      (lambda c, a: lambda x: 0.5 + c * np.abs(x - 0.5) ** (2 * a))(c, alpha),
                      c * 0.25 ** (2 * alpha) / 4))
        cases.append((f"odd cusp 1/2 + 0.3|x-0.3|^{2*alpha:.1f} sign, x0 = 0.3", alpha, 0.3,
                      (lambda a: lambda x: 0.5 + 0.3 * np.abs(x - 0.3) ** (2 * a) * np.sign(x - 0.3))(alpha),
                      0.3 * 0.21 ** (2 * alpha) * kappa(alpha)[0] / 2))
    cases.append(("kink 1/2 + 0.4|x-0.6|, x0 = 0.6 (2 alpha = 1)", 0.5, 0.6,
                  lambda x: 0.5 + 0.4 * np.abs(x - 0.6), 0.4 * 0.24 / 4))
    for name, alpha, x0, f, lb in cases:
        vals = []
        for j in range(0, 25, 4):
            s = 2 ** (-j / 2)
            e, _ = e_logistic(f, x0, s)
            vals.append(f"j={j}:{e / s ** (2 * alpha):.4f}")
        print(f"  {name} (alpha = {alpha}): claimed asymptotic lower bound {lb:.4f}")
        print("    " + "  ".join(vals))
    print()

    print("Corollary 9: e_{2^l}(f;p) [q=1, M=4] versus E_l = e(f;p;2^{-l/2}) and slope a_l")
    print("  ratio = e_{2^l}(f;p) / (E_l + |a_l| 2^{-l} + (1+|a_l|) 2^{-l M/2}) should stay bounded in l (the C_delta of step (ii))")
    tests = [("smooth factory p/(1+p)", lambda x: x / (1 + x), 0.3),
             ("even cusp alpha=0.3 at its vertex", lambda x: 0.5 + 0.5 * np.abs(x - 0.5) ** 0.6, 0.5),
             ("odd cusp alpha=0.7 at its vertex", lambda x: 0.5 + 0.3 * np.abs(x - 0.3) ** 1.4 * np.sign(x - 0.3), 0.3),
             ("kink at 0.6, evaluated at p=0.6", lambda x: 0.5 + 0.4 * np.abs(x - 0.6), 0.6),
             ("smooth 0.5+0.3 sin(5x), p=0.1 (near endpoint)", lambda x: 0.5 + 0.3 * np.sin(5 * x), 0.1)]
    for name, f, p in tests:
        rows = []
        rmax = 0.0
        for l in range(0, 21, 2):
            E, a = e_logistic(f, p, 2 ** (-l / 2))
            en = e_sheet(f, p, 2 ** l, q=1, M=4)
            denom = E + abs(a) * 2.0 ** (-l) + (1 + abs(a)) * 2.0 ** (-2 * l)
            r = en / denom
            rmax = max(rmax, r)
            rows.append(f"l={l}: e_n={en:.2e} E={E:.2e} r={r:.2f}")
        print(f"  [{name}] max ratio {rmax:.3f}")
        for i in range(0, len(rows), 4):
            print("    " + " | ".join(rows[i:i + 4]))
    print()

    print("Reverse direction (not claimed by constructor B): E_l / e_{2^l}(f;p) at the cusp vertex p = 1/2")
    f = lambda x: 0.5 + 0.5 * np.abs(x - 0.5) ** 0.6
    out = []
    for l in range(0, 21, 4):
        E, _ = e_logistic(f, 0.5, 2 ** (-l / 2))
        out.append(f"l={l}: {E / e_sheet(f, 0.5, 2 ** l):.3f}")
    print("  " + "  ".join(out))


if __name__ == "__main__":
    main()
