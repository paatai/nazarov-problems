# Curated by Paata Ivanisvili
# own numerical test of the two examples with the simplest structure: exponents of J in Proposition 4.1 (radial part) and the arithmetic of all exponents
from fractions import Fraction as F
import itertools, random
random.seed(3); bad = 0
def one(ps):                      # ps = p_1..p_m
    m = len(ps); ip = sum(1/p for p in ps); assert ip < 1
    p = 1/ip; pp = p/(p-1); al = ps+[pp]; M = m+1
    pmin, pmax = min(al), max(al); be = [1-1/q for q in al]
    assert sum(1/q for q in al) == 1 and sum(be) == m
    g1 = 1/(m*p+min(p-1, p/max(ps))); assert g1 == 1/(p*(m+1/pmax))
    # Prop 4.1: K = J^{m+1-1/P}, P = pmax', N = J^m, A = J^{m+1}
    P = pmax/(pmax-1); assert m+1-1/P == m+1/pmax and F(1)/(m+1/pmax) == p*g1
    # hidden cubes against the others
    for i in range(M): assert 2*(m-be[i]) >= m+1/al[i] >= m+1/pmax
    bmin = 1-1/pmin; psi = min(m+2*bmin, 2*(m-1)+2/pmax)
    for i in range(M):
        for r in range(1, M+1):
            for I in itertools.combinations(range(M), r):
                if i in I and r < M:
                    e = (r+2*sum(be[l] for l in range(M) if l not in I)) if r >= 2 else 2*(m-be[i]); assert e >= psi, (ps, I, e, psi)
    if pmin <= 2:                 # Prop 5.4: chi = J^{1/2}
        P = pmin/(pmin-1); assert P >= 2; k = 1/P+F(m, 2); n = 1+F(m-1, 2); a = 1+F(m, 2)
        assert (a-n)/k == 1/(m+2*bmin) and a/n == 1+F(1, m+1)
    else:
        P = pmin/(pmin-1); x = 1-1/P; k = 1/P+m*x; n = 1/P+m*x; a = 1+m*x          # Section 7.1
        assert (a-n)/k == 1/(m-1+pmin)
        P = pmax/(pmax-1); assert P < 2; k = m-1/P+F(1, 2); assert F(1, 2)/k == 1/(2*m-1+2/pmax)   # Prop 7.1
        assert psi <= m-1+pmin and psi <= 2*m-1+2/pmax
    if m == 2:
        psi2 = 4-2/pmin if pmin <= 2 else min(1+pmin, 3+2/pmax)
        h = lambda q: 2-2/q if q <= 2 else q-1
        assert 2+h(pmin) >= psi2 and all(3+2/q >= psi2 for q in al) and psi2 >= psi
    return True
cnt = 0
for _ in range(200000):
    m = random.choice([2, 2, 3, 4, 5]); ps = [F(random.randint(5, 60), random.randint(1, 12)) for _ in range(m)]
    if all(q > 1 for q in ps) and sum(1/q for q in ps) < 1: one(ps); cnt += 1
print('exponent arithmetic: no contradiction for', cnt, 'random choices of (m; p_1..p_m)')
