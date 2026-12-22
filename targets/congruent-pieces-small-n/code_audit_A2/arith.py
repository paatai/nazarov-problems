# Curated by Paata Ivanisvili
# Section 4 of constructor_A2.md, number theory by brute force in exact integer / Q(sqrt3) arithmetic, for all primes 5 <= p <= PMAX.
from fractions import Fraction as F
from math import isqrt, gcd
import itertools
PMAX = 43
primes = [p for p in range(5, PMAX + 1) if all(p % q for q in range(2, p))]

class S:  # a + b sqrt3
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = o if isinstance(o, S) else S(o); return S(s.a + o.a, s.b + o.b)
    def __sub__(s, o): o = o if isinstance(o, S) else S(o); return S(s.a - o.a, s.b - o.b)
    def __mul__(s, o): o = o if isinstance(o, S) else S(o); return S(s.a * o.a + 3 * s.b * o.b, s.a * o.b + s.b * o.a)
    def inv(s): n = s.a ** 2 - 3 * s.b ** 2; return S(s.a / n, -s.b / n)
    def __truediv__(s, o): o = o if isinstance(o, S) else S(o); return s * o.inv()
    def pos(s):  # > 0, exact
        a, b = s.a, s.b
        if a >= 0 and b >= 0: return a > 0 or b > 0
        if a <= 0 and b <= 0: return False
        return a * a > 3 * b * b if a > 0 else 3 * b * b > a * a
    def __eq__(s, o): o = o if isinstance(o, S) else S(o); return s.a == o.a and s.b == o.b
R3 = S(0, 1)

def rsqrt(q):  # rational square root or None
    if q < 0: return None
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    return F(a, b) if a * a == q.numerator and b * b == q.denominator else None

def ssqrt(z):  # square root in Q(sqrt3) or None
    if z.b == 0:
        r = rsqrt(z.a)
        if r is not None: return S(r)
        r = rsqrt(z.a / 3)
        return S(0, r) if r is not None else None
    d = rsqrt(z.a ** 2 - 3 * z.b ** 2)
    if d is None: return None
    for t in ((z.a + d) / 2, (z.a - d) / 2):
        r = rsqrt(t)
        if r: 
            w = S(r, z.b / 2 / r)
            if w * w == z: return w
    return None

def roots(A, B, C):  # A r^2 + 2 B r + C = 0 in Q(sqrt3)
    q = ssqrt(B * B - A * C)
    if q is None: return []
    return [(S(0) - B + q) / A, (S(0) - B - q) / A]

def comp(sides, L, n):
    """all x >= 0 with sum <= n and sum x_j s_j = L, exact (two coordinates)"""
    k, out = len(sides), []
    f = [float(s.a) + float(s.b) * 3 ** .5 for s in sides]
    Lf = float(L.a) + float(L.b) * 3 ** .5
    def go(i, x, left, rest):
        if i == k:
            if abs(rest) < 1e-6:
                t = S(0)
                for a, s in zip(x, sides): t = t + s * a
                if t == L: out.append(tuple(x))
            return
        for a in range(min(left, int(rest / f[i] + 1e-6)) + 1): go(i + 1, x + [a], left - a, rest - a * f[i])
    go(0, [], n, Lf)
    return out

print("4.3: x (N^2 - 2p) = 0 mod 4p, N even, p does not divide N, 0 <= x <= 2p  =>  x = 0 or 2p:",
      all(x in (0, 2 * p) for p in primes for N in range(2, 2 * p, 2) if N % p for x in range(2 * p + 1) if x * (N * N - 2 * p) % (4 * p) == 0))
ok = True
for p in [q for q in range(5, 2000) if all(q % r for r in range(2, isqrt(q) + 1))]:
    for nu in range(1, p + 1):  # 2 nu^2 (x-y) = 3p (x+y)
        u, v = 2 * nu * nu, 3 * p  # x+y : x-y = u : v
        x, y = u + v, u - v
        g = gcd(x, abs(y)); x //= g; y //= abs(g)
        ok &= 2 * (x + abs(y)) > 2 * p and y != 0
