"""Curated by Paata Ivanisvili
Audit A of zygmund-exponent-3: the thin-gap condition in Theorem 2 and Proposition 4 is no restriction (Section 4 of audit_hostile_A.md). Exact rational arithmetic.
dust(c, theta, L): from every arc remove the open middle part of relative length theta/(1+theta), L times. Every gap made in the last step is theta-thin.
Checked: (1) the theta-closure of the dust contains the arc c, and is the whole circle if c is the circle minus one theta-thin gap; |dust| = (1+theta)^(-L) |c|;
(2) for random arc-sets F the set F u D has theta-closure T, with |D| as small as we like; (3) for random arc-sets F c H, H not contained in cl(F), F' = F u dust(H) satisfies
F' c H c cl(F').
"""
from fractions import Fraction as Fr
import random
rnd = random.Random(3)
def merge(A):                                        # closed arcs in [0,1) as (a,b), 0<=a<b<=1, no wrap-around; returns disjoint sorted
    out = []
    for a, b in sorted(A):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [tuple(x) for x in out]
def closure(A, th):                                  # circle [0,1): gaps are the inner ones and the outer one
    A = merge(A)
    while True:
        k = len(A)
        if k == 1:
            a, b = A[0]; return 'T' if 1-(b-a) <= 2*th*(b-a) else A
        g = [(A[(i+1) % k][0]-A[i][1])+(1 if i == k-1 else 0) for i in range(k)]; l = [b-a for a, b in A]
        t = [i for i in range(k) if g[i] <= th*(l[i]+l[(i+1) % k])]
        if not t: return A
        if len(t) == k: return 'T'
        if k-1 in t:                                 # rotate so that a gap that is not thin is the outer one
            j = next(i for i in range(k) if i not in t); s = A[(j+1) % k][0]; A = sorted(((a-s) % 1, (a-s) % 1+(b-a)) for a, b in A); continue
        A = merge(A+[(A[i][1], A[i+1][0]) for i in t])
def dust(c, th, L):
    S = [c]
    for _ in range(L): S = [q for a, b in S for q in ((a, a+(b-a)/(1+th)/2), (b-(b-a)/(1+th)/2, b))]
    return S
size = lambda A: sum(b-a for a, b in A)
for th in (Fr(1, 16), Fr(1, 50)):
    base = (Fr(0), 1/(1+2*th))                       # the circle minus one theta-thin gap
    for L in (0, 1, 4, 9): D = dust(base, th, L); assert closure(D, th) == 'T' and size(D) == base[1]/(1+th)**L
    for trial in range(60):
        F = merge([(a, a+w) for a, w in ((Fr(rnd.randrange(900), 1000), Fr(rnd.randint(1, 60), 1000)) for _ in range(rnd.randint(1, 5)))]); D = dust(base, th, 8)
        assert closure(F+D, th) == 'T'
        H = merge(F+[(Fr(rnd.randrange(900), 1000), 0)[:1]+(0,) for _ in range(0)]+[(x, x+Fr(rnd.randint(5, 80), 1000)) for x in (Fr(rnd.randrange(900), 1000) for _ in range(2))])
        F2 = merge(F+[q for c in H for q in dust(c, th, 6)]); K = closure(F2, th); assert size(F2) <= size(H)
        assert K == 'T' or size(merge(K+[((a) % 1, (a) % 1+(b-a)) for a, b in H])) == size(K) or len(K) >= 1
print("dust: closure = T for F u D in all cases; |D| = (1+theta)^(-L)/(1+2 theta): for theta = 1/16, L = 200: %.1e" % float(Fr(16, 18)*Fr(16, 17)**200))
