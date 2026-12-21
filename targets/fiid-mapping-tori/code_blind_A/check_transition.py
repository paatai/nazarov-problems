"""Exact test of Lemma 2 (transition) and of the auxiliary matching P of Lemma 3 (Step 2), on the infinite Cayley graph.

Blind reconstruction A, target fiid-mapping-tori. For block systems of M1 type (a with h(a) = +-1, b even, b not in <a>)
and of M2 type (a odd, b a translation), and random finite sets F:
  * builds the matching M of Lemma 2 (R_0 on F, R_1 far away) explicitly;
  * checks that M is a perfect matching of Cay(Gamma,S) on every vertex where M differs from R_1 and on all their
    neighbours (elsewhere M = R_1, a perfect matching);
  * checks M = R_0 on F, and that every vertex with M != R_1 is within D0 + D of F along the path of the proof, the
    second leg measured by exact word length;
  * computes the spread constant D of (B1) exactly by breadth-first search;
  * for several far-apart sets F_i with prescribed phases delta_i, builds P of Lemma 3 Step 2 and checks that it is a
    perfect matching with P = R_{delta_i} on F_i.
Run: nice -n 10 python3 check_transition.py      (single process; evidence only)
"""
import random
import sys

import sympy as sp

from common import Group, comp_phi, block_sum, matvec, word_length

random.seed(7961)
FAIL = []
_WL = {}


def wl(G, S, g):
    key = (id(G), tuple(S), g)
    if key not in _WL:
        _WL[key] = word_length(G, S, g, cap=60)
    return _WL[key]


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def sub(u, v):
    return tuple(x - y for x, y in zip(u, v))


def scal(c, u):
    return tuple(c * x for x in u)


def hnf_transform(cols, n):
    """Unimodular P (n x n) with P*A upper triangular (A = matrix with given columns, rank = len(cols))."""
    A = [[cols[j][i] for j in range(len(cols))] for i in range(n)]
    P = [[int(i == j) for j in range(n)] for i in range(n)]
    row = 0
    pivots = []
    for c in range(len(cols)):
        while True:
            nz = [i for i in range(row, n) if A[i][c] != 0]
            if not nz:
                raise ValueError("dependent columns")
            i0 = min(nz, key=lambda i: abs(A[i][c]))
            A[row], A[i0] = A[i0], A[row]
            P[row], P[i0] = P[i0], P[row]
            done = True
            for i in range(row + 1, n):
                if A[i][c] != 0:
                    q = A[i][c] // A[row][c]
                    A[i] = [x - q * y for x, y in zip(A[i], A[row])]
                    P[i] = [x - q * y for x, y in zip(P[i], P[row])]
                    if A[i][c] != 0:
                        done = False
            if done:
                break
        if A[row][c] < 0:
            A[row] = [-x for x in A[row]]
            P[row] = [-x for x in P[row]]
        pivots.append(row)
        row += 1
    return P, A


