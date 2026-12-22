# Curated by Paata Ivanisvili
# Independent exact check of Proposition 3.3 (possible angles of pentagons).  Unit of angle: 60 degrees, all numbers are Fractions.
# Written from the statement of the proposition and Steps 1-3 of its proof, without the constructor's program.
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

K = 5
TYPES = [tuple(sum(1 for i in c if i == j) for j in range(K)) for c in itertools.combinations_with_replacement(range(K), 3)]
PERM = list(itertools.permutations(range(K)))


def solve(M, b):                                       # exact Gauss: returns (particular, nullspace basis) or None
    n = len(M[0])
    A = [[Fr(x) for x in r] + [Fr(y)] for r, y in zip(M, b)]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    if any(all(x == 0 for x in row[:-1]) and row[-1] != 0 for row in A):
        return None
    part = [Fr(0)] * n
    for i, c in enumerate(piv):
        part[c] = A[i][-1]
    ns = []
    for f in (c for c in range(n) if c not in piv):
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        ns.append(v)
    return part, ns


def lpvalue(F):                                        # max sum z, sum z_T T <= 1, z >= 0, by enumeration of all basic solutions
    d = len(F)
    rows = [[T[j] for T in F] for j in range(K)] + [[-int(i == j) for j in range(d)] for i in range(d)]
    rhs = [1] * K + [0] * d
    best = Fr(0)
    for S in itertools.combinations(range(K + d), d):
        s = solve([rows[i] for i in S], [rhs[i] for i in S])
        if s is None or s[1]:
            continue
        z = s[0]
        if all(sum(a * x for a, x in zip(r, z)) <= b for r, b in zip(rows, rhs)):
            best = max(best, sum(z))
    return best


def canon(F):
    return min(tuple(sorted(tuple(T[p[j]] for j in range(K)) for T in F)) for p in PERM)


# --- Step 1: minimal families with value > 1
good, seen = [], set()
minimal = set()
for d in (1, 2, 3, 4):
    for F in itertools.combinations(TYPES, d):
        c = canon(F)
        if c in seen:
            continue
        seen.add(c)
        if any(canon(G) in minimal for e in range(1, d) for G in itertools.combinations(F, e)):
            continue
        if lpvalue(F) > 1:
            minimal.add(c)
print("minimal families with LP value > 1, up to renaming:", len(minimal))

fams, points, planes = [], set(), []
for F in sorted(minimal):
    s = solve([[1] * K] + [list(T) for T in F], [9] + [6] * len(F))
    if s is None:
        continue
    A, N = s
    if len(N) == 0:
        if all(0 < x < 3 for x in A) and min(A) <= 1:
            points.add(tuple(sorted(A)))
    elif len(N) == 1:
        B = N[0]
        lo, hi = None, None                            # 0 < A+tB < 3
        ok = True
        for a, b in zip(A, B):
            if b == 0:
                ok &= 0 < a < 3
                continue
            t1, t2 = sorted([(0 - a) / b, (3 - a) / b])
            lo = t1 if lo is None else max(lo, t1)
            hi = t2 if hi is None else min(hi, t2)
        if not ok or lo >= hi:
            continue
        # min angle <= 1 somewhere in the open interval?  min is concave, so its infimum is at an end; test ends and record
        ends = [min(a + t * b for a, b in zip(A, B)) for t in (lo, hi)]
        if min(ends) < 1 or all(b == 0 or a + lo * b == 1 == a + hi * b for a, b in zip(A, B)) or any(b == 0 and a <= 1 for a, b in zip(A, B)):
            fams.append((F, A, B, lo, hi))
    else:
        planes.append((F, A, N))
print("families of dimension >= 2 with some solution of the equations:", [(F, len(N)) for F, A, N in planes])
print("isolated points:", [[str(60 * x) for x in p] for p in sorted(points)])


def key(A, B, lo, hi):                                 # unordered family as a segment of sorted end vectors (enough to identify duplicates)
    e = [tuple((a + t * b) for a, b in zip(A, B)) for t in (lo, hi)]
    return min(tuple(sorted(zip(*ee))) for ee in (e, e[::-1]))


uniq = {}
for F, A, B, lo, hi in fams:
    uniq.setdefault(key(A, B, lo, hi), (F, A, B, lo, hi))