print("4.4: for all p < 2000 and all N = 2 nu the only relation with at most 2p terms is trivial:", ok)
ok = True
for p in primes:  # dependent cases of 4.6
    for x in range(1, 2 * p + 1):
        for y in range(0, x):
            if gcd(x, y) == 1 and 3 * y * y < x * x:
                q = 6 * p * (x * x - y * y)
                if isqrt(q) ** 2 == q: ok &= x + y >= 2 * p and x % 2 == 1 and y % 2 == 1
print("4.6 dependent: 6p(x^2-y^2) square => x, y odd and x+|y| >= 2p:", ok)

tot = {}
for p in primes:
    n = 2 * p
    even = [(2 * i, 2 * j) for i in range(-p, p + 1) for j in range(-p, p + 1) if abs(i) + abs(j) <= p and (i or j)]
    # ---- 4.6 independent (a4 stands for a_4')
    for th in (90, 30, 150):
        for a1, a4 in even:
            for rho in roots(S(3 * n + a4 * a4), S(a1 * a4), S(a1 * a1 - 3 * n)):
                if rho.b == 0: continue                       # dependent case
                T = S(1); q = rho; L = (T * a1 + q * a4) / 3
                if not L.pos(): continue
                if th == 90: s = [T / 2 - q / (R3 * 2), T / (R3 * 2) + q / 2, T / (R3 * 2) - q / 2, T / 2 + q / (R3 * 2)]
                elif th == 30: s = [T - q / R3, T / R3, T / R3 - q, q / R3]
                else: s = [S(0) - q / R3, T / R3 + q, T / R3, T + q / R3]
                if not all(z.pos() for z in s): continue
                v = (abs(a4) - abs(a1)) // 2
                assert abs(a1) + abs(a4) == n and v % 2 and v >= -1, (p, th, a1, a4)
                w = isqrt((6 * v + 9) // 3); assert 3 * w * w == 6 * v + 9
                tot["4.6 shapes"] = tot.get("4.6 shapes", 0) + 1
                if a1 <= 0: tot["4.6 with a1 <= 0 (only sides b on the boundary)"] = tot.get("4.6 with a1 <= 0 (only sides b on the boundary)", 0) + 1; continue
                if p <= 23:
                    # sides with the value 1: a, b, d if a_4' > 0 (the case of the file); in the mirror image, a_4' < 0, they are d, c, a
                    c = comp([s[0], s[1], s[3]] if a4 > 0 else [s[3], s[2], s[0]], L, n)
                    m = min((sum(x) for x in c), default=None)
                    key = "4.6 a_4' > 0" if a4 > 0 else "4.6 a_4' < 0 (mirror images)"
                    tot[key] = tot.get(key, 0) + 1
                    assert all(x[0] % p == 0 and (x[1] + x[2]) % p == 0 for x in c), (p, th, a1, a4, c)
                    assert m is None or m >= p
                    tot["4.6 compositions of a side"] = tot.get("4.6 compositions of a side", 0) + len(c)
    # ---- 4.7
    for a1, a4 in even:
        al1, al4 = a1 // 2, a4 // 2
        x = S(F(3 * al1 ** 2 + al4 ** 2, 6 * p) - F(1, 2), F(al1 * al4, 3 * p)); L = S(a1) + S(0, F(a4, 3))
        if x.pos() and L.pos():
            s = [x + 1, R3, x, S(2)]
            if p <= 13 and not (al1 % p == 0 and al4 % p == 0):
                for c in comp(s, L, n):
                    if c[0] - c[2] >= 2: assert (c[0] + c[2]) % p == 0 and c[0] + c[2] >= p; tot["4.7 compositions"] = tot.get("4.7 compositions", 0) + 1
        # ---- 4.8
        x = S(F(3 * al1 ** 2 + al4 ** 2, 3 * p) - 1, F(-2 * al1 * al4, 3 * p)); L = S(a1) - S(0, F(a4, 3))
        if x.pos() and L.pos():
            s = [x + 2, R3, x, S(1)]
            if p <= 13 and not (al1 % p == 0 and al4 % p == 0):
                for c in comp(s, L, n):
                    if c[0] + c[2] >= 1: assert (c[0] + c[2]) % p == 0; tot["4.8 compositions"] = tot.get("4.8 compositions", 0) + 1
        # ---- 4.9: discriminants
        d1 = S(2 * n + a4 ** 2 - F(a1 ** 2, 3), F(-2 * a1 * a4, 3)) * n
        d2 = S(6 * n + a1 ** 2 + a4 ** 2, -2 * a1 * a4) * (3 * n)
        for nm, d in (("4.9 first order", d1), ("4.9 second order", d2)):
            if ssqrt(d) is not None:
                assert al1 % p == 0 and al4 % p == 0, (nm, p, a1, a4)
                tot[nm + ": squares"] = tot.get(nm + ": squares", 0) + 1
print("4.6-4.9 for p =", primes, ": no exception;", tot)

# ---- 4.11 : exponents of zeta_8
cexp = {15: 1, 30: 2, 45: 3, 90: 6, 120: 8, 135: 9, 165: 11}
def fillable(t, ang):
    return t == 0 or any(t >= a and fillable(t - a, ang) for a in ang)
def test(ang):
    k = 4; e = [0]
    for j in range(1, k): e.append((e[-1] + 4 - cexp[ang[j]]) % 8)                # eta_{j+1} = - eta_j / c_{j+1}
    al = min(ang); r = 60 // al; assert ang[0] == al
    val = lambda t: [(t[1] + (x if t[0] == 1 else -x)) % 8 for x in e]
    low = lambda j: fillable(180 - ang[j % k], ang) or (ang[j % k] <= 60 and fillable(60 - ang[j % k], ang))
    onb = lambda j: low(j) and low(j + 1)                                          # both ends of a side on the boundary are low
    types = [(o, z) for o in (1, -1) for z in range(8)]
    surv = []
    for m in (1, 2):
        for ty in itertools.combinations(types, m):
            V = [(t, j, v) for t in ty for j, v in enumerate(val(t))]
            allv = {v for _, _, v in V}
            if any(not (v == 0 and onb(j)) and (v + 4) % 8 not in allv for _, j, v in V): continue   # a side is on the boundary (value 1) or has a partner
            # corner: r pieces, m-th piece starts on the ray m*al : direct side 1, reversed side k ; all these values are chi(e^{i al m})
            if not all(any((val(t)[0] if t[0] == 1 else val(t)[k - 1]) == (cexp[al] * i) % 8 and (i > 0 or onb(0 if t[0] == 1 else k - 1))
                           and (i < r - 1 or onb(k - 1 if t[0] == 1 else 0)) for t in ty) for i in range(r)): continue
            # sequences of sides with the value 1 on a side of the triangle, from corner to corner
            E = [(ang[j], ang[(j + 1) % k]) for t, j, v in V if v == 0 and onb(j)]
            # sides of one kind that can only lie on the boundary (no partner -1): then n = 3 * (number on one side)
            forced = sorted({j + 1 for t, j, v in V if v == 0 and 4 not in allv})
            E = set(E) | {(b, a) for a, b in E}
            reach = {b for a, b in E if a <= 60 and fillable(60 - a, ang)}
            while True:
                new = {b for x in reach for a, b in E if 180 - x - a >= 0 and fillable(180 - x - a, ang)} - reach
                if not new: break
                reach |= new
            end = any(b <= 60 and fillable(60 - b, ang) for b in reach)
            surv.append((ty, "path" if end else "no path", sorted(E), "sides forced to the boundary: %s" % forced))
    return e, surv
for ang in ([15, 90, 120, 135], [15, 90, 135, 120], [15, 120, 90, 135], [30, 45, 120, 165], [30, 45, 165, 120], [30, 120, 45, 165]):
    e, s = test(ang)
    print("4.11", ang, "eta exponents", e, "sets of at most two types that pass the local tests:", s)
