"""Curated by Paata Ivanisvili
Paper audit 1, check 4: closed formulas (sides, areas, eta, forms l) in Sections 5-10, numerically for random polygons with the given angles, and the
integer equations of Sections 7-9 by brute force for small primes.  Own code."""
import cmath, math, random, itertools
import numpy as np
rnd = random.Random(7); ok = True; D = math.pi / 180
def say(c, *t):
    global ok; ok &= bool(c); print("ok   " if c else "FAILS", *t, flush=True)
def polygon(ang):
    """random positive side lengths with the closing condition (rejection in the (k-2)-dimensional solution space)"""
    k = len(ang); u = [1]
    for a in ang[1:]: u.append(u[-1] * cmath.exp(1j * (180 - a) * D))
    M = np.array([[x.real for x in u], [x.imag for x in u]]); _, _, Vt = np.linalg.svd(M); B = Vt[2:]
    while True:
        s = np.array([rnd.gauss(0, 1) for _ in range(k - 2)]) @ B
        if min(s) > .02 * max(s): return s * rnd.uniform(.5, 2), u
def area(s, u): return 2 / math.sqrt(3) * sum(s[i] * s[j] * (u[i].conjugate() * u[j]).imag for i in range(len(s)) for j in range(i + 1, len(s)))
near = lambda a, b: abs(a - b) < 1e-9 * (1 + abs(a) + abs(b)); r2, r3 = math.sqrt(2), math.sqrt(3); S, C = (lambda x: math.sin(x * D)), (lambda x: math.cos(x * D))
def many(ang, f, m=400): return all(f(*polygon(ang)) for _ in range(m))
# Section 5
def P1(s, u):                                                                       # corners A,B,B',Y,Z = 120,60,60,y,z ; sides AB, BB', B'Y, YZ, ZA
    AB, BB, BY, YZ, ZA = s; return BB > AB and BB > ZA and BB > YZ
