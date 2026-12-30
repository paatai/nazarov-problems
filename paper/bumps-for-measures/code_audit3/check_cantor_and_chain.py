# Curated by Paata Ivanisvili
"""Tests of single inequalities of Section 9 (version 1.2), exact rational arithmetic where possible.

1. Lemma 9.8 (a), (b), (c), with random and with adversarial sets D (four points per gap).
2. The holes for n = 2 in Section 9.3 (iii).
3. The kernel bound and the chains in the proof of Proposition 9.6.
4. The identities (9.17), (9.18) for the Cantor measure on all scales.
Evidence only; no proof depends on this program.
"""
import random
from fractions import Fraction as F
from bisect import bisect_left, bisect_right
import math
import functools
print = functools.partial(print, flush=True)

random.seed(20261229)
KMAX = 7
I = {0: [0]}                       # left end points times 4^k
for k in range(KMAX):
    I[k + 1] = sorted([4 * a for a in I[k]] + [4 * a + 3 for a in I[k]])


def cantor_function(t):
    """m((-oo, t]) for a rational number t, exact up to depth 34."""
    if t <= 0:
        return F(0)
    if t >= 1:
        return F(1)
    val, w = F(0), F(1)
    for _ in range(34):
        w /= 2
        t *= 4
        d = int(t)
        if d == 4:
            return val + 2 * w
        if d == 0:
            pass
        elif d == 3:
            val += w
            t -= 3
        else:
            return val + w          # t lies in a gap (or at its left end)
        if t == 0:
            return val
    return val


# ---------------------------------------------------------------- Lemma 9.8 (a), (b)
worst = min(F(b - a - 1, 4 ** k) * 4 ** k for k in range(1, KMAX + 1) for a, b in zip(I[k], I[k][1:]))
print("Lemma 9.8(a): smallest distance of two intervals of I_k, in units of 4^-k:", worst, "(claim: >= 2)")
mx = 0
for _ in range(20000):
    k = random.randint(0, KMAX)
    L = F(random.randint(1, 2000), 1000)                # length in units of 4^-k, at most 2
    x = F(random.randint(-2000, 1000 * 4 ** k + 2000), 1000)
    # closed interval [x, x+L] and closed intervals [a, a+1]
    c = sum(1 for a in I[k][max(0, bisect_left(I[k], x - 1) - 1): bisect_right(I[k], x + L) + 1] if a <= x + L and a + 1 >= x)
    mx = max(mx, c)
print("Lemma 9.8(a): largest number of intervals of I_k met by an interval of length <= 2*4^-k:", mx, "(claim: <= 2)")
r = 0
for _ in range(4000):
    e = random.uniform(-14, 1)
    rho = F(2 ** e).limit_denominator(4 ** 12)
    if rho <= 0:
        continue
    if random.random() < .5:
        k = random.randint(0, KMAX)
        x = F(random.choice(I[k]) + random.choice([0, 1]), 4 ** k) + rho * F(random.randint(-100, 100), 100)
    else:
        x = F(random.randint(-10 ** 6, 2 * 10 ** 6), 10 ** 6)
    mass = cantor_function(x + rho) - cantor_function(x - rho)
    r = max(r, float(mass) / math.sqrt(rho))
print("Lemma 9.8(b): sup m(B(x,rho))/rho^(1/2) found: %.4f (claim: <= 4)" % r)

# ---------------------------------------------------------------- Lemma 9.8 (c)
def gaps_meeting(lo, hi, depth):
    """components of R \\ E (gaps up to the generation depth, and the two half-lines) that meet (lo,hi)"""
    out = []
    if lo < 0:
        out.append((None, F(0)))
    if hi > 1:
        out.append((F(1), None))

    def rec(a, k):
        s = F(1, 4 ** (k + 1))
        if a > hi or a + 4 * s < lo or k > depth:
            return
        if a + s < hi and a + 3 * s > lo:
            out.append((a + s, a + 3 * s))
        rec(a, k + 1)
        rec(a + 3 * s, k + 1)
    rec(F(0), 0)
    return out


