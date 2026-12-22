"""Curated by Paata Ivanisvili
Audit A of zygmund-exponent-3: the thin-gap condition in Theorem 2 and in Proposition 4 is no restriction (Section 4 of audit_hostile_A.md). Exact rational arithmetic.
dust(c, theta, L): from the arc c remove the open middle part of relative length theta/(1+theta); repeat this L times in every remaining arc. |dust| = (1+theta)^(-L) |c|.
Checked: (1) cl_theta(dust(c)) is the circle if c is the circle minus one theta-thin gap; (2) hence cl_theta(F u dust) is the circle for every arc-set F;
(3) for arbitrary arc-sets F c H the set F' = F u dust(H) satisfies F c F' c H c cl_theta(F'); no gap of F in H has to be thin.
"""
from fractions import Fraction as Fr
import random
rnd = random.Random(3)
def merge(A):
    out = []
    for a, b in sorted(A):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [tuple(x) for x in out]
def cut(A):                                          # arcs (a,b) with 0<=a<1, b<=a+1, cut at 1 and merged in [0,1]
    return merge([p for a, b in A for p in (((a, b),) if b <= 1 else ((a, Fr(1)), (Fr(0), b-1)))])
size = lambda A: sum(b-a for a, b in cut(A))
inside = lambda A, B: size(list(A)+list(B)) == size(B)
def closure(A, th):                                  # disjoint closed arcs; 'T' = whole circle
    A = merge(A)
    while True:
        k = len(A); l = [b-a for a, b in A]
        if k == 1: return 'T' if 1-l[0] <= 2*th*l[0] else A
        g = [A[i+1][0]-A[i][1] for i in range(k-1)]+[A[0][0]+1-A[-1][1]]
        t = [g[i] <= th*(l[i]+l[(i+1) % k]) for i in range(k)]
        if all(t): return 'T'
        if not any(t): return A
        s = next(i for i in range(k) if not t[i])+1  # start after a gap that is not thin
        order = [(A[(s+i) % k], t[(s+i-1) % k], g[(s+i-1) % k]) for i in range(k)]; new = []; pos = None
        for (a, b), thin, gap in order:
            if new and thin: new[-1][1] += gap+(b-a)
            else:
                start = a if not new else new[-1][1]+gap
                new.append([start, start+(b-a)])
        A = sorted((a % 1, a % 1+(b-a)) for a, b in new)
        if len(A) > 1 and A[-1][1] > 1:              # rotate so that no arc crosses 1; remember nothing: only used through 'shift'
            closure.shift += A[-1][1]-1; d = A[-1][1]-1; A = sorted(((a-d) % 1, (a-d) % 1+(b-a)) for a, b in A)
def cl(A, th):
    closure.shift = Fr(0); K = closure(A, th)
    return K if K == 'T' else [((a+closure.shift) % 1, (a+closure.shift) % 1+(b-a)) for a, b in K]
def dust(c, th, L):
    S = [c]
    for _ in range(L): S = [q for a, b in S for q in ((a, a+(b-a)/(1+th)/2), (b-(b-a)/(1+th)/2, b))]
    return S
cnt = [0, 0]
for th in (Fr(1, 16), Fr(1, 50)):
    base = (Fr(0), 1/(1+2*th))
    for L in (0, 1, 4, 9): D = dust(base, th, L); assert cl(D, th) == 'T' and size(D) == base[1]/(1+th)**L
    for trial in range(150):
        F = merge([(a, a+w) for a, w in ((Fr(rnd.randrange(900), 1000), Fr(rnd.randint(1, 60), 1000)) for _ in range(rnd.randint(1, 5)))])
        assert cl(F+dust(base, th, 7), th) == 'T'; cnt[0] += 1
        H = merge(F+[(a, a+Fr(rnd.randint(5, 80), 1000)) for a in (Fr(rnd.randrange(900), 1000) for _ in range(3))])
        F2 = merge(F+[q for c in H for q in dust(c, th, 6)]); K = cl(F2, th)
        assert inside(F, F2) and inside(F2, H) and (K == 'T' or inside(H, K)); cnt[1] += (K0 := cl(F, th)) != 'T' and not inside(H, K0)
print("(1), (2): closure = circle in all %d cases; |dust| for theta = 1/16, L = 200: %.1e" % (cnt[0], float(Fr(16, 18)*Fr(16, 17)**200)))
print("(3): H c cl_theta(F u dust(H)) in all %d cases; in %d of them H is not contained in cl_theta(F)" % (cnt[0], cnt[1]))
