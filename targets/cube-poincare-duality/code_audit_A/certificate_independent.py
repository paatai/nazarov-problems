# Curated by Paata Ivanisvili
"""Independent verification of the certificate behind Theorem Q (auditor's code; nothing is imported from code_A).

Source of the data: the ten matrices are read from the printed LaTeX of constructor_A.md, section 3.2, and the feature
vectors are typed from the printed table of the same section.

 (1) positive definiteness: leading principal minors, exact (fraction-free elimination), and exact sign pattern of the
     characteristic polynomial;
 (2) identity (3.3) as an identity between polynomials in the seven region counts, separately for every choice of the
     empty sets among A,B,C,D (none; one of four; two of six).  Own polynomial arithmetic over Q;
 (3) identity (3.3) for ALL quadruples of actual subsets of {1..n}, n <= 7 (2^{3n} quadruples), integers only;
 (4) degree bounds used in the interpolation argument;
 (5) (3.1)-(3.4) against the definitions: F(P_t g) is computed pointwise on the cube as a polynomial in z = e^{-t}.
"""
import itertools, re, random, sys, os
from fractions import Fraction as Fr
from math import lcm
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = open(os.path.join(HERE, "..", "constructor_A.md"), encoding="utf-8").read()


# ---------------------------------------------------------------- printed matrices
def parse_matrices(txt):
    sec = txt[txt.index("### 3.2 The certificate"):txt.index("They are positive definite; the pivots")]
    out = {}
    pat = re.compile(r"G_(?:\{(\w+)\}|(\w))\s*=\s*(?:\\tfrac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d)))?\s*\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", re.S)
    for m in pat.finditer(sec):
        name = m.group(1) or m.group(2)
        num, den = int(m.group(3) or m.group(4)), int(m.group(5) or m.group(6))
        rows = [[Fr(int(x) * num, den) for x in r.split("&")] for r in m.group(7).split(r"\\")]
        out[name] = rows
    m = re.search(r"G_\{3oee\}=\\tfrac\{(\d+)\}(\d)", sec)
    out["3oee"] = [[Fr(int(m.group(1)), int(m.group(2)))]]
    m = re.search(r"G_\{3eee\}=(\d)", sec)
    out["3eee"] = [[Fr(int(m.group(1)))]]
    return out


G = parse_matrices(TEXT)
SIZES = {"0": 2, "1e": 3, "1o": 4, "2oo": 3, "2oe": 2, "2ee": 2, "3ooo": 3, "3ooe": 2, "3oee": 1, "3eee": 1}
assert {k: len(v) for k, v in G.items()} == SIZES, {k: len(v) for k, v in G.items()}
for k, M in G.items():
    assert all(len(r) == len(M) for r in M) and all(M[i][j] == M[j][i] for i in range(len(M)) for j in range(len(M))), k


def det(M):
    M = [r[:] for r in M]
    n, d = len(M), Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[p], M[c] = M[c], M[p]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return d


def charpoly_signs(M):
    """Elementary symmetric functions of the eigenvalues = sums of principal minors; all > 0 <=> positive definite."""
    n = len(M)
    return [sum(det([[M[i][j] for j in S] for i in S]) for S in itertools.combinations(range(n), k)) for k in range(1, n + 1)]


print("(1) positive definiteness")
for k, M in G.items():
    minors = [det([r[:t] for r in M[:t]]) for t in range(1, len(M) + 1)]
    es = charpoly_signs(M)
    assert all(x > 0 for x in minors) and all(x > 0 for x in es), k
    ev = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in M]))
    print(f"   G_{k:5s} leading minors {[str(x) for x in minors]}  smallest eigenvalue (float) {ev[0]:.5f}")

# ---------------------------------------------------------------- polynomial arithmetic in 7 variables
TYPES = [(1, 1, 0, 0), (0, 0, 1, 1), (1, 0, 1, 0), (0, 1, 0, 1), (1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 1, 1)]
NV = len(TYPES)