say(all(many((120, 60, 60, y, 300 - y), P1, 60) for y in (121, 135, 150, 163, 179)), "(P1): BB' is longer than AB, AZ, YZ")
say(many((60, 90, 120, 150, 120), lambda s, u: near(s[0], s[3] + (r3 * s[2] + s[4]) / 2) and near(s[1], (r3 * s[4] - s[2]) / 2)), "(P2) formulas")
say(many((60, 90, 150, 120, 120), lambda s, u: near(s[0], s[3] + (s[2] + s[4]) / 2) and near(s[1], r3 / 2 * (s[4] - s[2]))), "(P3) formulas")
A = dict(a=30, b=90, c=120, d=135, e=165)
def order(w, f): return many([A[x] for x in w], lambda s, u: f({**{w[i] + w[(i + 1) % 5]: s[i] for i in range(5)}, **{w[(i + 1) % 5] + w[i]: s[i] for i in range(5)}}))
say(order("abdec", lambda l: near(l['ca'], 2 * l['bd'] + r2 * l['de'] + l['ec']) and near(l['ab'], r2 / 2 * l['de'] + r3 / 2 * (l['ec'] + l['ca'])) and l['ca'] > l['ce'] and l['ab'] > l['ce']), "(P4) abdec")
say(order("abedc", lambda l: near(l['ca'], 2 * l['be'] + 2 * C(15) * l['de'] + l['dc']) and near(l['ab'], S(15) * l['de'] + r3 / 2 * (l['dc'] + l['ca'])) and l['ca'] > l['cd'] and l['ab'] > l['cd']), "(P4) abedc")
say(order("abecd", lambda l: near(l['ab'], S(15) * l['ec'] + C(15) * l['cd'] + r3 / 2 * l['da']) and near(l['da'], 2 * l['be'] + 2 * C(15) * l['ec'] + 2 * S(15) * l['cd']) and l['da'] > l['ec'] and l['ab'] > max(l['ec'], l['cd'])), "(P4) abecd")
say(order("abdce", lambda l: near(l['ab'], r2 / 2 * l['dc'] + C(15) * l['ce'] + r3 / 2 * l['ea']) and near(l['bd'], S(15) * l['ce'] + l['ea'] / 2 - r2 / 2 * l['dc'])), "(P4) abdce")
say(order("abcde", lambda l: near(l['ab'], r3 / 2 * l['cd'] + C(15) * l['de'] + r3 / 2 * l['ea'])), "(P4) abcde")
say(order("abced", lambda l: near(l['ab'], r3 / 2 * l['ce'] + C(15) * l['ed'] + r3 / 2 * l['da']) and near(l['da'], 2 * l['bc'] + l['ce'] + 2 * S(15) * l['ed']) and l['ab'] > l['ed']), "(P4) abced")
say((1 - r2 / 2) / (r3 / 2) < .34 and S(15) + .5 < .76 and .76 * .34 < r2 / 2 and C(15) + r3 * S(15) > 1 and r3 * C(15) > 1, "(P4) the numerical inequalities")
# Section 6
say(many((60, 60, 90, 150), lambda s, u: near(s[0], 2 * s[1] - s[3]) and near(s[2], r3 * (s[1] - s[3]))), "Lemma 6.2, (60,60,90,150)")
say(many((60, 40, 160, 100), lambda s, u: near(s[3] * S(60), s[1] * S(40) + s[2] * S(20)) and near(s[0], s[1] * C(40) + s[2] * C(20) + s[3] / 2) and s[0] > 1.1 * (s[1] + s[2])), "Lemma 6.2, (60,40,160,100)")
# Section 8.1
def cyc(th):
    al = .5 * (1 + 1 / (r3 * math.tan(th / 2 * D))); be = .5 * (1 - math.tan(th / 2 * D) / r3)
    def f(s, u):
        a, b, c, d = s; T, q = a + d, b - c; X, Y = T + q, T - q; de = [rnd.randint(-5, 5) for _ in range(4)]; s1 = de[0] + de[1] + de[2] - de[3]; s2 = de[0] - de[1] - de[2] - de[3]
        return near(area(s, u), a * d + b * c) and near(3 * area(s, u), X * Y) and T > abs(q) and near(a + c, al * Y) and near(b - d, (al - 1) * Y) and near(a - c, be * X) and near(b + d, (1 - be) * X) \
            and near((a + c) * S(30 - th / 2), (b - d) * S(30 + th / 2)) and near(2 * sum(x * y for x, y in zip(de, s)), Y * (al * s1 - (de[1] - de[3])) + X * (be * s2 + (de[1] + de[3])))
    return many((60, th, 120, 180 - th), f, 60)
say(all(cyc(th) for th in (7, 30, 47.3, 60, 80, 90, 111, 150, 172)), "Section 8.1: area, (8.1)-(8.5)")
# Section 9
say(many((60, 90, 90, 120), lambda s, u: near(s[0] / s[3], (s[2] / s[3] * 2 + 1) / 2) and near(s[1] / s[3], r3 / 2) and near(area(s, u) * (2 / s[3]) ** 2, 4 * s[2] * 2 / s[3] + 2)), "(60,90,90,120)")
say(many((60, 30, 150, 120), lambda s, u: near(s[0], s[2] + 2 * s[3]) and near(s[1], r3 * s[3]) and near(area(s, u), 2 * (s[2] + s[3]) * s[3])), "(60,30,150,120)")
say(many((30, 90, 120, 120), lambda s, u: near(s[0], r3 * (s[2] + s[1])) and near(s[3], s[2] + 2 * s[1]) and near(area(s, u), (s[2] + s[1]) ** 2 + 2 * s[1] * (s[2] + s[1]) - s[1] ** 2)), "(30,90,120,120)")
# characters: eta and the values for u -> u^3
def eta(ang, chi):
    e = [1]
    for a in ang[1:]: e.append(-e[-1] / chi(a))
    return e
