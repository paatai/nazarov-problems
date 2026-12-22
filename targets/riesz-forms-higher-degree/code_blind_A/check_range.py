# Curated by Paata Ivanisvili
# Evidence only, for the exact range of d-s in R2 (Section 3.7 of the report).
# (1) V_{2j}(A,B) = sqrt(j) |alpha' ^ beta' ^ (abar - bbar)|, where (abar, alpha') is an orthonormal change of the coordinates of A = (a_1,...,a_j).
# (2) Lemma 3.2: for psi(b) = det(Z^T b)^2, Z = (e_1+i e_2, e_3+i e_4, ...), and a standard Gaussian n x m matrix b,
#     E[psi(b) |U ^ b|^{-e}] = c_0 m! prod_{i<m} (e-i)/(n-m-i) psi(U),  c_0 = E |U ^ b|^{-e}.
# (3) For n = 4, m = 2 the quotient of the eigenvalues for (2,2) and 0 is e(e-1)/((4-e)(3-e)); compared with the computation on S^2 x S^2.
import numpy as np
from math import factorial, prod, comb
from fractions import Fraction
from scipy.integrate import quad
print('Curated by Paata Ivanisvili')
rng = np.random.default_rng(3)
gram = lambda M: abs(np.linalg.det(M.T @ M)) ** .5
print('(1) largest relative error of the formula for V_{2j}')
err = 0
for d, j in [(3, 2), (5, 2), (5, 3), (7, 3), (8, 4)]:
    for _ in range(20):
        A = rng.normal(size=(j, d)); B = rng.normal(size=(j, d))
        O = np.linalg.qr(np.column_stack([np.ones(j), rng.normal(size=(j, j - 1))]))[0].T; O[0] = 1 / j ** .5
        a, b = O @ A, O @ B; X = np.vstack([A, B])
        v = gram((X[1:] - X[0]).T); w = j ** .5 * gram(np.vstack([a[1:], b[1:], a[:1] - b[:1]]).T)
        err = max(err, abs(v - w) / v)
print('   %.1e' % err)
print('(2) E[psi(b)|U^b|^{-e}] / (c_0 m! psi(U)): simulation (standard error), formula')
def setup(m, n):
    Z = np.zeros((n, m), complex)
    for h in range(m): Z[2 * h, h] = 1; Z[2 * h + 1, h] = 1j
    W = np.linalg.qr(np.column_stack([np.eye(n)[:, [2 * h for h in range(m)]] + 0.25 * rng.normal(size=(n, m)), rng.normal(size=(n, n - m))]))[0]
    return Z.T @ W[:, :m], Z.T @ W[:, m:]                       # A = Z^T U, B = Z^T U^perp
def direct(m, n, e, N=200000, reps=40):                         # weights |G_2|^{-e}; finite variance only for 2e < n-2m+1
    A, B = setup(m, n); r = []; c0 = []
    for _ in range(reps):
        G1 = rng.normal(size=(N, m, m)); G2 = rng.normal(size=(N, n - m, m))
        w = np.linalg.det(np.einsum('aji,ajk->aik', G2, G2)) ** (-e / 2); c0.append(w.mean())
        r.append((np.linalg.det(np.einsum('ij,ajk->aik', A, G1) + np.einsum('ij,ajk->aik', B, G2)) ** 2 * w).mean())
    r = np.array(r) / np.mean(c0) / factorial(m) / np.linalg.det(A) ** 2
    return r.mean(), r.real.std() / reps ** .5
