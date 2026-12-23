"""Exact certificate for the heat flow inequality K1, for every dimension n (blind_reconstruction_A.md, section "Level 2").

NOTATION.  g real on {-1,1}^n, m = Eg, g0 = g - m, u = Delta^{-1} g0, d_k f(x) = (f(x) - f(x with x_k flipped))/2, E_k f = f - d_k f,
b_k = d_k u, b_ij = d_i d_j u, b_ijl = d_i d_j d_l u, g_k = d_k g, g_ij = d_i d_j g, |b|^2 = sum_k b_k^2, F(g) = E g^4 - m^4 - E|b|^4.

IDENTITY (*).   E g^3 Delta g - E |b|^2 <b, Delta b> + 4 F(g)  =
      E Q0(q1,q2)                          q1 = g0^2 - |b|^2,            q2 = 2 m g0
    + sum_k E Q1(p1,p2,p3,p4)              p1 = b_k E_k g,               p2 = sum_{j != k} b_jk E_k b_j,   p3 = g_k E_k g,   p4 = m b_k
    + sum_k E Q2(r1,r2,r3)                 r1 = g_k^2 - b_k^2,           r2 = 2 b_k (g_k - b_k),           r3 = sum_{j != k} b_jk^2
    + sum_{i<j} E Q3(s1,s2)                s1 = b_ij E_i E_j g,          s2 = (E_j b_i)(E_i b_j)
    + sum_{i != j} (19/2) E t^2            t  = b_ij E_i g_j
    + sum_{i<j} E Q4(c1,c2)                c1 = b_ij^2,                  c2 = 2 b_ij g_ij
    + sum_{p, {q,r}} 48 E d^2              d  = b_pqr E_p b_qr           (p,q,r distinct, {q,r} unordered)
    + sum_{ {i,j,l} } 18 E sum_{p in {i,j,l}} (z_p - zbar)^2     z_l = (E_l b_ij)(E_i E_j b_l),  zbar = (z_i+z_j+z_l)/3
with the positive definite rational matrices Q0..Q4 below.  So the left side is >= 0.

WHY A FINITE CHECK SUFFICES FOR ALL n.  Put v_S = ghat(S)/|S| (S nonempty), v_0 = m.  Both sides of (*) are quartic forms sum v_{S1}v_{S2}v_{S3}v_{S4} * coefficient over S1+S2+S3+S4 = 0 (symmetric
difference).  (*) holds for all g on all cubes iff for each such quadruple the coefficients agree after summation over the 24 orders of the quadruple.  Every element of the union lies in exactly two or in
all four of the sets, so a quadruple is described, up to a permutation of the coordinates, by the seven numbers N = (n1234, n12, n34, n13, n24, n14, n23).  As long as the sets are nonempty, both symmetrised
coefficients are polynomials in N of total degree <= 5: the left side is (size)*(product of four sizes) at most, and on the right a block with an index tuple of length k and features of degree d, d' in the sizes gives a
polynomial of degree k + d + d' (k,d,d') <= (1,2,2), (0,2,2), (2,1,1), (3,0,0).  A polynomial of degree <= 5 which vanishes on all integer points N0 + {x >= 0, sum x <= 5} is zero.  With N0 = (1,0,0,0,0,0,0) all four
sets are nonempty, so it suffices to check sum N <= 6.  If exactly one set is empty (say S4), the numbers are (n12,n13,n23); with N0 = (1,1,0) it suffices to check sum <= 7.  If two sets are empty, the other two are equal,
one number a = 1,2,...; a <= 6 suffices.  Three empty sets force the fourth to be empty; that coefficient is checked as well.
CHECK 1 does exactly this with explicit sets; CHECK 2 proves the polynomial identities symbolically (second, independent proof); CHECK 3 evaluates both sides of (*) directly from the definitions for random integer g, n <= 5.
All arithmetic is exact (integers and fractions).   usage: python3 certificate_K1.py"""
import itertools, random, sys, time
from fractions import Fraction as Fr
if not __debug__: raise SystemExit('run without -O: the checks are assertions')
Q0 = [[Fr(1), Fr(9, 8)], [Fr(9, 8), Fr(5, 2)]]
Q1 = [[Fr(3, 2), Fr(9, 2), Fr(5, 4), Fr(1)], [Fr(9, 2), Fr(18), Fr(13, 2), Fr(11, 2)], [Fr(5, 4), Fr(13, 2), Fr(3), Fr(5, 2)], [Fr(1), Fr(11, 2), Fr(5, 2), Fr(3)]]
Q2 = [[Fr(1), Fr(-7, 8), Fr(7, 4)], [Fr(-7, 8), Fr(3, 2), Fr(-19, 4)], [Fr(7, 4), Fr(-19, 4), Fr(24)]]
Q3 = [[Fr(13), Fr(5)], [Fr(5), Fr(2)]]
QT = Fr(19, 2)
Q4 = [[Fr(24), Fr(-5, 2)], [Fr(-5, 2), Fr(3, 2)]]
QD = Fr(48)
QZ = Fr(18)