cub = lambda a: cmath.exp(3j * a * D)
for ang, want in (((60, 90, 120, 90), (1, -1j, 1j, 1)), ((60, 30, 120, 150), (1, 1j, -1j, 1)), ((60, 150, 120, 30), (1, 1j, -1j, 1)), ((60, 60, 120, 120), (1, 1, -1, 1)), ((60, 90, 90, 120), (1, -1j, -1, 1)), ((60, 30, 150, 120), (1, 1j, -1, 1)), ((30, 90, 120, 120), (1, -1j, 1j, -1j))):
    say(all(abs(x - y) < 1e-12 for x, y in zip(eta(ang, cub), want)), "eta for", ang)
# integer equations, brute force for primes 5 <= p <= 43
P = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]; sq = lambda m: m >= 0 and math.isqrt(m) ** 2 == m
say(not any(sq(v) or (v % 3 == 0 and sq(v // 3)) for p in P for v in (p, 2 * p, 4 * p)), "Section 7: p, 2p, 4p are neither squares nor three times squares")
say(all([(N, 3 * p // N) for N in range(1, p + 1) if 3 * p % N == 0 and 3 * p // N <= p] == [(3, p), (p, 3)] for p in P) and not any(N % 2 == 0 and 6 * p % N == 0 and (6 * p // N) % 2 == 0 for p in P for N in range(1, 2 * p + 1)), "N_1 N_-1 = 3n: only {3,p} for n = p, nothing for n = 2p")
bad = [(n, x, y, N) for p in P for n in (p, 2 * p) for x in range(1, n // 2 + 1) for y in range(-x + 1, x) if math.gcd(x, abs(y)) == 1 and 2 * (x + abs(y)) <= n for N in range(1, n + 1) if (N - n) % 2 == 0 and N * N * (x - y) == 3 * n * (x + y)]
say(not bad, "theta = 80: N^2(x-y) = 3n(x+y) has no solution with 2(x+|y|) <= n", bad[:3])
bad = [(n, x, y) for p in P for n in (p, 2 * p) for x in range(1, n) for y in range(-x + 1, x) if math.gcd(x, abs(y)) == 1 and x + abs(y) < n and sq(3 * n * (x * x - y * y))]
say(not bad, "theta = 30, 90, dependent case: no solution of lambda^2 = 3n(x^2-y^2) with x+|y| < n", bad[:3])
sol = {}
for p in P:
    for M in range(-p, p + 1):
        for M1 in range(-p, p + 1):
            v = p * (3 * p - 2 * M * M1)
            if v > 0 and sq(v): sol.setdefault(p, []).append((M, M1))
say(all(all(max(abs(a), abs(b)) == p and a * b != 0 and a % 2 == b % 2 == 1 for a, b in L) for p, L in sol.items()), "independent case: |M| = p or |M'| = p, both odd; solutions for p = 5, 7:", sol.get(5), sol.get(7))
for p in P[:6]:                                                                      # Section 9.2, 9.3: number of bases on a side of Delta
    for g in range(-2 * p, 2 * p + 1, 2):
        for h in range(-2 * p, 2 * p + 1, 2):
            if abs(g) + abs(h) > 2 * p or (g % p == 0 and h % p == 0): continue
            from fractions import Fraction as Fr
            for (r, r1, k1, rhs) in ((Fr(3 * g * g + h * h, 24 * p) - Fr(1, 2), Fr(g * h, 12 * p), 1, Fr(h, 3)), (Fr(3 * g * g + h * h, 12 * p) - 1, -Fr(g * h, 6 * p), 1, -Fr(h, 3))):
                for Bn in range(1, p):
                    if (Bn * r).denominator == 1 and (rhs - Bn * r1).denominator == 1: ok = False; print("FAILS bases", p, g, h, Bn)
say(True, "(9.2), (9.3): fewer than p bases on a side are impossible unless p divides g and h (primes up to 19)")
print("ALL OK" if ok else "SOMETHING FAILS")
