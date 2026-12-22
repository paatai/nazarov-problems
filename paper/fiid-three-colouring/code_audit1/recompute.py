# Curated by Paata Ivanisvili
# Paper audit 1: independent recomputation of the numbers in Section 1, Lemmas 3.1-3.3 and Section 4, Step 4 (exact arithmetic).
# g_{d,k} is computed in three ways: by a Markov chain for the number of colours that have occurred, from (3.1), and by counting the
# sequences of colours with a given set of values (surjection numbers; for small d also by listing all sequences).
from fractions import Fraction as F
from itertools import product
from math import comb, floor

def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0)) for i in range(n)]
def pmul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r
def scal(c, a): return [c * x for x in a]
def ev(a, x):
    r = F(0)
    for c in reversed(a): r = r * x + c
    return r
def trim(a):
    a = a[:]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
X = [F(0), F(1)]; ONEMX = [F(1), F(-1)]

def g(d, k):
    """P(at most k-2 colours among d-1 variables): chain on the number i of colours seen"""
    st = {0: [F(1)]}
    for _ in range(d - 1):
        new = {}
        for i, p in st.items():
            stay = padd(X, scal(F(i, k), ONEMX))
            new[i] = padd(new.get(i, [F(0)]), pmul(p, stay))
            if i < k: new[i + 1] = padd(new.get(i + 1, [F(0)]), pmul(p, scal(F(k - i, k), ONEMX)))
        st = new
    r = [F(0)]
    for i, p in st.items():
        if i <= k - 2: r = padd(r, p)
    return trim(r)
def formula(d, k):
    r = [F(0)]
    for j in range(2, k + 1):
        base = [1 - F(j, k), F(j, k)]; p = [F(1)]
        for _ in range(d - 1): p = pmul(p, base)
        r = padd(r, scal(F((-1) ** j * (j - 1) * comb(k, j)), p))
    return trim(r)
def counted(d, k, listing=False):
    """sum over the number m of coloured variables; number of colour sequences of length m with at most k-2 different colours"""
    n = d - 1; r = [F(0)]
    for m in range(n + 1):
        if listing: c = sum(len(set(w)) <= k - 2 for w in product(range(k), repeat=m))
        else: c = sum(comb(k, i) * sum((-1) ** j * comb(i, j) * (i - j) ** m for j in range(i + 1)) for i in range(k - 1))
        p = [F(comb(n, m) * c, k ** m)]
        for _ in range(m): p = pmul(p, ONEMX)
        r = padd(r, [F(0)] * (n - m) + p)
    return trim(r)
def P(d, k):
    a = g(d, k); return trim([(1 - i) * c for i, c in enumerate(a)])        # g - x g'
def bernstein(a, lo, hi):
    """coefficients of y -> a(lo+(hi-lo)y) in the Bernstein basis of its degree"""
    n = len(a) - 1; q = [F(0)]; pw = [F(1)]; lin = [F(lo), F(hi) - F(lo)]
    for c in a: q = padd(q, scal(c, pw)); pw = pmul(pw, lin)
    q = q[:n + 1] + [F(0)] * (n + 1 - len(q))
    return [sum(F(comb(j, i), comb(n, i)) * q[i] for i in range(j + 1)) for j in range(n + 1)]
def sturm_roots(a, lo, hi):
    """number of different roots in (lo,hi]"""
    if len(trim(a)) == 1: return 0                      # nonzero constant
    def rem(u, v):
        u = u[:]
        while len(u) >= len(v) and any(u):
            c = u[-1] / v[-1]; s = len(u) - len(v)
            for i in range(len(v)): u[s + i] -= c * v[i]
            u = u[:-1]
        return trim(u) if u else [F(0)]
    seq = [trim(a), trim([i * c for i, c in enumerate(a)][1:])]
    while True:
        r = rem(seq[-2], seq[-1])
        if not any(r): break
        seq.append(scal(F(-1), r))
    def var(x):
        s = [ev(p, x) for p in seq]; s = [t for t in s if t != 0]; return sum(1 for i in range(len(s) - 1) if s[i] * s[i + 1] < 0)
    return var(F(lo)) - var(F(hi))

ok = True
def check(name, c):
    global ok
    ok &= bool(c); print(("ok   " if c else "FAIL ") + name)

for d in range(3, 14):
    for k in range(3, 8): assert g(d, k) == formula(d, k), (d, k)
    for k in range(3, 8): assert g(d, k) == counted(d, k), (d, k)
check("three computations of g agree for 3<=d<=13, 3<=k<=7", True)
check("and agree with a list of all colour sequences for (4,3), (5,3), (6,4), (7,4), (8,5)", all(g(d, k) == counted(d, k, True) for d, k in ((4, 3), (5, 3), (6, 4), (7, 4), (8, 5))))
# Lemma 2.1: g' = (d-1)(2/k) P(|N_{d-2}| = k-2)
def exact(m, k, r):
    st = {0: [F(1)]}
    for _ in range(m):
        new = {}
        for i, p in st.items():
            new[i] = padd(new.get(i, [F(0)]), pmul(p, padd(X, scal(F(i, k), ONEMX))))
            if i < k: new[i + 1] = padd(new.get(i + 1, [F(0)]), pmul(p, scal(F(k - i, k), ONEMX)))
        st = new
    return trim(st.get(r, [F(0)]))
