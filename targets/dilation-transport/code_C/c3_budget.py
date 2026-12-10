"""Per-ray budgets.  For each boundary ray: far-end mass int_{1-delta}^1 rho, exact prefix-sparse maximum Q (for unimodal rho:
Q = delta*w + max_b [(1-delta) R(b) - R((1-delta) b)]), the P3 bound with the best admissible m0 (m0 = M_max),
and the budget w*omega(1-s).  Reports whether a 'localized K2' (far end <= budget on every ray) can hold, and the
integral criterion  int w*omega(w/(M_max+w)) <= chi(1-s).  Also an LP check of the formula for Q on a few rays.
Evidence only.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import linprog
from c2_share_check import knothe_unif_exp, knothe_square, ray_density


def phi(u, kappa, delta):
    if kappa == 0:
        return u ** delta
    return (delta * u ** kappa + 1 - delta) ** (1 / kappa)


def chi(u, kappa, delta):
    return 1 - phi(1 - u, kappa, delta)


def Q_formula(R, lam, delta):
    w = R[-1]
    Rb = R
    Ra = np.interp((1 - delta) * lam, lam, R)
    return delta * w + np.max((1 - delta) * Rb - Ra)


def Q_lp(rho, lam, delta):
    n = len(lam) - 1
    dl = np.diff(lam)
    c = -0.5 * (rho[1:] + rho[:-1]) * dl
    A = np.tril(np.ones((n, n))) * dl[None, :]
    b = delta * lam[1:]
    res = linprog(c, A_ub=A, b_ub=b, bounds=[(0, 1)] * n, method="highs")
    return -res.fun


def run(fam, hfun, label, kappa, delta, nlam=1001, lpcheck=False):
    if fam == "exp":
        x, h, hp, s, T1p, D = knothe_unif_exp(hfun)
    else:
        x, h, hp, s, T1p, D = knothe_square(hfun)
    lam = np.linspace(0.0, 1.0, nlam)
    om = chi(1 - s, kappa, delta) / (1 - s)
    idx = range(0, len(x), 8)
    xs, far, Q, P3, W = [], [], [], [], []
    maxlpdiff = 0.0
    for k, i in enumerate(idx):
        rho = ray_density(fam, h[i], hp[i], T1p[i], D[i], lam)
        R = cumulative_trapezoid(rho, lam, initial=0.0)
        w = R[-1]
        rp = np.gradient(rho, lam)
        pos = rp > 1e-14
        Mmax = np.min((1 - kappa) * rho[pos] ** 2 / rp[pos] - R[pos]) if pos.any() else 1e30
        Mmax = max(Mmax, 0.0)
        Wt = Mmax + w
        p3 = Wt * chi(w / Wt, kappa, delta) if Mmax < 1e29 else delta * w
        q = Q_formula(R, lam, delta)
        if lpcheck and k % 25 == 0:
            ql = Q_lp(rho[::5], lam[::5], delta)
            qf = Q_formula(cumulative_trapezoid(rho[::5], lam[::5], initial=0.0), lam[::5], delta)
            maxlpdiff = max(maxlpdiff, abs(ql - qf) / w)
        xs.append(x[i]); far.append(w - np.interp(1 - delta, lam, R)); Q.append(q); P3.append(p3); W.append(w)
    xs, far, Q, P3, W = map(np.array, (xs, far, Q, P3, W))
    target = chi(1 - s, kappa, delta)
    over_far = np.mean(far > W * om * (1 + 1e-9))
    print(f"{fam:6s} {label:18s} d={delta:.2f} s={s:.3f} | sumQ/chi={np.trapezoid(Q, xs)/target:.4f} "
          f"mu(R_d)/chi={np.trapezoid(far, xs)/target:.4f} sumP3best/chi={np.trapezoid(P3, xs)/target:.4f} | "
          f"rays with far-end > budget: {over_far:.2f}, max far/budget={np.max(far/(W*om)):.3f}"
          + (f" | LP-vs-formula max rel diff {maxlpdiff:.1e}" if lpcheck else ""))


if __name__ == "__main__":
    for d in (0.25, 0.5, 0.8):
        run("exp", lambda x: 0.3 + 1.2 * x, "0.3+1.2x", 0.0, d, lpcheck=(d == 0.5))
        run("exp", lambda x: 1.0 + 0.1 * x, "1+0.1x", 0.0, d)
        run("exp", lambda x: 0.1 + 2.5 * x, "0.1+2.5x steep", 0.0, d, lpcheck=(d == 0.5))
        run("exp", lambda x: 1.0 + 0.5 * np.sin(2 * np.pi * x), "1+.5sin", 0.0, d)
        run("square", lambda x: 0.2 + 0.6 * x, "0.2+0.6x", 0.5, d, lpcheck=(d == 0.5))
        run("square", lambda x: 0.4 + 0.2 * x, "0.4+0.2x", 0.5, d)
        run("square", lambda x: 0.05 + 0.9 * x, "0.05+0.9x", 0.5, d)
