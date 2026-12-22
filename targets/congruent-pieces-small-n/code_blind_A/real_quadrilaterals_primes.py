# Curated by Paata Ivanisvili
# Ingredients of Theorem D for the cyclic orders (20,80,120,140), (20,80,140,120), (40,60,100,160):
# directions multiples of 20 degrees, real character chi(e^{i20k}) = (-1)^k, s = c + t d with s_3 = 1, s_4 = t.
# (1) N(Res(A,l)) over Q, Res = A at the zero of l, computed numerically from the six conjugates cos(10) -> cos(10j),
#     j in {1,5,7,11,13,17}, and compared with the exact value from real_character_sets.py;
#     also the norms of sin(d_2) and of sqrt3.
# (2) For (20,80,140,120): 9A(t) < 2 l(t)^2 for all real t (interval arithmetic), so N = +-p is impossible.
# (3) No two angles of {20,80,120,140} or of {40,60,100,160} have sum 180.
import math
from mpmath import iv, mp, mpf
mp.dps = 60
iv.dps = 40

EXACT = {(20, 80, 120, 140): 5184, (20, 80, 140, 120): 5184, (40, 60, 100, 160): 64}


def conj(j, a, exact=True):
    """everything at the conjugate cos(10 deg) -> cos(10 j deg): cos(10m) -> cos(10 m j)."""
    c = lambda m: mp.cos(mp.pi * m * j / 18)            # cos(10 m degrees) at the conjugate
    cosd = lambda d: c(d // 10)
    sind = lambda d: c((90 - d) // 10)
    d = [0]
    for q in range(1, 4):
        d.append(d[-1] + 180 - a[q])
    s3, s4 = (mpf(1), mpf(0)), (mpf(0), mpf(1))
    s2 = tuple(-(s3[i] * sind(d[2]) + s4[i] * sind(d[3])) / sind(d[1]) for i in (0, 1))
    s1 = tuple(-(s2[i] * cosd(d[1]) + s3[i] * cosd(d[2]) + s4[i] * cosd(d[3])) for i in (0, 1))
    s = [s1, s2, s3, s4]
    chi = [(-1) ** (e // 20) for e in d]
    l = [sum(x * q[i] for x, q in zip(chi, s)) for i in (0, 1)]
    C = [mpf(0)] * 3
    r3 = 2 * c(3)
    for i in range(4):
        for m in range(i + 1, 4):
            w = 2 * sind(d[m] - d[i]) / r3
            C[0] += w * s[i][0] * s[m][0]
            C[1] += w * (s[i][0] * s[m][1] + s[i][1] * s[m][0])
            C[2] += w * s[i][1] * s[m][1]
    Res = C[0] * l[1] ** 2 - C[1] * l[0] * l[1] + C[2] * l[0] ** 2
    return Res, sind(d[1]), r3


for a, ex in EXACT.items():
    pr = [mpf(1)] * 3
    for j in (1, 5, 7, 11, 13, 17):
        for q, v in enumerate(conj(j, a)):
            pr[q] *= v
    print(a, 'N(Res) numeric', mp.nstr(pr[0], 15), 'exact', ex, '| N(sin d2)', mp.nstr(pr[1], 12), '| N(sqrt3)', mp.nstr(pr[2], 12))

# (2) For (20,80,140,120): 9A(t) < 2 l(t)^2 for every real t (interval arithmetic): h = 2 l^2 - 9 A is a quadratic
#     polynomial with positive leading coefficient and negative discriminant.  So N = +-p, i.e. p l^2 = 9A, is impossible.
from seven_real import shape_data
for a in ((20, 80, 140, 120), (20, 80, 120, 140), (40, 60, 100, 160)):
    d, s, l, C = shape_data(a, 20)
    h = [2 * l[0] ** 2 - 9 * C[0], 4 * l[0] * l[1] - 9 * C[1], 2 * l[1] ** 2 - 9 * C[2]]
    disc = h[1] ** 2 - 4 * h[0] * h[2]
    print(a, '2l^2 - 9A: leading coefficient', mp.nstr(h[2].a, 8), 'discriminant', mp.nstr(disc.b, 8),
          '=> 9A < 2 l^2 for all t:', bool(h[2].a > 0 and disc.b < 0))

# (3)
for S in ((20, 80, 120, 140), (40, 60, 100, 160)):
    print(S, 'pairs with sum 180:', [(x, y) for x in S for y in S if x + y == 180])
