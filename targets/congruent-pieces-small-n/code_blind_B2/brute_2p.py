# Curated by Paata Ivanisvili
# Independent numerical check of Section 3 for small p (floating point).  n = 2p.
# For a quadrilateral (directions d_j multiples of 30, chi(u) = u^3 with values in {1,i,-1,-i}) all possible pairs (P,R) of Gaussian
# integers are listed (|P|_1 + |R|_1 <= n, same parity as n), the shape is computed from  P l + R conj(l) = 3L > 0,  n A = L^2,
# and then all "boundary words" of length L are searched: sequences of sides on a side of the triangle that obey the vertex types.
# For three such sides the common corners must fit, and the number of pieces with a side on the boundary must be <= n.
# By rigidity (Lemma 3) the ratio s4 : s3 lies in Q(sqrt3) (angles multiples of 30).  If the shape comes from a quadratic equation, this
# means that its discriminant is a square in Q(sqrt3); this is tested with the conjugate shape (sqrt3 -> -sqrt3, i.e. 30m -> 210m).
import itertools, math, sys
import numpy as np
from vertex_types import types


def geometry(a, k=1):
    d = [0]
    for j in range(1, 4):
        d.append(d[-1] + 180 - a[j])
    r = lambda x: math.radians(k * x)
    sn, cs = [math.sin(r(x)) for x in d], [math.cos(r(x)) for x in d]
    s2 = np.array([-sn[2] / sn[1], -sn[3] / sn[1]])
    s1 = -s2 * cs[1] - np.array([cs[2], cs[3]])
    S = np.array([s1, s2, [1, 0], [0, 1]])                     # rows: sides, columns: coefficients of s3, s4
    C = np.zeros(3)
    for i, j in itertools.combinations(range(4), 2):
        w = math.sin(r(d[j] - d[i])) / math.sin(r(60))
        C += w * np.array([S[i][0] * S[j][0], S[i][0] * S[j][1] + S[i][1] * S[j][0], S[i][1] * S[j][1]])
    return d, S, C


