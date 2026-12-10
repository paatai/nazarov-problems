"""Paper auditor 1: independent checks for paper/triangle-dissection (run from this folder; reads ../code only).

  1. Laczkovich, Thm 3.3 as quoted: f(x,y) = xy(x+2y)(y+2x) for (-25,18), (11,32), (-17,9), (-9,-8), (3,2);
     squarefree parts; the associated point on n Y^2 = X(X-1)(X+3) (X = (2x+y)/y, Y = 2w/y^2 where |f| = n w^2)
     and on the integral model v^2 = u(u-n)(u+3n) (u = nX, v = n^2 Y); non-integrality => infinite order (Nagell-Lutz);
     the triangle (|a|,|b|,c) = (|x(x+2y)|, |y(y+2x)|, x^2+xy+y^2) and its angle (60 or 120 degrees);
     smallest |x|,|y| realising each squarefree part <= 40 in a box (to compare with the 2022 MathOverflow list).
  2. |G'| for s = 5, 7, 11 by brute force over (M, t): own code, no use of kgrid.py.
  3. The isometries of the write-up's 5-piece record: rotation angle / reflection, cell-orientation character;
     Lemma 3.3 for all 13 calibration records (chi_c, det, det*chi_c).
  4. Negative test for the blind checker check.py: delete the isometries of two non-congruent pieces.
"""
import json
import math
import os
import sys
from fractions import Fraction as Fr
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")


def squarefree_part(n):
    n = abs(n)
    s, d = 1, 2
    while d * d <= n:
        while n % (d * d) == 0:
            n //= d * d
        if n % d == 0:
            s *= d
            n //= d
        d += 1
    return s * n


def isqrt_exact(n):
    r = math.isqrt(n)
    return r if r * r == n else None


