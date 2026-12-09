"""Hostile audit B, item 5: independent re-evaluation of the numerical obstruction V (constructor_B.md 5.3).

Example: kappa = 0, mu = density prop. to exp(-lam x) on K = (0,1), lam = 3.835734831176888 * 1.2010911045230035,
delta = 0.24551885394125328, B = union of 4 open intervals (exact float reprs from code_B/configs.py config(0,19)).
Independent of code_B: the core is computed with exact rationals from the endpoint (one-sided) characterization,
the forced time function is recomputed from scratch at 60 digits, and the final bound is enclosed with mpmath
interval arithmetic (crossing points certified by sign changes)."""
from fractions import Fraction as Fr
import mpmath as mp

LAM_S = ('3.835734831176888', '1.2010911045230035')
DELTA_S = '0.24551885394125328'
B_S = [('0.1710214400206741', '0.2053970499797168'), ('0.5321604734743441', '0.5936392227142698'),
       ('0.711486824117758', '0.7494289940071309'), ('0.8259572221703992', '0.8750857303775903')]

# ---------- 1. exact core (depends only on A = K \ B and K = (0,1), not on mu) ----------
d = Fr(DELTA_S)
B = [(Fr(l), Fr(r)) for l, r in B_S]

def Bmeas(x, y):
    return sum(max(Fr(0), min(r, y) - max(l, x)) for l, r in B)

def in_core(x):
    """x in K, not in closure(B): one-sided endpoint conditions (two-sided intervals follow by additivity)."""
    if any(l <= x <= r for l, r in B):
        return False
    for l, r in B:
        if r > x and Bmeas(x, r) > d * (r - x):
            return False
        if l < x and Bmeas(l, x) > d * (x - l):
            return False
    return True

# On (0, l1): binding constraints are x <= r_j - (sum_{i<=j}|B_i|)/delta.
cum = Fr(0); x0 = Fr(1)
for l, r in B:
    cum += r - l
    x0 = min(x0, r - cum / d)
print("x0 (exact rational, decimal) =", float(x0), " x0 < l1:", x0 < B[0][0])
assert in_core(x0) and not in_core(x0 + Fr(1, 10**12))
# every gap of closure(B): check where the core conditions can hold.  Each condition is linear in x on a gap,
# so the core restricted to a gap is an interval; test it exactly at the extreme feasible points.
gaps = [(Fr(0), B[0][0])] + [(B[i][1], B[i + 1][0]) for i in range(3)] + [(B[3][1], Fr(1))]
for (g0, g1) in gaps:
    # constraints of the form x <= c (from right ends) and x >= c' (from left ends): collect
    lo, hi = g0, g1
    for l, r in B:
        if r > g0:   # r_j to the right of the gap start: |B cap (x, r)| <= d (r - x), x in gap, x < r
            if r >= g1:  # constraint active on the whole gap: |B cap (x,r)| = |B cap (g1, r)| + (0) since gap has no B
                c = Bmeas(g1, r)
                # c <= d (r - x)  <=>  x <= r - c/d
                hi = min(hi, r - c / d)
        if l < g1:
            if l <= g0:
                c = Bmeas(l, g0)
                lo = max(lo, l + c / d)
    feasible = lo <= hi
    print(f"gap ({float(g0):.6f},{float(g1):.6f}): core part = " + (f"[{float(lo):.6f},{float(hi):.6f}]" if feasible else "empty"))

# ---------- 2. high precision forced-time computation ----------
def run(dps):
    mp.mp.dps = dps
    lam = mp.mpf(LAM_S[0]) * mp.mpf(LAM_S[1])
    dl = mp.mpf(DELTA_S)
    Bm = [(mp.mpf(l), mp.mpf(r)) for l, r in B_S]
    X0 = mp.mpf(x0.numerator) / x0.denominator
    E = mp.exp(-lam)
    F = lambda x: (1 - mp.exp(-lam * x)) / (1 - E)
    Finv = lambda w: -mp.log(1 - w * (1 - E)) / lam
    s = F(X0)
    T = lambda x: Finv(F(x) / s)
    assert abs(T(X0) - 1) < mp.mpf(10) ** (-dps + 5)
    tau = mp.mpf(0); xr = X0; bound = mp.mpf(0); steps = []
    for (l, r) in reversed(Bm):
        Z = lambda x, tau=tau: (1 - tau) * T(x) + tau * x
        if Z(xr) <= r:
            assert Z(xr) <= l
            continue
        xj = mp.findroot(lambda x: Z(x) - r, (mp.mpf('1e-6'), xr), solver='bisect' if dps < 0 else 'illinois')
        steps.append((xr, xj, tau))
        bound += (F(xr) - F(xj)) / s * s ** tau
        tau = (T(xj) - l) / (T(xj) - xj)
        xr = xj
    steps.append((xr, mp.mpf(0), tau))
    bound += F(xr) / s * s ** tau
    return lam, s, s ** dl, 1 - sum(F(r) - F(l) for l, r in Bm), bound, steps, T, F