class P:
    __slots__ = ("c",)

    def __init__(self, c=None):
        self.c = {k: v for k, v in (c or {}).items() if v != 0}

    @staticmethod
    def const(x):
        return P({(0,) * NV: Fr(x)})

    @staticmethod
    def var(i):
        e = [0] * NV
        e[i] = 1
        return P({tuple(e): Fr(1)})

    def __add__(self, o):
        o = o if isinstance(o, P) else P.const(o)
        r = dict(self.c)
        for k, v in o.c.items():
            r[k] = r.get(k, 0) + v
        return P(r)
    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.c.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, P) else P.const(o)))

    def __rsub__(self, o):
        return P.const(o) - self

    def __mul__(self, o):
        if not isinstance(o, P):
            return P({k: v * Fr(o) for k, v in self.c.items()})
        r = {}
        for k, v in self.c.items():
            for l, w in o.c.items():
                m = tuple(a + b for a, b in zip(k, l))
                r[m] = r.get(m, 0) + v * w
        return P(r)
    __rmul__ = __mul__

    def deg(self):
        return max((sum(k) for k in self.c), default=-1)

    def at(self, pt):
        s = Fr(0)
        for k, v in self.c.items():
            t = v
            for a, e in zip(pt, k):
                t *= a ** e
            s += t
        return s


N = [P.var(i) for i in range(NV)]
ZERO, ONE = P(), P.const(1)


def table_entry(block, mem1, size1, size2, inter, union_size, empt):
    """Value of phi_{block,I}(S1,S2) from the printed table.
    mem1: list, for each index of I, of the pair (index in S1, index in S2); sizes etc. may be polynomials or integers.
    empt: number of empty sets of the pair and which one: 0 none, 1 -> S1 empty, 2 -> S2 empty, 3 both.
    Returns None when the vector is not listed (= 0)."""
    def typ(m):                                                 # 'o' : in exactly one set, 'e' : in both, None : in neither
        return "o" if m[0] != m[1] else ("e" if m[0] else None)

    def other(m):                                               # cardinality of the set of the pair that does not contain i
        return size2 if m[0] else size1
    t = [typ(m) for m in mem1]
    if None in t:
        return None
    if empt == 3:
        return None
    if empt:
        sigma = size2 if empt == 1 else size1
        if block == "0":
            return [0, sigma]
        if block == "1o":
            return [sigma, 0, 0, 1]
        if block == "2oo":
            return [0, 0, 1]
        return None
    a, b, p, u = size1, size2, inter, union_size
    if block == "0":
        return [a * b - p, 0]
    if block == "1e":
        return [a * b - 1, p - 1, u] if t == ["e"] else None
    if block == "1o":
        return [a * b, p, other(mem1[0]) - p, 0] if t == ["o"] else None
    if block == "2oo":
        if t != ["o", "o"]:
            return None
        return [other(mem1[0]), 0, 0] if mem1[0] == mem1[1] else [0, 1, 0]
    if block == "2oe":
        return [1, other(mem1[0])] if t == ["o", "e"] else None
    if block == "2ee":
        return [1, a + b] if t == ["e", "e"] else None
    if block == "3ooo":
        if t != ["o"] * 3:
            return None
        s = [m[0] for m in mem1]
        if len(set(s)) == 1:
            return None
        return [1 if s.count(x) == 1 else 0 for x in s]
    if block == "3ooe":
        if t != ["o", "o", "e"]:
            return None
        return [1, 0] if mem1[0] == mem1[1] else [0, 1]
    if block == "3oee":
        return [1] if t == ["o", "e", "e"] else None
    if block == "3eee":
        return [1] if t == ["e"] * 3 else None
    raise KeyError(block)


# number of indices of each block, and the number by which a sum over ordered tuples of distinct elements must be divided
ARITY = {"0": 0, "1e": 1, "1o": 1, "2oo": 2, "2oe": 2, "2ee": 2, "3ooo": 3, "3ooe": 3, "3oee": 3, "3eee": 3}
DIVIDE = {"0": 1, "1e": 1, "1o": 1, "2oo": 1, "2oe": 1, "2ee": 1, "3ooo": 6, "3ooe": 2, "3oee": 2, "3eee": 6}


