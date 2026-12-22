"""Checks for additions.tex (text for the next version; one process).

 1. h_wbar = h_w for all words with S(w) = 0 (equation (7.3)), and the number of
    different projected maps is the number of classes sum_w 2^(-L(w)).
 2. Lemma 4.1 with the upper bound, exact, k <= 60.
 3. P(N >= n) = 2^(-n) E 2^(l_n) <= 8 * 3^(-n/2), exact, n <= 300.
 4. The constants in the proof of (c) at lambda = 1/40, exact.
 5. The transversality estimate |{gamma : |F| <= eps}| <= 8 eps for random pairs.
 6. Measured exponents of I_q(Pi_e mu, r) against d_q = log(2^q-1)/(2(q-1)log(1/lambda)).
"""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import log, pi
import cmath, random
import numpy as np

random.seed(3)
print('1. mirror symmetry')
for _ in range(4):
    lam, gam = random.uniform(.1, .33), random.uniform(0, 2 * pi)
    b = complex(random.gauss(0, 1), random.gauss(0, 1))
    A = {1: lam * cmath.exp(1j * gam), 2: lam * cmath.exp(-1j * gam)}
    T = {1: 0, 2: b}
    d = (A[1] - 1) * b
    e0 = 1j * d / abs(d)
    z2 = b / (1 - A[2])
    assert abs((z2 * e0.conjugate()).real) < 1e-12
    for n in (2, 4, 6, 8, 10):
        val, cls = {}, Q(0)
        for w in product((1, 2), repeat=n):
            if w.count(1) != n // 2:
                continue
            r, t, S, L = 1, 0, 0, 0
            for x in w:
                L += S == 0
                S += 1 if x == 1 else -1
                t += r * T[x]
                r *= A[x]
            val[w] = (t * e0.conjugate()).real
            cls += Q(1, 2**L)
        for w in val:
            assert abs(val[w] - val[tuple(3 - x for x in w)]) < 1e-12
        v = np.sort(np.array(list(val.values())))
        diff = 1 + int(np.sum(np.diff(v) > 1e-11))
        assert diff == cls, (n, diff, cls)
print('   (7.3) holds, and different classes give different maps (words of length <= 10): ok')

print('2. Lemma 4.1, both bounds')
for th in (Q(3, 2), Q(2), Q(5, 2), Q(8)):
    st = {0: Q(1)}
    for k in range(61):
        z, t = st.get(0, Q(0)), (th * th / (2 * th - 1))**k
        assert 2 * (th - 1) / (2 * th - 1) * t <= z <= t
        for _ in range(2):
            nx = defaultdict(Q)
            for s, p in st.items():
                f = th if s == 0 else 1
                nx[s + 1] += p * f / 2
                nx[s - 1] += p * f / 2
            st = nx
print('   ok')

print('3. P(N >= n)')
cnt, mx = {0: 1}, 0.0                            # 2^n E 2^(l_n) as integers
for n in range(1, 301):
    nx = defaultdict(int)
    for s, p in cnt.items():
        f = 2 if s == 0 else 1
        nx[s + 1] += p * f
        nx[s - 1] += p * f
    cnt = nx
    tot = sum(cnt.values())                      # P(N >= n) = tot / 4^n
    assert tot * tot * 3**n <= 64 * 16**n
    mx = max(mx, float(Q(tot * tot * 3**n, 16**n))**.5)
print(f'   P(N>=n) 3^(n/2) <= {mx:.4f} <= 8 for n <= 300: ok')

print('4. constants at lambda = 1/40')
l = Q(1, 40)
G0 = l + 2 * (1 + l) * l / (1 - l)
G1 = l + 2 * (1 + l) * (1 / (1 - l)**2 - 1)
print('  ', G0, float(G0), G1, float(G1))
assert G0 < Q(8, 100) and G1 < Q(14, 100) and Q(1, 50) + G0 < Q(1, 10) and Q(99, 100)**2 < 1 - Q(1, 100)
assert Q(315, 50) > Q(6283186, 10**6)

print('5. transversality, lambda = 1/40')
lam = 1 / 40
g = np.linspace(0, 2 * pi, 2000001)[:-1]
worst = 0.0
for _ in range(12):
    k = random.choice([1, 2, 3, 5, 9])

    def X(first):
        s, x = 0, np.zeros_like(g, dtype=complex)
        for j in range(9):
            c = first if j == 0 else random.choice((1, 2))
            if c == 2:
                x = x + lam**j * np.exp(1j * s * g)
            s += 1 if c == 1 else -1
        return x
    F = np.imag((lam * np.exp(-1j * g) - 1) * np.exp(1j * k * g) * (X(2) - X(1)))
    for eps in (.02, .005, .001):
        worst = max(worst, 2 * pi * float(np.mean(np.abs(F) <= eps)) / eps)
print(f'   largest measured value of |{{|F| <= eps}}|/eps: {worst:.3f} (bound 8)')
assert worst < 8

print('6. measured exponents')


def Iq(z, rs, q):
    z = np.sort(z)
    n = len(z)
    return np.array([np.mean(((np.searchsorted(z, z + r * (1 + 1e-9), 'right')
                               - np.searchsorted(z, z - r * (1 + 1e-9), 'left')) / n)**(q - 1)) for r in rs])


for lam, gam, N, m in ((.25, 1.0, 21, 15), (1 / 40, 2.0, 21, 9), (1 / 40, .7345, 21, 9)):
    z = np.zeros(1, complex); lin = np.ones(1, complex)
    u = np.exp(1j * gam)
    for _ in range(N):
        z = np.concatenate([z, z + lin]); lin = np.concatenate([lin * lam * u, lin * lam / u])
    d = lam * u - 1
    e0 = 1j * d / abs(d)
    y = (z * np.conj(e0)).real
    for q in (2, 4):
        dq = log(2**q - 1) / (2 * (q - 1) * log(1 / lam))
        ks = np.arange(1, m)
        I = Iq(y, 2.0 * lam**ks, q)
        two = (np.log(I[2:]) - np.log(I[:-2])) / (2 * log(lam) * (q - 1))
        print(f'   lambda={lam:.4f} gamma={gam} q={q}: d_q={dq:.5f}, s={log(2) / log(1 / lam):.5f}; '
              'exponent over two scales: ' + ' '.join(f'{t:.4f}' for t in two[-4:]))
print('done')