for dps in (40, 80):
    lam, s, phis, muA, bound, steps, T, F = run(dps)
    print(f"dps={dps}: lam={mp.nstr(lam, 20)} s={mp.nstr(s, 25)} phi(s)={mp.nstr(phis, 25)} mu(A)={mp.nstr(muA, 20)}")
    print(f"        optimal VT bound = {mp.nstr(bound, 30)}   deficit phi(s)-bound = {mp.nstr(phis - bound, 12)}")
for (a, b, tau) in steps:
    print(f"  step ({mp.nstr(b, 12)}, {mp.nstr(a, 12)}]: tau = {mp.nstr(tau, 12)}, mu_C mass = {mp.nstr((F(a) - F(b)) / s, 8)}")

# ---------- 3. interval enclosure of the bound ----------
iv = mp.iv
iv.dps = 50
lamI = iv.mpf(LAM_S[0]) * iv.mpf(LAM_S[1])
EI = iv.exp(-lamI)
X0I = iv.mpf(x0.numerator) / x0.denominator
FI = lambda x: (1 - iv.exp(-lamI * x)) / (1 - EI)
FinvI = lambda w: -iv.log(1 - w * (1 - EI)) / lamI
sI = FI(X0I)
TI = lambda x: FinvI(FI(x) / sI)
BmI = [(iv.mpf(l), iv.mpf(r)) for l, r in B_S]
mp.mp.dps = 80
eps = mp.mpf('1e-40')
lamM = mp.mpf(LAM_S[0]) * mp.mpf(LAM_S[1]); EM = mp.exp(-lamM)
FM = lambda x: (1 - mp.exp(-lamM * x)) / (1 - EM)
FinvM = lambda w: -mp.log(1 - w * (1 - EM)) / lamM
sM = FM(mp.mpf(x0.numerator) / x0.denominator)
TM = lambda x: FinvM(FM(x) / sM)
tauI = iv.mpf(0); xrI = X0I; boundI = iv.mpf(0); xr_hi = mp.mpf(x0.numerator) / x0.denominator
for (l, r) in list(reversed(BmI)):
    ta, tb = mp.mpf(tauI.a), mp.mpf(tauI.b)
    rr = mp.mpf(r.a)
    root = lambda tt: mp.findroot(lambda x: TM(x) - tt * (TM(x) - x) - rr, (mp.mpf('1e-6'), xr_hi), solver='illinois')
    xa, xb = root(ta), root(tb)          # root is increasing in tau (Z decreasing in tau, increasing in x)
    lo = iv.mpf(xa - eps); hi = iv.mpf(xb + eps)
    Zlo = TI(lo) - iv.mpf(ta) * (TI(lo) - lo)     # max over tau of Z(lo, tau) is at tau = ta
    Zhi = TI(hi) - iv.mpf(tb) * (TI(hi) - hi)     # min over tau of Z(hi, tau) is at tau = tb
    assert Zlo.b < r.a and Zhi.a > r.b, "crossing not certified"
    xjI = iv.mpf([xa - eps, xb + eps])
    boundI += (FI(xrI) - FI(xjI)) / sI * sI ** tauI
    tauI = (TI(xjI) - l) / (TI(xjI) - xjI)
    xrI = xjI; xr_hi = xb + eps
boundI += FI(xrI) / sI * sI ** tauI
phiI = sI ** iv.mpf(DELTA_S)
print("interval enclosure: bound in", boundI, "\n                    phi(s) in", phiI)
print("certified bound < phi(s):", boundI.b < phiI.a)
