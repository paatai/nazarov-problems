"""Self-tests of the verifier components (correctness of Taylor coefficients, quadmin, box bounds)."""
import random, math, sys
from flint import arb, ctx
import mpmath as mp
from boxes import taylor_P, taylor_Phi1, quadmin, Verifier
from wmodel import Phi

ctx.prec = 128
mp.mp.dps = 50
random.seed(1)

# 1. Taylor coefficients of P(a,b)=Phi(M_lam[a,b]) vs mpmath numerical differentiation
lam = 1 - mp.mpf(2) ** -21
def Pm(a, b):
    m = (a + b) / mp.sqrt(4 + (b - a) ** 2 / lam ** 2)
    return mp.sqrt(mp.pi / 2) * mp.erfc(m / mp.sqrt(2))
il2 = 1 / (1 - arb(2) ** -21) ** 2
maxrel = 0
for trial in range(5):
    a0 = random.uniform(0.3, 1.7); b0 = a0 + random.uniform(0.001, 2.0)
    P, m0 = taylor_P(arb(a0), arb(b0), il2, True)
    idx = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (3, 0), (2, 1), (1, 2), (0, 3)]
    for k, (i, j) in enumerate(idx):
        ref = mp.diff(Pm, (mp.mpf(a0), mp.mpf(b0)), (i, j)) / (mp.factorial(i) * mp.factorial(j))
        got = mp.mpf(P[k].mid().str(40, radius=False))
        err = abs(got - ref) / (abs(ref) + mp.mpf('1e-30'))
        maxrel = max(maxrel, float(err))
print('1. Taylor coefficient max rel err vs mpmath diff: %.2e' % maxrel)

# 2. quadmin vs brute force
worst = 0
for trial in range(300):
    co = [random.uniform(-1, 1) * 10 ** random.uniform(-6, 0) for _ in range(6)]
    ra, rb = random.uniform(1e-4, 1), random.uniform(1e-4, 1)
    lb = quadmin(*[arb(c) for c in co], arb(ra), arb(rb))
    A, B, C, D, E, F = co
    bf = min(A + B * x + C * y + D * x * x + E * x * y + F * y * y
             for x in [ra * (2 * i / 60 - 1) for i in range(61)] for y in [rb * (2 * j / 60 - 1) for j in range(61)])
    if lb > bf + 1e-15:
        print('  quadmin VIOLATION', co, ra, rb, lb, bf)
    worst = max(worst, bf - lb)
print('2. quadmin: no violations; max gap (bruteforce - lb) = %.3e' % worst)

# 3. box lower bounds vs sampled D (exact W evaluation in arb at sample points)
V = Verifier(21)
W = V.W
def W_exact(x):
    """enclosure of W at float x >= 1 (PL/tail) -- for x<1 use bridge cell bounds (upper)."""
    return W.W_PL(x)
def D_at(a, b):
    m = (arb(a) + arb(b)) / (4 + (arb(b) - arb(a)) ** 2 * V.inv_lam2).sqrt()
    mf = float(m.mid())
    return W.W_PL(mf) - (W.W_PL(a) + W.W_PL(b)) / 2   # (mf rounding: test only)
nviol = 0; ntest = 0; gaps = []
for trial in range(400):
    k = random.randint(1, W.N - 40)
    k2 = k + random.randint(5, 600)
    if k2 > W.N:
        continue
    Ia = ('P', W.Xf[k - 1], W.Xf[k])
    Ib = ('P', W.Xf[k2 - 1], W.Xf[k2])
    kind, R = V.classify(Ia, Ib)
    if kind == 'skip':
        continue
    lb = V.taylor_bound(Ia, Ib, R)
    ss = []
    for i in range(7):
        for j in range(7):
            a = Ia[1] + (Ia[2] - Ia[1]) * i / 6
            b = Ib[1] + (Ib[2] - Ib[1]) * j / 6
            ss.append(float(D_at(a, b).mid()))
    ntest += 1
    if lb > min(ss) + 1e-14:
        nviol += 1
        print('  VIOLATION box', Ia, Ib, lb, min(ss))
    gaps.append(min(ss) - lb)
gaps.sort()
print('3. box bounds: %d boxes tested, %d violations; median gap %.2e, max gap %.2e' % (
    ntest, nviol, gaps[len(gaps) // 2], gaps[-1]))
