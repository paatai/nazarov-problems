# Curated by Paata Ivanisvili
# Exact enumeration of the possible angle sets (unit = 60 degrees).
# Every point of the dissection at which corners of pieces meet has angle sum 1 (corner of the triangle),
# 3 (on a side of the triangle or of a piece) or 6 (elsewhere).  A relation is (m,t): m.alpha = t, t in {1,3,6}.
# Necessary condition (C): (1,...,1; 3(k-2)) = sum lam*(m;t), lam >= 0, over relations valid for alpha, total weight of t=1 positive.
# Dual certificate: w in Q^k, w_i > 0, sum w_i <= 3(k-2), w.m >= t on a set G of relations, and w.m > t for t=1 in G when sum w_i = 3(k-2).
# If (C) holds for alpha there is a relation with w.m < t, or one with t=1 and w.m <= t; since w_i>0 these are finitely many.
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

TS = (1, 3, 6)


def rat(x, D=5000):
    return Fr(float(x)).limit_denominator(D)


def solve_affine(rows, k):
    """exact solution set of m.alpha=t: (particular, basis) or None"""
    M = [[Fr(a) for a in m] + [Fr(t)] for m, t in rows]
    piv = []
    r = 0
    for c in range(k):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        q = M[r][c]
        M[r] = [x / q for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    for i in range(r, len(M)):
        if M[i][k] != 0:
            return None
    part = [Fr(0)] * k
    for i, c in enumerate(piv):
        part[c] = M[i][k]
    basis = []
    for c in range(k):
        if c in piv:
            continue
        v = [Fr(0)] * k
        v[c] = Fr(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][c]
        basis.append(v)
    return part, basis


def enum_leq(w, bound, strict):
    """all m in N^k, m != 0, with w.m < bound (strict) or <= bound"""
    k = len(w)
    out = []

    def rec(i, rem, cur):
        if i == k:
            if any(cur):
                out.append(tuple(cur))
            return
        c = 0
        while True:
            val = rem - c * w[i]
            if val < 0 or (strict and val == 0):
                break
            rec(i + 1, val, cur + [c])
            c += 1
    rec(0, Fr(bound), [])
    return out


def enum_eq(alpha):
    out = []
    k = len(alpha)

    def rec(i, rem, cur, t):
        if i == k:
            if rem == 0:
                out.append((tuple(cur), t))
            return
        c = 0
        while c * alpha[i] <= rem:
            rec(i + 1, rem - c * alpha[i], cur + [c], t)
            c += 1
    for t in TS:
        rec(0, Fr(t), [], t)
    return out


def interior_point(part, basis, k):
    """maximise z: alpha_1>=z, alpha_{i+1}-alpha_i>=0, 3-alpha_k>=z. returns rational alpha or None (with exact Farkas proof of emptiness)"""
    d = len(basis)
    if d == 0:
        a = part
        ok = a[0] > 0 and a[-1] < 3 and all(a[i] <= a[i + 1] for i in range(k - 1))
        return a if ok else None
    P = np.array([[float(x) for x in v] for v in basis]).T
    p0 = np.array([float(x) for x in part])
    # rows g(alpha) >= z*sel ; g linear: list of (coef vector, const, sel)
    for mode in (1, 0):   # mode 1: all rows get the slack z (is the closed cell empty?), mode 0: only alpha_1>0, alpha_k<3 strict
        G = [([1 if j == 0 else 0 for j in range(k)], 0, 1), ([-1 if j == k - 1 else 0 for j in range(k)], 3, 1)]
        for i in range(k - 1):
            G.append(([(-1 if j == i else 1 if j == i + 1 else 0) for j in range(k)], 0, mode))
        A = []
        b = []
        for g, c, s in G:
            g = np.array(g, float)
            A.append(np.r_[-g @ P, s])
            b.append(g @ p0 + c)
        res = linprog(np.r_[np.zeros(d), -1], A_ub=np.array(A), b_ub=b, bounds=[(None, None)] * d + [(None, 1)], method='highs')
        assert res.status == 0
        z = res.x[-1]
        if mode == 1 and z > -1e-9:
            continue
        if mode == 0 and z > 1e-9:
            y = [rat(x) for x in res.x[:d]]
            al = [part[i] + sum(y[j] * basis[j][i] for j in range(d)) for i in range(k)]
            assert al[0] > 0 and al[-1] < 3 and all(al[i] <= al[i + 1] for i in range(k - 1)), 'rounding'
            return al
        # emptiness: exact Farkas certificate from the dual multipliers
        lam = [rat(-x) for x in res.ineqlin.marginals]
        assert all(l >= 0 for l in lam)
        for j in range(d):
            assert sum(l * sum(Fr(g[i]) * basis[j][i] for i in range(k)) for l, (g, c, s) in zip(lam, G)) == 0
        tot = sum(l * (sum(Fr(g[i]) * part[i] for i in range(k)) + c) for l, (g, c, s) in zip(lam, G))
        sel = sum(l * s for l, (g, c, s) in zip(lam, G))
        assert sel > 0 and (tot < 0 if mode == 1 else tot <= 0)
        return None


def relations_of_family(part, basis, alpha_star):
    k = len(part)
    out = []
    for m, t in enum_eq(alpha_star):
        if all(sum(m[i] * v[i] for i in range(k)) == 0 for v in basis):
            out.append((m, t))
    return out


def primal(G, k):
    """max total weight of corners subject to the balance; returns None if infeasible"""
    if not G:
        return None
    A = np.array([list(m) + [t] for m, t in G], float).T
    b = np.array([1.0] * k + [3.0 * (k - 2)])
    c = np.array([-1.0 if t == 1 else 0.0 for m, t in G])
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * len(G), method='highs')
    if r.status != 0:
        return None
    return -r.fun


