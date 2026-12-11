"""Sanity check (numerical evidence only) for R3/R6: compute the unique k-reflectionless periodic
discrete configuration with given weights (Corollary periodic / Theorem discreteunique of the paper),
and report the gap ratios gamma_s/mu_s.  Phi_1 by a direct sum plus Euler-Maclaurin tail."""
import sys
import numpy as np
from scipy.optimize import fsolve

def phi1(y, beta, N=60):
    y = np.mod(y, 1.0)
    out = np.zeros_like(y)
    m = (y > 0) & (y < 1)
    yy = y[m]
    n = np.arange(N)[:, None]
    s = ((yy + n) ** (-beta) - (1 - yy + n) ** (-beta)).sum(0)
    a, b = yy + N, 1 - yy + N
    # Euler-Maclaurin tail: sum_{n>=N} f(n), f(n) = (y+n)^-b - (1-y+n)^-b
    integral = -(a ** (1 - beta) - b ** (1 - beta)) / (1 - beta)
    f0 = a ** (-beta) - b ** (-beta)
    f1 = -beta * (a ** (-beta - 1) - b ** (-beta - 1))
    f3 = -beta * (beta + 1) * (beta + 2) * (a ** (-beta - 3) - b ** (-beta - 3))
    s += integral + f0 / 2 - f1 / 12 + f3 / 720
    out[m] = s
    return out

def fields(q, c, beta):
    D = q[:, None] - q[None, :]
    P = phi1(D.ravel(), beta).reshape(D.shape)
    np.fill_diagonal(P, 0.0)
    return P @ c

def solve(c, beta):
    c = np.asarray(c, float)
    n = len(c)
    mu = (c + np.roll(c, -1)) / 2
    g0 = mu / mu.sum()
    q0 = np.concatenate([[0.0], np.cumsum(g0)[:-1]])
    def F(x):
        q = np.concatenate([[0.0], x])
        return fields(q, c, beta)[1:]
    x = fsolve(F, q0[1:], xtol=1e-13, maxfev=20000)
    q = np.concatenate([[0.0], x])
    res = np.abs(fields(q, c, beta)).max()
    gam = np.diff(np.concatenate([q, [1.0]]))
    return q, gam, mu / c.sum(), res

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for beta in [0.3, 0.5, 0.8]:
        worst_medium_min = 0
        for trial in range(60):
            n = rng.integers(3, 14)
            k = np.ones(n, int)
            nheavy = rng.integers(0, 3)
            for _ in range(nheavy):
                k[rng.integers(n)] = rng.integers(2, 8)
            K = k.sum()
            c = k / K
            q, gam, muh, res = solve(c, beta)
            if res > 1e-8 or np.any(gam <= 0):
                print("nonconverged", beta, k, res); continue
            ratio = gam / muh
            s = int(np.argmin(ratio))
            med = (k[s] == 1) and (k[(s + 1) % n] == 1)
            if med:
                worst_medium_min += 1
                print(f"beta={beta} k={k.tolist()} MIN AT MEDIUM GAP: lambda={ratio[s]:.6f} 1/(1+m)={1/(1+1/K):.4f}")
        print(f"beta={beta}: trials with min ratio at a medium-medium gap: {worst_medium_min}")
    # a few explicit examples
    for beta in [0.5]:
        for k in [[3, 1, 1, 1, 1], [5, 1, 1, 1, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1]]:
            k = np.array(k); c = k / k.sum()
            q, gam, muh, res = solve(c, beta)
            print(beta, k.tolist(), "res=%.1e" % res, "ratios=", np.round(gam / muh, 5).tolist())
