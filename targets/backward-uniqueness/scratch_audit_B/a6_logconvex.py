"""Lemma 5.3' (frequency function / log-convexity), finite-dimensional sanity checks (evidence only; the lemma is
dimension-free, so a finite-dim counterexample to any inequality in the chain would be fatal).
System: A e' = -(I - P(t)) e,  A = diag(alpha_n) > 0 with tiny eigenvalues (stiff), P(t) self-adjoint, ||P|| <= gamma < 1.
Checks along trajectories:
  (i)   E' = -2D,  D' = -<P'e,e> - 2<Ae',e'>   (finite differences)
  (ii)  N = D/E satisfies N(t) <= N(t0) exp( int ||P'|| / (1-gamma) )
  (iii) log E(t) >= log E(t0) - 2 N_* (t - t0)
Then the same with NON-symmetric P (the lemma does not apply): report whether the N-bound (ii) fails."""
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(11)
n = 40
alpha = np.exp(-np.linspace(0, 12, n))      # spectrum from 1 down to 6e-6
gam = 0.5


def make_P(sym):
    B = [rng.standard_normal((n, n)) for _ in range(3)]
    if sym:
        B = [b + b.T for b in B]
    norms = [np.linalg.norm(b, 2) for b in B]
    B = [b / nb for b, nb in zip(B, norms)]
    om = rng.uniform(0.5, 3, 3)

    def P(t):
        M = sum(np.cos(om[k] * t + k) * B[k] for k in range(3)) / 3
        return gam * M

    def dP(t):
        return gam * sum(-om[k] * np.sin(om[k] * t + k) * B[k] for k in range(3)) / 3
    return P, dP


def run(sym, T=3.0):
    P, dP = make_P(sym)
    rhs = lambda t, e: -(e - P(t) @ e) / alpha
    jac = lambda t, e: -(np.eye(n) - P(t)) / alpha[:, None]
    e0 = rng.standard_normal(n)
    ts = np.linspace(0, T, 3001)
    sol = solve_ivp(rhs, (0, T), e0, method='Radau', t_eval=ts, jac=jac, rtol=1e-10, atol=1e-14)
    E = np.array([np.dot(alpha * e, e) for e in sol.y.T])
    D = np.array([np.dot(e - P(t) @ e, e) for t, e in zip(ts, sol.y.T)])
    N = D / E
    nPp = np.array([np.linalg.norm(dP(t), 2) for t in ts])
    intPp = np.concatenate([[0], np.cumsum(0.5 * (nPp[1:] + nPp[:-1]) * np.diff(ts))])
    boundN = N[0] * np.exp(intPp / (1 - gam))
    # (i) FD checks of E' and D'
    dt = ts[1] - ts[0]
    Ep = np.gradient(E, dt)
    Dp = np.gradient(D, dt)
    Dp_formula = []
    for t, e in zip(ts, sol.y.T):
        ep = rhs(t, e)
        Dp_formula.append(-np.dot(dP(t) @ e, e) - 2 * np.dot(alpha * ep, ep))
    Dp_formula = np.array(Dp_formula)
    sl = slice(50, -50)
    errE = np.max(np.abs(Ep + 2 * D)[sl] / np.abs(D[sl]))
    errD = np.max(np.abs(Dp - Dp_formula)[sl] / (np.abs(Dp_formula[sl]) + 1e-30))
    viol = np.max(N / boundN)
    return errE, errD, viol, N[0], N.max()


for sym in [True, False]:
    out = [run(sym) for _ in range(6)]
    if sym:
        print("symmetric P:   max rel FD error E'=-2D: %.1e ; D' formula: %.1e ; max N/N-bound = %.4f (must be <= 1)"
              % (max(o[0] for o in out), max(o[1] for o in out), max(o[2] for o in out)))
    else:
        print("NON-symmetric P (lemma not applicable): max N/N-bound = %.4f ; N(0) -> max N: %s"
              % (max(o[2] for o in out), [(round(o[3], 2), round(o[4], 2)) for o in out[:3]]))
