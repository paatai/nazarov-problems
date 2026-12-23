r"""Curated by Paata Ivanisvili.  Checks for constructor_A2.md, Theorem 7 (sparse Laguerre sums); evidence only.
Q = sum q_i L_{k_i}, 0<=k_1<...<k_n, 0<=a<b.  C(a) = matrix of L_{k_i}(a+u) in the basis L_m(u); ||Q||_a = |C(a)q|.
(1) max over q of ||Q||_a/||Q||_b divided by the norm of the n x n Toeplitz matrix T_n(b-a) = (E_{i-m}(b-a)), and by L_{n-1}(-(b-a));
(2) max over q of |Q(a)|^2/(n ||Q||_a^2);  (3) equality in (1) for k_i = i-1."""
from mpmath import mp, mpf, matrix, svd_r, qr, nstr, sqrt, inverse
import random
mp.dps = 60; rnd = random.Random(4)
def ser(c, N):
    E = [mpf(1)]
    for m in range(1, N+1): E.append(c*sum(j*E[m-j] for j in range(1, m+1))/m)
    return E
def R(K, a):
    d = ser(-a, max(K)); N = max(K)+1
    C = matrix(N, len(K))
    for j, k in enumerate(K):
        for m in range(k+1): C[m, j] = d[k-m]
    return C
def orth(C):    # Gram-Schmidt: C = Q r
    N, n = C.rows, C.cols; Q = []; r = matrix(n, n)
    for j in range(n):
        v = [C[i, j] for i in range(N)]
        for _ in range(2):
            for l, q in enumerate(Q):
                c = sum(x*y for x, y in zip(v, q)); r[l, j] += c; v = [x-c*y for x, y in zip(v, q)]
        s = sqrt(sum(x*x for x in v)); r[j, j] = s; Q.append([x/s for x in v])
    return Q, r
w1 = w2 = w3 = w4 = mpf(0); eq = mpf(0)
for t in range(250):
    n = rnd.randint(1, 6); kmax = rnd.choice([6, 9, 14, 22]); K = sorted(rnd.sample(range(kmax+1), min(n, kmax))); n = len(K)
    if t % 10 == 0: K = list(range(n))
    a = mpf(rnd.choice([0, 0, '0.3', 2, 6]))*mpf(rnd.uniform(.5, 1.5)); b = a+mpf(rnd.choice(['0.2', 1, 4, 12]))*mpf(rnd.uniform(.5, 1.5))
    Qa, ra = orth(R(K, a)); Qb, rb = orth(R(K, b)); s = max(svd_r(ra*inverse(rb), compute_uv=False))
    E = ser(b-a, n); T = matrix(n, n)
    for m in range(n):
        for i in range(m, n): T[m, i] = E[i-m]
    nT = max(svd_r(T, compute_uv=False)); q1 = s/nT
    if K == list(range(n)): eq = max(eq, abs(q1-1))
    else: w1 = max(w1, q1); w2 = max(w2, s/sum(E[:n]))
    val = sum(sum(q)**2 for q in Qa)/n; w3 = max(w3, val)
    M = ra*inverse(rb); w4 = max(w4, max(abs(M[m, i])/E[i-m] for m in range(n) for i in range(m, n)))
print('(1) max ratio, K not {0..n-1}: relative to ||T_n||:', nstr(w1, 10), '; relative to L_{n-1}(-(b-a)):', nstr(w2, 10))
print('    entrywise: max |(R(a)R(b)^{-1})_{mi}|/E_{i-m}(b-a):', nstr(w4, 12))
print('(2) max of |Q(a)|^2/(n ||Q||_a^2):', nstr(w3, 12)); print('(3) K = {0..n-1}: max |ratio-1|:', nstr(eq, 3))
