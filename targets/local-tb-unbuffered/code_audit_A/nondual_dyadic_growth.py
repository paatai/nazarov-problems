"""Curated by Paata Ivanisvili

Numerical evidence (not a proof): for p < 2 the perfect dyadic local Tb theorem is FALSE if the testing conditions
1_Q T b_Q in L^{q'} are weakened to 1_Q T b_Q in L^p (same exponent as b_Q), even for symmetric operators.

Model.  T symmetric, K(x,y) = k_I/|I| for x, y in different halves of I, |k_I| <= 1, finite depth.  For a dyadic J let
    G_J(M,X) = inf { avg_J |f|^p + avg_J |X + T_J f|^p :  avg_J f = M },      T_J = 1_J T 1_J.
Testing with b_J, T b_J in L^p, constant A0, for all J   <=>   G_J(1,0) <= A0^p for all J.
Rules.  k_I = 0:  G_J(M,X) = inf_{sum th_i M_i = M} sum th_i G_i(M_i,X).   Equal halves, k_I = k:  G_J(M,X) <= G(M, X + kM/2)  (drift).
Majorants.  G_J(M,X) <= A|M|^p + B|X + cM|^p.   Drift changes c only.  Put w = B^{-1/(p-1)}, L = B|c|^p.  Testing: A + L <= A0^p.
If A <= 2 and c is large, then f with M = 1, X = -c gives T_J f = c + O(1) in L^p with ||f||_p <= 2^{1/p}:  ||T_J|| >= c/4.
Steps, for L in a fixed range [L_min, L_max]:
  (N) mix two copies with c(1+g), c(1-g):  A and w grow, d log w / d log A close to (p-1)^{-3} > 1  if p < 2 ( = 1 if p = 2);
  (M) mix two elements with the same c:     A and w are averaged arithmetically (up to a small slack).
(N) up to A = rho, then (M) with elements of small A, and so on: w is unbounded while A <= rho, L <= L_max.
"""
import numpy as np
from scipy.optimize import minimize_scalar

def mixed_cost(children, th, p):
    (A1, B1, c1), (A2, B2, c2) = children; t1, t2 = th
    def val(M, X):
        g = lambda h: (t1 * (A1 * abs(M + t2 * h) ** p + B1 * abs(X + c1 * (M + t2 * h)) ** p)
                       + t2 * (A2 * abs(M - t1 * h) ** p + B2 * abs(X + c2 * (M - t1 * h)) ** p))
        s = abs(M) + abs(X) / max(abs(c1), abs(c2))
        return min(minimize_scalar(g, bracket=(-s, 1.1 * s), method="brent", options=dict(xtol=1e-11)).fun, g(0.0))
    return val

def needed_B(val, p, c, A, nd=160):
    """smallest B with val(M,X) <= A|M|^p + B|X+cM|^p on a logarithmic grid of directions"""
    B = val(0.0, 1.0)
    for y in np.logspace(-6, 6, nd):
        for s in (1, -1):
            B = max(B, (val(1.0, s * y * c - c) - A) / (y * c) ** p)
    return B

def step_N(p, L, g, slack=0.1):
    v = mixed_cost([(1.0, L, 1 + g), (1.0, L, 1 - g)], (.5, .5), p)
    r = minimize_scalar(lambda c: v(1.0, -c), bracket=(.9, 1.1), method="brent")
    A = r.fun * (1 + slack * g * g)
    B = needed_B(v, p, r.x, A)
    return np.log(A), -np.log(B / L) / (p - 1)

def step_M(p, L, A2, ratio=4.0, delta=.01, th=(2 / 3, 1 / 3)):
    B1, B2 = L, L * ratio ** (-(p - 1))
    w = th[0] * B1 ** (-1 / (p - 1)) + th[1] * B2 ** (-1 / (p - 1)); Bbar = w ** (-(p - 1))
    v = mixed_cost([(1.0, B1, 1.0), (A2, B2, 1.0)], th, p)
    av = th[0] + th[1] * A2; lo, hi = .98, 1.5 * av
    for _ in range(22):
        m = .5 * (lo + hi)
        if needed_B(v, p, 1.0, m, nd=80) <= Bbar * (1 + delta): hi = m
        else: lo = m
    return hi / av - 1

def growth(ratio, rho, delta, eA, p, J=200, iters=20000):
    f = 2 ** (1 / ratio); tau = ((1 + delta) ** (1 / (p - 1)) - .5) / 1.5
    A = np.full(J + 2, np.inf); A[0] = 1.0; log = {}
    for it in range(1, iters + 1):
        B = A.copy()
        up = A[:-1] * f; up[up > rho] = np.inf; B[1:] = np.minimum(B[1:], up)
        mx = ((1 - tau) * A[:-2] + tau * A[2:]) * (1 + eA); mx[mx > rho] = np.inf
        B[1:-1] = np.minimum(B[1:-1], mx)
        A = B; top = int(np.max(np.nonzero(np.isfinite(A))[0]))
        if it in (10, 100, 1000, iters) or top == J + 1: log[it] = top
        if top == J + 1: break
    return log

if __name__ == "__main__":
    p, L = 1.5, 500.0
    rs = []
    for g in (.05, .1, .2):
        dA, dw = step_N(p, L, g); rs.append(dw / dA)
        print(f"(N) p={p} L={L:.0f} g={g}: d log A={dA:.5f}, d log w={dw:.5f}, ratio={dw/dA:.2f}   [limit (p-1)^-3={(p-1)**-3:.1f}]")
    for A2 in (1.0, 1.1, 1.5):
        print(f"(M) p={p} L={L:.0f} children A=(1,{A2}), w ratio 4: A_J/average - 1 = {step_M(p, L, A2):.1e}  (slack in B: 1%)")
    print("(growth) level j means w = 2^j; A <= 2; highest level reached after n rounds:")
    print("   p=1.5, measured ratio, slacks 1% in B and 1e-4 in A:", growth(min(rs), 2.0, .01, 1e-4, 1.5))
    print("   same with ratio 1 (the dual case p=2):              ", growth(1.0, 2.0, .01, 1e-4, 1.5))
