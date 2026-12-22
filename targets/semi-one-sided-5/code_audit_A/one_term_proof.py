# Curated by Paata Ivanisvili
"""Exact check for the proof in Section 6 of the audit (Conjecture X for K = {k}, k <= 7): the symmetric matrix Q with Q_mm = m(2k-m), Q_im = -i (k-m)^2/m (1 <= i < m < k) is positive definite
for 2 <= k <= 7 (all pivots of the rational LDL^T factorization are positive) and has a negative direction for k = 8.  Also a random test of the algebraic identity
k^2 sum |u_i|^2 - |W_k|^2 = - sum_{m=1}^{k-1} (2k(k-m)/m) Re<W_m,u_m> + Q[u_1..u_{k-1}],  W_m = sum_{i<m} (m-i) u_i."""
from fractions import Fraction as F
import random
def Q(k): return [[F(i*(2*k-i)) if i == j else -F(min(i, j)*(k-max(i, j))**2, max(i, j)) for j in range(1, k)] for i in range(1, k)]
def pivots(A):
    A = [r[:] for r in A]; n = len(A); p = []
    for i in range(n):
        p.append(A[i][i])
        if A[i][i] == 0: return p
        for r in range(i+1, n): f = A[r][i]/A[i][i]; A[r] = [x-f*y for x, y in zip(A[r], A[i])]
    return p
for k in range(2, 13): p = pivots(Q(k)); print('k = %2d: %s, smallest pivot %.5f' % (k, 'positive definite' if min(p) > 0 else 'NOT positive', float(min(p))))
random.seed(1); bad = 0
for _ in range(300):
    k = random.randint(2, 9); u = [[F(random.randint(-9, 9)) for _ in range(3)] for _ in range(k)]; ip = lambda x, y: sum(a*b for a, b in zip(x, y)); W = lambda m: [sum((m-i)*u[i][c] for i in range(m)) for c in range(3)]; q = Q(k)
    L = k*k*sum(ip(x, x) for x in u)-ip(W(k), W(k)); R = -sum(F(2*k*(k-m), m)*ip(W(m), u[m]) for m in range(1, k))+sum(q[i-1][j-1]*ip(u[i], u[j]) for i in range(1, k) for j in range(1, k)); bad += L != R
print('identity: %d failures in 300 random integer tests' % bad)
# the same identity for actual measures (floating point): k^2 M G - int |W_k|^2 dmu = k sum (k-m)|d_m|^2 + Q[u], relation (6.2), and |d_k|^2 <= 4 M^2 G
import numpy as np
rng = np.random.default_rng(4); e1 = e2 = 0; mx = 0
for _ in range(2000):
    k = int(rng.integers(1, 8)); J = int(rng.integers(1, 9)); w = rng.exponential(size=J)*np.exp(rng.uniform(-3, 3)); th = rng.uniform(0, 2*np.pi, J); M = w.sum(); mu = [(w*np.exp(-1j*q*th)).sum() for q in range(k+1)]; d = [1+0j]
    for q in range(1, k+1): d.append(-2/q*sum(j*mu[j]*d[q-j] for j in range(1, q+1)))
    d = np.array(d); G = (abs(d[:k])**2).sum(); z = np.exp(1j*np.outer(np.arange(k+1), th)); u = d[:, None]*z; W = lambda m: sum((m-i)*u[i] for i in range(m))
    for m in range(1, k+1): e2 = max(e2, abs(m*d[m]+2*(w*np.conj(z[m])*W(m)).sum())/(1+abs(m*d[m])+M*abs(W(m)).max()))
    q = np.array([[float(x) for x in r] for r in Q(k)]) if k > 1 else np.zeros((0, 0)); L = k*k*M*G-(w*abs(W(k))**2).sum(); R = k*sum((k-m)*abs(d[m])**2 for m in range(1, k))+(sum((w*(q[i-1, j-1]*u[i]*np.conj(u[j])).real).sum() for i in range(1, k) for j in range(1, k)) if k > 1 else 0)
    e1 = max(e1, abs(L-R)/(k*k*M*G)); mx = max(mx, abs(d[k])**2/(4*M*M*G))
print('2000 random measures, k <= 7: relative error of the identity %.1e, of (6.2) %.1e; largest |d_k|^2/(4 M^2 G) = %.6f' % (e1, e2, mx))
