# Audit check of the transplantation formula in Theorem 4: for q homogeneous harmonic of degree j on R^n,
# |X|^{N-j} C_{N-j}^{(j+(n-1)/2)}(X_0/|X|) q(X') is a homogeneous harmonic polynomial of degree N on R^{n+1},
# and C_k^{(nu)}(1) > 0.  Exact symbolic computation.
import sympy as sp
for n in (3, 4):
    X = sp.symbols('x0:%d' % (n + 1))
    R2 = sum(x ** 2 for x in X)
    t = sp.symbols('t')
    qs = [(1, X[1]), (2, X[1] * X[2]), (3, X[1] ** 3 - 3 * X[1] * X[2] ** 2), (2, X[1] ** 2 - X[3] ** 2)]
    for N in (3, 4, 6):
        for j, q in qs:
            nu = sp.Rational(n - 1, 2) + j
            k = N - j
            C = sp.Poly(sp.gegenbauer(k, nu, t), t)
            F = sum(c * X[0] ** m[0] * R2 ** ((k - m[0]) // 2) for m, c in C.terms()) * q
            lap = sp.expand(sum(sp.diff(F, x, 2) for x in X))
            assert lap == 0 and sp.gegenbauer(k, nu, 1) > 0, (n, N, j)
print('transplantation formula: harmonic in all tested cases (n = 3, 4; N = 3, 4, 6), C_k(1) > 0')
