# Curated by Paata Ivanisvili
# Rigorous check of every number used in Theorems 1-3 (exact rational arithmetic
# and interval arithmetic with outward rounding, 60 digits).
from fractions import Fraction as F
from mpmath import iv, mp
iv.dps = 60
mp.dps = 60
log = iv.log

def I(x):
    if isinstance(x, F):
        return iv.mpf(x.numerator) / iv.mpf(x.denominator)
    return iv.mpf(x)

def show(name, x):
    print(f"{name}: [{mp.nstr(mp.mpf(x.a), 15)}, {mp.nstr(mp.mpf(x.b), 15)}]")

def root(f, lo, hi):
    """enclosure of the unique zero of an increasing function f given by interval evaluation"""
    lo, hi = mp.mpf(lo), mp.mpf(hi)
    assert f(iv.mpf(lo)).b < 0 < f(iv.mpf(hi)).a
    for _ in range(120):
        mid = (lo + hi) / 2
        v = f(iv.mpf(mid))
        if v.b < 0:
            lo = mid
        elif v.a > 0:
            hi = mid
        else:
            break
    return iv.mpf([lo, hi])

print("== Theorem 1 ==")
eps = F(1, 20); p = F(19, 40)
assert 2 * p + eps == 1
q2 = (1 - eps) ** 2 * F(3, 8)
print("sum of q_h^2 =", q2, " 3*sum =", 3 * q2, "> 1:", 3 * q2 > 1)
assert 3 * q2 > 1                                  # equivalent to tau* < 1
taustar = log(I(1 / q2)) / log(I(3)); show("tau* (upper bound for D_+)", taustar)
assert taustar.b < 0.987
tmu = root(lambda t: 2 * I(p) ** 2 * iv.exp(t * log(I(3))) + I(eps) ** 2 * iv.exp(t * log(I(4))) - 1, 0.5, 1)
show("D(mu)", tmu)
dC = log(I(2)) / log(I(3)); show("D(mu')", dC); show("sum", tmu + dC)
assert (tmu + dC).a > 1.3
print("== Theorem 1, general q: bound at eps = 0 and at eps = 1/20 ==")
for q in ["1.05", "1.1", "1.2", "1.3", "1.5", "2", "3", "5", "10", "100"]:
    qi = iv.mpf(q)
    S = 2 * iv.exp(-qi * log(I(4))) + iv.exp(-qi * log(I(2)))
    b0 = -log(S) / ((qi - 1) * log(I(3)))
    b1 = b0 - qi * log(I(1 - eps)) / ((qi - 1) * log(I(3)))
    tq = root(lambda t: 2 * iv.exp(qi * log(I(p))) * iv.exp(t * log(I(3))) + iv.exp(qi * log(I(eps))) * iv.exp(t * log(I(4))) - 1, 0, 200)
    print(f"  q={q:>5}: bound(eps=0) {mp.nstr(mp.mpf(b0.b),8)}  bound(eps=1/20) {mp.nstr(mp.mpf(b1.b),8)}  D_q(mu)+D_q(mu') {mp.nstr(mp.mpf((tq/(qi-1)+dC).a),8)}")
    assert b0.b < 1

print("== Theorem 2 ==")
thr = 1 - iv.sqrt(I(F(8, 9))); show("threshold 1-sqrt(8/9)", thr)
b = iv.exp(-dC * log(I(100))); show("100^{-log2/log3} (upper bound for eps)", b)
assert b.b < thr.a
bb = (log(I(F(8, 3))) - 2 * log(1 - b)) / log(I(3)); show("bound for D_+ at eps = 100^{-log2/log3}", bb)
assert bb.b < 1
s = root(lambda t: 1 - 2 * iv.exp(-t * log(I(3))) - iv.exp(-t * log(I(100))), 0.5, 1); show("s for c=1/100", s)
show("eps=c^s for c=1/100", iv.exp(-s * log(I(100))))