def hole(lo, hi, mode):
    """sup over a in [lo,hi] of dist(a, E u D), D has four points in every gap (chosen by mode)"""
    l = hi - lo
    depth = 0
    while F(1, 4 ** depth) > l / 40:
        depth += 1
    best = F(0)
    for (u, v) in gaps_meeting(lo, hi, depth):
        if u is None:
            best = max(best, min(-lo, -lo))
            continue
        if v is None:
            best = max(best, hi - 1)
            continue
        if mode == 'fifths':
            D = [u + (v - u) * F(i, 5) for i in range(1, 5)]
        elif mode == 'random':
            D = sorted(u + (v - u) * F(random.randint(1, 999), 1000) for _ in range(4))
        else:                       # adversary: equally spaced points in the part of the gap inside [lo,hi]
            p, q = max(u, lo), min(v, hi)
            # end points of the part that are end points of the gap belong to E, the other ones are free
            le, re = p == u, q == v
            m = q - p
            if le and re:
                D = [p + m * F(i, 5) for i in range(1, 5)]
            elif le or re:
                # distances: from the E end: spacing 2d ... last one covers d up to the free end: 4*2d + d = m
                d = m / 9
                D = [p + 2 * d * i for i in range(1, 5)] if le else [q - 2 * d * i for i in range(1, 5)]
            else:
                d = m / 8
                D = [p + d + 2 * d * i for i in range(4)]
            D = [min(max(t, u + (v - u) / 10 ** 6), v - (v - u) / 10 ** 6) for t in D]
        pts = [u] + sorted(D) + [v]
        for s, t in zip(pts, pts[1:]):
            c = (s + t) / 2
            c = min(max(c, lo), hi)
            if s <= c <= t:
                best = max(best, min(c - s, t - c))
    return best / l


for mode in ('fifths', 'random', 'adversary'):
    w = F(1)
    for _ in range(600):
        l = F(4 ** random.uniform(-6, 4)).limit_denominator(4 ** 10)
        k = random.randint(0, KMAX)
        base = F(random.choice(I[k]), 4 ** k)
        lo = base - l * F(random.randint(0, 1000), 1000)
        w = min(w, hole(lo, lo + l, mode))
    print("Lemma 9.8(c), D = %-9s: smallest hole/length found %.5f (claim: >= 1/512 = %.5f)" % (mode, float(w), 1 / 512))

# ---------------------------------------------------------------- holes for n = 2, Section 9.3 (iii)
def nearest(a1, a2):
    """distance of (a1,a2) from F_0 for n = 2"""
    d = math.hypot(a1, max(0.0, -a2, a2 - 1))
    for k in range(1, 40):
        s = 2.0 ** -k
        if abs(a1 - s) >= d and k > 3 and s < a1:
            break
        i = min(max(round(a2 / s - .5), 0), 2 ** k - 1)
        d = min(d, math.hypot(a1 - s, a2 - (i + .5) * s))
    return d


w = 1
for _ in range(400):
    l = 4 ** random.uniform(-5, 3)
    c1 = random.choice([0, 2.0 ** -random.randint(1, 10)]) + l * random.uniform(-1, 1)
    c2 = random.uniform(-.2, 1.2)
    b = 0
    for i in range(16):
        for j in range(16):
            b = max(b, nearest(c1 + l * ((i + .5) / 16 - .5), c2 + l * ((j + .5) / 16 - .5)))
    w = min(w, b / l)
print("Section 9.3 (iii), n = 2: smallest hole/length found on a 16x16 grid: %.4f (claim: >= kappa(n) > 0)" % w)

# ---------------------------------------------------------------- Proposition 9.6
w = 1e9
for _ in range(200000):
    n = random.choice([1, 2, 3])
    x = [random.choice([-1, 1]) * 2 ** random.uniform(-4, 12) for _ in range(n)]
    y = [random.choice([-1, 1]) * 2 ** random.uniform(-4, 12) for _ in range(n)]
    # Q has the centre 0 and the side 1; 2^j Q = [-2^(j-1), 2^(j-1))^n
    j = 0
    while not all(-2.0 ** (j - 1) <= t < 2.0 ** (j - 1) for t in x + y):
        j += 1
    ux, uy = 1 + math.sqrt(sum(t * t for t in x)), 1 + math.sqrt(sum(t * t for t in y))
    # |R_j|^-1 > (6*2^j)^-n; claim |R_j|^-1 >= 48^-n (ux uy)^-n
    w = min(w, ((6 * 2 ** j) ** -1.0) * 48 * ux * uy)
print("Proposition 9.6: min of 48 u(x)u(y)/(6*2^j l), claim >= 1: %.3f" % w)

# ---------------------------------------------------------------- (9.17), (9.18): exact, n = 1 and products
def in_A(i):
    while i:
        if i % 4 not in (0, 3):
            return False
        i //= 4
    return True


A = [i for i in range(4 ** 5) if in_A(i)]
assert all(i % 3 == 0 for i in A) and min(b - a for a, b in zip(A, A[1:])) == 3


def m_inf(lo, hi):
    """m_inf([lo,hi]) for n = 1 inside [-oo, 4^5)"""
    return sum(cantor_function(F(hi) - i) - cantor_function(F(lo) - i) for i in A)


bad = 0
for k in range(-3, 4):
    s = F(4) ** (-k)
    for i in random.sample(A[:32], 6):
        if s * (i + 2) > 4 ** 5:
            continue
        cell = m_inf(s * i, s * (i + 1))
        star = m_inf(s * (i - 1), s * (i + 2))
        if cell != F(2) ** (-k) or star != cell:
            bad += 1
print("(9.18), n = 1, k = -3..3: number of violations of m_inf(G) = m_inf(G*) = 2^-k:", bad)
