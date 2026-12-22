"""Tests of the formulas used in blind_reconstruction_A.md (evidence only; no proof uses them).
(1) Jacobian of the normal map v -> (v - grad a)/|v - grad a| on S^{n-1}: J = det(I - H + p p^T)/(1+|p|^2)^{n/2}.
(2) kernel of (Laplacian)^2 R^2 and the size of its part of degree >= m.
(3) E Q = 0 for Q = -Lap a + ((Lap a)^2 - |H|^2 - (n-2)|p|^2)/2 (Bochner).
(4) E_k^2 lambda_k^2 is decreasing for even k >= 4."""
import numpy as np, sympy as sp
rng = np.random.default_rng(1)

# (1) random even polynomial a on S^{n-1}, Jacobian by finite differences
def test_jac(n):
    T2 = rng.normal(size=(n, n)); T2 = (T2 + T2.T) / 2 * .1
    c4 = rng.normal(size=n) * .1
    A = lambda x: (x @ T2 @ x) / (x @ x) + np.sum(c4 * x ** 4) / (x @ x) ** 2           # homogeneous of degree 0
    def grad(x):
        r2 = x @ x
        return 2 * (T2 @ x) / r2 - 2 * (x @ T2 @ x) * x / r2 ** 2 + 4 * c4 * x ** 3 / r2 ** 2 - 4 * np.sum(c4 * x ** 4) * x / r2 ** 3
    v = rng.normal(size=n); v /= np.linalg.norm(v)
    Q = np.linalg.qr(np.column_stack([v, rng.normal(size=(n, n - 1))]))[0]; Q[:, 0] = v
    B = np.linalg.qr(np.column_stack([v, Q[:, 1:]]))[0][:, 1:]
    p = B.T @ grad(v)
    h = 1e-4
    geo = lambda s, e: np.cos(s) * v + np.sin(s) * e
    H = np.zeros((n - 1, n - 1))
    for i in range(n - 1):
        for j in range(n - 1):
            if i == j:
                H[i, i] = (A(geo(h, B[:, i])) - 2 * A(v) + A(geo(-h, B[:, i]))) / h ** 2
            else:
                d = lambda s: (A(geo(s, (B[:, i] + B[:, j]) / 2 ** .5)) - 2 * A(v) + A(geo(-s, (B[:, i] + B[:, j]) / 2 ** .5))) / s ** 2
                e = lambda s: (A(geo(s, (B[:, i] - B[:, j]) / 2 ** .5)) - 2 * A(v) + A(geo(-s, (B[:, i] - B[:, j]) / 2 ** .5))) / s ** 2
                H[i, j] = (d(h) - e(h)) / 2
    nu = lambda x: (lambda w: w / np.linalg.norm(w))(x - grad(x))
    N0 = nu(v); C = np.linalg.qr(np.column_stack([N0, rng.normal(size=(n, n - 1))]))[0][:, 1:]
    D = np.column_stack([C.T @ (nu(geo(1e-5, B[:, i])) - nu(geo(-1e-5, B[:, i]))) / 2e-5 for i in range(n - 1)])
    return abs(np.linalg.det(D)), np.linalg.det(np.eye(n - 1) - H + np.outer(p, p)) / (1 + p @ p) ** (n / 2)
for n in (3, 4, 6, 9):
    print("(1) n=%d  |det d nu| = %.6f   formula %.6f" % ((n,) + test_jac(n)))

# (2) symbolic kernel; decomposition for several n
t, N = sp.symbols('t n')
q = 1 - t ** 2
Lap = lambda g: sp.simplify((1 - t ** 2) * sp.diff(g, t, 2) - (N - 1) * t * sp.diff(g, t))
K = (N - 3) ** 2 * q ** sp.Rational(-1, 2) - (N - 4) * (4 * N - 18) * q ** sp.Rational(-3, 2) + 3 * (N - 4) * (N - 6) * q ** sp.Rational(-5, 2)
print("(2) Lap^2 (1-t^2)^(-1/2) - formula =", sp.simplify(Lap(Lap(q ** sp.Rational(-1, 2))) - K))
from scipy.special import roots_jacobi, gammaln
def leg(n, kmax, x):
    P = [np.ones_like(x), x]
    for k in range(1, kmax): P.append(((2 * k + n - 2) * x * P[k] - k * P[k - 1]) / (k + n - 2))
    return P
for n in (20, 50, 100, 200):
    x, w = roots_jacobi(400, (n - 3) / 2 - 2.5 if n > 12 else 0, (n - 3) / 2 - 2.5)      # weight with the singular factor removed
    w = w * (1 - x ** 2) ** 2.5; w /= w.sum()
    cc = np.exp(2 * gammaln((n - 1) / 2) - gammaln((n - 2) / 2) - gammaln(n / 2))
    q_ = 1 - x ** 2
    Kx = cc * ((n - 3) ** 2 * q_ ** -.5 - (n - 4) * (4 * n - 18) * q_ ** -1.5 + 3 * (n - 4) * (n - 6) * q_ ** -2.5)
    P = leg(n, 10, x); out = []; rest = Kx.copy()
    lam = {2: -1 / (n - 1), 4: 3 / ((n - 1) * (n + 1)), 6: -15 / ((n - 1) * (n + 1) * (n + 3)), 8: 105 / ((n - 1) * (n + 1) * (n + 3) * (n + 5))}
    s = np.sqrt(n) * np.abs(x)
    for k in (0, 2, 4, 6, 8):
        if k: 
            m = k; bound = rest / (n ** (2 - m / 2) * (1 + s ** m) * q_ ** -2.5); out.append("m=%d: %.2f" % (m, np.abs(bound).max()))
        nk = 1 / (w @ P[k] ** 2); coef = (w @ (Kx * P[k])) * nk
        if k: assert abs(coef / nk - (k * (k + n - 2)) ** 2 * lam[k] ** 2) < 1e-6 * (k * (k + n - 2)) ** 2 * lam[k] ** 2 + 1e-9, (k, coef / nk)
        rest = rest - coef * P[k]
    print(f"    n={n}: eigenvalues E_k^2 lambda_k^2 confirmed for k=2..8; sup |K_m| / (n^(2-m/2)(1+(sqrt n t)^m)(1-t^2)^(-5/2)): " + ", ".join(out))

# (4)
for n in (7, 8, 20, 300):
    k = np.arange(4, 4000, 2.); r = ((k + 2) * (k + n) / (k * (k + n - 2)) * (k + 1) / (n + k - 1))
    print("(4) n=%d: largest ratio (E_{k+2}lambda_{k+2})/(E_k lambda_k), k>=4: %.4f" % (n, r.max()))