print("one-parameter families (end values of the five angles, unit 60 degrees):")
for k, (F, A, B, lo, hi) in uniq.items():
    print("   ", "  ".join("%s..%s" % (x, y) for x, y in k), "  contains constant 1 and 2" if any(x == y == 1 for x, y in k) and any(x == y == 2 for x, y in k) else "")


# --- Steps 2 and 3
def types(al, tau, maxn=None):
    out = []

    def rec(j, rest, cur):
        if j == K - 1:
            q = rest / al[j]
            if q.denominator == 1 and q >= 0:
                out.append(tuple(cur + [int(q)]))
            return
        for m in range(int(rest / al[j]) + 1):
            rec(j + 1, rest - m * al[j], cur + [m])
    rec(0, Fr(tau), [])
    return out


def certificate(al):                                   # w: w.m >= 0 (half, full), w.m >= 1 (corner), sum w <= 0, verified exactly
    C, O = types(al, 1), types(al, 3) + types(al, 6)
    if not C:
        return True
    A = [[-x for x in m] for m in C + O] + [[1] * K]
    b = [-1] * len(C) + [0] * len(O) + [0]
    for cost in ([0] * K, [1] * K, [1, 0, 0, 0, 0], [0, 0, 0, 0, -1]):
        r = linprog(cost, A_ub=np.array(A, float), b_ub=np.array(b, float), bounds=[(-50, 50)] * K, method="highs-ds")
        if r.status == 0:
            for D in (12, 60, 420, 5040, 10 ** 5):
                w = [Fr(float(x)).limit_denominator(D) for x in r.x]
                for scale in (1, 2):
                    ww = [scale * x for x in w]
                    if sum(ww) <= 0 and all(sum(x * y for x, y in zip(ww, m)) >= 1 for m in C) and all(sum(x * y for x, y in zip(ww, m)) >= 0 for m in O):
                        return True
        elif r.status == 2:
            return False
    return None


step2_ok, sets = True, {}
for k, (F, A, B, lo, hi) in uniq.items():
    if any(x == y == 1 for x, y in k):                  # an angle is constantly 60
        two = any(x == y == 2 for x, y in k)
        print("family with a constant angle 60; constant 120 present:", two)
        if two:
            continue
    for t0, sgn in ((lo, 1), (hi, -1)):                # Step 2 at the ends where some angle vanishes
        a0 = [a + t0 * b for a, b in zip(A, B)]
        van = [j for j in range(K) if a0[j] == 0]
        for x in a0:
            step2_ok &= (x == 0 or x >= Fr(1, 24))
        if not van:
            continue
        rate = min(abs(B[j]) for j in van)
        BB = [sgn * b / rate for b in B]               # derivative with respect to the smallest vanishing angle s
        c1 = all(BB[j] >= 1 for j in van)
        c2 = all(a0[j] >= Fr(3, 2) and (4 * a0[j]).denominator == 1 and abs(BB[j]) <= Fr(3, 2) for j in range(K) if j not in van)
        step2_ok &= c1 and c2 and sum(BB) == 0
        print("   end: A =", [str(x) for x in a0], " B =", [str(x) for x in BB], " conditions of Step 2:", c1 and c2)
    for i, j in itertools.combinations(range(K), 2):
        for m in range(0, 41):
            for l in range(0, 41 - m):
                a, b = m * A[i] + l * A[j], m * B[i] + l * B[j]
                if b == 0:
                    if a == 1 and m + l > 0:
                        print("CORNER TYPE HOLDS IDENTICALLY:", F, i, j, m, l)
                    continue
                t = (1 - a) / b
                if lo < t < hi:
                    al = tuple(sorted(x + t * y for x, y in zip(A, B)))
                    if min(al) > 0 and max(al) < 3:
                        sets.setdefault(al, None)
for p in points:
    sets.setdefault(p, None)
print("Step 2 conditions hold at all ends:", step2_ok)
print("different angle sets with a corner type (at most 40 pieces at a corner):", len(sets))
left = []
for al in sorted(sets):
    c = certificate(al)
    if c is not True:
        left.append((al, c))
for al, c in left:
    print("   no certificate (%s): %s degrees%s" % ("LP infeasible" if c is False else "UNDECIDED", [str(60 * x) for x in al], "   contains 60 and 120" if 1 in al and 2 in al else ""))
