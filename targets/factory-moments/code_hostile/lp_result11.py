"""Hostile audit, numerical check N2 (evidence only).

HNP Result 11 (= Lorentz 1963, Thm 3) is used in Proposition C with Omega(h) = M 2^{-i alpha} (1+h), i.e. in the
constant-bound form: P Bernstein-positive of degree m, 0 <= P <= 1 on [0,1]  =>  |P''(x)| <= K Delta_m(x)^{-2}.
HNP themselves use Result 11 only with power functions Omega(t) = t^j, so the constant form is tested here.

LP: maximize +-P''(x0) over a_k >= 0 with sum_k a_k p_{m,k}(y) <= 1 on a fine grid (a relaxation of P <= 1).
Report R(m, x0) = max |P''(x0)| * Delta_m(x0)^2. Boundedness in m supports the cited inequality.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.special import gammaln


def bern_matrix(m, y):
    k = np.arange(m + 1)
    lc = gammaln(m + 1) - gammaln(k + 1) - gammaln(m - k + 1)
    with np.errstate(divide="ignore"):
        ly = np.log(y)[:, None]
        l1y = np.log1p(-y)[:, None]
    A = lc[None, :] + k[None, :] * ly + (m - k)[None, :] * l1y
    A = np.where(np.isnan(A), -np.inf, A)
    out = np.exp(A)
    out[y == 0, :] = 0.0
    out[y == 0, 0] = 1.0
    out[y == 1, :] = 0.0
    out[y == 1, m] = 1.0
    return out


def second_derivs(m, x0):
    """p''_{m,k}(x0) for all k, via the degree-(m-2) second-difference formula (exact, any x0 in [0,1])."""
    if m < 2:
        return np.zeros(m + 1)
    b = bern_matrix(m - 2, np.array([x0]))[0]  # p_{m-2,j}(x0)
    d = np.zeros(m + 1)
    # P'' = m(m-1) sum_j (a_{j+2} - 2 a_{j+1} + a_j) p_{m-2,j}
    for j in range(m - 1):
        d[j + 2] += b[j]
        d[j + 1] -= 2 * b[j]
        d[j] += b[j]
    return m * (m - 1) * d


def delta(m, x):
    return max(np.sqrt(x * (1 - x) / m), 1.0 / m)


def run():
    print("N2: LP test of Result 11, constant Omega. R = max|P''(x0)| * Delta_m(x0)^2")
    for m in [8, 16, 32, 64, 128, 256]:
        # grid: dense near endpoints (Delta_m ~ 1/m there) and uniform inside
        t = np.linspace(0, 1, 6 * m + 1)
        y = np.unique(np.concatenate([t, 0.5 - 0.5 * np.cos(np.pi * np.linspace(0, 1, 8 * m + 1))]))
        A = bern_matrix(m, y)
        row = []
        for x0 in [0.5, 0.25, 0.1, 1.0 / m, 0.0]:
            d2 = second_derivs(m, x0)
            best = 0.0
            for sgn in [1, -1]:
                res = linprog(-sgn * d2, A_ub=A, b_ub=np.ones(len(y)), bounds=[(0, None)] * (m + 1), method="highs")
                if res.status == 0:
                    best = max(best, -res.fun)
            row.append(best * delta(m, x0) ** 2)
        print(f"  m={m:4d}  x0=1/2: {row[0]:.4f}  1/4: {row[1]:.4f}  1/10: {row[2]:.4f}  1/m: {row[3]:.4f}  0: {row[4]:.4f}")


if __name__ == "__main__":
    run()
