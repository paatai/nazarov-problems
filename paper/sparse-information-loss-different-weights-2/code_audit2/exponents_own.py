# Curated by Paata Ivanisvili
# Own exact test (fractions) of all statements on the exponents: (1.2), e(I) >= e, kappa(I) >= n, Corollary 2 (equivalences),
# Corollary 4, "p_min <= 2 => min eps_k = eps_1" (sheet), the example table, the exponents in Section 5.4 and in the proof of Thm 1(b).
from fractions import Fraction as F
import random, itertools
random.seed(7); H = F(1, 2)
def data(r):                                   # r: reciprocals 1/q_1 >= ... >= 1/q_{m+1}, sum 1
    m = len(r)-1; S = [sum(r[:k]) for k in range(m+2)]
    eps = {k: m+1-k+(k-S[k])/min(S[k], H) for k in range(1, m+1)}; kap = {k: m-k+k*max(F(2), 1/S[k]) for k in range(1, m+1)}
    for k in eps:
        if S[k] <= H: assert eps[k] == kap[k] == m-k+k/S[k]
        if S[k] >= H: assert eps[k] == m+1+k-2*S[k] and kap[k] == m+k
    return m, S, eps, kap
def vec(m):
    mode = random.random()
    if mode < .25: a = [random.randint(1, 4) for _ in range(m+1)]
    elif mode < .5: a = [random.randint(1, 60) for _ in range(m+1)]
    elif mode < .75: a = [random.randint(90, 110) for _ in range(m+1)]
    else: a = [random.choice([1, 2, 3])*10**random.randint(0, 2) for _ in range(m+1)]
    s = sum(a); return sorted((F(x, s) for x in a), reverse=True)
cnt = {}; bad = 0
for _ in range(60000):
    m = random.randint(2, 8); r = vec(m); M = m+1; m, S, eps, kap = data(r); last = r[-1]
    e0 = min([eps[k] for k in range(1, m)]+[2*m-2+2*last]); n0 = min([kap[k] for k in range(1, m)]+[F(2*m-1)])
    if _ % 6 == 0:                             # all index sets I (proper, non-empty)
        for sz in range(1, M):
            for C in itertools.combinations(range(M), sz):
                T = sum(r[j] for j in C); s = sz; Isz = M-s; th = min(T, H)
                e = Isz+(s-T)/th if Isz >= 2 else (m-T)/th
                kI = e if T <= H else e+2*T-1
                assert e >= e0 and kI >= n0
                if Isz >= 2: assert e >= eps[s] and kI >= kap[s] and kI == m-s+s*max(F(2), 1/T)
    mn = min(eps.values()); agree = mn == e0; q1 = 1/r[0]
    if m >= 5: cond = True
    elif m == 4: cond = q1 <= 3+2*last or r[0]+r[1] >= 1/(2+last)
    elif m == 3: cond = q1 <= 2+2*last
    else: cond = False
    assert agree == cond, (m, r)
    if q1 <= 2: assert mn == eps[1] == m+2-2*r[0] and n0 == m+1 == min(kap.values())
    if m >= 3: assert n0 == min(kap[k] for k in range(1, m)) == min(kap.values())
    if m == 2 and q1 > 2: assert n0 == 3 and min(kap.values()) == 1+q1 <= 4
    if m == 3: assert min(kap.values()) == (2+max(F(2), q1) if q1 <= 3 else 5)
    for k in eps: assert (k-S[k])/eps[k] < min(S[k], H) and (k-S[k])/min(S[k], H)+M-k == eps[k] and k/min(S[k], H)+m-k == kap[k]
    if m == 2: assert eps[1] == (4-2*r[0] if q1 <= 2 else 1+q1) and eps[2] == 3+2*last
    cnt[(m, agree)] = cnt.get((m, agree), 0)+1
print('all identities, inequalities and equivalences true; cases (m, bounds agree):', dict(sorted(cnt.items())))
for m in range(3, 8):
    r = [F(1, m+1)]*(m+1); _, S, eps, kap = data(r); p = F(m+1, m); a, b = min(eps.values()), min(kap.values())
    e0 = min([eps[k] for k in range(1, m)]+[2*m-2+2*r[-1]]); print('m=%d: min eps = %s at k=%s; gamma_2 in [%s, %s]; min kappa = %s at k=%s; beta_2 = %s' % (m, a, [k for k in eps if eps[k] == a], 1/(p*a), 1/(p*e0), b, [k for k in kap if kap[k] == b], 1+1/b))