def det(M):
    M = [r[:] for r in M]; n = len(M); d = Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            for j in range(c, n): M[i][j] -= f * M[c][j]
    return d

# ---------------------------------------------------------------- CHECK 1: explicit sets
def w(S): return max(1, len(S))                      # ghat(S) = w(S) v_S, also for the empty set
def left(S1, S2, S3, S4):
    """coefficient of v1 v2 v3 v4 (this order) in E g^3 Delta g - E|b|^2<b,Delta b> + 4 (E g^4 - m^4 - E|b|^4)"""
    prod = w(S1) * w(S2) * w(S3) * w(S4); bb = len(S1 & S2) * len(S3 & S4)
    return prod * len(S4) - bb * len(S4) + 4 * (prod - (0 if (S1 or S2 or S3 or S4) else 1) - bb)
def feats(A, B, n):
    """coefficient of v_A v_B (A from the first factor, B from the second) in each function of the certificate; returns dict (block, index) -> vector"""
    a, b, c = len(A), len(B), len(A & B); wa, wb = w(A), w(B); o = {}
    q1 = a * b - c if A and B else 0                                    # g0^2 - |b|^2
    q2 = 2 * a if (A and not B) else 0                                  # 2 g0 m : first factor g0, second factor m (v_0 = m)
    if q1 or q2: o[('0',)] = (q1, q2)
    for k in range(n):
        if k in A and k not in B:                                       # b_k E_k g, sum_j b_jk E_k b_j, g_k E_k g, b_k m
            o[('1', k)] = (wb, c, a * wb, 1 if not B else 0)
        elif k in A and k in B:                                         # g_k^2 - b_k^2, 2 b_k (g_k - b_k), sum_{j != k} b_jk^2
            o[('2', k)] = (a * b - 1, 2 * (b - 1), c - 1)
    for i, j in itertools.combinations(range(n), 2):
        ia, ja, ib, jb = i in A, j in A, i in B, j in B
        if ia and ja and not ib and not jb: o[('3', i, j)] = (wb, 0)    # b_ij E_iE_j g
        if ia and not ja and jb and not ib: o[('3', i, j)] = (0, 1)     # (E_j b_i)(E_i b_j)
        if ia and ja and ib and jb: o[('4', i, j)] = (1, 2 * b)         # b_ij^2, 2 b_ij g_ij
        if ia and ja and jb and not ib: o[('t', i, j)] = (b,)           # b_ij E_i g_j
        if ia and ja and ib and not jb: o[('t', j, i)] = (b,)
    for I in itertools.combinations(range(n), 3):
        for p in I:
            q, r = [x for x in I if x != p]
            if q in A and r in A and p in A and q in B and r in B and p not in B: o[('d', p, q, r)] = (1,)   # b_pqr E_p b_qr
            if q in A and r in A and p not in A and p in B and q not in B and r not in B:                    # z_p = (E_p b_qr)(E_qE_r b_p)
                o[('z',) + I] = tuple((1 if x == p else 0) for x in I)
    return o