def shapes(a, n, step):
    """all (P, R, sides normalised to L = 1) with positive sides"""
    d, S, C = geometry(a)
    if step == 30:
        eta = np.array([1j ** ((x // 30) % 4) for x in d])
        cand = [(complex(p1, p2), complex(r1, r2)) for p1 in range(-n, n + 1) for p2 in range(-(n - abs(p1)), n - abs(p1) + 1)
                for r1 in range(-(n - abs(p1) - abs(p2)), n - abs(p1) - abs(p2) + 1)
                for r2 in range(-(n - abs(p1) - abs(p2) - abs(r1)), n - abs(p1) - abs(p2) - abs(r1) + 1)
                if (p1 + p2 + r1 + r2 - n) % 2 == 0]
    else:                                                      # step 20: real character
        eta = np.array([(-1.0) ** (x // 20) for x in d])
        cand = [(complex(N), 0j) for N in range(-n, n + 1) if (N - n) % 2 == 0]
    l = eta @ S
    out = {}
    _, Sc, Cc = geometry(a, 7)                                 # conjugate shape data
    lc = eta @ Sc

    def in_field(P, R):
        ds = []
        for ll, CC in ((l, C), (lc, Cc)):
            m = P * ll + R * np.conj(ll)
            q = 9 * n * CC - np.array([m[0].real ** 2, 2 * m[0].real * m[1].real, m[1].real ** 2])
            ds.append(q[1] ** 2 - 4 * q[0] * q[2])
        if min(ds) < -1e-6:
            return False
        x, y = (math.sqrt(max(0, z)) for z in ds)
        return any(abs(12 * u - round(12 * u)) < 1e-6 and abs(12 * v - round(12 * v)) < 1e-6
                   for u, v in (((x + y) / 2, (x - y) / 2 / math.sqrt(3)), ((x - y) / 2, (x + y) / 2 / math.sqrt(3))))
    for P, R in cand:
        m = P * l + R * np.conj(l)
        ts = []
        if abs(m[0].imag) < 1e-9 and abs(m[1].imag) < 1e-9:
            q = 9 * n * C - np.array([m[0].real ** 2, 2 * m[0].real * m[1].real, m[1].real ** 2])
            pts = np.roots(q[::-1]) if abs(q[2]) > 1e-9 else ([-q[0] / q[1]] if abs(q[1]) > 1e-9 else [])
            ts = [(1.0, float(z.real)) for z in np.atleast_1d(pts) if abs(complex(z).imag) < 1e-7]
            if step == 30 and not in_field(P, R):
                ts = []
        else:
            v = np.array([m[1].imag, -m[0].imag])
            v = v if v[1] > 0 else -v
            q = 9 * n * (C[0] * v[0] ** 2 + C[1] * v[0] * v[1] + C[2] * v[1] ** 2)
            M = (m[0] * v[0] + m[1] * v[1]).real
            if abs(q - M * M) < 1e-8 * max(1, abs(q)):
                ts = [(float(v[0]), float(v[1]))]
        for v in ts:
            v = np.array(v)
            s = S @ v
            L = (m @ v).real / 3
            if min(s) > 1e-9 and L > 1e-9:
                out.setdefault(tuple(np.round(s / L, 9)), []).append((P, R))
    return out


def words(a, n):
    """dict: (first side with its start corner, last side with its end corner) -> set of count vectors k (at most n sides)"""
    ends = {}
    for m in types(a, 180):
        for x in set(m):
            for y in set(m):
                if x != y or m.count(x) >= 2:
                    ends.setdefault(x, set()).add(y)
    start = {x for m in types(a, 60) for x in m}
    single = (60,) in types(a, 60)
    sides = []
    for j in range(4):
        sides += [(j, j, (j + 1) % 4), (j, (j + 1) % 4, j)]    # (side, start corner, end corner)
    level = {}
    for j, x, y in sides:
        if a[x] in start:
            k = tuple(int(i == j) for i in range(4))
            level.setdefault(((j, x), (j, y)), set()).add(k)
    res = {}
    for _ in range(n):
        new = {}
        for (f, (j, y)), ks in level.items():
            if a[y] in start:
                res.setdefault((f, (j, y)), set()).update(ks)
            for j2, x2, y2 in sides:
                if a[x2] in ends.get(a[y], ()):
                    e = np.eye(4, dtype=int)[j2]
                    new.setdefault((f, (j2, y2)), set()).update(tuple(int(q) for q in np.array(k) + e) for k in ks if sum(k) < n)
        level = new
    return res


def corner_ok(a, last, first):
    """last = (side, end corner) on one side of the triangle, first = (side, start corner) on the next one"""
    (j, y), (i, x) = last, first
    if a[y] == 60 and a[x] == 60:
        return x == y and i != j                              # the same corner of one piece, its two sides
    return a[y] < 60 and a[x] < 60 and (a[x], a[y]) != (60, 60)


def run(a, p, step, base=None, corner=True):
    n = 2 * p
    sh = shapes(a, n, step)
    W = words(a, n)
    allk = sorted({k for ks in W.values() for k in ks})
    if not allk:
        print('%s p = %d: %d shapes; the vertex types allow no boundary word at all' % (a, p, len(sh)), flush=True)
        return []
    K = np.array(allk)
    surv = []
    rep = 0
    minsum = 99
    for s, prs in sh.items():
        ok = {allk[i] for i in np.nonzero(np.abs(K @ np.array(s) - 1) < 1e-7)[0]}
        if not ok:
            continue
        rep += 1
        minsum = min([minsum] + [sum(k) for k in ok])
        cl = [(f, l, k) for (f, l), ks in W.items() for k in ks if k in ok]
        found = False
        for A, B, D in itertools.product(cl, repeat=3):
            if corner_ok(a, A[1], B[0]) and corner_ok(a, B[1], D[0]) and corner_ok(a, D[1], A[0]):
                tot = np.array(A[2]) + B[2] + D[2]
                c60 = sum(a[z[0][1]] == 60 for z in (A, B, D))
                if tot.sum() - c60 > n:
                    continue
                if base is not None and tot[list(base)].sum() > n:
                    continue
                found = True
                break
        if found:
            surv.append((s, prs[:3], (A[2], B[2], D[2])))
    print('%s p = %d: %d shapes, %d of them with boundary words of length L (least number of sides %s), %d with a consistent boundary'
          % (a, p, len(sh), rep, minsum if rep else '-', len(surv)), flush=True)
    for s, prs, ks in surv[:6]:
        print('      sides/L', [round(float(x), 5) for x in s], ' (P,R):', prs, ' boundary', ks)
    return surv


if __name__ == '__main__':
    ps = [int(x) for x in sys.argv[1].split(',')]
    print('numbers of shapes: after the area identity, the identity P l + R conj(l) = 3L and (multiples of 30) the field test')
    for p in ps:
        run((60, 80, 120, 100), p, 20)
        run((20, 80, 120, 140), p, 20)
        run((20, 80, 140, 120), p, 20)
        run((60, 60, 120, 120), p, 30, base=(0, 2))
        run((60, 120, 90, 90), p, 30, base=(1, 3))
        run((60, 120, 150, 30), p, 30, base=(1, 3))
        run((60, 90, 120, 90), p, 30)
        run((60, 30, 120, 150), p, 30)
        run((30, 90, 120, 120), p, 30)
        run((30, 120, 90, 120), p, 30)
