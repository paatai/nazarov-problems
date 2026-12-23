# Checks for optional.diff (Section "The remaining case").
# Usage: nice -n 10 python3 check_optional.py > check_optional.txt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize

print("1. Energy of the function v of the remark: direct integration and M^2/4 - a(M-a) log 2; e^2/4 = %.6f" % (np.e**2/4))
for a in (0.01, 0.125, np.e/4):
    M = brentq(lambda M: M*(1 - np.log(M)) - 2*a*np.log(2), 1.0001, np.e)
    s = np.sqrt(M)

    def b(r):
        if r <= .5: return 0.0
        if r <= 1: return a*np.log(2*r)
        if r <= s: return a*np.log(2) + M*np.log(r)
        return r*r/2

    def db(r):
        return 0.0 if r <= .5 else a/r if r <= 1 else M/r if r <= s else r
    P = [0, .5, 1, s]
    E1 = sum(quad(lambda r: (db(r) - r)**2*r, u, v)[0] for u, v in zip(P[:-1], P[1:]))
    E2 = sum(quad(lambda r: abs(b(r) - r*r/2)*r, u, v)[0] for u, v in zip(P[:-1], P[1:]))
    mx = max(b(r) - r*r/2 for r in np.linspace(0, 2, 4001))
    print("   a=%.3f M=%.5f: %.6f %.6f, max of v: %.1e, jump of b at sqrt M: %.1e" %
          (a, M, E1 + 4*E2, M*M/4 - a*(M - a)*np.log(2), mx, a*np.log(2) + M*np.log(s) - M/2))

print("   for a=e/4: M = e/2 = %.5f, energy (e^2/16)(1-log 2) = %.6f" % (np.e/2, np.e**2/16*(1 - np.log(2))))
print("2. Radial minimum problem for I_h(c), c = (1-kappa) c_*, by a discretized quadratic program")


def solve(hfun, kappa, start, n=114, Rm=1.9):
    r = np.linspace(0, Rm, n + 1)
    mid = 0.5*(r[1:] + r[:-1])
    dr = Rm/n
    # charges q_i >= 0 on the circles r_i, i=0..n (r_0 replaced by the first midpoint); m(mid_j) = sum_{i<=j} q_i
    A = np.tril(np.ones((n, n + 1)))[:, :n + 1]
    A = np.array([[1.0 if i <= j else 0.0 for i in range(n + 1)] for j in range(n)])
    w = dr/mid
    H = 2*A.T @ (w[:, None]*A)
    const = -Rm**4/4
    hv = hfun(r)
    cs = 2*quad(lambda t: -hfun(np.array([t]))[0]*t, 0, Rm, limit=200)[0]
    # b(r_k) = Rm^2/2 - sum_{j>=k} w_j m_j <= r_k^2/2
    B = np.array([[w[k:][A[k:, i] > 0].sum() for i in range(n + 1)] for k in range(n)])
    rhs = Rm**2/2 - r[:-1]**2/2
    f = lambda q: 0.5*q @ H @ q + const
    g = lambda q: H @ q
    cons = [{"type": "eq", "fun": lambda q: q.sum() - Rm**2, "jac": lambda q: np.ones(n + 1)},
            {"type": "ineq", "fun": lambda q: B @ q - rhs, "jac": lambda q: B},
            {"type": "ineq", "fun": lambda q: hv @ q + kappa*cs, "jac": lambda q: hv}]
    q0 = np.zeros(n + 1)
    m = np.interp(r, *start)
    m = np.where(r**2 > start[1][-1], r**2, m)
    q0[0] = m[0]
    q0[1:] = np.maximum(np.diff(m), 0)
    q0 *= Rm**2/q0.sum()
    res = minimize(f, q0, jac=g, constraints=cons, bounds=[(0, None)]*(n + 1), method="SLSQP", options={"maxiter": 500, "ftol": 1e-10})
    return res.fun, res.success, cs


h1 = lambda r: np.where(r < 1, -(1 - np.minimum(r, 1)**2)**3, 0.0)
h2 = lambda r: np.where(r < 1, -(1 - 4*r**2)**2*(1 - np.minimum(r, 1)**2)**3, 0.0)
z = 1e-9
s1 = ([0, 1 - z, 1, 1.9], [0, 0, np.e, np.e])
s2 = ([0, .5 - z, .5, 1 - z, 1, 1.9], [0, 0, np.e/4, np.e/4, np.e/2, np.e/2])
for name, hf, st in (("disc", h1, s1), ("disc without the circle |x|=1/2", h2, s2)):
    out = []
    for kap in (0.5, 0.2, 0.05, 0.01, 0.001, 1e-4, 0.0):
        v, ok, cs = solve(hf, kap, st)
        out.append("%.4f%s" % (v, "" if ok else "(?)"))
    print("   G = %s: kappa = .5, .2, .05, .01, .001, .0001, 0: %s" % (name, "  ".join(out)))
