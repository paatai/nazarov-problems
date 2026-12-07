"""Auditor-1 checks of items 1, 3 and 5 (own derivations; single core)."""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 40

# Item 1: xi0 = 2, delta = 1/2, w = 1/10 on (0,1), w = 1 on [1,2], E = (0, 21/20).
d = Fr(1, 2)
def W_int(lo, hi):
    """W((lo,hi)) for 0 <= lo <= hi <= 2."""
    a = max(Fr(0), min(hi, Fr(1)) - lo) if lo < 1 else Fr(0)
    a = (min(hi, Fr(1)) - lo) / 10 if lo < 1 else Fr(0)
    b = max(Fr(0), hi - max(lo, Fr(1)))
    return max(a, Fr(0)) + b
e_hi = Fr(21, 20)
worst = None
# condition (4.1) is piecewise linear in eta; check on a fine rational grid plus breakpoints
grid = sorted(set([Fr(k, 4000) for k in range(1, 8000)] + [Fr(1), e_hi]))
for eta in grid:
    lhs = W_int(eta, e_hi) if eta < e_hi else Fr(0)
    rhs = d * W_int(eta, Fr(2))
    margin = rhs - lhs
    if worst is None or margin < worst[0]:
        worst = (margin, eta)
print("item1: min margin of (4.1) over grid:", worst, "  |E| =", e_hi, " delta*xi0 =", d * 2)

# Item 3: superadditivity check of M_kappa(.,.;delta) numerically on random data (sanity only).
import random
random.seed(1)
def M(u, v, t, k):
    if k == 0:
        return u**t * v**(1 - t)
    return (t * u**k + (1 - t) * v**k) ** (1 / k)
viol = 0
for _ in range(20000):
    k = random.choice([-3.0, -1.0, -0.2, 0.0, 0.3, 0.7, 1.0])
    t = random.uniform(0.01, 0.99)
    u, v = random.uniform(1e-3, 0.5), random.uniform(1e-3, 0.5)
    s = u + v
    if s >= 1:
        continue
    Fz = random.uniform(u, 1 - v)
    Gz = 1 - Fz
    bound = 1 - M(u, Fz, t, k) - M(v, Gz, t, k)
    chi = 1 - M(s, 1, t, k)
    if bound < chi - 1e-12:
        viol += 1
print("item3: violations of 1-M(u,F)-M(v,G) >= chi(1-s):", viol)

# Item 5: p(x) = c (1 + sin(5x)/10) on (0,1)
Z = mp.quad(lambda x: 1 + mp.sin(5 * x) / 10, [0, 1])
c = 1 / Z
print("item5: c =", mp.nstr(c, 20), " 10/11 =", mp.nstr(mp.mpf(10) / 11, 20), " closed form Z = 1+(1-cos5)/50:",
      mp.nstr(1 + (1 - mp.cos(5)) / 50, 20))
p = lambda x: c * (1 + mp.sin(5 * x) / 10)
dp = lambda x: c * mp.cos(5 * x) / 2
F = lambda x: c * (x + (1 - mp.cos(5 * x)) / 50)
G = lambda x: 1 - F(x)
worstG = worstF = mp.inf
for j in range(1, 4000):
    x = mp.mpf(j) / 4000
    worstG = min(worstG, dp(x) * G(x) + p(x) ** 2)   # (log G)'' < 0  iff  p'G + p^2 > 0
    worstF = min(worstF, p(x) ** 2 - dp(x) * F(x))   # (log F)'' < 0  iff  p'F < p^2
print("item5: min of p'G+p^2 =", mp.nstr(worstG, 10), "; min of p^2-p'F =", mp.nstr(worstF, 10))
print("item5: min p^2 >= 81c^2/100 =", mp.nstr(81 * c**2 / 100, 10), " vs 81c/110 =", mp.nstr(81 * c / 110, 10),
      " vs c/2 =", mp.nstr(c / 2, 10))
x = 3 * mp.pi / 10
d2logp = mp.diff(lambda y: mp.log(p(y)), x, 2)
print("item5: (log p)''(3pi/10) =", mp.nstr(d2logp, 15), " 25/9 =", mp.nstr(mp.mpf(25) / 9, 15), " 3pi/10 =", mp.nstr(x, 10))
print("item5: p(pi/10)/c, p(3pi/10)/c, p(1)/c =", mp.nstr(p(mp.pi / 10) / c, 8), mp.nstr(p(x) / c, 8), mp.nstr(p(1) / c, 8))
