"""Structure of finitely generated subgroups K = <T> of Gamma_rho, and coverage tests (audit A).

K = M x| <g1> with d = gcd h(T) > 0, g1 in K with h(g1) = d, M = K cap Z^n a sigma-invariant lattice, sigma = rho^d.
If d = 0, K = M is a lattice.
"""
from math import gcd
from itertools import combinations, product

from gamma import Gamma, matvec, rank_F2


def ext_gcd_list(vals):
    """Return (d, coeffs) with d = gcd(vals) >= 0 and sum c_i v_i = d."""
    d, coeffs = 0, [0] * len(vals)
    for i, v in enumerate(vals):
        if v == 0:
            continue
        if d == 0:
            d, coeffs = abs(v), [0] * len(vals)
            coeffs[i] = 1 if v > 0 else -1
            continue
        # combine d (= sum coeffs*vals) with v
        a, b = d, v
        x0, y0, x1, y1 = 1, 0, 0, 1
        while b:
            q = a // b
            a, b = b, a - q * b
            x0, x1 = x1, x0 - q * x1
            y0, y1 = y1, y0 - q * y1
        if a < 0:
            a, x0, y0 = -a, -x0, -y0
        coeffs = [c * x0 for c in coeffs]
        coeffs[i] += y0
        d = a
    return d, coeffs


def lattice_basis(vectors, n):
    """Integer row echelon form (HNF-like) of the Z-span of the given vectors; returns list of basis rows."""
    rows = [list(v) for v in vectors if any(v)]
    basis = []
    col = 0
    while rows and col < n:
        nz = [r for r in rows if r[col] != 0]
        z = [r for r in rows if r[col] == 0]
        if not nz:
            col += 1
            continue
        while len(nz) > 1:
            nz.sort(key=lambda r: abs(r[col]))
            p = nz[0]
            new = [p]
            for r in nz[1:]:
                q = r[col] // p[col]
                rr = [a - q * b for a, b in zip(r, p)]
                if rr[col] != 0:
                    new.append(rr)
                elif any(rr):
                    z.append(rr)
            nz = new
        p = nz[0]
        if p[col] < 0:
            p = [-a for a in p]
        basis.append(p)
        rows = [r for r in z if any(r)]
        col += 1
    return basis


def coords(basis, v):
    """Integer coordinates of v in the echelon basis (assumes v in the span); None if not in span."""
    v = list(v)
    n = len(v)
    c = []
    for b in basis:
        piv = next(i for i in range(n) if b[i] != 0)
        if v[piv] % b[piv] != 0:
            return None
        q = v[piv] // b[piv]
        c.append(q)
        v = [a - q * bb for a, bb in zip(v, b)]
    if any(v):
        return None
    return c