def lacz(x, y):
    f = x * y * (x + 2 * y) * (y + 2 * x)
    n = squarefree_part(f)
    w = isqrt_exact(abs(f) // n)
    a, b, c = x * (x + 2 * y), y * (y + 2 * x), x * x + x * y + y * y
    assert a * a - a * b + b * b == c * c
    angle = 60 if a * b > 0 else 120
    X = Fr(2 * x + y, y)
    Y = Fr(2 * w, y * y)
    sign = 1 if f > 0 else -1
    assert sign * n * Y * Y == X * (X - 1) * (X + 3)
    m = sign * n
    u, v = m * X, m * m * Y
    assert v * v == u * (u - m) * (u + 3 * m)
    return f, n, w, (abs(a), abs(b), c, angle), (X, Y, sign), (u, v)


def part1():
    print("== 1. Laczkovich, Theorem 3.3 as quoted (x, y nonzero, x+2y != 0 != y+2x)")
    for x, y in [(-25, 18), (11, 32), (-17, 9), (-9, -8), (3, 2), (1, -3)]:
        f, n, w, tri, (X, Y, sg), (u, v) = lacz(x, y)
        integral = (u.denominator == 1 and v.denominator == 1)
        print("(x,y)=(%d,%d): x+2y=%d, y+2x=%d, f=%d, |f|=%d=%d*%d^2; triangle %s (angle %d deg between the first two sides); "
              "point (X,Y)=(%s,%s) on (%+d)n Y^2=X(X-1)(X+3), n=%d; model v^2=u(u-m)(u+3m), m=+-n: (u,v)=(%s,%s) %s"
              % (x, y, x + 2 * y, y + 2 * x, f, abs(f), n, w, tri[:3], tri[3], X, Y, sg, n, u, v,
                 "integral" if integral else "NON-INTEGRAL => infinite order (Nagell-Lutz)"))
    B = 200
    best = {}
    for x in range(-B, B + 1):
        for y in range(-B, B + 1):
            if x == 0 or y == 0 or x + 2 * y == 0 or y + 2 * x == 0 or math.gcd(x, y) != 1:
                continue
            s = squarefree_part(x * y * (x + 2 * y) * (y + 2 * x))
            if s <= 40 and (s not in best or max(abs(x), abs(y)) < max(map(abs, best[s]))):
                best[s] = (x, y)
    print("squarefree parts <= 40 realised with |x|,|y| <= %d: %s" % (B, sorted(best)))
    print("smallest witnesses:", {s: best[s] for s in sorted(best)})
    pos = sorted({squarefree_part(x * y * (x + 2 * y) * (y + 2 * x)) for x in range(1, 60) for y in range(1, 60)
                  if math.gcd(x, y) == 1})
    print("with x, y > 0 only (<= 59): squarefree parts <= 70:", [s for s in pos if s <= 70])


# ---------------------------------------------------------------- 2. |G'|
D6 = []


def mm(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def point_group():
    gram = ((2, 1), (1, 2))
    out = []
    for a, b, c, d in product(range(-1, 2), repeat=4):
        M = ((a, b), (c, d))
        MT = ((a, c), (b, d))
        if mm(mm(MT, gram), M) == gram:
            out.append(M)
    assert len(out) == 12
    return out


def tiles(s):
    """tiles of Delta_s as frozensets of 3 vertices, lattice coordinates times 6."""
    out = []
    cells = [((6 * i, 6 * j), (6 * i + 6, 6 * j), (6 * i, 6 * j + 6)) for i in range(s) for j in range(s - i)]
    cells += [((6 * i + 6, 6 * j), (6 * i, 6 * j + 6), (6 * i + 6, 6 * j + 6)) for i in range(s - 1) for j in range(s - 1 - i)]
    for V in cells:
        C = (sum(p[0] for p in V) // 3, sum(p[1] for p in V) // 3)
        for i in range(3):
            for j in range(3):
                if i != j:
                    E = ((V[i][0] + V[j][0]) // 2, (V[i][1] + V[j][1]) // 2)
                    out.append(frozenset([V[i], E, C]))
    return out


def gprime(s):
    T = tiles(s)
    TS = set(T)
    t0 = T[0]
    cnt = 0
    for M in point_group():
        for tx in range(-2 * s - 2, 2 * s + 3):
            for ty in range(-2 * s - 2, 2 * s + 3):
                t = (6 * tx, 6 * ty)
                g = lambda p: (M[0][0] * p[0] + M[0][1] * p[1] + t[0], M[1][0] * p[0] + M[1][1] * p[1] + t[1])
                if any(frozenset(g(p) for p in tt) in TS for tt in T):
                    cnt += 1
    return len(T), cnt


def part2():
    print("== 2. |G'| (elements of G mapping some tile of Delta_s onto a tile of Delta_s), own brute force")
    for s in (5, 7, 11):
        nt, c = gprime(s)
        print("s=%d: %d tiles, |G'| = %d" % (s, nt, c))


# ---------------------------------------------------------------- 3. calibration isometries, Lemma 3.3
def part3():
    print("== 3. write-up records: isometries and Lemma 3.3")
    sys.path.insert(0, os.path.join(CODE, "code_A"))
    import kgrid as K
    for fn in ["sol_s5_n5_bary.json", "sol_s5_n10_bary.json", "sol_s5_n15_bary.json", "sol_s5_n30_bary.json",
               "sol_s5_n15_bary_c3_0.json"]:
        rec = json.load(open(os.path.join(CODE, "code_A", fn)))
        s, n = rec["s"], rec["n"]
        isos = rec["isometries"]
        desc = []
        for m, lx, ly in isos:
            k, f = K.D6_KF[m]
            desc.append(("rot %d" % (60 * k % 360)) if f == 0 else "refl")
        chis = {"chi_c": [K.cell_orient(m) for m, _, _ in isos], "det": [K.det_sign(m) for m, _, _ in isos]}
        chis["det*chi_c"] = [a * b for a, b in zip(chis["chi_c"], chis["det"])]

        def eps(tri, which):
            V, Mi, C = [tuple(p) for p in tri]
            up = ((C[0] % 6, C[1] % 6) == (2, 2))
            ec = 1 if up else -1
            # orientation of (V, Mi, C) in lattice coords (orientation-preserving linear map to the plane)
            o = (Mi[0] - V[0]) * (C[1] - V[1]) - (Mi[1] - V[1]) * (C[0] - V[0])
            ed = 1 if o > 0 else -1
            return {"chi_c": ec, "det": ed, "det*chi_c": ec * ed}[which]
        allt = [t for p in rec["pieces"] for t in p]
        line = []
        for which in ("chi_c", "det", "det*chi_c"):
            pq = sum(chis[which])
            lhs = pq * sum(eps(t, which) for t in rec["pieces"][0])
            rhs = sum(eps(t, which) for t in allt)
            line.append("%s: (p-q)=%d, (p-q)*E(Q)=%d, E(Delta)=%d %s" % (which, pq, lhs, rhs, "OK" if lhs == rhs else "FAIL"))
        print("%s: n=%d, isometries: %s; %s" % (fn, n, ", ".join(desc) if n <= 5 else "%d listed" % len(isos), "; ".join(line)))


# ---------------------------------------------------------------- 4. blind checker negative test
def part4():
    print("== 4. blind checker check.py: omitted isometries")
    sys.path.insert(0, os.path.join(CODE, "code_blind_A"))
    import check as C
    for fn in ["v2_bary_5_5.json", "v2_bary_5_30.json"]:
        data = json.load(open(os.path.join(CODE, "code_blind_A", "sols", fn)))
        print(fn, "original:", C.check(data))
        bad = json.loads(json.dumps(data))
        P = bad["pieces"]
        P[-1][0], P[-2][0] = P[-2][0], P[-1][0]
        bad["isos"] = bad["isos"][:-2]
        try:
            r = C.check(bad)
            print(fn, "tampered (tile swapped between the last two pieces, their isometries deleted): ACCEPTED", r)
        except AssertionError as e:
            print(fn, "tampered: rejected (%s)" % e)
        bad2 = json.loads(json.dumps(data))
        P = bad2["pieces"]
        P[-1][0], P[-2][0] = P[-2][0], P[-1][0]
        try:
            C.check(bad2)
            print(fn, "tile swapped, isometries kept: ACCEPTED (unexpected)")
        except AssertionError as e:
            print(fn, "tile swapped, isometries kept: rejected (%s)" % e)


if __name__ == "__main__":
    parts = sys.argv[1:] or ["1", "2", "3", "4"]
    for p in parts:
        globals()["part" + p]()
