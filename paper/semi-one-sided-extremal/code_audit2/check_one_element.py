# Curated by Paata Ivanisvili
"""One-element sets K = {k} (paper audit 2).
1. Exact check, in rational arithmetic, of the positivity used in optional.diff (Conjecture 1 for K = {k}, k <= 7):
   Q_mm = m(2k-m), Q_im = -i(k-m)^2/m (i < m < k); x > 0 with Qx > 0; pivots for k = 2,...,9.
2. The identity (4.3) of optional.diff as a polynomial identity (Gram matrix with free entries).
3. The theorem of Stupin (arXiv:1104.3984, Theorem 2): his determinants, and a random test of |d_k| <= 2M for (k-1)M <= 2.
4. The inequality (4.2) for random measures, k <= 7, and for k = 8,...,18 (evidence only).
"""
from fractions import Fraction as Fr
import numpy as np, sympy as sp
def Q(k): return [[Fr(m*(2*k-m)) if i == m else -Fr(min(i, m)*(k-max(i, m))**2, max(i, m)) for m in range(1, k)] for i in range(1, k)]
def pivots(A):
    A = [r[:] for r in A]; p = []
    for j in range(len(A)):
        p.append(A[j][j])
        if p[-1] <= 0: break
        for i in range(j+1, len(A)):
            f = A[i][j]/A[j][j]; A[i] = [a-f*b for a, b in zip(A[i], A[j])]
    return p
X = {2: [1], 3: [1]*2, 4: [1]*3, 5: [1]*4, 6: [2, 2, 1, 1, 1], 7: [42, 33, 20, 10, 4, 1]}
for k in range(2, 10):
    p = pivots(Q(k)); s = "Qx = "+", ".join(str(sum(q*t for q, t in zip(r, X[k]))) for r in Q(k)) if k in X else ""
    assert k not in X or all(sum(q*t for q, t in zip(r, X[k])) > 0 for r in Q(k)); assert (len(p) == k-1 and min(p) > 0) == (k <= 7)
    print("k=%d: Q %s  %s" % (k, "positive definite" if k <= 7 else "not positive semidefinite (pivot %.2f)" % float(p[-1]), s))
for k in range(1, 10):
    g = [[sp.Symbol('g%d_%d' % (min(i, j), max(i, j))) for j in range(k)] for i in range(k)]          # real Gram matrix <u_i,u_j>
    lhs = k*k*sum(g[i][i] for i in range(k))-sum((k-i)*(k-j)*g[i][j] for i in range(k) for j in range(k))
    q = Q(k); rhs = -sum(sp.Rational(2*k*(k-m), m)*sum((m-i)*g[i][m] for i in range(m)) for m in range(1, k))+sum(sp.Rational(q[i-1][m-1].numerator, q[i-1][m-1].denominator)*g[i][m] for i in range(1, k) for m in range(1, k))
    assert sp.expand(lhs-rhs) == 0
print("identity (4.3): exact for k <= 9")
t = sp.symbols('t', positive=True)
for m in range(1, 9): assert sp.expand(sp.Matrix(m, m, lambda i, j: 2 if i == j else 2*(1-abs(i-j)*t)).det()-4**(m-1)*t**(m-1)*(2-(m-1)*t)) == 0
rng = np.random.default_rng(3)
def coeffs(m, z, k):
    a = [0]+[-2*np.sum(m*np.conj(z)**q) for q in range(1, k+1)]; d = [1+0j]
    for q in range(1, k+1): d.append(sum(j*a[j]*d[q-j] for j in range(1, q+1))/q)
    return np.array(d)
def rand(k, M):
    n = rng.integers(1, k+3); m = rng.dirichlet(np.ones(n)*rng.choice([.3, 1, 5]))*M
    return m, np.exp(2j*np.pi*(rng.random(n) if rng.random() < .6 else (rng.integers(0, k, n)+.03*rng.normal(size=n))/k))
w = 0
for _ in range(20000): k = int(rng.integers(2, 10)); M = 2/(k-1)*rng.choice([1., .9, .5]); w = max(w, abs(coeffs(*rand(k, M), k)[k])/(2*M))
print("Stupin: determinants exact for sizes <= 8; max |d_k|/(2M) for (k-1)M <= 2 in 20000 tests: %.6f" % w)
def star(k):
    M = rng.choice([.1, 1, 3, 10, 30]); m, z = rand(k, M); d = coeffs(m, z, k); W = sum((k-i)*d[i]*z**i for i in range(k)); s = k*sum((k-i)*abs(d[i])**2 for i in range(1, k)); G = np.sum(abs(d[:k])**2)
    return (np.sum(m*abs(W)**2)+s)/(k*k*M*G), np.sum(m*abs(W)**2)/(k*k*M*G)
a = max(star(int(rng.integers(1, 8)))[0] for _ in range(20000)); b = max(star(int(rng.integers(8, 19)))[1] for _ in range(8000))
print("inequality (4.2), k <= 7: max left/right = %.6f; without the second term for 8 <= k <= 18: %.6f" % (a, b))
