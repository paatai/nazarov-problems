# Curated by Paata Ivanisvili
# Side question (linear model): for a real m x m matrix M with unit diagonal let
# R(M) = min{ |x|_inf : |(Mx)_j| >= 1 for all j }.  By linear programming duality
# 1/R(M) = max over sign vectors s of min over b in the simplex of |M^T (s b)|_1.
import itertools
import numpy as np
from scipy.optimize import linprog, minimize_scalar


def inner(M, s):
    m = M.shape[0]
    A = M.T * s
    c = np.r_[np.zeros(m), np.ones(m)]
    Aub = np.block([[A, -np.eye(m)], [-A, -np.eye(m)]])
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(2 * m), A_eq=[np.r_[np.ones(m), np.zeros(m)]],
                b_eq=[1], bounds=[(0, None)] * (2 * m), method='highs')
    return r.fun


def R(M):
    m = M.shape[0]
    return 1 / max(inner(M, np.array((1,) + s)) for s in itertools.product((1, -1), repeat=m - 1))


def twisted(m, q):
    P = np.zeros((m, m))            # P e_j = e_{j-1}, with a sign change when it wraps around
    for i in range(m):
        P[i, (i + 1) % m] = 1 if i + 1 < m else -1
    M = sum(q ** k * np.linalg.matrix_power(P, k) for k in range(m))
    assert np.allclose(np.diag(M), 1)
    return M


for m in range(2, 7):
    f = lambda q: (1 + q) / (1 + q ** m)
    q = minimize_scalar(lambda q: -f(q), bounds=(0, 1), method='bounded').x
    print(f'twisted shift m={m} q={q:.4f}: R by LP {R(twisted(m, q)):.5f}, (1+q)/(1+q^m) {f(q):.5f}')
print('limit of max_q (1+q)/(1+q^m) for m=10^4:', round(max((1 + q) / (1 + q ** 10 ** 4) for q in np.linspace(0.99, 1, 100001)), 4))

M = np.array([[1, 2 / 3, 0, -2 / 3], [-2 / 3, 1, -2 / 3, 0], [0, 2 / 3, 1, 2 / 3], [2 / 3, 0, -2 / 3, 1]])
worst = max(np.abs(M @ np.array(n)).min() for n in itertools.product((-1, 0, 1), repeat=4) if any(n))
print('m=4 example: max over n in {-1,0,1}^4, n != 0, of min_j |(Mn)_j| =', round(worst, 4), '; R(M) =', round(R(M), 4))
