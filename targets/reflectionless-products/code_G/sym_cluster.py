"""Symmetric self-similar clusters at 0 (evidence only).

nu = sum_{j in Z} lambda^{j kappa} sum_i w_i (delta_{theta_i lambda^j} + delta_{-theta_i lambda^j}),
theta_0 = 1 < theta_1 < ... < lambda, w_0 = 1.
By symmetry the normalised field is odd and W(lambda t) = lambda^{kappa-beta} W(t) exactly, so
W = 0 at all atoms iff W(theta_i) = 0 for all i. (H1) fails at 0 iff kappa <= beta/2.
Question: can a zero (kappa, w) have kappa <= beta/2 ?  (Such a zero would be a candidate for a
k-reflectionless measure without (H1); its reflectionless property would still need a proof, see
constructor_G.md, section 9. Part (2) below did not converge; two_atom.py replaces it.)
Double precision; the index range is truncated where the summands drop below 1e-18 (geometric decay
in both directions); for q >> t the pair k(t-q)+k(t+q) is evaluated by a stable expansion.
"""
import numpy as np
from scipy.optimize import brentq, fsolve

def pair(t, q, beta):
    """k(t-q) + k(t+q) for q > 0, t > 0, with k(0) = 0; stable for q >> t."""
    out = np.empty_like(q)
    small = q < 50 * t
    a = t - q[small]
    b = t + q[small]
    ka = np.where(a != 0, np.sign(a) * np.abs(a) ** (-beta), 0.0)
    out[small] = ka + b ** (-beta)
    qb = q[~small]
    x = t / qb  # (q+t)^-b - (q-t)^-b = q^-b [(1+x)^-b - (1-x)^-b]
    out[~small] = qb ** (-beta) * (np.expm1(-beta * np.log1p(x)) - np.expm1(-beta * np.log1p(-x)))
    return out

def field(t, lam, kap, beta, thetas, ws):
    L = np.log(lam)
    jneg = int(np.ceil(42.0 / (kap * L))) + 2           # lam^{-j kap} < 1e-18
    jpos = int(np.ceil(42.0 / ((1 + beta - kap) * L))) + 2  # lam^{j(kap-1-beta)} < 1e-18
    js = np.arange(-jneg, jpos + 1).astype(float)
    tot = 0.0
    for th, w in zip(thetas, ws):
        q = th * np.exp(js * L)
        wt = w * np.exp(kap * js * L)
        tot += np.sum(wt * pair(t, q, beta))
    return tot

def one_atom_roots(lam, beta, n=80):
    f = lambda kap: field(1.0, lam, kap, beta, [1.0], [1.0])
    ks = np.linspace(0.01, 1 + beta - 0.01, n)
    vals = np.array([f(x) for x in ks])
    roots = [brentq(f, ks[i], ks[i + 1], xtol=1e-13) for i in range(n - 1) if vals[i] * vals[i + 1] < 0]
    return roots, vals

if __name__ == "__main__":
    print("(1) one atom per scale period: zeros kappa* of W(1) on (0.01, 1+beta-0.01)")
    for beta in [0.1, 0.3, 0.5, 0.8, 0.95]:
        for lam in [1.1, 1.5, 2.0, 5.0, 30.0, 1e3, 1e6]:
            roots, vals = one_atom_roots(lam, beta)
            mono = bool(np.all(np.diff(vals) < 0))
            print(f"beta={beta} lam={lam:g}: kappa*={['%.6f' % r for r in roots]}  "
                  f"W(1) decreasing on grid: {mono}  min over kappa<=beta/2 of W(1): "
                  f"{min(field(1.0, lam, x, beta, [1.0], [1.0]) for x in np.linspace(0.01, beta/2, 20)):.4e}")
    print()
    print("(2) two atoms per period: atoms 1, theta (weights 1, w); solve W(1)=W(theta)=0 for (kappa, log w)")
    for beta in [0.3, 0.5, 0.8]:
        for lam in [2.0, 4.0, 20.0]:
            for th in [1.02, 1.2, 0.5 * (1 + lam), lam / 1.2, lam / 1.02]:
                def F(x):
                    kap, lw = x
                    if not (0.005 < kap < 1 + beta - 0.005):
                        return [1e3, 1e3]
                    w = np.exp(lw)
                    return [field(1.0, lam, kap, beta, [1.0, th], [1.0, w]),
                            field(th, lam, kap, beta, [1.0, th], [1.0, w])]
                sols = []
                for k0 in [0.1, 0.4, 0.8, 1.0, 1.2]:
                    for lw0 in [-6, -2, 0, 2, 6]:
                        if k0 >= 1 + beta:
                            continue
                        sol, info, ier, msg = fsolve(F, [k0, lw0], full_output=True)
                        if ier == 1 and max(abs(np.array(F(sol)))) < 1e-9:
                            sols.append((round(sol[0], 7), round(np.exp(sol[1]), 7)))
                sols = sorted(set(sols))
                print(f"beta={beta} lam={lam:g} theta={th:.4g}: solutions (kappa, w) = {sols}  beta/2={beta/2}")