def certificate(G, k, rng, tries, filt):
    """w with w.m>=t on G, sum w <= 3(k-2) and strictness as above; choose the one with the fewest new relations"""
    best = None
    zbest = 0.02
    S = 3 * (k - 2)
    for tr in range(tries):
        # variables w, z (min of w), y (slack on corner relations)
        nv = k + 2
        A = []
        b = []
        for m, t in G:
            row = np.zeros(nv)
            row[:k] = -np.array(m, float)
            if t == 1:
                row[k + 1] = 1
            A.append(row)
            b.append(-t)
        for i in range(k):
            row = np.zeros(nv)
            row[i] = -1
            row[k] = 1
            A.append(row)
            b.append(0)
        eq = None
        row = np.zeros(nv)
        row[:k] = 1
        obj = np.zeros(nv)
        obj[k] = -1
        obj[k + 1] = -0.5
        if tr:
            obj[:k] = -rng.dirichlet(np.ones(k)) * rng.uniform(0, 1.5)
            obj[k] = -rng.uniform(0.2, 1.5)
            obj[k + 1] = -rng.uniform(0.1, 1)
        A.append(row)
        b.append(S)
        zlo = 0.02 if tr == 0 else 0.6 * zbest
        r = linprog(obj, A_ub=np.array(A), b_ub=b, bounds=[(0, None)] * k + [(zlo, None), (0.02, 1)], method='highs')
        if r.status != 0:
            continue
        w = [rat(x) for x in r.x[:k]]
        if min(w) <= 0 or sum(w) > S:
            continue
        if tr == 0:
            zbest = max(0.02, float(min(w)))
        import math
        if 6.0 ** k / math.factorial(k) / float(np.prod([float(x) for x in w])) > 20000:
            continue
        ok = True
        for m, t in G:
            v = sum(a * c for a, c in zip(m, w))
            if v < t or (t == 1 and v <= t and sum(w) == S):
                ok = False
        if not ok:
            continue
        if filt is None:
            return w, []
        N = []
        for t in TS:
            for m in enum_leq(w, t, strict=not (t == 1)):
                if (m, t) not in G:
                    N.append((m, t))
        N = [x for x in N if filt(x)]
        if best is None or len(N) < len(best[1]):
            best = (w, N)
        if len(N) == 0:
            break
    return best


