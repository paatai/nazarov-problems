"""EVIDENCE ONLY (floating point): the primal heat-flow inequality (L_p): E|f|^{p-2} f Delta f <= E|grad f|^{p-2} <grad f, grad Delta f>, real f, n = 2, 3.
It says that t -> E|grad P_t f|^p - E|P_t f|^p is decreasing, which implies C1 for that p. Minimum of (rhs-lhs)/rhs found: 0."""
import numpy as np
from scipy.optimize import minimize
from evidence_dual_opt import setup
rng = np.random.default_rng(1)
for n in (2, 3):
    N, X, W, T = setup(n); size = np.array([bin(S).count('1') for S in range(N)])
    D = np.array([W @ np.diag([(S >> j) & 1 for S in range(N)]) @ W.T / N for j in range(n)]); L = D.sum(0)
    def obj(f, p):
        Lf = L @ f; g = D @ f; w2 = (g**2).sum(0) + 1e-24
        rhs = np.mean(w2**(p / 2 - 1) * (g * (D @ Lf)).sum(0)); return (rhs - np.mean((f * f + 1e-24)**(p / 2 - 1) * f * Lf)) / rhs
    for p in (1.1, 1.2, 4 / 3, 1.5, 1.7, 1.9):
        print('n', n, 'p', round(p, 3), 'min', min(minimize(obj, W @ (rng.normal(size=N) * 0.6**size), args=(p,), method='L-BFGS-B', options=dict(maxiter=400)).fun for _ in range(12)))
