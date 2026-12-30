# Curated by Paata Ivanisvili
# Checks of the statements that are new in the text of the paper (Proposition 1.2, Proposition 7.2).
import math
from collections import Counter
from fractions import Fraction
import mpmath as mp


def primes(n):
    return [p for p in range(3, n) if all(p % d for d in range(2, int(p**0.5) + 1))]


def S(p):
    return [2 * p * k + (k * k % p) for k in range(p)]


def R(L):
    c = Counter()
    for a in L:
        for b in L:
            if a != b:
                c[a - b] += 1
    return max(c.values())


# 1. R(S_p) = 1, S_p in [0, 2p^2)
for p in primes(60):
    s = S(p)
    assert R(s) == 1 and 0 <= min(s) and max(s) < 2 * p * p
# 2. the single spectrum: first blocks
b, Lam = 1, []
for p in primes(30):
    D = 2 * p * p * b
    B = [2 * D + b * s for s in S(p)]
    assert min(B) >= 2 * D and max(B) < 3 * D
    Lam += B
    b = 3 * D + 1
    assert R(Lam) == 1
print('R(Lambda) = 1 for the first', len(primes(30)), 'blocks,', len(Lam), 'elements')
# 3. the measures |J_p| and Step 3
J = lambda p: (p - 1) / (2 * math.pi * math.e**2 * p * p)
P = primes(20000)
for p, q in zip(P, P[1:]):
    assert J(q) < J(p) and q < 2 * p
    assert 1 / (3 * math.pi * math.e**2 * p) <= J(p) <= 1 / (2 * math.pi * math.e**2 * p)
    m = J(q)                      # the worst m for the prime p is just above |J_q|
    assert 2 * p >= 1 / (3 * math.pi * math.e**2 * m)
print('Step 3 holds for the primes below 20000; |J_3| =', J(3))
# 4. the function f_p is at most sqrt(p) e^{-(p-1)} on J_p
mp.mp.dps = 120
for p in [3, 5, 7, 11, 13, 17]:
    s = S(p)
    A = mp.matrix(p - 1, p - 1)
    rhs = mp.matrix(p - 1, 1)
    scale = mp.mpf(2 * p * p)
    for j in range(p - 1):
        for k in range(p - 1):
            A[j, k] = (mp.mpf(s[k]) / scale) ** j
        rhs[j] = -(mp.mpf(s[p - 1]) / scale) ** j
    c = list(mp.lu_solve(A, rhs)) + [mp.mpf(1)]
    nrm = mp.sqrt(sum(x * x for x in c))
    c = [x / nrm for x in c]
    x0 = mp.mpf(p - 1) / (4 * mp.pi * mp.e**2 * p * p)
    M = max(abs(sum(ck * mp.expjpi(2 * l * x0 * t / 20) for ck, l in zip(c, s))) for t in range(21))
    assert M <= mp.sqrt(p) * mp.e ** (-(p - 1))
    print('p = %d: max on J_p %s, bound %s' % (p, mp.nstr(M, 4), mp.nstr(mp.sqrt(p) * mp.e ** (-(p - 1)), 4)))
# 5. Proposition 7.2 (i): |P(0)| = cosh(2 d artanh rho) >= exp(n rho/3)/2
for n in range(3, 400):
    d = (n - 1) // 2
    for rho in [1e-4, 1e-3, 1e-2]:
        assert math.cosh(2 * d * math.atanh(rho)) >= 0.5 * math.exp(n * rho / 3)
# 6. Proposition 7.2 (ii): measure of {|Z| >= s} by simulation of independent phases
import random
random.seed(1)
for n in [100, 200]:
    s = 2 * math.sqrt(n * math.log(5 * n))
    trials, bad = 20000, 0
    for _ in range(trials):
        re = im = 0.0
        for _ in range(n):
            t = random.random() * 2 * math.pi
            re += math.cos(t)
            im += math.sin(t)
        bad += (re * re + im * im >= s * s)
    print('n = %d: P(|Z| >= s) about %.5f, bound %.5f < 1/n = %.5f; n/s = %.2f' % (n, bad / trials, 4 / (5 * n), 1 / n, n / s))
print('all assertions hold')