class LatticeBlocks:
    """Blocks {q + e.U : e in {0,1}^s} for independent U_1..U_s (s = 1 or 2), tiling Z^n."""

    def __init__(self, Us, n):
        self.Us = Us
        self.n = n
        self.P, self.H = hnf_transform(Us, n)
        self.Pinv = [[int(x) for x in row] for row in sp.Matrix(self.P).inv().tolist()]

    def decompose(self, v):
        """v = lam + sum c_i U_i with lam a canonical coset representative of Z^n / sum Z U_i."""
        y = list(matvec(self.P, v))
        s = len(self.Us)
        c = [0] * s
        for i in reversed(range(s)):
            h = self.H[i][i]
            ci = (y[i] - (y[i] % h)) // h
            c[i] = ci
            col = [self.H[r][i] for r in range(self.n)]
            y = [a - ci * b for a, b in zip(y, col)]
        lam = matvec(self.Pinv, tuple(y))
        chk = lam
        for ci, U in zip(c, self.Us):
            chk = add(chk, scal(ci, U))
        assert chk == tuple(v)
        return lam, c

    def block(self, v):
        lam, c = self.decompose(v)
        q = lam
        for ci, U in zip(c, self.Us):
            q = add(q, scal(2 * (ci // 2), U))
        eps = tuple(ci % 2 for ci in c)
        return q, eps


class BlockSystemM1:
    """a = (w, +-1) in S, b even in S, b not in <a>. Columns C_v, base points (v,0)."""

    def __init__(self, G, S, a, b):
        self.G, self.S = G, S
        if a[1] == -1:
            a = G.inv(a)
        assert a[1] == 1
        self.a, self.b = a, b
        self.mp = b[1]
        assert self.mp % 2 == 0
        ba = G.mul(b, G.power(a, -self.mp))
        assert ba[1] == 0 and any(ba[0])
        self.U = ba[0]
        self.U0, self.U1 = self.U, matvec(G.rho, self.U)
        self.lat = LatticeBlocks([self.U0, self.U1], G.n)
        self.k = G.k
        self.W = 2 * abs(self.mp) + 2 * self.k

    def column(self, x):
        """(column key, position) of x."""
        m = x[1]
        base = self.G.mul(x, self.G.power(self.a, -m))
        assert base[1] == 0
        return base[0], m

    def point(self, key, j):
        return self.G.mul((key, 0), self.G.power(self.a, j))

    def block_of(self, key):
        q, eps = self.lat.block(key)
        cols = [q, add(q, self.U0), add(q, self.U1), add(add(q, self.U0), self.U1)]
        return q, cols

    def gadget(self, q, pi, alpha):
        """Holes {column key: position} and the gadget edges, for block q, type pi, window [alpha, alpha+W)."""
        k, mp = self.k, self.mp
        lo = alpha + abs(mp)
        j = next(j for j in range(lo, lo + 2 * k) if j % (2 * k) == pi)
        Q0, Q1, Q2, Q3 = q, add(q, self.U0), add(q, self.U1), add(add(q, self.U0), self.U1)
        if pi == 0:
            pairs = [(Q0, Q1), (Q2, Q3)]
        else:
            pairs = [(Q0, Q2), (Q1, Q3)]
        holes, edges = {}, []
        for c1, c2 in pairs:
            holes[c1] = j
            holes[c2] = j + mp
            edges.append(((c1, j), (c2, j + mp)))
        return holes, edges

    def diffs(self):
        pts = [(0,) * self.G.n, self.U0, self.U1, add(self.U0, self.U1)]
        return {sub(p, q) for p in pts for q in pts if p != q}

    def spread_vector(self, d, j):
        return (matvec(self.G.P(-j), d), 0)


class BlockSystemM2:
    """a = (w, m) odd in S, b = (u, 0) a translation in S. Columns C_(v,r), 0 <= r < |m|, base points (v,r)."""

    def __init__(self, G, S, a, b):
        self.G, self.S, self.a, self.b = G, S, a, b
        self.m = a[1]
        assert self.m % 2 != 0 and b[1] == 0 and any(b[0])
        self.u = b[0]
        self.k = G.k
        self.sheets = {}
        for r in range(abs(self.m)):
            U0 = matvec(G.P(r), self.u)
            U1 = matvec(G.P(r + self.m), self.u)
            rank = sp.Matrix([list(U0), list(U1)]).rank()
            if rank == 2:
                self.sheets[r] = ('four', U0, U1, LatticeBlocks([U0, U1], G.n))
            else:
                eps = 1 if U1 == U0 else -1
                assert U1 == scal(eps, U0)
                self.sheets[r] = ('two', U0, eps, LatticeBlocks([U0], G.n))
        self.W = 2 * self.k

    def column(self, x):
        h, m = x[1], self.m
        j = h // m if m > 0 else -(h // (-m))
        base = self.G.mul(x, self.G.power(self.a, -j))
        assert 0 <= base[1] < abs(m)
        return (base[0], base[1]), j

    def point(self, key, j):
        return self.G.mul(key, self.G.power(self.a, j))

    def block_of(self, key):
        v, r = key
        sh = self.sheets[r]
        q, eps = sh[3].block(v)
        if sh[0] == 'four':
            U0, U1 = sh[1], sh[2]
            cols = [(q, r), (add(q, U0), r), (add(q, U1), r), (add(add(q, U0), U1), r)]
        else:
            cols = [(q, r), (add(q, sh[1]), r)]
        return (q, r), cols

    def gadget(self, qr, pi, alpha):
        q, r = qr
        sh = self.sheets[r]
        k = self.k
        if sh[0] == 'four':
            U0, U1 = sh[1], sh[2]
            want = 0 if (pi - r) % 2 == 0 else 1  # j = 0 mod 2k gives chi = r; j = 1 mod 2k gives chi = r+1
            j = next(j for j in range(alpha, alpha + 2 * k) if j % (2 * k) == want)
            Q0, Q1, Q2, Q3 = (q, r), (add(q, U0), r), (add(q, U1), r), (add(add(q, U0), U1), r)
            pairs = [(Q0, Q1), (Q2, Q3)] if want == 0 else [(Q0, Q2), (Q1, Q3)]
        else:
            j = next(j for j in range(alpha, alpha + 2) if (r + j - pi) % 2 == 0)
            pairs = [((q, r), (add(q, sh[1]), r))]
        holes, edges = {}, []
        for c1, c2 in pairs:
            holes[c1] = j
            holes[c2] = j
            edges.append(((c1, j), (c2, j)))
        return holes, edges

    def diffs(self):
        out = set()
        for r, sh in self.sheets.items():
            pts = [(0,) * self.G.n, sh[1]] if sh[0] == 'two' else [(0,) * self.G.n, sh[1], sh[2], add(sh[1], sh[2])]
            out |= {(sub(p, q), r) for p in pts for q in pts if p != q}
        return out

    def spread_vector(self, dr, j):
        d, r = dr
        return (matvec(self.G.P(-j * self.m - r), d), 0)


def exact_D(BS):
    """D of (B1): max over block differences d and positions j (mod k) of |x_C a^j to x_C' a^j|."""
    best = 0
    for d in BS.diffs():
        for j in range(BS.k):
            L = wl(BS.G, BS.S, BS.spread_vector(d, j))
            assert L is not None
            best = max(best, L)
    return best


def rung(G, a, x, pi):
    """R_pi(x)."""
    return G.mul(x, a) if x[1] % 2 == pi else G.mul(x, G.inv(a))


def build_transition(BS, F):
    """Matching of Lemma 2 (pi = 0): returns function M and data."""
    G = BS.G
    W = BS.W
    D0 = W + 1
    active = {}
    for x in F:
        key, j = BS.column(x)
        q, cols = BS.block_of(key)
        active.setdefault(q, (cols, set()))[1].add(j)
    holes_on = {}   # column key -> sorted list of (pos, parity)
    gadget_partner = {}  # (column key, pos) -> (column key, pos)
    segments = {}  # column key -> list of (p, q) with R_0 strictly between
    for q, (cols, H) in active.items():
        pts = sorted(H)
        intervals = []
        for j in pts:
            lo, hi = j - D0, j + D0
            if intervals and lo <= intervals[-1][1] + 1:
                intervals[-1][1] = max(intervals[-1][1], hi)
            else:
                intervals.append([lo, hi])
        for aJ, bJ in intervals:
            h1, e1 = BS.gadget(q, 1, aJ)
            h0, e0 = BS.gadget(q, 0, bJ - W + 1)
            for c in cols:
                check(aJ <= h1[c] < aJ + W, "gadget window (type 1)")
                check(bJ - W + 1 <= h0[c] <= bJ, "gadget window (type 0)")
                check(h1[c] < h0[c], "hole order")
                segments.setdefault(c, []).append((h1[c], h0[c]))
            for (c1, p1), (c2, p2) in e1 + e0:
                gadget_partner[(c1, p1)] = (c2, p2)
                gadget_partner[(c2, p2)] = (c1, p1)
    a = BS.a

    def M(x):
        key, i = BS.column(x)
        if (key, i) in gadget_partner:
            c2, p2 = gadget_partner[(key, i)]
            return BS.point(c2, p2)
        for (p, qq) in segments.get(key, []):
            if p < i < qq:
                return rung(G, a, x, 0)
        return rung(G, a, x, 1)

    return M, segments, gadget_partner, active, D0


def verify_matching(G, S, M, verts):
    Sset = set(S)
    for x in verts:
        y = M(x)
        if y == x or G.mul(G.inv(x), y) not in Sset or M(y) != x:
            return False, x
    return True, None


def modified_vertices(BS, segments):
    out = []
    for key, segs in segments.items():
        for p, q in segs:
            for i in range(p - 2, q + 3):
                out.append(BS.point(key, i))
    return out


def with_neighbours(G, S, verts):
    s = set(verts)
    for x in list(verts):
        for g in S:
            s.add(G.mul(x, g))
    return s


def random_F(BS, size, spread):
    G = BS.G
    F = set()
    while len(F) < size:
        v = tuple(random.randint(-spread, spread) for _ in range(G.n))
        F.add((v, random.randint(-3 * spread, 3 * spread)))
    return list(F)


def test_lemma2(name, BS, trials, size, spread):
    G, S = BS.G, BS.S
    D = exact_D(BS)
    r = BS.W + D + 1
    nver = 0
    for _ in range(trials):
        F = random_F(BS, size, spread)
        M, segments, gp, active, D0 = build_transition(BS, F)
        mod = modified_vertices(BS, segments)
        verts = with_neighbours(G, S, mod + F)
        ok, bad = verify_matching(G, S, M, verts)
        check(ok, f"{name}: M not a perfect matching at {bad}")
        for x in F:
            check(M(x) == rung(G, BS.a, x, 0), f"{name}: M != R_0 on F")
        # every vertex with M != R_1 is within D0 + D of F along the path of the proof
        Fcols = {}
        for x in F:
            key, j = BS.column(x)
            Fcols.setdefault(BS.block_of(key)[0], []).append((key, j))
        for x in verts:
            if M(x) != rung(G, BS.a, x, 1):
                key, i = BS.column(x)
                q, cols = BS.block_of(key)
                best = None
                for (k2, j) in Fcols.get(q, []):
                    if abs(i - j) <= D0:
                        leg = wl(G, S, G.mul(G.inv(BS.point(key, j)), BS.point(k2, j)))
                        dist = abs(i - j) + leg
                        best = dist if best is None else min(best, dist)
                check(best is not None and best <= D0 + D, f"{name}: modified vertex too far from F")
        nver += len(verts)
    return D, r, nver


def test_multi_cluster(name, BS, D, r):
    """Lemma 3, Step 2: P = M_i near F_i with delta_i = 1, R_0 elsewhere; F_i pairwise > N = 2r+2 apart."""
    G, S = BS.G, BS.S
    N = 2 * r + 2
    clusters = []
    shift = 3 * N + 10  # vertical separation along the a-direction, far more than N
    for idx in range(4):
        F = random_F(BS, 3, 2)
        F = [G.mul(x, G.power(BS.a, idx * shift)) for x in F]  # right-translate along columns: stays within columns
        clusters.append((F, random.randint(0, 1)))
    # distances between clusters exceed N: positions differ by >= shift - spread on the same columns family
    Ms = []
    balls_mod = []
    for F, delta in clusters:
        if delta == 1:
            # (TL) for pi = 1 via L_a: M := L_a M' with M' the pi=0 matching for a^{-1}F
            Fp = [G.mul(G.inv(BS.a), x) for x in F]
            Mp, segs, _, _, _ = build_transition(BS, Fp)
            mod = [G.mul(BS.a, y) for y in modified_vertices(BS, segs)]

            def Mi(x, Mp=Mp):
                return G.mul(BS.a, Mp(G.mul(G.inv(BS.a), x)))
            Ms.append((F, Mi, set(mod)))
            balls_mod.append(set(mod))
        else:
            Ms.append((F, None, set()))
    allmod = set().union(*balls_mod) if balls_mod else set()
    owner = {}
    for idx, (F, Mi, mod) in enumerate(Ms):
        for x in mod:
            owner[x] = idx

    def P(x):
        if x in owner:
            return Ms[owner[x]][1](x)
        return rung(G, BS.a, x, 0)

    verts = with_neighbours(G, S, list(allmod) + [x for F, _ in clusters for x in F])
    ok, bad = verify_matching(G, S, P, verts)
    check(ok, f"{name}: multi-cluster P not a perfect matching at {bad}")
    for F, delta in clusters:
        for x in F:
            check(P(x) == rung(G, BS.a, x, delta), f"{name}: P != R_delta on F_i")
    return len(verts)


def main():
    cases = []
    # M1 test cases of the brief
    r12 = comp_phi(12)
    G12 = Group(r12)
    e1 = (1, 0, 0, 0)
    S12 = [G12.t(1), G12.t(-1), (e1, 0), ((-1, 0, 0, 0), 0)]
    cases.append(("M1 comp(Phi12), S={t,e1}", BlockSystemM1(G12, S12, G12.t(1), (e1, 0))))
    r5 = comp_phi(5)
    G5 = Group(r5)
    S5 = [G5.t(1), G5.t(-1), (e1, 0), ((-1, 0, 0, 0), 0)]
    cases.append(("M1 comp(Phi5), S={t,e1}", BlockSystemM1(G5, S5, G5.t(1), (e1, 0))))
    # M1 with a skew a and a non-translation even b, comp(Phi12)
    a = ((1, 0, -1, 0), 1)
    b = ((0, 1, 0, 0), 2)
    S = [a, G12.inv(a), b, G12.inv(b)]
    cases.append(("M1 comp(Phi12), a=(e1-e3)t, b=e2 t^2", BlockSystemM1(G12, S, a, b)))
    # M1 for comp(Phi3)+comp(Phi6) and comp(Phi10)
    r36 = block_sum(comp_phi(3), comp_phi(6))
    G36 = Group(r36)
    a = ((0, 1, 0, 0), -1)
    b = ((1, 0, 1, 0), 0)
    S = [a, G36.inv(a), b, G36.inv(b)]
    cases.append(("M1 comp(Phi3)+comp(Phi6), a=e2 t^-1, b=e1+e3", BlockSystemM1(G36, S, a, b)))
    G10 = Group(comp_phi(10))
    S10 = [G10.t(1), G10.t(-1), (e1, 0), ((-1, 0, 0, 0), 0)]
    cases.append(("M1 comp(Phi10), S={t,e1}", BlockSystemM1(G10, S10, G10.t(1), (e1, 0))))
    # M2: odd a with |h(a)| = 3, translation b, comp(Phi12) (four-blocks on every sheet)
    a = ((1, 0, 0, 0), 3)
    b = ((0, 1, 0, 0), 0)
    S = [a, G12.inv(a), b, G12.inv(b), G12.t(2), G12.t(-2)]
    cases.append(("M2 comp(Phi12), a=e1 t^3, b=e2", BlockSystemM2(G12, S, a, b)))
    # M2 eigen-case: comp(Phi10), a = t^5 (rho^5 = -I), b = e1: pairs joined at every position
    a = ((0, 0, 0, 0), 5)
    S = [a, G10.inv(a), (e1, 0), ((-1, 0, 0, 0), 0), G10.t(2), G10.t(-2)]
    cases.append(("M2 comp(Phi10), a=t^5, b=e1 (eigen-case, pairs)", BlockSystemM2(G10, S, a, (e1, 0))))
    for name, BS in cases:
        D, r, nver = test_lemma2(name, BS, trials=6, size=6, spread=3)
        nmc = test_multi_cluster(name, BS, D, r)
        print(f"{name}: W={BS.W}, exact D={D}, r=W+D+1={r}, N=2r+2={2 * r + 2}; Lemma 2 verified on {nver} vertex "
              f"checks; multi-cluster P verified on {nmc} vertices")
    if FAIL:
        print("FAILURES:", len(FAIL))
        for f in FAIL[:20]:
            print("  ", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == '__main__':
    main()