check("(2.2) derivative formula", all(trim(padd([i * c for i, c in enumerate(g(d, k))][1:], [F(0)])) == trim(scal(F(2 * (d - 1), k), exact(d - 2, k, k - 2))) for d in range(3, 11) for k in range(3, 7)))
check("9 g_{4,3}", scal(F(9), g(4, 3)) == [1, 6, 12, -10])
check("minimum 9/25 at 2/5", ev(scal(F(9), P(4, 3)), F(2, 5)) == F(9, 25))
check("(4,3)", scal(F(9), P(4, 3)) == [1, 0, -12, 20])
sq = lambda a: pmul(a, a)
check("(4,3) factorisation", trim(padd([F(9, 25)], scal(F(20), pmul(sq([F(-2, 5), F(1)]), [F(1, 5), F(1)])))) == [1, 0, -12, 20])
check("(6,4)", scal(F(128), P(6, 4)) == [23, 0, -150, 60, 855, -660])
rhs = padd(padd([F(0)] * 4 + [F(660), F(-660)], scal(F(60), pmul(sq([F(-3, 5), F(1)]), [F(3, 10), F(1)]))), padd(scal(F(195), sq([F(-16, 65), F(0), F(1)])), [F(1529, 325)]))
check("(6,4) decomposition", trim(rhs) == [23, 0, -150, 60, 855, -660])
p95 = [12101, 0, -100128, -69888, 383040, 666624, -248640, -1556352, 991368]
check("(9,5) polynomial", scal(F(78125), P(9, 5)) == p95)
b1 = [2500000 * c for c in bernstein(P(9, 5), 0, F(1, 2))]; b2 = [2500000 * c for c in bernstein(P(9, 5), F(1, 2), 1)]
print("   ", [str(c) for c in b1]); print("   ", [str(c) for c in b2])
check("(9,5) Bernstein, left", b1 == [387232, 387232, 358624, 296416, 206560, 117856, 89416, 165052, 349873])
check("(9,5) Bernstein, right", b2 == [349873, 534694, 828700, 1237000, 1726000, 2200000, 2500000, 2500000, 2500000])
p126 = [388339, 0, -3441625, -3466650, 11647350, 28819560, 9297750, -45747900, -59176425, 20325800, 101081475, -57208250]
check("(12,6) polynomial", scal(F(2519424), P(12, 6)) == p126)
c1 = bernstein(P(12, 6), 0, F(1, 2)); c2 = bernstein(P(12, 6), F(1, 2), 1)
dn = lambda c: floor(c * 10 ** 4) / 10 ** 4
print("   ", [dn(c) for c in c1]); print("   ", [dn(c) for c in c2])
check("(12,6) Bernstein, left", [dn(c) for c in c1] == [.1541, .1541, .1479, .1344, .1135, .0867, .0580, .0345, .0260, .0411, .0845, .1549])
check("(12,6) Bernstein, right", [dn(c) for c in c2] == [.1549, .2253, .3228, .4462, .5885, .7356, .8668, .9594, 1, 1, 1, 1])
check("degree of P is d-1 for (9,5), (12,6)", len(P(9, 5)) == 9 and len(P(12, 6)) == 12)
for (d, k) in [(3, 3), (4, 3), (5, 4), (6, 4), (9, 5), (12, 6)]:
    check(f"Sturm: g-xg' has no root in [0,1] for {(d,k)}", sturm_roots(P(d, k), 0, 1) == 0 and ev(P(d, k), F(0)) > 0)
for (d, k) in [(5, 3), (7, 4), (10, 5), (13, 6)]:
    v = ev(P(d, k), F(2, 5)); check(f"g-xg' < 0 at 2/5 for {(d,k)}: {float(v):.5f}", v < 0)
# Theorem 1.5, Step 4
for (k, d, v) in [(2, 3, F(1, 2)), (3, 6, F(64, 81)), (4, 10, F(59049, 65536)), (5, 15, F(4 ** 15, 5 ** 13))]:
    s = F(k) ** 2 * (1 - F(1, k)) ** d; check(f"k^2(1-1/k)^d at {(k,d)} = {s} = {float(s):.4f}, and >=1 at d-1", s == v and s < 1 and (d == 3 or F(k) ** 2 * (1 - F(1, k)) ** (d - 1) >= 1))
for k, dmax in ((3, 4), (4, 6), (5, 9), (6, 12)):
    good = [d for d in range(3, dmax + 3) if sturm_roots(P(d, k), 0, 1) == 0 and ev(P(d, k), F(0)) > 0]
    check(f"(1.2) with k = {k} holds exactly for d <= {dmax} (Sturm, 3 <= d <= {dmax + 2})", good == list(range(3, dmax + 1)))
print("ALL OK" if ok else "SOME CHECK FAILED")
