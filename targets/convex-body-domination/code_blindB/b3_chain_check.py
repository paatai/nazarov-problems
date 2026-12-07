"""Numerical sanity check (evidence only) of the normalizations used in Section 5 (claim B3).

For step functions f, g on Q (N equal cells, values in R^n) and a random invertible A:
  (P4)   <|Af|> = sqrt(pi/2) * E|gamma| * M*(AK)                       (identity)
  chain  <|Af|> * <|A^{-T} g|> <= (pi/2) (E|gamma|)^2 M*(AK) M(AK) (K.L)
where K = <<f>>, L = <<g>>, AK = <<Af>>, h_{AK}(t) = <|t.Af|>, and the gauge
||t||_{AK} = max{ t.b : h_{AK}(b) <= 1 } is computed by linear programming.
M, M* are estimated by Monte Carlo over the sphere; K.L exactly by sign enumeration.
"""
import itertools
import math

import numpy as np
from scipy.optimize import linprog
from scipy.special import gammaln


def mean_gauss_norm(n):
    return math.sqrt(2.0) * math.exp(gammaln((n + 1) / 2) - gammaln(n / 2))


def support(theta, F):
    return np.abs(F @ theta).mean()


def gauge(theta, F):
    """max theta.b s.t. (1/N) sum_i |b.F_i| <= 1, via variables (b, s), s_i >= |b.F_i|."""
    N, n = F.shape
    c = np.concatenate([-theta, np.zeros(N)])
    A1 = np.hstack([F, -np.eye(N)])
    A2 = np.hstack([-F, -np.eye(N)])
    A3 = np.concatenate([np.zeros(n), np.ones(N) / N])[None, :]
    A_ub = np.vstack([A1, A2, A3])
    b_ub = np.concatenate([np.zeros(2 * N), [1.0]])
    bounds = [(None, None)] * n + [(0, None)] * N
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    return -res.fun


def dot_KL(F, G):
    N = F.shape[0]
    Gram = F @ G.T
    signs = np.array(list(itertools.product([-1.0, 1.0], repeat=N - 1)))
    signs = np.hstack([np.ones((signs.shape[0], 1)), signs])
    return np.abs(signs @ Gram).sum(axis=1).max() / N**2


def main():
    rng = np.random.default_rng(1)
    N, samples = 10, 4000
    for n in (2, 3, 4):
        for trial in range(3):
            F = rng.standard_normal((N, n)) * rng.exponential(1.0, (N, 1))
            G = rng.standard_normal((N, n)) * rng.exponential(1.0, (N, 1))
            A = rng.standard_normal((n, n))
            AF = F @ A.T
            AinvTG = G @ np.linalg.inv(A)
            thetas = rng.standard_normal((samples, n))
            thetas /= np.linalg.norm(thetas, axis=1, keepdims=True)
            Mstar = np.mean([support(t, AF) for t in thetas])
            M = np.mean([gauge(t, AF) for t in thetas[:600]])
            Eg = mean_gauss_norm(n)
            lhs_p4 = np.linalg.norm(AF, axis=1).mean()
            rhs_p4 = math.sqrt(math.pi / 2) * Eg * Mstar
            lhs = lhs_p4 * np.linalg.norm(AinvTG, axis=1).mean()
            rhs = (math.pi / 2) * Eg**2 * Mstar * M * dot_KL(F, G)
            print(f"n={n} trial={trial}: (P4) {lhs_p4:.4f} vs {rhs_p4:.4f} | chain lhs {lhs:.4f} <= rhs {rhs:.4f} ? {lhs <= rhs * 1.03}")


if __name__ == "__main__":
    main()
