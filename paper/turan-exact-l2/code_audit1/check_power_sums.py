# Curated by Paata Ivanisvili
# Paper audit 1 of turan-exact-l2: (5.3), (5.4) and the norms in Remark 5.1 (exact rational arithmetic), Theorem 1.5
# (Gram matrices), the asymptotics in Remarks 5.2 and 5.3. Evidence only. Run time: a few seconds.
from fractions import Fraction as Fr
from math import comb, factorial
import random
import mpmath as mp
from mpmath import mpf, mpc, matrix, lu_solve
random.seed(7)

def binom_gen(x, k):
    # generalized binomial for integer x (possibly negative)
    r = Fr(1)
    for i in range(k):
        r = r * (x - i) / (i + 1)
    return r

def t(k, x, N):
    # t_k(x) = k! nabla^k [C(x,k) C(x-N,k)], nabla f(x) = f(x+1)-f(x)
    s = Fr(0)
    for i in range(k + 1):
        s += (-1) ** (k - i) * comb(k, i) * binom_gen(x + i, k) * binom_gen(x + i - N, k)
    return factorial(k) * s

def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def kappa_disc(n, m, N):
    G = [[Fr(sum(Fr(k) ** (i + j) for k in range(m + 1, m + N + 1))) for j in range(n)] for i in range(n)]
    e = [Fr(1)] + [Fr(0)] * (n - 1)
    return solve(G, e)[0]

ok = True
for n in range(1, 6):
    for m in (-1, 0, 1, 3):
        for N in range(n, n + 4):
            k0 = kappa_disc(n, m, N)
            s = Fr(0)
            for k in range(n):
                nrm = Fr(N)
                for i in range(1, k + 1):
                    nrm *= (N * N - i * i)
                nrm /= (2 * k + 1)
                # check the norm
                assert sum(t(k, x, N) ** 2 for x in range(N)) == nrm
                s += t(k, -m - 1, N) ** 2 / nrm
            if s != k0:
                ok = False; print("MISMATCH (5.3)", n, m, N, k0, s)
            if m == -1:
                s2 = Fr(0)
                for k in range(n):
                    num = 1
                    for i in range(1, k + 1): num *= (N - i)
                    den = N
                    for i in range(1, k + 1): den *= (N + i)
                    s2 += Fr((2 * k + 1) * num, den)
                    assert t(k, 0, N) == (-1) ** k * num
                if s2 != k0:
                    ok = False; print("MISMATCH (5.4)", n, N)
print("(5.3), (5.4), norms and t_k(0):", ok)

mp.mp.dps = 60
def ratio(zs, m, N):
    n = len(zs)
    G = matrix(n, n)
    for j in range(n):
        for k in range(n):
            G[j, k] = sum(zs[k] ** l * mp.conj(zs[j]) ** l for l in range(m + 1, m + N + 1))
    v = matrix([1] * n)
    x = lu_solve(G, v)
    return mp.re(sum(x))
worst = {}
for n in range(1, 6):
    w = mpf(0); wd = mpf(0)
    for trial in range(120):
        m = random.choice([-1, 0, 1, 2, 5]); N = n + random.choice([0, 1, 2, 5])
        kd = kappa_disc(n, m, N); kd = mpf(kd.numerator) / kd.denominator
        r = random.choice([0, 0.05, 1, 30])
        spread = random.choice([0.1, 1, 3.2])
        zs = [mp.exp(1j * random.uniform(-spread, spread)) * (1 + r * random.random()) for _ in range(n)]
        w = max(w, ratio(zs, m, N) / kd)
    m, N = 1, n + 3
    kd = kappa_disc(n, m, N); kd = mpf(kd.numerator) / kd.denominator
    zs = [mp.exp(1j * mpf(j) / 10 ** 4) for j in range(n)]
    print("n", n, "max ratio Theorem 1.5:", mp.nstr(w, 8), " near confluent:", mp.nstr(ratio(zs, m, N) / kd, 12))

print("Remark 5.2: kappa°(0,N)*N/n^2 for n=3, N=10^3:", float(kappa_disc(3, 0, 1000) * 1000 / 9))
print("Remark 5.3: M*kappa°(-1,M+1)/n^2 for n=3, M=10^3:", float(kappa_disc(3, -1, 1001) * 1000 / 9))