def kernel_poly(pos, empty):
    """K(S_{pos0}, S_{pos1}; S_{pos2}, S_{pos3}) as a polynomial in the region counts; `empty`: set of positions of empty sets."""
    alive = [i for i, t in enumerate(TYPES) if not any(t[e] for e in empty)]
    size = [sum((N[i] for i in alive if TYPES[i][z]), ZERO) for z in range(4)]
    s1, s2, s3, s4 = pos
    p12 = sum((N[i] for i in alive if TYPES[i][s1] and TYPES[i][s2]), ZERO)
    p34 = sum((N[i] for i in alive if TYPES[i][s3] and TYPES[i][s4]), ZERO)
    u12 = sum((N[i] for i in alive if TYPES[i][s1] != TYPES[i][s2]), ZERO)
    u34 = sum((N[i] for i in alive if TYPES[i][s3] != TYPES[i][s4]), ZERO)
    assert not (u12 - u34).c
    em = lambda x, y: (1 if x in empty else 0) + (2 if y in empty else 0)
    tot, per_block_degree = ZERO, {}
    for block, r in ARITY.items():
        for tt in itertools.product(alive, repeat=r):
            m12 = [(TYPES[i][s1], TYPES[i][s2]) for i in tt]
            m34 = [(TYPES[i][s3], TYPES[i][s4]) for i in tt]
            x = table_entry(block, m12, size[s1], size[s2], p12, u12, em(s1, s2))
            y = table_entry(block, m34, size[s3], size[s4], p34, u34, em(s3, s4))
            if x is None or y is None:
                continue
            count, used = ONE, {}
            for i in tt:                                        # distinct elements: falling factorials
                count = count * (N[i] - used.get(i, 0))
                used[i] = used.get(i, 0) + 1
            val = ZERO
            for i, xi in enumerate(x):
                for j, yj in enumerate(y):
                    val = val + (xi if isinstance(xi, P) else P.const(xi)) * (yj if isinstance(yj, P) else P.const(yj)) * G[block][i][j]
            term = count * val * Fr(1, DIVIDE[block])
            per_block_degree[block] = max(per_block_degree.get(block, -1), term.deg())
            tot = tot + term
    return tot, per_block_degree


def left_poly(empty):
    alive = [i for i, t in enumerate(TYPES) if not any(t[e] for e in empty)]
    size = [sum((N[i] for i in alive if TYPES[i][z]), ZERO) for z in range(4)]
    w = [ONE if z in empty else size[z] for z in range(4)]
    cap = lambda x, y: sum((N[i] for i in alive if TYPES[i][x] and TYPES[i][y]), ZERO)
    X = w[0] * w[1] * w[2] * w[3] * 3 - cap(0, 1) * cap(2, 3) - cap(0, 2) * cap(1, 3) - cap(0, 3) * cap(1, 2)
    return ((size[0] + size[1] + size[2] + size[3]) * Fr(1, 4) + 4) * X


print("(2) identity (3.3) as polynomials in the region counts")
for r in range(3):
    for empty in itertools.combinations(range(4), r):
        L = left_poly(set(empty))
        parts = [kernel_poly(pos, set(empty)) for pos in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]]
        R = parts[0][0] + parts[1][0] + parts[2][0]
        assert not (L - R).c, (empty, (L - R).c)
        assert len(R.c) > 0
        print(f"   empty sets {['ABCD'[e] for e in empty] or 'none'}: difference = 0;  degree left {L.deg()}, right {max(q[0].deg() for q in parts)}; "
              f"degrees by block (pair AB|CD) {parts[0][1]}")

# ---------------------------------------------------------------- brute force over actual sets
SCALE = lcm(*[x.denominator for M in G.values() for r in M for x in r])
GI = {k: np.array([[int(x * SCALE) for x in r] for r in M], dtype=np.int64) for k, M in G.items()}