class Subgroup:
    def __init__(self, G: Gamma, T):
        self.G = G
        n, k = G.n, G.k
        T = list(T)
        self.T = T
        hs = [g[1] for g in T]
        d, coeffs = ext_gcd_list(hs)
        self.d = d
        gens_trans = []
        if d == 0:
            gens_trans = [g[0] for g in T]
            self.g1 = None
            closure = [v for v in gens_trans]
            # K abelian (all translations); conjugation does not enter
            self.M = lattice_basis(closure, n)
            self.sigma = None
            return
        g1 = G.e()
        for g, c in zip(T, coeffs):
            g1 = G.mul(g1, G.power(g, c))
        assert g1[1] == d
        self.g1 = g1
        for g in T:
            m = G.mul(g, G.power(g1, -(g[1] // d)))
            assert m[1] == 0
            gens_trans.append(m[0])
        # Z[sigma]-span, sigma = conjugation by g1 = rho^d on translations
        span = []
        for v in gens_trans:
            w = tuple(v)
            for _ in range(k):
                span.append(w)
                w = G.act(d, w)
        self.M = lattice_basis(span, n)
        self.mtau = gens_trans
        if self.M:
            sig = []
            for b in self.M:
                c = coords(self.M, G.act(d, b))
                assert c is not None
                sig.append(c)
            # sig[i] = coordinates of sigma(b_i); matrix acting on coordinate row vectors x -> x*sig
            self.sigma = sig
        else:
            self.sigma = []

    def rank(self):
        return len(self.M)

    def is_cyclic(self):
        if self.d == 0:
            return self.rank() <= 1
        return self.rank() == 0

    def is_trivial(self):
        return self.d == 0 and self.rank() == 0

    def _sigma_minus_I_mod2(self):
        r = self.rank()
        return [[(self.sigma[i][j] - (1 if i == j else 0)) % 2 for j in range(r)] for i in range(r)]

    def dim_H1_F2(self):
        r = self.rank()
        if self.d == 0:
            return r
        if r == 0:
            return 1
        # M/((sigma - I)M + 2M): rows of (sigma - I) mod 2 span the image in coordinates (row convention)
        A = self._sigma_minus_I_mod2()
        return 1 + (r - rank_F2(A))

    def hom_to_Z2_with_one_on(self, elems):
        """Is there f: K -> Z/2 with f = 1 on all given elements of K?"""
        G = self.G
        r = self.rank()
        if self.d == 0:
            # K = M lattice; f = linear functional mod 2 on coordinates
            cs = [coords(self.M, g[0]) for g in elems]
            assert all(c is not None for c in cs)
            for lam in product([0, 1], repeat=r):
                if all(sum(a * b for a, b in zip(lam, c)) % 2 == 1 for c in cs):
                    return True
            return False
        # f(g1) = eps; f on M = lam with lam o sigma = lam mod 2, i.e. lam in left kernel of (sigma - I)
        A = self._sigma_minus_I_mod2() if r else []
        lams = []
        for lam in product([0, 1], repeat=r):
            # A[i] = coordinates of sigma(b_i) - b_i; lam must vanish on all of them
            if all(sum(lam[j] * A[i][j] for j in range(r)) % 2 == 0 for i in range(r)):
                lams.append(lam)
        for eps in (0, 1):
            for lam in lams:
                good = True
                for g in elems:
                    q = g[1] // self.d
                    m = G.mul(g, G.power(self.g1, -q))
                    c = coords(self.M, m[0]) if r else []
                    assert c is not None
                    val = (sum(a * b for a, b in zip(lam, c)) + q * eps) % 2
                    if val != 1:
                        good = False
                        break
                if good:
                    return True
        return False

    def satisfies_R(self):
        """K = M x|_sigma Z with M != 0, det(I - sigma|M) odd (then no eigenvalue 1); sigma has finite order."""
        if self.d == 0 or self.rank() == 0:
            return False
        r = self.rank()
        A = self._sigma_minus_I_mod2()
        return rank_F2(A) == r

    def sigma_order(self):
        r = self.rank()
        ident = [[int(i == j) for j in range(r)] for i in range(r)]
        P = [row[:] for row in self.sigma]
        for j in range(1, 241):
            if P == ident:
                return j
            P = [[sum(P[i][l] * self.sigma[l][jj] for l in range(r)) for jj in range(r)] for i in range(r)]
        return None

    def mpart_coords(self, tau):
        """Coordinates in the basis of M of m with tau = m g1^(h(tau)/d)."""
        q = tau[1] // self.d
        m = self.G.mul(tau, self.G.power(self.g1, -q))
        assert m[1] == 0
        return coords(self.M, m[0])

    def in_I_plus_sigma(self, c):
        """Is the element of M with coordinates c in (I + sigma)M?  (row convention: x -> x * sig)"""
        import sympy
        r = self.rank()
        B = sympy.Matrix([[int(i == j) + self.sigma[i][j] for j in range(r)] for i in range(r)])
        if B.det() == 0:
            return False
        x = sympy.Matrix([c]) * B.inv()
        return all(v.is_integer for v in x)

    def contains_power(self, a, b):
        """Is b in <a> (inside Gamma)?"""
        G = self.G
        if a[1] == 0:
            return b == G.e() or b == a or b == G.inv(a)  # only used with h(a) != 0
        if b[1] % a[1] != 0:
            return False
        return G.power(a, b[1] // a[1]) == b


def prod_pivots(basis):
    """Index [Z^n : span] for a full-rank echelon basis = |product of pivots|."""
    p = 1
    for b in basis:
        piv = next(x for x in b if x != 0)
        p *= piv
    return p


def sym_classes(S, G):
    """Split a symmetric set into inverse classes {s, s^-1}; returns list of representatives."""
    reps = []
    seen = set()
    for s in S:
        if s in seen:
            continue
        reps.append(s)
        seen.add(s)
        seen.add(G.inv(s))
    return reps


def subsets_T(S, G):
    reps = sym_classes(S, G)
    for r in range(1, len(reps) + 1):
        for comb in combinations(reps, r):
            T = []
            for s in comb:
                T.append(s)
                if G.inv(s) != s:
                    T.append(G.inv(s))
            yield comb, T


def thm1_applies(K: Subgroup, T):
    if not K.satisfies_R():
        return False
    d = K.d
    for a in T:
        if abs(a[1]) != d:
            continue
        for b in T:
            if (b[1] // d) % 2 == 0 and b != K.G.e() and not K.contains_power(a, b):
                return True
    return False


def thm2_applies(K: Subgroup, T):
    if not K.satisfies_R():
        return False
    d = K.d
    odd = [a for a in T if a[1] != 0 and (a[1] // d) % 2 == 1]
    trans = [b for b in T if b[1] == 0 and any(b[0])]
    return bool(odd) and bool(trans)


def exp2_clause_applies(K: Subgroup, T):
    """Sheet (5)(b), last clauses, for <T> = K of rank 2 with (R) (so K is a tricosm or hexacosm group, sigma of
    order 3 or 6): tricosm type, some tau in T with h(tau)/d = +-2; hexacosm type, such a tau whose M-part lies in
    (I + sigma)M (the image of (w, 2), w in (I + rho)Z^2, under an isomorphism K -> hexacosm group)."""
    if not K.satisfies_R() or K.rank() != 2:
        return None
    o = K.sigma_order()
    for tau in T:
        if tau[1] == 0 or abs(tau[1] // K.d) != 2:
            continue
        if o == 3:
            return 'tricosm type, h/d = +-2'
        if o == 6 and K.in_I_plus_sigma(K.mpart_coords(tau)):
            return 'hexacosm type, h/d = +-2, M-part in (I + sigma)M'
    return None


def coverage(G: Gamma, S, verbose=False):
    """Classify a symmetric generating set S of Gamma.

    Returns dict with:
      generates: <S> = Gamma
      existing: list of (T, reason) for sheet items applied to <T>, T a symmetric subset of S (T = S allowed), and lifted:
                (4)(a) [dim H1(<T>;F2) >= 2, <T> infinite]; (4)(b) with A = 1 [<T> not cyclic, f = 1 on T];
                (5)(a)/(b) when <T> has rank 2 and (R) (a tricosm or hexacosm group): Theorem 1/2 conditions and the
                exponent-2 clauses
      new_direct: Theorem 1 / Theorem 2 of constructor A applied to S itself with rank >= 4, Corollary 3
      new_sub: Theorem 1 / Theorem 2 applied to <T> of rank >= 4 for proper T (lifted)
      lemma4: Theorem 1 / Theorem 2 on S (any rank) or Corollary 3 -- the three results of Lemma 4(b)
    """
    K = Subgroup(G, S)
    full_rank = K.d == 1 and K.rank() == G.n
    index_one = full_rank and abs(prod_pivots(K.M)) == 1
    res = {'generates': index_one, 'existing': [], 'new_direct': [], 'new_sub': [], 'lemma4': []}
    reps = sym_classes(S, G)
    for comb, T in subsets_T(S, G):
        KT = Subgroup(G, T)
        if KT.is_trivial():
            continue
        name = '{' + ', '.join(str(s) for s in comb) + '}'
        if KT.dim_H1_F2() >= 2:
            res['existing'].append((name, '(4)(a) on <T>: dim H1(<T>;F2) = %d' % KT.dim_H1_F2()))
        if not KT.is_cyclic() and KT.hom_to_Z2_with_one_on(T):
            res['existing'].append((name, '(4)(b), A = 1: <T> not cyclic, f = 1 on T'))
        full = len(comb) == len(reps)
        for nm, f in (('Theorem 1', thm1_applies), ('Theorem 2', thm2_applies)):
            if f(KT, T):
                why = '%s on <T> (d = %d, rank %d)' % (nm, KT.d, KT.rank())
                if full:
                    res['lemma4'].append((name, why))
                if KT.rank() == 2:
                    res['existing'].append((name, '(5)(a)/(b) first clauses = ' + why))
                else:
                    (res['new_direct'] if full else res['new_sub']).append((name, why))
        e2 = exp2_clause_applies(KT, T)
        if e2:
            res['existing'].append((name, '(5)(b) exponent-2 clause on <T> (d = %d): %s' % (KT.d, e2)))
    S_odd = [s for s in S if s[1] % 2 != 0]
    if S_odd:
        Ko = Subgroup(G, S_odd)
        if not Ko.is_cyclic():
            res['new_direct'].append(('S_odd', 'Corollary 3: <S_odd> not cyclic'))
            res['lemma4'].append(('S_odd', 'Corollary 3: <S_odd> not cyclic'))
    return res