Z3 = [[QZ * (Fr(1 if i == j else 0) - Fr(1, 3)) for j in range(3)] for i in range(3)]      # sum (z_p - zbar)^2 = z^T (1 - J/3) z
FORM = {'0': Q0, '1': Q1, '2': Q2, '3': Q3, '4': Q4, 't': [[QT]], 'd': [[QD]], 'z': Z3}
def pair(f, h):
    s = Fr(0)
    for key, x in f.items():
        y = h.get(key)
        if y is not None:
            Q = FORM[key[0]]; s += sum(Q[i][j] * x[i] * y[j] for i in range(len(x)) for j in range(len(y)) if x[i] and y[j])
    return s
def config_ok(S, n):
    S = [frozenset(x) for x in S]; f = {(i, j): feats(S[i], S[j], n) for i in range(4) for j in range(4) if i != j}; L = 0; R = Fr(0)
    for s in itertools.permutations(range(4)): L += left(*(S[i] for i in s)); R += pair(f[(s[0], s[1])], f[(s[2], s[3])])
    return L == R
TYPES = ((0, 1, 2, 3), (0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2))
def sets(N):
    S = [set(), set(), set(), set()]; i = 0
    for cnt, g in zip(N, TYPES):
        for _ in range(cnt):
            for x in g: S[x].add(i)
            i += 1
    return S, i
def tuples(k, total):
    if k == 1: yield (total,); return
    for x in range(total + 1):
        for r in tuples(k - 1, total - x): yield (x,) + r
def check1():
    cnt = 0
    for tot in range(1, 7):
        for N in tuples(7, tot):
            S, n = sets(N)
            if N[1:] and N[1] < N[2]: continue                          # only the trivial symmetry (S1,S2)<->(S3,S4) is used to halve the work
            assert config_ok(S, n), N
            cnt += 1
    c1 = 0
    for tot in range(1, 8):
        for (x, y, z) in tuples(3, tot): S, n = sets((0, x, 0, y, 0, 0, z)); assert config_ok(S, n), (x, y, z); c1 += 1
    for a in range(0, 9): S, n = sets((0, a, 0, 0, 0, 0, 0)); assert config_ok(S, n), a; c1 += 1
    return cnt, c1

