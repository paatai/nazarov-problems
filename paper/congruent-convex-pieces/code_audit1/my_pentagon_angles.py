"""Curated by Paata Ivanisvili
Paper audit 1, check 1: Proposition 4.2 (angles of pentagons), own program, written before the program of the paper was read.
Unit of angle: 60 degrees.  Exact rational arithmetic; floating point linear programs only propose vectors, which are verified exactly.
Step 1: ALL sets of at most four linearly independent types (not only minimal ones) with LP value > 1 and all angle vectors that they allow.
Step 2: the claims on the ends of the parameter intervals.  Step 3: all parameters with a corner type of at most 40 pieces."""
import itertools, sys, time
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.optimize import linprog
t00 = time.time()
TYPES = [t for t in itertools.product(range(4), repeat=5) if sum(t) == 3]

def solve_affine(rows, rhs):
    """solution set of rows*x = rhs over Q: (point, basis) or None"""
    M = [[Fr(a) for a in r] + [Fr(b)] for r, b in zip(rows, rhs)]; piv = []; r = 0; n = len(rows[0])
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; d = M[r][c]; M[r] = [a / d for a in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    if any(all(a == 0 for a in row[:-1]) and row[-1] != 0 for row in M): return None
    free = [c for c in range(n) if c not in piv]; pt = [Fr(0)] * n
    for i, c in enumerate(piv): pt[c] = M[i][-1]
    basis = []
    for f in free:
        v = [Fr(0)] * n; v[f] = Fr(1)
        for i, c in enumerate(piv): v[c] = -M[i][f]
        basis.append(v)
    return pt, basis, len(piv)

def lpvalue(S):
    """max sum z, z >= 0, sum z_T T <= 1, exactly, for linearly independent types: all basic solutions"""
    k = len(S); best = Fr(0)
    for size in range(1, k + 1):
        for sub in itertools.combinations(S, size):
            for coords in itertools.combinations(range(5), size):
                sol = solve_affine([[T[c] for T in sub] for c in coords], [1] * size)
                if sol is None or sol[1]: continue
                z = sol[0]
                if min(z) < 0: continue
                if all(sum(a * T[c] for a, T in zip(z, sub)) <= 1 for c in range(5)): best = max(best, sum(z))
    return best

def feasible_line(pt, v):
    """open interval of t with 0 < pt+t v < 3"""
    lo, hi = None, None
    for p, a in zip(pt, v):
        if a == 0:
            if not 0 < p < 3: return None
            continue
        x, y = sorted([(0 - p) / a, (3 - p) / a]); lo = x if lo is None else max(lo, x); hi = y if hi is None else min(hi, y)
    return (lo, hi) if lo < hi else None

def canon_line(pt, v, iv):
    """canonical form of a one-parameter family up to permutation: the two end points (as sorted pairs)"""
    A = [p + iv[0] * a for p, a in zip(pt, v)]; B = [p + iv[1] * a for p, a in zip(pt, v)]
    return min(tuple(sorted(zip(A, B))), tuple(sorted(zip(B, A))))

lines, points, planes = {}, {}, []
cnt = [0] * 5; perms = list(itertools.permutations(range(5)))
seen = set()
for size in (1, 2, 3, 4):
    for S in itertools.combinations(TYPES, size):
        key = min(tuple(sorted(tuple(T[i] for i in p) for T in S)) for p in perms)
        if key in seen: continue
        seen.add(key)
        sol = solve_affine([list(T) for T in S], [6] * size)
        if sol is None or sol[2] < size: continue                                  # linearly dependent
        sol = solve_affine([list(T) for T in S] + [[1] * 5], [6] * size + [9])
        if sol is None: continue
        pt, basis, rk = sol
        # quick exclusion of empty angle sets
        if len(basis) == 0:
            if not all(0 < a < 3 for a in pt) or min(pt) > 1: continue
        elif len(basis) == 1:
            iv = feasible_line(pt, basis[0])
            if iv is None: continue
            if min(min(p + iv[0] * a, p + iv[1] * a) for p, a in zip(pt, basis[0])) >= 1 : continue     # no angle <= 1 inside (open interval)
        val = lpvalue(S)
        if val <= 1: continue
        if len(basis) >= 2:
            # two parameters: is the set of angles non-empty?  floating LP, minimum of each angle
            m = len(basis); A = []; b = []
            for j in range(5):
                A.append([float(-v[j]) for v in basis] + [1.]); b.append(float(pt[j])); A.append([float(v[j]) for v in basis] + [1.]); b.append(float(3 - pt[j]))
            ok = False
            for j in range(5):
                res = linprog([0.] * m + [-1.], A_ub=A + [[float(v[j]) for v in basis] + [0.]], b_ub=b + [float(1 - pt[j])], bounds=[(None, None)] * m + [(None, 1)])
                ok |= res.status == 0 and -res.fun > 1e-9
            if ok: planes.append((S, pt, basis, val))
            continue
        cnt[size] += 1
        if len(basis) == 0: points.setdefault(tuple(sorted(pt)), []).append((S, val))
        else: lines.setdefault(canon_line(pt, basis[0], iv), []).append((S, val, pt, basis[0], iv))
print("types: %d; classes of sets of types looked at: %d; time %.0f s" % (len(TYPES), len(seen), time.time() - t00))
print("two-parameter families:"); two = []
for S, pt, basis, val in planes: print("   ", S, "LP value", val, " point", [str(a) for a in pt], " directions", [[str(a) for a in v] for v in basis])
def has12(al): return 1 in al and 2 in al
print("isolated angle sets from four types: %d, not containing both 60 and 120: %s" % (len(points), [[str(a * 60) for a in p] for p in points if not has12(p)]))
fams = []
for c, L in lines.items():
    const = [x for x in c if x[0] == x[1]]; special = (Fr(1), Fr(1)) in const and (Fr(2), Fr(2)) in const
    if not special: fams.append((c, L[0]))
def online(pnt):
    for c in lines:
        for q in set(itertools.permutations(pnt)):
            ts = {(a - x) / (y - x) for a, (x, y) in zip(q, c) if x != y}
            if all(a == x for a, (x, y) in zip(q, c) if x == y) and len(ts) == 1 and 0 < min(ts) < 1: return True
    return False
print("every isolated angle set contains 60 and 120 or lies on one of the one-parameter families:", all(has12(p) or online(p) for p in points))
print("one-parameter families: %d, not special cases of {1,2,x,y,z}: %d" % (len(lines), len(fams)))
for c, L in fams: print("   angles from", [str(a) for a, b in c], "to", [str(b) for a, b in c], " LP value", L[1])

# the nine families of the paper, evaluated at the ends of their intervals
P = [(lambda t: [2, 2, 1 + t, 4 - 2 * t, t], Fr(1, 2), 2), (lambda t: [2, 2 * t, 4 - 2 * t, 3 - t, t], Fr(1, 2), Fr(3, 2)), (lambda t: [2, (4 + 2 * t) / 3, (10 - 4 * t) / 3, (7 - t) / 3, t], Fr(1, 4), Fr(5, 2)),
     (lambda t: [2, 2 + t / 2, 2 - t, 3 - t / 2, t], Fr(0), 2), (lambda t: [3 - t, 2 * t, 2 * t, 6 - 4 * t, t], Fr(3, 4), Fr(3, 2)), (lambda t: [(12 - 2 * t) / 5, (6 + 4 * t) / 5, (9 + t) / 5, (18 - 8 * t) / 5, t], Fr(3, 8), Fr(9, 4)),
     (lambda t: [3 - t, 2 * t, (3 + t) / 2, (9 - 5 * t) / 2, t], Fr(3, 5), Fr(3, 2)), (lambda t: [2 + t / 3, 2 - 2 * t / 3, 2 - t / 6, 3 - t / 2, t], Fr(0), 3), (lambda t: [(3 + t) / 2, 3 - t, 6 - 2 * t, (3 * t - 3) / 2, t], Fr(3, 2), 3)]
mine = {c for c, L in fams}; paper = set()
for f, a, b in P:
    A, B = [Fr(x) for x in f(Fr(a))], [Fr(x) for x in f(Fr(b))]; paper.add(min(tuple(sorted(zip(A, B))), tuple(sorted(zip(B, A)))))
print("the nine families of the paper and my families coincide:", mine == paper, " only mine:", len(mine - paper), " only paper:", len(paper - mine))

# Step 2
ok2 = True
for c in mine | paper:
    for e in (0, 1):
        E = [x[e] for x in c]; O = [x[1 - e] for x in c]
        if any(0 < a < Fr(1, 4) for a in E): ok2 = False
        van = [j for j in range(5) if E[j] == 0]
        if not van: continue
        j0 = min(van, key=lambda j: O[j]); A = E; B = [(O[j] - E[j]) / O[j0] for j in range(5)]
        good = sum(B) == 0 and all((B[j] >= 1) if A[j] == 0 else (A[j] >= Fr(3, 2) and (4 * A[j]).denominator == 1 and abs(B[j]) <= Fr(3, 2)) for j in range(5)); ok2 &= good
        print("   end %s: A = %s, B = %s  %s" % (e, [str(a) for a in A], [str(b) for b in B], "ok" if good else "FAILS"))
print("Step 2, claims on the ends:", ok2)

# Step 3
cand = set()
for c in mine | paper:
    A = [x[0] for x in c]; V = [x[1] - x[0] for x in c]
    for i in range(5):
        for j in range(i, 5):
            for p in range(1, 41):
                for q in range(0, 41 - p) if i < j else (0,):
                    d = p * V[i] + q * V[j]; r = 1 - p * A[i] - q * A[j]
                    if d == 0:
                        assert r != 0
                        continue
                    t = r / d
                    if 0 < t < 1:
                        al = tuple(sorted(a + t * v for a, v in zip(A, V)))
                        if all(0 < a < 3 for a in al): cand.add(al)
print("Step 3: different angle sets with a corner type of at most 40 pieces: %d" % len(cand))
def types(al, tau):
    D = 1
    for a in al: D = D * a.denominator // gcd(D, a.denominator)
    w = [int(a * D) for a in al]; T = tau * D; out = []
    def rec(i, rest, cur):
        if i == len(w):
            if rest == 0: out.append(tuple(cur))
            return
        for k in range(rest // w[i] + 1): rec(i + 1, rest - k * w[i], cur + [k])
    order = sorted(range(len(w)), key=lambda i: -w[i]); w0 = w; w = [w0[i] for i in order]; rec(0, T, [])
    return [tuple(m[order.index(i)] for i in range(len(w))) for m in out]
def certificate(al):
    C, H, F = types(al, 1), types(al, 3), types(al, 6)
    if not C: return "no corner type", None
    k = len(al); Aub = [[-float(x) for x in m] for m in H + F] + [[-float(x) for x in m] for m in C] + [[1.] * k]; b = [0.] * len(H + F) + [-1.] * len(C) + [0.]
    res = linprog([0.] * k, A_ub=Aub, b_ub=b, bounds=[(-1e4, 1e4)] * k, method="highs")
    if res.status == 0:
        obj = linprog([0.] * k + [1.], A_ub=[r + [0.] for r in Aub] + [[(1. if a == b else 0.) for b in range(k)] + [-1.] for a in range(k)] + [[(-1. if a == b else 0.) for b in range(k)] + [-1.] for a in range(k)], b_ub=b + [0.] * (2 * k), bounds=[(None, None)] * (k + 1), method="highs")
        for den in (1, 2, 3, 4, 5, 6, 8, 10, 12, 24, 60, 120, 1000, 10 ** 5, 10 ** 7):
            w = [Fr(round(x * den), den) for x in obj.x[:k]]
            if sum(w) > 0: w[max(range(k), key=lambda i: w[i])] -= sum(w)
            if sum(w) <= 0 and all(sum(a * b for a, b in zip(w, m)) >= 0 for m in H + F) and all(sum(a * b for a, b in zip(w, m)) > 0 for m in C): return "excluded", w
        for den in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):                          # rational vertices of the linear program
            for sol in (obj.x[:k], res.x):
                w = [Fr(float(x)).limit_denominator(den) for x in sol]
                if sum(w) <= 0 and all(sum(a * b for a, b in zip(w, m)) >= 0 for m in H + F) and all(sum(a * b for a, b in zip(w, m)) > 0 for m in C): return "excluded", w
        # tiny angles: the vector B of Step 2 of the paper
        for c in mine | paper:
            for q in set(itertools.permutations(al)):
                ts = {(a - x) / (y - x) for a, (x, y) in zip(q, c) if x != y}
                if len(ts) == 1 and 0 < min(ts) < 1 and all(a == x for a, (x, y) in zip(q, c) if x == y):
                    for sg in (1, -1):
                        w = [sg * (y - x) for x, y in c]; ww = []; used = set()
                        for a in al: i = next(i for i in range(5) if q[i] == a and i not in used); used.add(i); ww.append(w[i])
                        if ww and sum(ww) == 0 and all(sum(a * b for a, b in zip(ww, m)) >= 0 for m in H + F) and all(sum(a * b for a, b in zip(ww, m)) > 0 for m in C): return "excluded", ww
        return "LP feasible, no exact vector", None
    return "BALANCED", None
left = []; bad = []
for al in sorted(cand):
    r, w = certificate(al)
    if r == "BALANCED": left.append(al)
    elif r.startswith("LP"): bad.append(al)
print("angle sets for which no exact vector was found:", len(bad))
print("angle sets without a vector:", [[str(a * 60) for a in al] for al in left]); print("not decided:", bad)
rest = [al for al in left if not has12(al)]
want = {tuple(sorted(Fr(x, 60) for x in s)) for s in ((30, 90, 120, 135, 165), (60, 90, 105, 135, 150))}
print("those without {60,120} are exactly the two sets of Proposition 4.2:", set(rest) == want, "; time %.0f s" % (time.time() - t00))
