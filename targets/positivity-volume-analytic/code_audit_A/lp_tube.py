# Audit check of the exponent n-1 (numerical evidence only), independent of Sections 5-8 of constructor_A.md.
# rho_N(n) = inf { rho : there is a harmonic polynomial P of degree <= N in R^n with P(0) > 0 and
#                  P <= 0 on {x in B : |x'| >= rho} }.
# Averaging over rotations about the x_1-axis, P may be taken axisymmetric:
#   P = sum_j a_j r^j C_j(cos t)/C_j(1)   (Gegenbauer polynomials with parameter (n-2)/2).
# LP: maximise a_0 subject to P <= 0 on a grid off the tube and mean of P over the grid = -1.
# The value changes sign at rho_N.  Theorem 3 predicts rho_N >= c/log N, Section 8 gives rho_N <= C/log N,
# for every n >= 3; so the smallest volume among tubes is of the order (log N)^{1-n}.
import numpy as np
import sys
from scipy.optimize import linprog


def basis(N, n, r, c):
    """r^j C_j^{(nu)}(c)/C_j^{(nu)}(1), j = 0..N, nu = (n-2)/2 > 0 (n >= 3); n = 2: r^j cos(j t)."""
    nu = (n - 2) / 2
    G = np.zeros((N + 1, r.size))
    G[0] = 1.0
    if N >= 1:
        G[1] = c
    for j in range(1, N):
        # normalised recurrence: (j+2nu) g_{j+1} = 2(j+nu) c g_j - j g_{j-1}
        G[j + 1] = (2 * (j + nu) * c * G[j] - j * G[j - 1]) / (j + 2 * nu)
    return G * r[None, :] ** np.arange(N + 1)[:, None]


def grid(rho, N):
    m = 26 + 2 * N
    # Chebyshev-type points in x1 on the tube boundary and on the unit sphere, and a coarse interior grid
    L = np.sqrt(1 - rho ** 2)
    t = np.cos(np.pi * (np.arange(3 * m) + 0.5) / (3 * m))
    pts = [(L * t, np.full(t.size, rho))]
    th0 = np.arcsin(rho)
    th = th0 + (np.pi - 2 * th0) * (1 - np.cos(np.pi * np.arange(3 * m) / (3 * m - 1))) / 2
    pts.append((np.cos(th), np.sin(th)))
    k = 24
    a = np.linspace(-1, 1, 2 * k + 1)
    b = rho + (1 - rho) * (np.linspace(0, 1, k + 1) ** 1.5)
    A, B = np.meshgrid(a, b)
    ok = A ** 2 + B ** 2 < 1
    pts.append((A[ok], B[ok]))
    x = np.concatenate([p[0] for p in pts])
    y = np.concatenate([p[1] for p in pts])
    return x, y


def value(N, n, rho):
    x, y = grid(rho, N)
    r = np.hypot(x, y)
    c = np.where(r > 0, x / np.maximum(r, 1e-300), 1.0)
    G = basis(N, n, r, c)
    # Dual LP (well conditioned): is there a probability measure on the grid orthogonal to degrees 1..N ?
    # minimise the l1 violation of the moment conditions.
    M = G.shape[1]
    A_eq = np.vstack([np.hstack([G[1:], np.eye(N), -np.eye(N)]),
                      np.hstack([np.ones((1, M)), np.zeros((1, 2 * N))])])
    b_eq = np.zeros(N + 1)
    b_eq[-1] = 1
    cost = np.concatenate([np.zeros(M), np.ones(2 * N)])
    res = linprog(cost, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method='highs-ds',
                  options=dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10))
    return res.fun if res.status == 0 else np.nan


def rhoN(N, n, tol=1e-9):
    lo, hi = 0.02, 0.98  # lo: measure exists (violation 0); hi: no measure (violation > 0)
    for _ in range(17):
        mid = (lo + hi) / 2
        v = value(N, n, mid)
        if v < tol:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == '__main__':
    print('n, N, rho_N, rho_N*log N, 1/rho_N')
    for n in [int(s) for s in sys.argv[1].split(',')]:
        for N in [int(s) for s in sys.argv[2].split(',')]:
            q = rhoN(N, n)
            print(n, N, '%.5f' % q, '%.4f' % (q * np.log(N)), '%.4f' % (1 / q), flush=True)
