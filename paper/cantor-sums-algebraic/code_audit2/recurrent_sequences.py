# Curated by Paata Ivanisvili
# Paper audit 2 of paper/cantor-sums-algebraic: tests of Lemma 3.4 (recurrent integer sequences), Lemma 4.1 (d) and Lemma 3.1.
# Lemma 3.4 (iv): the longest integer sequence with the recurrence of P and |Delta_m - rho^m u_0| <= 2 is searched for a given size
# of the first terms.  With a second place of absolute value > 1 it has to be short (length <= C(1 + h(alpha))); for Pisot numbers it is infinite.
from fractions import Fraction as Fr
from itertools import product
import math, random
from decimal import Decimal as De, getcontext
getcontext().prec = 80
random.seed(7)
P = {'5/2': [-5, 2], '3+sqrt2': [7, -6, 1], '(5+sqrt3)/2': [11, -10, 2], '1+sqrt2 (Pisot)': [-1, -2, 1], '2+sqrt3 (Pisot)': [1, -4, 1]}
R2, R3 = De(2).sqrt(), De(3).sqrt()
RHO = {'5/2': De('2.5'), '3+sqrt2': 3+R2, '(5+sqrt3)/2': (5+R3)/2, '1+sqrt2 (Pisot)': 1+R2, '2+sqrt3 (Pisot)': 2+R3}
def longest(name, B, cap=60):
    a = P[name]; D = len(a)-1; best = (0, None)
    for init in product(range(-B, B+1), repeat=D):
        if init == (0,)*D: continue
        s = list(init)
        while len(s) < cap:
            num = -sum(a[i]*s[len(s)-D+i] for i in range(D))
            if num % a[D]: break
            s.append(num//a[D])
        # largest M such that |s_m - rho^m u0| <= 2 for all m <= M with a real u0: intersect the intervals for u0
        lo, hi, M = De('-Infinity'), De('Infinity'), -1
        for m, x in enumerate(s):
            r = RHO[name]**m; lo, hi = max(lo, (x-2)/r), min(hi, (x+2)/r)
            if lo > hi: break
            M = m
        if M > best[0]: best = (M, init)
    return best
print('Curated by Paata Ivanisvili')
for name in P:
    print('Lemma 3.4 (iv)', name, [(B, longest(name, B)[0]) for B in ((5, 50, 500, 5000) if len(P[name]) == 2 else (3, 10, 30, 100))], '(size of the first terms, largest M; cap 59)')
# Lemma 4.1 (d) in exact arithmetic for b = 5/2 and b = 7/3
for a0, a1 in ((-5, 2), (-7, 3)):
    b = Fr(-a0, a1); ok = True
    for _ in range(300):
        w = Fr(random.randint(-10**9, 10**9), 10**9+7)*2
        k = [math.floor(b**j*w+Fr(1, 2)) for j in range(40)]
        c = [None]+[a1*k[j]+a0*k[j-1] for j in range(1, 40)]
        pre = [k[j]/b**j for j in range(40)]
        for t in range(0, 40):
            for T in (t, min(39, t+1), 39): ok &= pre[T] == pre[t]+Fr(1, a1)*sum(Fr(c[j])/b**j for j in range(t+1, T+1))
        ok &= all(2*abs(x) <= a1-a0 for x in c[1:]) and all(abs(w-pre[j])*b**j <= Fr(1, 2) for j in range(40))
    print('Lemma 4.1 (a),(c),(d) exact, b =', b, ok)
# Lemma 3.1: rho_v = log|beta|_v - theta log|gamma|_v (not normalised) at the other places
L = math.log
def show(name, bn, gn, places):
    th = L(bn)/L(gn); print('Lemma 3.1', name, [(v, round(L(x)-th*L(y), 4)) for v, x, y in places])
show('(5/2,5)', 2.5, 5, [('2', 2, 1), ('5', 1/5, 1/5)])
show('(7/3,9)', 7/3, 9, [('3', 3, 1/9), ('7', 1/7, 1)])
show('(3,2+sqrt3)', 3, 2+3**.5, [('conjugate', 3, 2-3**.5), ('3', 1/3, 1)])
show('(1+sqrt2,2+sqrt3), both units', 1+2**.5, 2+3**.5, [('(+,-)', 1+2**.5, 2-3**.5), ('(-,+)', 2**.5-1, 2+3**.5), ('(-,-)', 2**.5-1, 2-3**.5)])