# ---------------------------------------------------------------- CHECK 2: symbolic polynomial identities
def check2():
    import sympy as sp
    names = sp.symbols('n1234 n12 n34 n13 n24 n14 n23', integer=True, nonnegative=True); out = []
    member = {t: tuple(1 if i in t else 0 for i in range(4)) for t in TYPES}; inv = {v: k for k, v in member.items()}
    def run(N, empty):
        num = dict(zip(TYPES, N)); size = lambda i: sum(num[t] for t in TYPES if i in t); inter = lambda i, j: sum(num[t] for t in TYPES if i in t and j in t)
        W = lambda i: 1 if i in empty else size(i)
        def count(conds):
            """number of ordered tuples of distinct coordinates whose membership in (S1..S4) is prescribed: conds = list of 4-tuples of 0/1"""
            r = sp.Integer(1); used = {}
            for c in conds:
                t = inv.get(tuple(c))
                if t is None: return sp.Integer(0)
                r *= num[t] - used.get(t, 0); used[t] = used.get(t, 0) + 1
            return r
        L = R = sp.Integer(0)
        for s in itertools.permutations(range(4)):
            A, B, C, D = s; prod = W(A) * W(B) * W(C) * W(D); e = len(empty); bb = inter(A, B) * inter(C, D); sD = 0 if D in empty else size(D)
            L += prod * sD - bb * sD + 4 * (prod - bb - (1 if e == 4 else 0))
            def cond(pa, pb, pc, pd): v = [0] * 4; v[A] = pa; v[B] = pb; v[C] = pc; v[D] = pd; return v
            def f(X, Y):                                                 # polynomials of the features, first factor X, second factor Y
                a, b, c = (0 if X in empty else size(X)), (0 if Y in empty else size(Y)), inter(X, Y); wb = W(Y); Ye = Y in empty; Xe = X in empty
                return dict(q=(0 if (Xe or Ye) else a * b - c, 2 * a if (Ye and not Xe) else 0), p=(wb, c, a * wb, 1 if Ye else 0), r=(a * b - 1, 2 * (b - 1), c - 1), s=(wb, 1), t=(b,), c=(1, 2 * b))
            x, y = f(A, B), f(C, D); form = lambda Q, u, v: sum(Q[i][j] * u[i] * v[j] for i in range(len(u)) for j in range(len(v)))
            R += form(Q0, x['q'], y['q']) + count([cond(1, 0, 1, 0)]) * form(Q1, x['p'], y['p']) + count([cond(1, 1, 1, 1)]) * form(Q2, x['r'], y['r'])
            P = {0: [(1, 0), (1, 0)], 1: [(1, 0), (0, 1)]}               # s1: i,j both in the first set only; s2: i in the first, j in the second (or conversely)
            half = Fr(1, 2)
            for al in (0, 1):
                for be in (0, 1):
                    # sum over unordered {i,j} = 1/2 sum over ordered (i,j); s2 is a function of {i,j}: average its coefficient over the two orientations
                    oas, obs = ([P[0]] if al == 0 else [P[1], P[1][::-1]]), ([P[0]] if be == 0 else [P[1], P[1][::-1]])
                    for oa in oas:
                        for ob in obs: R += half * Fr(1, len(oas) * len(obs)) * Q3[al][be] * x['s'][al] * y['s'][be] * count([cond(*(oa[k] + ob[k])) for k in (0, 1)])
            R += QT * x['t'][0] * y['t'][0] * count([cond(1, 0, 1, 0), cond(1, 1, 1, 1)])
            R += half * form(Q4, x['c'], y['c']) * count([cond(1, 1, 1, 1)] * 2)
            R += half * QD * count([cond(1, 0, 1, 0), cond(1, 1, 1, 1), cond(1, 1, 1, 1)])
            z = lambda odd: [(0, 1) if k == odd else (1, 0) for k in range(3)]                             # z_p: p in the second factor, the other two in the first
            for pa in range(3):
                for pb in range(3): R += Fr(1, 6) * Z3[pa][pb] * count([cond(*(z(pa)[k] + z(pb)[k])) for k in range(3)])
        return sp.expand(L - R)
    n = names
    out.append(('no empty set', run(n, set())))
    out.append(('one empty set', run((0, n[1], 0, n[3], 0, 0, n[6]), {3})))
    out.append(('two empty sets', run((0, n[1], 0, 0, 0, 0, 0), {2, 3})))
    out.append(('four empty sets', run((0,) * 7, {0, 1, 2, 3})))
    for nm, v in out: assert v == 0, (nm, v)
    return [nm for nm, _ in out]