def phi_sets(S1, S2):
    """printed table evaluated on actual sets; dict (block, I) -> vector"""
    U, V = sorted(S1 ^ S2), sorted(S1 & S2)
    a, b, p = len(S1), len(S2), len(V)
    d = {}
    if a == 0 and b == 0:
        return d
    if a == 0 or b == 0:
        s = a + b
        d["0", ()] = (0, s)
        for i in U:
            d["1o", (i,)] = (s, 0, 0, 1)
            for j in U:
                if j != i:
                    d["2oo", (i, j)] = (0, 0, 1)
        return d
    o = {i: (b if i in S1 else a) for i in U}
    d["0", ()] = (a * b - p, 0)
    for i in V:
        d["1e", (i,)] = (a * b - 1, p - 1, len(U))
        for j in V:
            if j != i:
                d["2ee", (i, j)] = (1, a + b)
        for j in V:
            for k in V:
                if i < j < k:
                    d["3eee", (i, j, k)] = (1,)
    for i in U:
        d["1o", (i,)] = (a * b, p, o[i] - p, 0)
        for j in U:
            if j != i:
                d["2oo", (i, j)] = (o[i], 0, 0) if (i in S1) == (j in S1) else (0, 1, 0)
        for j in V:
            d["2oe", (i, j)] = (1, o[i])
        for j in V:
            for k in V:
                if j < k:
                    d["3oee", (i, j, k)] = (1,)
        for j in U:
            if i < j:
                for k in V:
                    d["3ooe", (i, j, k)] = (1, 0) if (i in S1) == (j in S1) else (0, 1)
        for j in U:
            for k in U:
                if i < j < k:
                    s = (i in S1, j in S1, k in S1)
                    if s[0] == s[1] != s[2]:
                        d["3ooo", (i, j, k)] = (0, 0, 1)
                    elif s[0] == s[2] != s[1]:
                        d["3ooo", (i, j, k)] = (0, 1, 0)
                    elif s[1] == s[2] != s[0]:
                        d["3ooo", (i, j, k)] = (1, 0, 0)
    return d


def gram(n):
    """KU[U][A,C] = K(A,A+U; C,C+U), scaled by SCALE; also returns the features for the sum of squares."""
    M = 1 << n
    sets = [frozenset(i for i in range(n) if m >> i & 1) for m in range(M)]
    KU, feats = np.zeros((M, M, M), dtype=np.int64), []
    for U in range(M):
        cols = {}
        rows = [phi_sets(sets[A], sets[A ^ U]) for A in range(M)]
        for d in rows:
            for key in d:
                cols.setdefault(key, len(cols))
        for block, g in GI.items():
            keys = [k for k in cols if k[0] == block]
            if not keys:
                continue
            idx = {k: t for t, k in enumerate(keys)}
            arr = np.zeros((M, len(keys), len(g)), dtype=np.int64)
            for A, d in enumerate(rows):
                for k, v in d.items():
                    if k[0] == block:
                        arr[A, idx[k]] = v
            KU[U] += np.einsum("aki,ij,ckj->ac", arr, g, arr, optimize=True)
            feats.append((U, block, arr))
    return KU, feats