def tilted(m, n, e, N=100000, reps=40):                         # G_2 = O T^T, O uniform on V_{n-m,m}, T T^T Wishart with n-m-e degrees of freedom (Bartlett)
    A, B = setup(m, n); r = []; nu = n - m
    for _ in range(reps):
        G1 = rng.normal(size=(N, m, m)); H = rng.normal(size=(N, nu, m))
        L = np.linalg.cholesky(np.einsum('aji,ajk->aik', H, H)); O = np.einsum('aij,akj->aik', H, np.linalg.inv(L))
        T = np.tril(rng.normal(size=(N, m, m)), -1)
        for i in range(m): T[:, i, i] = np.sqrt(rng.chisquare(nu - e - i, size=N))
        G2 = np.einsum('aij,akj->aik', O, T)
        r.append((np.linalg.det(np.einsum('ij,ajk->aik', A, G1) + np.einsum('ij,ajk->aik', B, G2)) ** 2).mean())
    r = np.array(r) / factorial(m) / np.linalg.det(A) ** 2
    return r.mean(), r.real.std() / reps ** .5
for name, f, cases in [('direct', direct, [(1, 3, 0.7), (1, 3, -0.5), (2, 5, 0.5)]), ('tilted', tilted, [(2, 5, 1.5), (3, 7, 1.5)])]:
    for m, n, e in cases:
        v, s = f(m, n, e)
        print('   %s m=%d n=%d e=%4.1f   %8.5f %+8.5fi (%.5f)   %8.5f' % (name, m, n, e, v.real, v.imag, s, prod((e - i) / (n - m - i) for i in range(m))))
print("(2') the terms E[e_r(Y^T Y) det(S)^{-e/2}] / c_0, Y = first m rows of G_2, S = G_2^T G_2: simulation / formula C(m,r)^2/C(n-m,r) prod_{i<r}(n-m-e-i), r = 1..m")
def terms(m, n, e, N=1000000):
    nu = n - m; H = rng.normal(size=(N, nu, m))
    L = np.linalg.cholesky(np.einsum('aji,ajk->aik', H, H)); O = np.einsum('aij,akj->aik', H, np.linalg.inv(L))
    T = np.tril(rng.normal(size=(N, m, m)), -1)
    for i in range(m): T[:, i, i] = np.sqrt(rng.chisquare(nu - e - i, size=N))
    Y = np.einsum('aij,akj->aik', O, T)[:, :m]; ev = np.linalg.eigvalsh(np.einsum('aji,ajk->aik', Y, Y))
    E = np.zeros((N, m + 1)); E[:, 0] = 1
    for i in range(m): E[:, 1:] = E[:, 1:] + ev[:, i:i + 1] * E[:, :-1]
    return [E[:, r].mean() / (comb(m, r) ** 2 / comb(nu, r) * prod(nu - e - i for i in range(r))) for r in range(1, m + 1)]
for m, n, e in [(2, 4, 0.5), (3, 7, 1.5), (3, 8, 1.5), (4, 10, 2.5)]:
    print('   m=%d n=%d e=%.1f   ' % (m, n, e) + ' '.join('%.4f' % x for x in terms(m, n, e)))
ok = all(sum((-1) ** r * factorial(m - r) * Fraction(comb(m, r) ** 2, comb(nu, r)) * prod([nu - e - i for i in range(r)], start=Fraction(1)) for r in range(m + 1))
         == factorial(m) * prod([(e - i) / (nu - i) for i in range(m)], start=Fraction(1)) for m in range(1, 7) for nu in range(m, 12) for e in (Fraction(1, 3), Fraction(7, 5), Fraction(-1, 2), Fraction(9, 2)))
print('   sum_r (-1)^r (m-r)! C(m,r)^2/C(nu,r) prod_{i<r}(nu-e-i) = m! prod_{i<m}(e-i)/(nu-i) in exact arithmetic, m <= 6, nu <= 11:', ok)
print('(3) quotient of eigenvalues, S^2 x S^2 by quadrature, and e(e-1)/((4-e)(3-e))')
for e in (0.2, 0.5, 0.8):
    g = lambda y: (1 + y) ** (1 - e) + (1 - y) ** (1 - e)
    q = quad(lambda y: (3 * y * y - 1) / 2 * g(y), -1, 1)[0] / quad(g, -1, 1)[0]
    print('   e=%.1f  %.8f  %.8f' % (e, q, e * (e - 1) / ((4 - e) * (3 - e))))
