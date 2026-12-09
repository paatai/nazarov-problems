"""Hostile audit, Prop. 6.4(b), second attempt (see zonal_zero_divisor.py for the setting).

Changes: (i) beta is chosen so that rho0 is the LARGEST zero of D = beta - m_beta in (0,1] (no further degeneracy
of the Volterra equation on (rho0,1]); (ii) instead of smallest singular values (a first-kind integral operator is
compact, so they always decay) we impose alpha_t(y) ~ (y-rho0)^gamma with p(rho0) = 1 and test whether the
least-squares solutions p_N CONVERGE as N grows; control: a wrong exponent; (iii) the final candidate is checked by an
independent adaptive quadrature of corr(alpha(rho X), beta(rho X)) on a fine rho grid.
Run: nice -n 10 python3 zonal_zero_divisor2.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.special import roots_jacobi, comb, eval_chebyt
from scipy.integrate import quad

c = np.array([comb(2 * n, n, exact=True) / 4.0**n for n in range(40)])


def bf(b, y):
    js = np.arange(1, len(b) + 1)
    return np.sum(b * np.asarray(y)[..., None]**(2 * js), -1)


def mf(b, rho):
    js = np.arange(1, len(b) + 1)
    return np.sum(b * c[js] * np.asarray(rho)[..., None]**(2 * js), -1)


def dbf(b, y):
    js = np.arange(1, len(b) + 1)
    return np.sum(b * 2 * js * np.asarray(y)[..., None]**(2 * js - 1), -1)


def dmf(b, rho):
    js = np.arange(1, len(b) + 1)
    return np.sum(b * c[js] * 2 * js * np.asarray(rho)[..., None]**(2 * js - 1), -1)


def search(J=5, trials=20000, seed=0):
    rng = np.random.default_rng(seed)
    rr = np.linspace(1e-3, 1, 2001)
    found = []
    for _ in range(trials):
        b = rng.normal(size=J)
        D = bf(b, rr) - mf(b, rr)
        idx = np.where(np.sign(D[1:]) != np.sign(D[:-1]))[0]
        if len(idx) == 0:
            continue
        i = idx[-1]
        lo, hi = rr[i], rr[i + 1]
        for _ in range(60):
            mid = (lo + hi) / 2
            if np.sign(bf(b, mid) - mf(b, mid)) == np.sign(bf(b, lo) - mf(b, lo)):
                lo = mid
            else:
                hi = mid
        rho0 = (lo + hi) / 2
        if not (0.3 < rho0 < 0.85):
            continue
        r = dmf(b, rho0) / dbf(b, rho0)
        if 0.72 < r < 0.9:
            found.append((rho0, r, b / np.max(np.abs(b))))
    return found


def system(b, rho0, gamma, N, M=None, nq=100):
    M = M or 4 * (N + 1)
    k = np.arange(M)
    rhos = rho0 + (1 - rho0) * (1 - np.cos(np.pi * (k + 0.5) / M)) / 2
    x, wq = roots_jacobi(nq, -0.5, gamma)
    w = (1 + x) / 2
    wq = wq * 2.0**(-gamma - 0.5)
    S = np.zeros((M, N + 1))
    for i, rho in enumerate(rhos):
        y = rho0 + (rho - rho0) * w
        t = 2 * (y - rho0) / (1 - rho0) - 1
        common = wq * (bf(b, y) - mf(b, rho)) / np.sqrt(rho + y)
        S[i] = [np.sum(common * eval_chebyt(n, t)) for n in range(N + 1)]
    # weight rows by (rho-rho0)^{gamma+1/2}: the actual covariance (times pi/2)
    return rhos, S * ((rhos - rho0)**(gamma + 0.5))[:, None]


def solve_constrained(b, rho0, gamma, N):
    """min ||S p|| subject to p(rho0) = sum_n p_n T_n(-1) = 1."""
    rhos, S = system(b, rho0, gamma, N)
    cvec = np.array([(-1.0)**n for n in range(N + 1)])
    # eliminate p_0: p_0 = 1 - sum_{n>=1} p_n (-1)^n
    A = S[:, 1:] - np.outer(S[:, 0], cvec[1:])
    rhs = -S[:, 0]
    q, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    p = np.concatenate([[1 - cvec[1:] @ q], q])
    return p, np.linalg.norm(S @ p) / np.sqrt(len(rhos))


def alpha_t(y, p, rho0, gamma):
    y = np.asarray(y, float)
    out = np.zeros_like(y)
    m = y > rho0
    t = 2 * (y[m] - rho0) / (1 - rho0) - 1
    out[m] = (y[m] - rho0)**gamma * sum(p[n] * eval_chebyt(n, t) for n in range(len(p)))
    return out


def corr(b, p, rho0, gamma, rho):
    fa = lambda th: alpha_t(np.array([abs(rho * np.cos(th))]), p, rho0, gamma)[0]
    fb = lambda th: bf(b, np.array([rho * np.cos(th)]))[0]
    pts = [np.arccos(min(1.0, rho0 / rho))] if rho > rho0 else None
    E = lambda f, pp: quad(f, 0, np.pi / 2, points=pp, limit=400, epsabs=1e-16, epsrel=1e-13)[0] * 2 / np.pi
    Ea, Eb = E(fa, pts), E(fb, None)
    Eab, Eaa, Ebb = E(lambda th: fa(th) * fb(th), pts), E(lambda th: fa(th)**2, pts), E(lambda th: fb(th)**2, None)
    va, vb = Eaa - Ea**2, Ebb - Eb**2
    return Eab - Ea * Eb, (Eab - Ea * Eb) / np.sqrt(va * vb) if va > 0 else 0.0


if __name__ == "__main__":
    found = search()
    print(f"random search: {len(found)} even polynomials beta (degree <= 10) whose largest zero rho0 of D in (0,1] has "
          f"s2/s1 in (0.72, 0.9)")
    found.sort(key=lambda z: -z[1])
    for rho0, r, b in found[:2]:
        gamma = (1.5 * r - 1) / (1 - r)
        print(f"\nbeta coefficients (y^2..y^10) = {np.array2string(b, precision=5)}; rho0 = {rho0:.6f}; s2/s1 = {r:.5f}; "
              f"gamma = {gamma:.4f}")
        yy = np.linspace(rho0, 1, 1501)
        for g, label in ((gamma, "correct gamma"), (gamma + 0.5, "control gamma+0.5"), (max(gamma - 0.5, 0.05), "control gamma-0.5")):
            prev, line = None, []
            for N in (6, 10, 14, 18, 22, 26, 30):
                p, res = solve_constrained(b, rho0, g, N)
                a = alpha_t(yy, p, rho0, g)
                d = np.max(np.abs(a - prev)) / np.max(np.abs(a)) if prev is not None else np.nan
                line.append(f"N={N}: res {res:.1e}, change {d:.1e}, max|a| {np.max(np.abs(a)):.2e}")
                prev = a
            print(f"   {label}: " + "; ".join(line))
        p, res = solve_constrained(b, rho0, gamma, 30)
        a = alpha_t(yy, p, rho0, gamma)
        print(f"   candidate (N=30): sign changes of alpha_t on (rho0,1]: {int(np.sum(np.diff(np.sign(a[1:])) != 0))}; "
              f"max|alpha_t| = {np.max(np.abs(a)):.3e}")
        out = [corr(b, p, rho0, gamma, rho) for rho in np.linspace(rho0 + 0.005, 1.0, 25)]
        print("   independent quadrature: max |corr(alpha(rho X), beta(rho X))| over 25 rho in (rho0,1]: "
              f"{max(abs(z[1]) for z in out):.2e}; max |Cov| = {max(abs(z[0]) for z in out):.2e}")
        np.savetxt(f"zonal_candidate_rho0_{rho0:.4f}.txt", np.concatenate([[rho0, gamma], b, p]),
                   header="rho0, gamma, beta coefficients (y^2..y^10), Chebyshev coefficients of p on [rho0,1]")
