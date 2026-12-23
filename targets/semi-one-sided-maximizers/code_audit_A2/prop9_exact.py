# Curated by Paata Ivanisvili
# Proposition 9 of constructor_A2.md: the identity as an identity of polynomials in x (rational arithmetic), k <= 24; the coefficient bound at rational points; Section 4, last item (coefficient of V^2-|v|^2 at z^k).
from fractions import Fraction as F
from math import comb, factorial
def lag(n, al): return [F((-1)**j*(comb(n+al, n-j) if n+al >= 0 else (1 if n == j == 0 else 0)), factorial(j)) for j in range(n+1)]                   # L_n^{(al)}, al = 0, 1
def lagm(n): return [F(1)] if n == 0 else [F(0)]+[F((-1)**j*comb(n-1, n-j), factorial(j)) for j in range(1, n+1)]                                      # L_n^{(-1)}
def mul(a, b):
    c = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return c
def add(a, b, t=1): n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+t*(b[i] if i < len(b) else 0) for i in range(n)]
def trim(a):
    while a and a[-1] == 0: a = a[:-1]
    return a
ok = 0
for n in range(1, 12): assert trim(add(add(lagm(n), lag(n-1, 0)), lag(n, 0), -1)) == []                                                                # L_n = L_{n-1}+L_n^{(-1)}
for k in range(2, 25):
    L = [F(0)]
    for i in range(k): L = add(L, mul(lagm(i), lagm(i)))
    L = add(L, mul(lag(k-1, 0), lag(k-1, 0)), -1); R = [F(0)]
    for n in range(k-1): R = add(R, mul(lag(n, 0), lag(n, 0)), F(1, n+1))
    R = add(R, mul(lag(k-2, 1), lag(k-2, 1)), F(1, k-1))
    for n in range(k-2): R = add(R, mul(lag(n, 1), lag(n, 1)), F(1, (n+1)*(n+2)))
    assert trim(add(L, [F(0)]+R, -1)) == []; ok += 1
ev = lambda p, x: sum(c*x**i for i, c in enumerate(p)); bad = 0; mx = 0
for k in range(1, 21):
    for t in range(1, 160): x = F(t, 4); b = [ev(lagm(i), x) for i in range(k+1)]; q = b[k]**2/(x*x*sum(c*c for c in b[:k])); bad += q > 1; mx = max(mx, q)
print('identity: exact for k = 2..24 (%d cases); L_k^{(-1)}(x)^2 <= x^2 sum_{i<k} L_i^{(-1)}(x)^2 at 159 rational points x <= 39.75, k <= 20: %d violations, largest quotient %.6f' % (ok, bad, float(mx)))
