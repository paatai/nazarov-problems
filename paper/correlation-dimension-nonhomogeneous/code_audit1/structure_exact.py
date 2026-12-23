"""Paper audit 1: exact checks of the combinatorial steps (rational arithmetic, small cases).
Every line of output is the result of asserted identities or inequalities between rationals,
except where 'float' is written."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import log, comb, gcd
from collections import Counter, defaultdict
import random

random.seed(1)


# ---------------------------------------------------------------- systems on the line
def comp(sys, w):
    """(ratio, translation) of f_w for sys = {letter: (ratio, translation)}."""
    r, t = Q(1), Q(0)
    for a in w:
        t += r * sys[a][1]; r *= sys[a][0]
    return r, t


def images_disjoint(sys):
    iv = sorted((t, t + r) for r, t in sys.values())
    return iv[0][0] >= 0 and iv[-1][1] <= 1 and all(a[1] < b[0] for a, b in zip(iv, iv[1:]))


# ---------------------------------------------------------------- Lemma 3.1, Theorem 1
g = {0: (Q(1, 3), Q(0)), 2: (Q(1, 3), Q(2, 3))}
c = Counter(g[a][1] + g[b][1] for a in g for b in g)
assert c == {Q(0): 1, Q(2, 3): 2, Q(4, 3): 1}
assert images_disjoint({**g, 3: (Q(1, 4), Q(3, 8))})
print('Lemma 3.1: translations 2d/3, d = 0,1,2 with multiplicities 1,2,1; separation in Theorem 1(a)')

# ---------------------------------------------------------------- Lemma 4.1
P0 = lambda k: Q(comb(2 * k, k), 4 ** k)
KK = [Q(0)]
for k in range(1, 121): KK.append(P0(k) - sum(KK[j] * P0(k - j) for j in range(1, k)))
assert KK[1] == Q(1, 2)
for th in (Q(101, 100), Q(5, 4), Q(3, 2), Q(2), Q(5, 2), Q(4), Q(33, 2)):
    Z = [Q(1)]
    for k in range(1, 121): Z.append(sum(th * KK[j] * Z[k - j] for j in range(1, k + 1)))
    G = th ** 2 / (2 * th - 1)
    assert all(2 * (th - 1) / (2 * th - 1) * G ** k <= Z[k] <= G ** k for k in range(121))
# the definition of Z (zeros at times 0,...,2k-1) against brute force
for k in range(1, 7):
    for th in (Q(3, 2), Q(7, 3)):
        tot = Q(0)
        for w in product((1, -1), repeat=2 * k):
            s, L = 0, 0
            for x in w: L += (s == 0); s += x
            if s == 0: tot += th ** L
        z = [Q(1)]
        for j in range(1, k + 1): z.append(sum(th * KK[i] * z[j - i] for i in range(1, j + 1)))
        assert tot / 4 ** k == z[k]
print('Lemma 4.1: 2(th-1)/(2th-1) G^k <= Z_2k <= G^k, G = th^2/(2th-1), for 7 values of theta, k <= 120')

# ---------------------------------------------------------------- Proposition 9
b = {16: Q(0), 36: Q(1, 4)}
F = {(w, e): (Q(1, w), b[w] + Q(e, 2)) for w in b for e in (0, 1)}
Gs = {e: (Q(1, 24), Q(e, 2)) for e in (0, 1)}
assert images_disjoint(F) and images_disjoint(Gs)
assert sorted(F.values()) == sorted([(Q(1, 16), Q(0)), (Q(1, 16), Q(1, 2)), (Q(1, 36), Q(1, 4)), (Q(1, 36), Q(3, 4))])
for n in (2, 4, 6):
    sumL, allmaps = Counter(), Counter()
    for w in product((16, 36), repeat=n):
        if w.count(16) * 2 != n: continue
        S, zero = 0, []
        for x in w: zero.append(S == 0); S += 1 if x == 16 else -1
        L = sum(zero); sumL[L] += 1
        byz, tr = Counter(), {}
        # translations of the two factors
        X = {}
        for e in product((0, 1), repeat=n):
            r, t = comp(F, list(zip(w, e))); assert r == Q(1, 24 ** n); X[e] = t
        Y = {e: comp(Gs, e)[1] for e in product((0, 1), repeat=n)}
        for e in X:
            for ee in Y:
                z = tuple(e[i] + ee[i] if zero[i] else (e[i], ee[i]) for i in range(n))
                t = X[e] + Y[ee]
                assert tr.setdefault(z, t) == t                    # map depends only on (w, zeta)
                byz[z] += 1; allmaps[t] += 1
        for z, N in byz.items():
            m = 1
            for i in range(n):
                if zero[i] and z[i] == 1: m *= 2
            assert N == m
        for q in (2, 3, 4): assert sum(N ** q for N in byz.values()) == (2 + 2 ** q) ** L * 4 ** (n - L)
    k = n // 2
    for q in (2, 3, 4):
        th = Q(2 + 2 ** q, 4)
        z = [Q(1)]
        for j in range(1, k + 1): z.append(sum(th * KK[i] * z[j - i] for i in range(1, j + 1)))
        assert sum(th ** L * N for L, N in sumL.items()) == 2 ** n * z[k]
    print(f'Proposition 9, n = {n}: map depends only on (w, zeta); sums over zeta and w as in the text;'
          f' {len(allmaps)} different maps in all')

# ---------------------------------------------------------------- Remark 4.2
f = {i: (Q(1, 20), Q(i, 5)) for i in range(3)}
h = {j: (Q(1, 21), Q(11, 20) + Q(j, 5)) for j in range(3)}
six = {**{('f', i): v for i, v in f.items()}, **{('g', j): v for j, v in h.items()}}
nine = {(i, j): comp(six, [('f', i), ('g', j)]) for i in range(3) for j in range(3)}
assert images_disjoint(six) and images_disjoint(nine)
assert all(nine[i, j] == (Q(1, 420), Q(11, 400) + Q(j, 100) + Q(i, 5)) for i, j in nine)
cc = Counter(nine[x][1] + nine[y][1] for x in nine for y in nine)
mm = (1, 2, 3, 2, 1)
assert cc == {Q(11, 200) + Q(bb, 100) + Q(a, 5): mm[a] * mm[bb] for a in range(5) for bb in range(5)} and len(cc) == 25
assert sum(v * v for v in cc.values()) == 361
print('Remark 4.2: 25 different maps, multiplicities m_a m_b, sum of squares 19^2; both systems separated')

# ---------------------------------------------------------------- Remark 5.1
assert comp(F, [(16, 0), (36, 0)]) == (Q(1, 576), Q(1, 64)) and comp(F, [(36, 0), (16, 0)]) == (Q(1, 576), Q(1, 4))
assert comp(Gs, (0, 0)) == (Q(1, 576), 0) and comp(Gs, (0, 1)) == (Q(1, 576), Q(1, 48))
one = Q(576, 575)
assert Q(1, 64) * one == Q(9, 575) and Q(1, 4) - Q(1, 64) == Q(15, 64) == Q(45, 4) * Q(1, 48)
print('Remark 5.1: constants 9/575, 15/64, 45/4')


# ---------------------------------------------------------------- Lemma 6.1, Theorems 4 and 5, Corollary 6
def meeting_reached(a, bb):
    """Corollary 6: from every reachable difference a meeting is reachable (finite graph), and the
    letters n_i, m_j of the proof lead to a meeting before a further letter is needed."""
    seen, todo = {0}, [0]                     # A - B
    succ = {}
    while todo:
        x = todo.pop()
        succ[x] = [x + i for i in a] if x < 0 else [x - j for j in bb] if x > 0 else [i - j for i in a for j in bb]
        for y in succ[x]:
            if y not in seen: seen.add(y); todo.append(y)
    good = {x for x in seen if 0 in succ[x]}
    while True:
        new = {x for x in seen if x not in good and any(y in good for y in succ[x])}
        if not new: break
        good |= new
    return good == seen, seen


def reading(x, A, B):
    """Read lists A, B from difference x by the rule of the proof; steps until a meeting, or None."""
    A, B, d, first = list(A), list(B), x, True
    while True:
        if d == 0 and not first: return True
        if d <= 0:
            if not A: return None
            da = A.pop(0)
        else: da = 0
        if d >= 0:
            if not B: return None
            db = B.pop(0)
        else: db = 0
        d += da - db; first = False


cnt = 0
for _ in range(400):
    a = [random.randint(1, 9) for _ in range(random.randint(2, 3))]
    bb = [random.randint(1, 9) for _ in range(random.randint(2, 3))]
    ok, seen = meeting_reached(a, bb); assert ok
    dg = 0
    for v in a + bb: dg = gcd(dg, v)
    assert all(x % dg == 0 for x in seen)
    for x in seen:
        for _ in range(3):
            # random letters with x + sum n_i a_i = sum m_j b_j
            for _ in range(200):
                n = [random.randint(0, 5) for _ in a]; m = [random.randint(0, 5) for _ in bb]
                if x + sum(p * q for p, q in zip(n, a)) == sum(p * q for p, q in zip(m, bb)) and (x or (any(n) and any(m))):
                    A = [v for v, k in zip(a, n) for _ in range(k)]; B = [v for v, k in zip(bb, m) for _ in range(k)]
                    random.shuffle(A); random.shuffle(B)
                    assert reading(x, A, B) is True; cnt += 1
                    break
print(f'Corollary 6: a meeting is reachable from every reachable difference (400 systems);'
      f' reading order tested on {cnt} letter lists')

# Theorem 5 / Corollary 6 on explicit commensurable systems: t_*, stopping set, disjoint cylinders, gain
half = Q(1, 2)


def stop_set(sysf, sysg, rho, depth):
    """Pairs (u, v): first meeting with ratio <= rho, explored while ratio >= 2^-depth."""
    out, todo = [], [((), (), Q(1), Q(1))]
    while todo:
        u, v, lu, lv = todo.pop()
        if u and lu == lv and lu <= rho: out.append((u, v, lu)); continue
        if min(lu, lv) < Q(1, 2 ** depth): continue
        A = [(u + (i,), lu * sysf[i][0]) for i in sysf] if lu >= lv else [(u, lu)]
        B = [(v + (j,), lv * sysg[j][0]) for j in sysg] if lv >= lu else [(v, lv)]
        todo += [(uu, vv, a, bb) for uu, a in A for vv, bb in B]
    return out


for (sf, sg) in (({1: (half ** 3, Q(0)), 2: (half ** 5, Q(1, 2))}, {1: (half ** 4, Q(1, 7)), 2: (half ** 6, Q(2, 3))}),
                 ({1: (half ** 4, Q(1, 9)), 2: (half ** 7, Q(3, 5))}, {1: (half ** 3, Q(0)), 2: (half ** 8, Q(5, 6))})):
    assert images_disjoint(sf) and images_disjoint(sg)
    ex = lambda s, i: len(bin(s[i][0].denominator)) - 3
    kk, ll = ex(sg, 1) + ex(sg, 2), ex(sf, 1) + ex(sf, 2)
    u1, u2, v1, v2 = (1, 2) * kk, (2, 1) * kk, (1, 2) * ll, (2, 1) * ll
    # smaller words with the same property exist for the test: use n(u) = n, m(v) = m of a short relation
    best = None
    for n1 in range(1, 7):
        for n2 in range(1, 7):
            for m1 in range(1, 9):
                for m2 in range(1, 9):
                    if n1 * ex(sf, 1) + n2 * ex(sf, 2) == m1 * ex(sg, 1) + m2 * ex(sg, 2):
                        T = n1 * ex(sf, 1) + n2 * ex(sf, 2)
                        if best is None or T < best[0]: best = (T, n1, n2, m1, m2)
    for (U1, U2, V1, V2) in ((u1, u2, v1, v2), ((1,) * best[1] + (2,) * best[2], (2,) * best[2] + (1,) * best[1],
                                               (1,) * best[3] + (2,) * best[4], (2,) * best[4] + (1,) * best[3])):
        (r1, c1), (r2, c2), (s1, d1), (s2, d2) = comp(sf, U1), comp(sf, U2), comp(sg, V1), comp(sg, V2)
        assert r1 == r2 == s1 == s2 and c1 != c2 and d1 != d2
        ts = (c1 - c2) / (d2 - d1); assert c1 + ts * d1 == c2 + ts * d2 and ts != 0
        # the three maps in the proof of Theorem 4(a) are always different
        assert len({c1 + ts * d1, c1 + ts * d2, c2 + ts * d1}) == 3
    rho = r1; st = stop_set(sf, sg, rho, best[0] + 14)
    pairs = {(u, v) for u, v, _ in st}
    assert (U1, V1) in pairs and (U2, V2) in pairs
    pre = lambda x, y: x[:len(y)] == y or y[:len(x)] == x
    lst = sorted(pairs, key=lambda p: len(p[0]))[:700]
    assert all(not (pre(x[0], y[0]) and pre(x[1], y[1])) for i, x in enumerate(lst) for y in lst[:i])
    q, wts, wtg = 2.0, (0.3, 0.7), (0.6, 0.4)

    def tau(s, p):
        lo, hi = 0.0, 9.0
        for _ in range(80):
            m = (lo + hi) / 2
            if sum(pi ** q * float(s[i][0]) ** -m for i, pi in zip((1, 2), p)) < 1: lo = m
            else: hi = m
        return lo
    ta, tb = tau(sf, wts), tau(sg, wtg)
    Pw = lambda s, p, t, w: __import__('math').prod(p[i - 1] ** q * float(s[i][0]) ** -t for i in w)
    mass = sum(Pw(sf, wts, ta, u) * Pw(sg, wtg, tb, v) for u, v, _ in st)
    pw_ = lambda p, w: __import__('math').prod(p[i - 1] for i in w)
    merged, rat = defaultdict(float), {}
    for u, v, l in st:
        t = comp(sf, u)[1] + ts * comp(sg, v)[1]
        merged[l, t] += pw_(wts, u) * pw_(wtg, v)
    tot = sum(x ** q * float(l) ** -(ta + tb) for (l, t), x in merged.items())
    # total tilted mass of the stopping set, up to ratio 2^-3000, by dynamic programming on (A, B)
    a_ = {i: ex(sf, i) for i in (1, 2)}; b_ = {j: ex(sg, j) for j in (1, 2)}
    PA = {i: wts[i - 1] ** q * 2.0 ** (a_[i] * ta) for i in (1, 2)}; PB = {j: wtg[j - 1] ** q * 2.0 ** (b_[j] * tb) for j in (1, 2)}
    assert abs(sum(PA.values()) - 1) < 1e-9 and abs(sum(PB.values()) - 1) < 1e-9
    level, full, T = {0: {0: 1.0}}, 0.0, best[0]       # level[min(A, B)][A - B]
    for m in range(3001):
        for d, x in level.pop(m, {}).items():
            if d == 0 and m >= T: full += x; continue
            for i in ((1, 2) if d <= 0 else (0,)):
                for j in ((1, 2) if d >= 0 else (0,)):
                    da, db = a_.get(i, 0), b_.get(j, 0)
                    AA, BB = m + max(d, 0) + da, m + max(-d, 0) + db
                    row = level.setdefault(min(AA, BB), {})
                    row[AA - BB] = row.get(AA - BB, 0.0) + x * PA.get(i, 1.0) * PB.get(j, 1.0)
    w1, w2 = pw_(wts, U1) * pw_(wtg, V1), pw_(wts, U2) * pw_(wtg, V2)
    gain = ((w1 + w2) ** q - w1 ** q - w2 ** q) * float(rho) ** -(ta + tb)
    assert full > 1 - 1e-6 and gain > 1e-4 and tot >= mass + gain - 1e-12
    print(f'Theorem 5 (float), ratios 2^-{a_[1]},2^-{a_[2]} | 2^-{b_[1]},2^-{b_[2]}, rho = 2^-{T}, t_* = {ts}: tilted mass of S'
          f' {full:.7f}, gain G {gain:.6f}; {len(st)} pairs with disjoint cylinders listed (mass {mass:.4f}, merged {tot:.4f})')

# ---------------------------------------------------------------- Proposition 7 by brute force
R = 7
cases = Counter()
for _ in range(300):
    dim = random.choice((1, 2, 2, 3))
    vec = lambda: tuple(random.randint(0, 2) for _ in range(dim))
    I = []
    while len(I) < random.randint(2, 3):
        v = vec()
        if any(v): I.append(v)
    J = []
    while len(J) < random.randint(2, 3):
        v = vec()
        if any(v): J.append(v)
    # ratios prod p_k^(-v_k): relations sum n_i v_i = sum m_j w_j
    tot = lambda V, n: tuple(sum(n[i] * V[i][k] for i in range(len(V))) for k in range(dim))
    left, right = defaultdict(list), defaultdict(list)
    for n in product(range(R), repeat=len(I)):
        if any(n): left[tot(I, n)].append(n)
    for m in product(range(R), repeat=len(J)):
        if any(m): right[tot(J, m)].append(m)
    rel = [(n, m) for k in left if k in right for n in left[k] for m in right[k]]
    if not rel: cases['no exact relation (box)'] += 1; continue
    # doubled resonance: one key with two words on each side
    many = lambda L: len(L) > 1 or sum(x > 0 for x in L[0]) > 1
    doubled = any(many(left[k]) and many(right[k]) for k in left if k in right)
    single = any(all(all(n[i] == 0 for i in range(len(I)) if i != i0) for n, _ in rel) for i0 in range(len(I))) or \
        any(all(all(m[j] == 0 for j in range(len(J)) if j != j0) for _, m in rel) for j0 in range(len(J)))
    assert doubled == (not single), (I, J)
    cases['doubled' if doubled else 'single letter'] += 1
print('Proposition 7, equivalence on random ratio lists (relations with exponents <= 6):', dict(cases))
