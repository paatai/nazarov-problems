# Lemma 2.3 (interpolation) and one full step of the constructions; exact rational arithmetic.
import random, math
from fractions import Fraction as Fr
from mpmath import mp, mpf, mpc, exp as mexp, log as mlog, fabs
random.seed(7)

def nodes(M, Q, r):
    return [Q*k + r[k] for k in range(-(2*M-1), 2*M, 2)]

def lag(F, i, t):
    n = F[i]; v = Fr(1)
    for j, nu in enumerate(F):
        if j != i:
            v *= Fr(t-nu, n-nu)
    return v

def poly_with_zero(D, m, supp=None):
    # random integer trig polynomial (dict freq->coef) with spec in [-D,D] and a zero of order >= m:
    # multiply a random polynomial by (1-e^{ix})^m
    d = 2*D - m
    assert d >= 0
    c = [random.randint(-5, 5) for _ in range(d+1)]
    if all(x == 0 for x in c): c[0] = 1
    for _ in range(m):
        c = [ (c[i] if i < len(c) else 0) - (c[i-1] if i >= 1 else 0) for i in range(len(c)+1)]
    return {i-D: Fr(x) for i, x in enumerate(c) if x}

worst0 = 0; worstA = 0
for trial in range(160):
    M = random.randint(1, 9)
    Q = random.randint(2, 60)
    hi = (Q+1)//2 - 1          # r < Q/2
    ch = random.random()
    r = {k: (hi if ch < .2 else 0 if ch < .4 else random.randint(0, hi)) for k in range(-(2*M-1), 2*M, 2)}
    F = nodes(M, Q, r)
    assert len(set(F)) == 2*M and 0 not in F
    S = sum(Fr(1, abs(n)) for n in F)
    assert float(S) <= (5+math.log(M))/Q + 1e-12
    l0 = [abs(lag(F, i, 0)) for i in range(2*M)]
    assert max(l0) <= 2*M
    worst0 = max(worst0, float(max(l0))/(2*M))
    D = random.randint(1, 12); m = random.randint(1, 2*D)
    v = poly_with_zero(D, m)
    if not v: continue
    A = sum(abs(c) for c in v.values())
    g = [-sum(c*lag(F, i, t) for t, c in v.items()) for i in range(2*M)]
    # zero of order >= 2M of v+g
    for j in range(2*M):
        s = sum(c*(Fr(t)**j if j else 1) for t, c in v.items()) + sum(gi*(Fr(n)**j if j else 1) for gi, n in zip(g, F))
        assert s == 0
    gA = float(sum(abs(x) for x in g))
    DS = float(D*S)
    bound = 4*M*M*DS**m*math.exp(DS)*float(A)
    assert gA <= bound*(1+1e-12), (gA, bound)
    if bound > 0: worstA = max(worstA, gA/bound)
print("Lemma 2.3: ok, max |l_n(0)|/(2M) =", worst0, " max ratio ||g||_A/bound =", worstA)

# one-sided nodes for comparison (claim in Section 1.6)
for M in (7, 14, 28):
    F = [k*32*61 + 100 for k in range(1, 4*M, 2)]
    print("one-sided nodes, M =", M, " max|l_n(0)| = %.3g" % float(max(abs(lag(F, i, 0)) for i in range(2*M))))