def search(k, tries=3, verbose=True, seed=0):
    rng = np.random.default_rng(seed)
    base = ((1,) * k, 3 * (k - 2))
    seen = {}
    fam = []
    pts = {}
    stats = dict(nodes=0, empty=0, points=0, badpoints=0)
    stack = [[base]]
    while stack:
        R = stack.pop()
        sol = solve_affine(R, k)
        if sol is None:
            continue
        part, basis = sol
        key = (tuple(part), tuple(map(tuple, basis)))
        if key in seen:
            continue
        seen[key] = 1
        stats['nodes'] += 1
        al = interior_point(part, basis, k)
        if al is None:
            stats['empty'] += 1
            continue
        if not basis:
            stats['points'] += 1
            G = enum_eq(al)
            # LP duality: a certificate exists iff (C) fails.  One LP decides; certificates are verified exactly.
            c = certificate(G, k, rng, 1, None)
            if c is None:
                v = primal(G, k)
                assert v is not None and v > 1e-9, ('undecided', al)
                pts[tuple(al)] = v
            else:
                stats['badpoints'] += 1
            continue
        G = relations_of_family(part, basis, al)
        v = primal(G, k)
        if v is not None and v > 1e-9:
            fam.append((part, basis, al, G))
            continue

        def filt(x):
            s2 = solve_affine(R + [x], k)
            if s2 is None:
                return False
            return True
        c = certificate(G, k, rng, tries, filt)
        assert c is not None, ('no certificate', part, basis, G)
        w, N = c
        if verbose and len(basis) >= k - 2:
            print('dim', len(basis), 'relations', G[:6], 'w', [str(x) for x in w], 'branches', len(N), flush=True)
        for x in N:
            stack.append(R + [x])
    return fam, pts, stats


if __name__ == '__main__':
    for k in (int(x) for x in sys.argv[1:] or (3, 4, 5)):
        fam, pts, st = search(k)
        print('k =', k, st)
        print(' families:')
        for part, basis, al, G in fam:
            print('  dim', len(basis), 'sample', [str(60 * x) for x in al], 'relations', [(m, 60 * t) for m, t in G][:12])
        CLAIM = {3: [(30, 45, 105), (12, 72, 96), (30, 40, 110)],
                 4: [(30, 90, 120, 120), (60, 60, 90, 150), (15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150),
                     (60, 75, 90, 135), (20, 80, 120, 140), (40, 60, 100, 160), (60, 72, 96, 132)],
                 5: [(30, 90, 120, 135, 165), (60, 90, 105, 135, 150)]}[k]
        # every family found must force the claimed form identically: relations in G (valid on the whole family) giving
        # k=3: a corner of 60, or two corners with sum 60 (then the third is 120);
        # k=4,5: a corner i of 60 and a corner j with 60 + alpha_j = 180, i.e. alpha_j = 120 (the rest has sum (k-3)*180);
        # for k=4 the remaining two corners then have sum 180, for k=5 the remaining three have sum 360.
        allok = True
        for part, basis, al, G in fam:
            Gs = set(G)
            ok = False
            e = lambda *idx: tuple(sum(1 for j in idx if j == q) for q in range(k))
            for i in range(k):
                if k == 3 and ((e(i), 1) in Gs or any((e(i, j), 1) in Gs for j in range(k) if j != i)):
                    ok = True
                if k > 3 and (e(i), 1) in Gs and any((e(i, j), 3) in Gs for j in range(k) if j != i):
                    ok = True
            allok &= ok
        print(' all families have the claimed form:', allok, '(number of families', len(fam), ')')
        iso = sorted(tuple(60 * x for x in a) for a in pts)
        print(' isolated angle sets passing (C):')

        def infam(a):
            for part, basis, al, G in fam:
                for perm in set(itertools.permutations(a)):
                    if all(sum(mi * p for mi, p in zip(m, perm)) == t for m, t in G):
                        return True
            return False
        rest = []
        for a in sorted(pts):
            f = infam(a)
            if not f:
                rest.append(tuple(int(60 * x) if (60 * x).denominator == 1 else 60 * x for x in a))
            print('  ', [str(60 * x) for x in a], 'in family' if f else 'ISOLATED')
        print(' isolated sets outside the families equal the claimed exceptional sets:', sorted(rest) == sorted(CLAIM))
