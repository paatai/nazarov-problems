"""Convex-optimisation evidence (not proof) for the cited and proved inequalities.

(a) Ingham's L^1 bound at the critical length: min int_I |f| subject to a_{lam0} = 1 should be >= 1/2.
(b) Protected run: upper bounds for inf_a int_I|f| / sum_{Gamma} |a|/R by phase alternation
    (fix phases b, minimise int_I|f| s.t. Re sum_Gamma conj(b) a / R = 1, reset b = sgn a).
Quadrature: Gauss-Legendre on I = [-1/2, 1/2] with many more nodes than the bandwidth.
Run:  nice -n 10 timeout 600 python3 check_ratios.py
"""
import numpy as np
import cvxpy as cp

rng = np.random.default_rng(3)


def quad(nq):
    x, w = np.polynomial.legendre.leggauss(nq)
    return x / 2, w / 2


def design(lams, nq):
    t, w = quad(nq)
    return np.exp(2j * np.pi * np.outer(t, lams)), w


def l1_min_coeff(lams, i0, nq):
    E, w = design(lams, nq)
    a = cp.Variable(len(lams), complex=True)
    prob = cp.Problem(cp.Minimize(w @ cp.abs(E @ a)), [a[i0] == 1])
    prob.solve(solver=cp.CLARABEL)
    return prob.value


def run_ratio(lams, run_idx, nq, iters=6):
    E, w = design(lams, nq)
    R = np.arange(1, len(lams) + 1)
    b = np.exp(2j * np.pi * rng.random(len(run_idx)))
    best = np.inf
    for _ in range(iters):
        a = cp.Variable(len(lams), complex=True)
        lin = cp.real(cp.sum(cp.multiply(np.conj(b) / R[run_idx], a[run_idx])))
        prob = cp.Problem(cp.Minimize(w @ cp.abs(E @ a)), [lin == 1])
        prob.solve(solver=cp.CLARABEL)
        av = a.value
        WG = np.sum(np.abs(av[run_idx]) / R[run_idx])
        best = min(best, prob.value / WG)
        nz = np.abs(av[run_idx]) > 1e-12
        b = np.where(nz, av[run_idx] / np.maximum(np.abs(av[run_idx]), 1e-300), b)
    return best


if __name__ == "__main__":
    print("(a) Ingham L^1 bound: min int|f| with a_{lam0}=1 (cited value: >= 1/2)")
    for M in [8, 16, 32]:
        for theta in [0.5, 0.05]:
            lams = np.concatenate([np.arange(M), M - 1 + 1 + theta + np.arange(M)])
            nq = int(8 * lams.max()) + 400
            vals = [l1_min_coeff(lams, i0, nq) for i0 in (0, M - 1, M, 2 * M - 1)]
            print(f"  two blocks M={M:3d} theta={theta:4.2f}: " + " ".join(f"{v:.4f}" for v in vals))
    print("(b) protected run: phase-alternation upper bounds for inf int|f| / W_Gamma")
    for M in [8, 16, 32, 48]:
        for theta in [0.5, 0.1]:
            low = -1 - np.arange(M)[::-1] * 1.0 - 0.3          # M points below the run
            run = np.arange(M) * 1.0                           # the protected run
            high = M - 1 + 1 + theta + np.arange(M)            # M points above
            lams = np.concatenate([low, run, high])
            nq = int(8 * (lams.max() - lams.min())) + 400
            ridx = np.arange(M, 2 * M)
            v_mid = run_ratio(lams, ridx, nq)
            lams2 = np.concatenate([run, high])
            v_bot = run_ratio(lams2, np.arange(M), nq)
            print(f"  M={M:3d} theta={theta:4.2f}: run in the middle {v_mid:.4f}, run at the bottom {v_bot:.4f}")
