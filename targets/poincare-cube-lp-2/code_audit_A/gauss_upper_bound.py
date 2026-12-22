# Curated by Paata Ivanisvili
"""Audit numerics (evidence only): the upper bound for T_p from odd functions of one Gaussian variable, against the lower bound of Theorem 3.

By the central limit theorem T_p <= lambda_p := inf E|h'(G)|^p/E|h(G)|^p over odd h.  A minimizer solves
(|h'|^{p-1} w)' = -lambda |h|^{p-1} w on (0,infinity), w = exp(-x^2/2), h(0) = 0.  For v = h/h' this is
    v' = 1 + (lambda v^p - x v)/(p-1),  v(0) = 0,  lambda v^{p-1} ~ x at infinity.
Integration from the right (stable direction): W = lambda v^{p-1} satisfies W' = W(W-x) + (p-1) W/v, W(X) = X+1/X.  lambda_p is the value
for which v vanishes exactly at x = 0.
usage: python3 gauss_upper_bound.py
"""
import math
from scipy.integrate import solve_ivp


def end(lam, p, X=9.0):
    """v(0) if v > 0 on (0,X), and minus the zero of v otherwise"""
    r = 1 / (p - 1)
    f = lambda x, W: [W[0] * (W[0] - x) + (p - 1) * W[0] * math.exp(-r * math.log(W[0] / lam))]
    e = lambda x, W: W[0] - lam                                  # v = 1
    e.terminal = True
    s = solve_ivp(f, (X, 0), [X + 1 / X], events=(e,), method="LSODA", rtol=1e-10, atol=1e-12)
    if not len(s.t_events[0]):
        return math.exp(r * math.log(s.y[0, -1] / lam))
    x0 = s.t_events[0][0]
    g = lambda x, v: [1 + (lam * max(v[0], 0.0) ** p - x * v[0]) / (p - 1)]
    z = lambda x, v: v[0]
    z.terminal = True
    s = solve_ivp(g, (x0, 0), [1.0], events=(z,), method="LSODA", rtol=1e-10, atol=1e-12)
    return -s.t_events[0][0] if len(s.t_events[0]) else s.y[0, -1]


for p in (1.01, 1.02, 1.05, 1.08, 1.1, 1.1122, 1.1156, 8 / 7, 1.2, 1.3, 4 / 3):
    a, b = 0.5, 2.0                                              # end(a) > 0 > end(b)
    for _ in range(40):
        m = (a + b) / 2
        if end(m, p) > 0:
            a = m
        else:
            b = m
    print("p = %.4f: lower bound of Theorem 3: %.4f; Gaussian upper bound for T_p: min(1, %.4f)"
          % (p, (2 / math.pi) ** (max(4 - 3 * p, 0) / 2), b), flush=True)
