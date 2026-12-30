# Curated by Paata Ivanisvili
# Paper audit 2 of paper/cantor-sums-algebraic: Remark 1.4 (table), Remark 1.3 (Mahler measure), condition (2.2), Remark 11.2.
from mpmath import mp, mpf, log, polyroots, fabs, floor
mp.dps = 60
def big(P):                       # P = coefficients, highest first; returns the root > 2 and the Mahler measure
    r = polyroots(P, maxsteps=500, extraprec=500)
    real = [z.real for z in r if fabs(z.imag) < mpf(10)**-40 and z.real > 2]
    th = max(real); M = mpf(abs(P[0]))
    for z in r: M *= max(1, abs(z))
    return th, M, r
N = {'5/2': [2, -5], '7/3': [3, -7], '(5+sqrt3)/2': [2, -10, 11], '3+sqrt2': [1, -6, 7], 'sqrt10': [1, 0, -10],
     '2+sqrt3': [1, -4, 1], '1+sqrt2': [1, -2, -1], 'tau': [1, -2, -2, -2, 1]}
for q in (3, 4, 5, 6, 9, 24, 25, 26): N[str(q)] = [1, -q]
def norm(P): return mpf(P[-1]) / P[0]          # up to sign
pairs = [('5/2', '5'), ('7/3', '9'), ('(5+sqrt3)/2', '3'), ('3+sqrt2', '3'), ('sqrt10', '3'), ('2+sqrt3', '3'), ('1+sqrt2', '3'), ('1+sqrt2', '4'),
         ('1+sqrt2', '5'), ('1+sqrt2', '25'), ('1+sqrt2', '26'), ('tau', '4'), ('3', '4'), ('3', '5'), ('3', '6')]
print('Curated by Paata Ivanisvili')
print('pair, d_a+d_b, (1/a-2)(1/b-2), M(1/a)>1/a or M(1/b)>1/b, sup of t in Remark 11.2')
for x, y in pairs:
    (b, Mb, _), (g, Mg, _) = big(N[x]), big(N[y])
    s = log(2)/log(b) + log(2)/log(g); gap = (b-2)*(g-2)
    NP = (Mb > b*(1+mpf(10)**-30)) or (Mg > g*(1+mpf(10)**-30))
    if s > 1:
        two_kappa = min(2**(1-1/s)-1, mpf(1)/2); t = 1 + 1/(1-two_kappa); ts = mp.nstr(t, 8)
    else: ts = '-'
    print('(%s,%s): %s  %s  %s  %s' % (x, y, mp.nstr(s, 9), mp.nstr(gap, 6), 'every real' if NP else 'algebraic', ts))
print('integer pairs p<q with d>1:', [(p, q) for p in range(3, 9) for q in range(p+1, 40) if log(2)/log(p)+log(2)/log(q) > 1])
print('q with d(1+sqrt2)+d(q)>1 and gap condition:', [q for q in range(3, 40) if log(2)/log(big(N['1+sqrt2'])[0])+log(2)/log(q) > 1 and (big(N['1+sqrt2'])[0]-2)*(q-2) > 1])
t, M, r = big(N['tau']); print('tau =', mp.nstr(t, 12), 'moduli of the conjugates', [mp.nstr(abs(z), 8) for z in r])
