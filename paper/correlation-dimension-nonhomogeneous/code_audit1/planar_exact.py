"""Paper audit 1: Theorem 8, Remark 7.1, the proposed remark on planar slices, and the blocks of
additions.tex (md5 a11c1922e3899044b2d2994b8a682c93; the constants for lambda <= 1/10 are those
of its first version, md5 8df5988179e9ced90f30663dbfb54f3b).  Exact arithmetic with the rotation
cos g = 3/5, sin g = 4/5 (g/pi is irrational) and rational lambda, b; e_0 is not normalized."""
from fractions import Fraction as Q
from itertools import product
from math import comb, sqrt, pi, log
from collections import Counter, defaultdict
import random, cmath


class C:                                   # Gaussian rationals
    __slots__ = ('x', 'y')
    def __init__(s, x, y=0): s.x, s.y = Q(x), Q(y)
    def __add__(s, o): return C(s.x + o.x, s.y + o.y)
    def __sub__(s, o): return C(s.x - o.x, s.y - o.y)
    def __mul__(s, o): return C(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
    def __eq__(s, o): return s.x == o.x and s.y == o.y
    def __hash__(s): return hash((s.x, s.y))
    def conj(s): return C(s.x, -s.y)
    def dot(s, o): return s.x * o.x + s.y * o.y


rot, one = C(Q(3, 5), Q(4, 5)), C(1)
K = [Q(0)]
P0 = lambda k: Q(comb(2 * k, k), 4 ** k)
for k in range(1, 40): K.append(P0(k) - sum(K[j] * P0(k - j) for j in range(1, k)))

for lam, b in ((Q(1, 4), C(1)), (Q(3, 10), C(2, -1)), (Q(1, 10), C(Q(1, 3), 5))):
    L = C(lam)
    lin = {1: L * rot, 2: L * rot.conj()}; tr = {1: C(0), 2: b}

    def f(w):                              # (linear part, f_w(0))
        A, t = one, C(0)
        for a in w: t = t + A * tr[a]; A = A * lin[a]
        return A, t
    v = (L * rot - one) * b                # (lam R_g - 1) b
    e0 = C(-v.y, v.x)
    assert v != C(0) and e0.dot(v) == 0
    assert f((1, 2))[1] - f((2, 1))[1] == v and f((1, 2))[1] == L * rot * b and f((2, 1))[1] == b
    for n in (2, 4, 6, 8, 10):
        cls, first, LL = defaultdict(list), 0, Counter()
        for w in product((1, 2), repeat=n):
            S, pre = 0, []
            for a in w: pre.append(S); S += 1 if a == 1 else -1
            if S: continue
            A, t = f(w)
            assert A == C(lam ** n)        # no rotation
            l = sum(p == 0 for p in pre); LL[l] += 1; first += l == 1
            cls[tuple(abs(p) for p in pre)].append((l, e0.dot(t)))
        assert first == 4 ** (n // 2) * K[n // 2]
        for c in cls.values():             # class of w: 2^L(w) words, one map
            assert len(c) == 2 ** c[0][0] and len(set(c)) == 1
        maps = {x[1] for c in cls.values() for x in c}
        cat = comb(n, n // 2) // (n // 2 + 1)
        assert len(cls) == cat == len(maps)
    print(f'lam={lam}: words with S=0 have no rotation; 4^j K_j first returns; classes of 2^L(w) words with one map; '
          f'number of maps = Catalan number for n <= 10')
    w4 = [w for w in product((1, 2), repeat=4) if sum(w) == 6]
    c4 = Counter(e0.dot(f(w)[1]) for w in w4)
    assert len(w4) == 6 and sorted(c4.values()) == [2, 4]       # 1122 and 2211 coincide as well
    # slices: f_1 f_2 and f_2 f_1 have ratio lam^2 and fixed points on a line orthogonal to e_0
    r = C(1 / (1 - lam ** 2)); p, q = f((1, 2))[1] * r, f((2, 1))[1] * r
    assert e0.dot(p) == e0.dot(q) and p != q and f((1, 2))[0] == f((2, 1))[0] == C(lam ** 2)
print('Remark 7.1: multiplicities 4 and 2; planar slices: fixed points of f_1f_2, f_2f_1 on one line orthogonal to e_0')

# bound of draft 1 against the bound of additions.tex, and the limit q -> infinity
for q in (1.01, 1.5, 2, 3, 6, 20):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if (2 ** q - 2) / 4 * m * m < sqrt(1 - m * m): lo = m
        else: hi = m
    d1 = 1 - log(1 / lo) / ((q - 1) * log(2)); d2 = log(2 ** q - 1) / (2 * (q - 1) * log(2))
    assert 0.5 < d2 < d1 < 1
    print(f'   q={q}: bound/s draft 1 {d1:.4f}, additions {d2:.4f}')

# additions.tex, Block 3: P(N >= n) exactly, and the constants
z2 = [Q(1)]
for j in range(1, 40): z2.append(sum(2 * K[i] * z2[j - i] for i in range(1, j + 1)))
dp = {0: Q(1)}                             # E 2^{l_n} by dynamic programming on |S|
for n in range(1, 61):
    new = defaultdict(Q)
    for s, x in dp.items():
        if s == 0: new[1] += 2 * x         # reward 2 for the zero at time n-1; |S| becomes 1
        else: new[s + 1] += x / 2; new[s - 1] += x / 2
    dp = new
    PN = sum(dp.values()) / 2 ** n         # P(N >= n) = 2^{-n} E 2^{l_n}
    assert PN ** 2 * 3 ** n <= 64
    assert PN <= Q(2, 2 ** n) * sum(z2[k] for k in range(40) if 2 * k < n)
print('Block 3: P(N >= n) <= 8*3^(-n/2) for n <= 60; last value of P*3^(n/2):', round(float(PN) * 3 ** 30, 4))


def consts(l, G, G1, eps, sn, cs, half, arc, tot):
    """|G| <= G, |G'| <= G1*k, |F| <= eps => |sin| < sn, |cos| > cs, |F'| > half*k, measure <= tot*eps."""
    assert l + 2 * (1 + l) * l / (1 - l) == G and l + 2 * (1 + l) * (1 / (1 - l) ** 2 - 1) == G1
    assert G + eps < sn and 1 - sn ** 2 > cs ** 2 and cs - G1 > half
    assert 2 * 2 / half == arc and arc <= tot and tot * eps > 2 * Q(3141593, 10 ** 6)


consts(Q(1, 40), Q(121, 1560), Q(7999, 60840), Q(1, 50), Q(1, 10), Q(99, 100), Q(1, 2), 8, 315)
assert Q(121, 1560) < Q(8, 100) and Q(7999, 60840) < Q(14, 100) and 315 * 2 == 630 and 630 * 8 == 5040
consts(Q(1, 10), Q(31, 90), Q(499, 810), Q(1, 20), Q(4, 10), Q(91, 100), Q(1, 4), 16, 126)
print('Block 3: all constants in the proof of (c) for lambda <= 1/40, and those for lambda <= 1/10')

# float: F(gamma) from the definition of Y against the formula, and the measure of {|F| <= eps}
random.seed(5)


def Xf(w, g, lamf):
    z, A = 0, 1
    for a in w:
        if a == 2: z += A
        A *= lamf * cmath.exp(1j * g * (1 if a == 1 else -1))
    return z


for lamf, eps, bound in ((1 / 40, 1 / 50, 8), (1 / 10, 1 / 20, 16)):
    worst = 0
    for _ in range(40):
        n = random.randint(1, 6)
        while True:
            pre = [random.choice((1, 2)) for _ in range(n)]
            S = [0]
            for a in pre: S.append(S[-1] + (1 if a == 1 else -1))
            if min(S) >= 0 and S[-1] >= 1: break
        k = S[-1]
        a, b2 = [2] + [random.choice((1, 2)) for _ in range(11)], [1] + [random.choice((1, 2)) for _ in range(11)]
        M, cnt = 4000, 0
        for i in range(M):
            g = 2 * pi * (i + .5) / M
            vv = lamf * cmath.exp(1j * g) - 1; e = 1j * vv / abs(vv)
            F = ((lamf * cmath.exp(-1j * g) - 1) * cmath.exp(1j * k * g) * (Xf(a, g, lamf) - Xf(b2, g, lamf))).imag
            if i % 400 == 0:
                Y = lambda w: (e.conjugate() * Xf(w, g, lamf)).real
                assert abs(abs(Y(pre + a) - Y(pre + b2)) - lamf ** n * abs(F) / abs(vv)) < 1e-12
            cnt += abs(F) <= eps
        worst = max(worst, 2 * pi * cnt / M / eps)
    assert worst <= bound
    print(f'Block 3 (float), lambda = {lamf}: formula for Y - Y\' confirmed; measure of |F| <= {eps} is at most {worst:.2f} eps (bound {bound} eps)')

# Blocks 4a, 4b

def comp(sys, w):
    r, t = Q(1), Q(0)
    for a in w: t += r * sys[a][1]; r *= sys[a][0]
    return r, t


A = {(w, e): (Q(1, w), {16: Q(0), 36: Q(1, 4)}[w] + Q(e, 2)) for w in (16, 36) for e in (0, 1)}
G = {e: (Q(1, 24), Q(e, 2)) for e in (0, 1)}
u1, u2, v1, v2 = comp(A, [(16, 0), (36, 0)]), comp(A, [(16, 1), (36, 0)]), comp(G, (1, 0)), comp(G, (0, 0))
assert u1[0] == u2[0] == v1[0] == v2[0] and (u1[1] - u2[1]) / (v2[1] - v1[1]) == 1
rho = Q(1, 4); assert (0 - (1 - rho)) / (0 - (1 - rho)) == 1
print('Block 4a, 4b: t_* = 1')