# ---------------------------------------------------------------- CHECK 3: direct evaluation on cubes
def check3(rng):
    done = []
    for n, reps in ((1, 5), (2, 5), (3, 5), (4, 3), (5, 1)):
        X = range(2**n); av = lambda f: sum(f, Fr(0)) / 2**n; dk = lambda f, k: [(f[x] - f[x ^ (1 << k)]) / 2 for x in X]; Ek = lambda f, k: [(f[x] + f[x ^ (1 << k)]) / 2 for x in X]; mul = lambda f, h: [a * b for a, b in zip(f, h)]
        chi = lambda S, x: -1 if bin(S & x).count('1') % 2 else 1; deg = lambda S: bin(S).count('1')
        for _ in range(reps):
            g = [Fr(rng.randint(-5, 5)) for x in X]; hat = [av([g[x] * chi(S, x) for x in X]) for S in X]; syn = lambda c: [sum((c[S] * chi(S, x) for S in X), Fr(0)) for x in X]
            m = hat[0]; g0 = [y - m for y in g]; Dg = syn([deg(S) * hat[S] for S in X]); u = syn([hat[S] / deg(S) if S else Fr(0) for S in X]); lap = lambda f: [sum(c) for c in zip(*[dk(f, k) for k in range(n)])]
            b = [dk(u, k) for k in range(n)]; gk = [dk(g, k) for k in range(n)]; bb = [sum(b[k][x]**2 for k in range(n)) for x in X]; assert lap(g) == Dg and lap(u) == g0
            lb = [lap(b[k]) for k in range(n)]; F = av([y**4 for y in g]) - m**4 - av([y * y for y in bb]); LHS = av([g[x]**3 * Dg[x] for x in X]) - av([bb[x] * sum(b[k][x] * lb[k][x] for k in range(n)) for x in X]) + 4 * F
            quad = lambda Q, fs: av([sum(Q[i][j] * fs[i][x] * fs[j][x] for i in range(len(fs)) for j in range(len(fs))) for x in X])
            R = quad(Q0, [[g0[x]**2 - bb[x] for x in X], [2 * m * y for y in g0]]); B = {(i, j): dk(b[j], i) for i in range(n) for j in range(n) if i != j}
            for k in range(n):
                o = [j for j in range(n) if j != k]; Eg = Ek(g, k)
                R += quad(Q1, [mul(b[k], Eg), [sum((B[(k, j)][x] * Ek(b[j], k)[x] for j in o), Fr(0)) for x in X] if o else [Fr(0)] * 2**n, mul(gk[k], Eg), [m * y for y in b[k]]])
                R += quad(Q2, [[gk[k][x]**2 - b[k][x]**2 for x in X], [2 * b[k][x] * (gk[k][x] - b[k][x]) for x in X], [sum((B[(k, j)][x]**2 for j in o), Fr(0)) for x in X]])
                for j in o: R += QT * av([y * y for y in mul(B[(k, j)], Ek(gk[j], k))])
            for i, j in itertools.combinations(range(n), 2):
                R += quad(Q3, [mul(B[(i, j)], Ek(Ek(g, i), j)), mul(Ek(b[i], j), Ek(b[j], i))]) + quad(Q4, [[y * y for y in B[(i, j)]], [2 * a * c for a, c in zip(B[(i, j)], dk(gk[j], i))]])
            for I in itertools.combinations(range(n), 3):
                z = []
                for p in I:
                    q, r = [y for y in I if y != p]; R += QD * av([y * y for y in mul(dk(B[(q, r)], p), Ek(B[(q, r)], p))]); z.append(mul(Ek(B[(q, r)], p), Ek(Ek(b[p], q), r)))
                R += quad(Z3, z)
            assert LHS == R, (n, LHS, R)
        done.append((n, reps))
    return done
if __name__ == '__main__':
    t0 = time.time()
    for nm, Q in (('Q0', Q0), ('Q1', Q1), ('Q2', Q2), ('Q3', Q3), ('Q4', Q4)):
        assert all(Q[i][j] == Q[j][i] for i in range(len(Q)) for j in range(len(Q))); mins = [det([r[:k] for r in Q[:k]]) for k in range(1, len(Q) + 1)]; assert min(mins) > 0; print('PASS', nm, 'is positive definite; leading principal minors', [str(x) for x in mins])
    print('PASS  scalars 19/2, 48, 18 are positive')
    a, b = check1(); print('PASS  CHECK 1: coefficients agree for', a, 'configurations without empty sets or with (sum N <= 6) and', b, 'with empty sets', round(time.time() - t0), 's', flush=True)
    print('PASS  CHECK 2: symbolic polynomial identity:', check2(), round(time.time() - t0), 's', flush=True)
    print('PASS  CHECK 3: both sides of (*) agree for random integer g on cubes (n, repetitions):', check3(random.Random(1)), round(time.time() - t0), 's')
    print('K1 HOLDS FOR EVERY n AND EVERY REAL g')
