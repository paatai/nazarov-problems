# Curated by Paata Ivanisvili
# Lemma 3.4 of main_v2.tex in exact rational arithmetic: P_l^k(0) = P_l^{(k)}(0) up to the sign, and
# (l-k)!/(l+k)! P_l^k(0)^2 = w_{(l+k)/2} w_{(l-k)/2} (0 if l-k is odd); the sum over |k|<=l is 1 (e_0 is a unit vector).
from fractions import Fraction as Fr
from math import comb, factorial
w = lambda a: Fr(comb(2*a, a), 4**a)
P = [[Fr(1)], [Fr(0), Fr(1)]]
LM = 40
for l in range(1, LM):
    n = [Fr(0)]*(l+2)
    for i, c in enumerate(P[l]): n[i+1] += Fr(2*l+1, l+1)*c
    for i, c in enumerate(P[l-1]): n[i] -= Fr(l, l+1)*c
    P.append(n)
ok = True
for l in range(LM+1):
    s = Fr(0)
    for k in range(l+1):
        v = Fr(factorial(l-k), factorial(l+k))*(P[l][k]*factorial(k))**2
        ok &= v == (w((l+k)//2)*w((l-k)//2) if (l-k) % 2 == 0 else 0); s += v*(2 if k else 1)
    ok &= s == 1
print('Lemma 3.4 and sum over k = 1, exact, for all l <= %d:' % LM, ok)