print("== Theorem 3 ==")
sig = root(lambda t: 1 - iv.exp(-t * log(I(16))) - iv.exp(-t * log(I(36))), 0.1, 0.5); show("sigma", sig)
L24 = log(I(24))
D1 = 2 * sig; D2 = log(I(2)) / L24; gain = log(I(F(9, 8))) / (2 * L24)
show("D(mu)=2 sigma", D1); show("D(mu')", D2); show("sum", D1 + D2); show("gain", gain); show("bound for D_+", D1 + D2 - gain)
assert (D1 + D2).b < 1
# 1/16 < 1/4, 1/4+1/36 < 1/2, 1/2+1/16 < 3/4, 3/4+1/36 < 1 : strong separation of the first system
assert F(1,16) < F(1,4) and F(1,4)+F(1,36) < F(1,2) and F(1,2)+F(1,16) < F(3,4) and F(3,4)+F(1,36) <= 1
assert F(1,24) < F(1,2) and F(1,2)+F(1,24) <= 1
assert 16 * 36 == 24 ** 2
# strong separation, Theorem 1
assert F(1,3) < F(3,8) and F(3,8)+F(1,4) < F(2,3)
print("== Truncated equation (3/2) F_N(z_N) = 1 and the bound t_N ==")
from math import comb
def P(n):   # probability that simple random walk returns to 0 for the first time at time n (n even)
    k = n // 2
    return F(comb(2 * k, k), (2 * k - 1) * 4 ** k)
for N in [2, 4, 6, 8, 12, 20, 50, 200, 1000]:
    Ps = [(n, P(n)) for n in range(2, N + 1, 2)]
    if F(3, 2) * sum(x for _, x in Ps) <= 1:
        print("  N =", N, ": (3/2) F_N(1) <= 1, no gain at this level", float(F(3,2)*sum(x for _, x in Ps))); continue
    lo, hi = mp.mpf('0.5'), mp.mpf(1)
    f = lambda z: mp.mpf(3) / 2 * sum(mp.mpf(x.numerator) / x.denominator * z ** n for n, x in Ps) - 1
    for _ in range(100):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    print("  N =", N, " z_N =", mp.nstr(hi, 10), " t_N =", mp.nstr(mp.mpf((D1 + D2).b) + mp.log(hi) / mp.log(24), 10))
print("  limit z = sqrt(8/9) =", mp.nstr(mp.sqrt(mp.mpf(8) / 9), 10))

print("== Theorem 3', natural weights (normalized Hausdorff measures) ==")
sn = root(lambda t: 1 - 2 * iv.exp(-t * log(I(16))) - 2 * iv.exp(-t * log(I(36))), 0.1, 0.9); show("s = dim E = D(mu)", sn)
Qa = 2 * iv.exp(-sn * log(I(16))); Qb = 2 * iv.exp(-sn * log(I(36))); dl = Qa - Qb
show("A = 2*16^{-s}", Qa); show("B = 2*36^{-s}", Qb); show("delta = A-B", dl)
assert dl.b < mp.mpf(1) / 3 and dl.a > 0
gn = log(I(9) * (1 - dl * dl) / 8) / (2 * L24)
show("sum s + log2/log24", sn + D2); show("gain", gn); show("bound for D_+", sn + D2 - gn)
assert gn.a > 0.01 and (sn + D2).b < 1
print("== Hausdorff (exact) dimensions of the measures, for comparison ==")
pf = [I(F(19,40)), I(F(19,40)), I(F(1,20))]; la = [I(3), I(3), I(4)]
H1 = -sum(x * log(x) for x in pf) / sum(x * log(l) for x, l in zip(pf, la)); show("Theorem 1: dim mu", H1); show("  dim mu + dim mu'", H1 + dC)
pa = iv.exp(-sig * log(I(16))) / 2; pb = iv.exp(-sig * log(I(36))) / 2
H3 = -2 * (pa * log(pa) + pb * log(pb)) / (2 * pa * log(I(16)) + 2 * pb * log(I(36))); show("Theorem 3: dim mu", H3); show("  dim mu + dim mu'", H3 + D2)
print("ALL ASSERTIONS PASSED")
