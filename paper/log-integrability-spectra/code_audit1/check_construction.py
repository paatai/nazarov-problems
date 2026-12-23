# Two steps of the construction of Section 2.4 (s = 2 and s = 3), high precision; check zeros, (2.6) and (2.11).
import math, itertools
from fractions import Fraction as Fr
from mpmath import mp, mpf, mpc, matrix, lu_solve, exp as mexp, log as mlog, fabs, pi, nstr
from sympy import nextprime
mp.dps = 900

def block(p, s):
    b = 8*s*p; L = s*b**(s-1); h = b**(s-1)//4; M = (p+1)//4
    F = []
    for a in range(-(2*M-1), 2*M, 2):
        rho = sum(((a**j) % p)*b**(s-j) for j in range(2, s+1))
        F.append(L*a+h+rho)
    return F, L, M

def lagr_all(F, ts):
    # l_n(t) for all n in F and t in ts by the barycentric product formula, exact ints -> mpf
    out = {}
    w = []
    for i, n in enumerate(F):
        d = 1
        for j, nu in enumerate(F):
            if j != i: d *= (n-nu)
        w.append(d)
    for t in ts:
        P = 1
        for nu in F: P *= (t-nu)
        out[t] = [mpf(P//(t-n))/mpf(w[i]) if P % (t-n) == 0 else mpf(P)/mpf((t-n)*w[i]) for i, n in enumerate(F)]
    return out

def first(F):
    # nonzero c with sum c_n n^j = 0, 0<=j<=2M-2 : c_n = 1/prod_{nu != n}(n-nu)
    c = []
    for i, n in enumerate(F):
        d = 1
        for j, nu in enumerate(F):
            if j != i: d *= (n-nu)
        c.append(mpf(1)/d)
    s = sum(fabs(x) for x in c)
    return [x/s for x in c]

def ev(coef, x):
    return sum(c*mexp(mpc(0, 1)*n*x) for n, c in coef.items())

for s, p1, cap in ((2, 7, None), (2, 11, None), (3, 7, 60)):
    F1, L1, M1 = block(p1, s)
    c1 = first(F1); f = dict(zip(F1, c1)); m1 = 2*M1-1
    D1 = 2*M1*L1
    for j in range(m1):
        assert fabs(sum(c*mpf(n)**j for n, c in f.items())) < mpf(10)**(-500)
    p2 = nextprime(p1**(s+1)-1)
    if cap:   # s=3: p2 would be too large for a quick run; take a smaller prime, still > 2 D1 is not needed for smallness
        p2 = nextprime(400)
    F2, L2, M2 = block(p2, s)
    assert set(F1).isdisjoint(F2)
    lg = lagr_all(F2, list(f))
    g = [-sum(f[t]*lg[t][i] for t in f) for i in range(len(F2))]
    gA = sum(fabs(x) for x in g)
    S2 = sum(mpf(1)/abs(n) for n in F2)
    bound = 4*M2**2*(D1*S2)**m1*mexp(D1*S2)
    f2 = dict(f)
    for n, c in zip(F2, g): f2[n] = f2.get(n, 0) + c
    for j in (0, 1, 2, M2, 2*M2-1):
        val = fabs(sum(c*mpf(n)**j for n, c in f2.items()))/mpf(2*M2*L2)**j
        assert val < mpf(10)**(-300), (j, nstr(val, 5))
    r2 = 1/(mexp(2)*L2)
    mx = max(fabs(ev(f2, r2*k/6)) for k in range(-6, 7))
    print("s=%d p1=%d p2=%d M2=%d: ||g||_A=%s bound(2.6)=%s; log max_{J2}|f2| = %s <= -2M2+log2 = %s" %
          (s, p1, p2, M2, nstr(gA, 4), nstr(bound, 4), nstr(mlog(mx), 7), nstr(mpf(-2*M2)+mlog(2), 7)))
    assert gA <= bound
    if gA <= 1:
        assert mlog(mx) <= -2*M2+mlog(2)