print("(3) brute force over actual subsets of {1..n}")
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
for n in range(1, nmax + 1):
    M = 1 << n
    KU, _ = gram(n)
    pc = np.array([bin(m).count("1") for m in range(M)], dtype=np.int64)
    w = np.maximum(pc, 1)
    idx = np.arange(M)
    checked = 0
    for A in range(M):
        B, C = np.meshgrid(idx, idx, indexing="ij")
        D = A ^ B ^ C
        X = 3 * w[A] * w[B] * w[C] * w[D] - pc[A & B] * pc[C & D] - pc[A & C] * pc[B & D] - pc[A & D] * pc[B & C]
        s = pc[A] + pc[B] + pc[C] + pc[D]
        lhs4 = SCALE * (s + 16) * X                               # 4*SCALE*(s/4+4)*X
        rhs4 = 4 * (KU[A ^ B, A, C] + KU[A ^ C, A, B] + KU[A ^ D, A, B])
        ok = lhs4 == rhs4
        if A == 0:
            assert not ok[0, 0]                                   # the excluded quadruple: left 12, right 0
            ok[0, 0] = True
        assert ok.all()
        checked += M * M - (A == 0)
    print(f"   n={n}: (3.3) holds for all {checked} quadruples (A,B,C,D) with A+B+C+D = 0, not all empty;"
          f"  excluded quadruple fails as it must (left {4 * 3}, right 0)")

# ---------------------------------------------------------------- definitions against sum of squares
print("(5) (3.1)-(3.4) against the definitions")


def zpoly_mul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def zpoly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fr(0)) + (b[i] if i < len(b) else Fr(0)) for i in range(n)]


def definition_test(n, rng, real_values):
    pts = list(itertools.product([1, -1], repeat=n))
    g = {x: Fr(rng.randint(-9, 9), rng.randint(1, 4)) if real_values else Fr(rng.randint(-1, 1)) for x in pts}
    subsets = [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    chi = {(S, x): (-1) ** sum(1 for i in S if x[i] == -1) for S in subsets for x in pts}
    gh = {S: sum(g[x] * chi[S, x] for x in pts) / len(pts) for S in subsets}
    # u_z = Delta^{-1}(P_t g - E g), z = e^{-t}, as a polynomial in z at every point; b = its discrete gradient from the definition
    def poly_at(coef, x):
        r = [Fr(0)] * (n + 1)
        for S in subsets:
            r[len(S)] += coef(S) * chi[S, x]
        return r
    gz = {x: poly_at(lambda S: gh[S], x) for x in pts}
    uz = {x: poly_at(lambda S: gh[S] / len(S) if S else Fr(0), x) for x in pts}
    F = [Fr(0)]
    for x in pts:
        g2 = zpoly_mul(gz[x], gz[x])
        F = zpoly_add(F, [c / len(pts) for c in zpoly_mul(g2, g2)])
        b2 = [Fr(0)]
        for j in range(n):
            y = x[:j] + (-x[j],) + x[j + 1:]
            bj = [(p - q) / 2 for p, q in zip(uz[x], uz[y])]
            b2 = zpoly_add(b2, zpoly_mul(bj, bj))
        F = zpoly_add(F, [-c / len(pts) for c in zpoly_mul(b2, b2)])
    m = gh[frozenset()]
    F[0] -= m ** 4
    F0 = sum(F)                                                  # t = 0  <=>  z = 1
    dF0 = -sum(k * c for k, c in enumerate(F))                   # d/dt at t=0  =  -z d/dz at z=1
    v = {S: (gh[S] / len(S) if S else m) for S in subsets}
    sos = Fr(0)
    for U in subsets:
        acc = {}
        for A in subsets:
            B = A ^ U
            for key, vec in phi_sets(A, B).items():
                cur = acc.setdefault(key, [Fr(0)] * len(vec))
                for i, t in enumerate(vec):
                    cur[i] += v[A] * v[B] * t
        for (block, _), vec in acc.items():
            q = sum(vec[i] * G[block][i][j] * vec[j] for i in range(len(vec)) for j in range(len(vec)))
            assert q >= 0
            sos += q
    assert -dF0 / 4 + 4 * F0 == sos
    assert F0 >= 0
    return F0


rng = random.Random(20261221)
for n in range(1, 5):
    k = 12 if n < 4 else 4
    vals = [definition_test(n, rng, t % 2 == 0) for t in range(k)]
    print(f"   n={n}: -phi'(0)/4 + 4 phi(0) = sum of squares, exactly, for {k} random rational g;  F(g) >= 0 in all cases (min {float(min(vals)):.4g})")
print("ALL CHECKS PASSED")
