"""R4 evidence: the reduced ODE (delta + 1/2)_k [w] = (1/2)_k w^(2k+1), w = u/R, delta = -d/dtau, tau = -log s^2.

The equilibrium w = 1 (tau -> infinity <=> s -> 0) has a one-dimensional stable manifold, which should coincide with the
explicit family w_beta(tau) = (1 + beta e^{-tau})^{-1/2} (beta = b R^2; the ellipsoids, and their analytic continuations).

  (a) k = 2 (n = 6): shooting.  For fixed w(0) = (1+beta)^{-1/2} find w'(0) by bisection on the escape direction;
      compare with the explicit value w_beta'(0) = (beta/2) (1+beta)^{-3/2}.
  (b) k = 2, 3, 4: start at X_0 + eps v_s (v_s the stable eigenvector, eigenvalue -1), integrate backward in tau
      (forward in s), and measure the distance of the orbit to the explicit curve {(w_beta, w_beta', ...)}.
"""
import numpy as np
from math import comb
from scipy.integrate import solve_ivp
from numpy.polynomial import polynomial as Pl


def rhs_factory(k):
    # (delta + 1/2)_k w = prod_{i=1}^k (delta + i - 1/2) w, delta = -D  =>  prod_{i} (-(D - (i - 1/2))) w
    #   = (-1)^k prod (D - (i-1/2)) w.  Write prod_{i=1}^k (x - (i - 1/2)) = sum c_j x^j (c_k = 1).
    c = np.array([1.0])
    for i in range(1, k + 1):
        c = Pl.polymul(c, [-(i - 0.5), 1.0])
    poch = np.prod([i - 0.5 for i in range(1, k + 1)])  # (1/2)_k

    def rhs(t, X):
        # X = (w, w', ..., w^{(k-1)}); (-1)^k sum_j c_j w^{(j)} = poch w^{2k+1}
        w = X[0]
        top = ((-1) ** k * poch * w ** (2 * k + 1) - sum(c[j] * X[j] for j in range(k))) / c[k]
        return np.concatenate([X[1:], [top]])

    return rhs, c, poch


def explicit(beta, tau, k):
    """w_beta and its tau-derivatives up to order k-1, by finite symbolic recursion (exact formula via sympy-free series)."""
    import sympy as sp
    T, Bt = sp.symbols('T Bt')
    w = (1 + Bt * sp.exp(-T)) ** sp.Rational(-1, 2)
    out = []
    for j in range(k):
        out.append(float(w.subs({T: tau, Bt: beta})))
        w = sp.diff(w, T)
    return np.array(out)


print("(a) k = 2 (n = 6): shooting for the stable manifold")
rhs, c, poch = rhs_factory(2)


def escape(w0, w1, T=40.0):
    hi_thr, lo_thr = max(w0, 1.0) + 0.5, min(w0, 1.0) / 2

    def ev_hi(t, X):
        return X[0] - hi_thr
    ev_hi.terminal = True

    def ev_lo(t, X):
        return X[0] - lo_thr
    ev_lo.terminal = True
    sol = solve_ivp(rhs, [0, T], [w0, w1], events=[ev_hi, ev_lo], rtol=1e-12, atol=1e-14)
    if sol.t_events[0].size:
        return +1
    if sol.t_events[1].size:
        return -1
    return 0


for beta in [-0.6, -0.3, 0.4, 1.5, 4.0]:
    w0 = (1 + beta) ** -0.5
    lo, hi = -5.0, 5.0
    assert escape(w0, lo) == -1 and escape(w0, hi) == +1
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        e = escape(w0, mid)
        if e == +1:
            hi = mid
        elif e == -1:
            lo = mid
        else:
            lo = hi = mid
            break
    pred = 0.5 * beta * (1 + beta) ** -1.5
    print(f"   beta = {beta:5.2f}: w(0) = {w0:.6f}, shooting w'(0) = {0.5*(lo+hi):.10f}, explicit = {pred:.10f}, "
          f"diff = {abs(0.5*(lo+hi)-pred):.1e}")

print("(b) backward integration of the stable manifold vs the explicit family")
for k in [2, 3, 4]:
    rhs, c, poch = rhs_factory(k)
    # stable eigenvector for lambda = -1 of the companion system: (1, -1, 1, ...)
    vs = np.array([(-1.0) ** j for j in range(k)])
    for sgn in [+1, -1]:
        eps = 1e-7
        X0 = np.zeros(k)
        X0[0] = 1.0
        X0 = X0 + sgn * eps * vs
        # backward in tau: from tau_0 down to tau_0 - L
        # w_beta at tau_0: 1 - beta e^{-tau0}/2 + ...  so beta e^{-tau0} ~ -2 sgn eps;  choose tau0 = 0 bookkeeping
        sol = solve_ivp(rhs, [0, -14.0], X0, rtol=1e-12, atol=1e-15, dense_output=True)
        tau_end = sol.t[-1]
        Xe = sol.y[:, -1]
        # fit beta' at tau_end from w (w = (1+q)^{-1/2}, q = beta e^{-tau}) and compare all derivatives
        q = Xe[0] ** -2 - 1
        beta_eff = q * np.exp(tau_end)
        Ex = explicit(beta_eff, tau_end, k)
        err = np.abs(Ex - Xe).max()
        print(f"   k = {k}, side {sgn:+d}: orbit reaches w = {Xe[0]:.6f} (q = beta e^-tau = {q:.4f}); "
              f"max |X - X_explicit(beta fitted from w)| = {err:.2e}")
