"""Exact checks of the algebra behind M0, M1, M2, M4(b), M4(c), M5 (blind reconstruction A).

Run: nice -n 10 python3 check_algebra.py   (single core; prints a summary, exits non-zero on any failure)
Evidence only: the proofs in blind_reconstruction_A.md do not depend on this script.
"""
import itertools
import random
import sys

import sympy as sp

from common import (Group, comp_phi, block_sum, companion, matvec, matmul, identity, det, rank_mod2, unit,
                    cyclotomic_coeffs)

random.seed(20261221)
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------- examples satisfying (R)
TRI = [[0, -1], [1, -1]]
HEX = [[1, -1], [1, 0]]
EXAMPLES = {
    'comp(Phi5)': comp_phi(5), 'comp(Phi10)': comp_phi(10), 'comp(Phi12)': comp_phi(12),
    'comp(Phi7)': comp_phi(7), 'comp(Phi9)': comp_phi(9), 'comp(Phi15)': comp_phi(15),
    'comp(Phi3)+comp(Phi6)': block_sum(comp_phi(3), comp_phi(6)),
    'comp(Phi3)+comp(Phi5)': block_sum(comp_phi(3), comp_phi(5)),
    'comp(Phi12)+comp(Phi3)': block_sum(comp_phi(12), comp_phi(3)),
    'tricosm': TRI, 'hexacosm': HEX,
}


def char_has_root(M, r):
    x = sp.Symbol('x')
    p = sp.Matrix(M).charpoly(x).as_expr()
    return p.subs(x, r) == 0


def condition_R(M):
    n = len(M)
    G = Group(M)
    I = identity(n)
    IminusM = [[I[i][j] - M[i][j] for j in range(n)] for i in range(n)]
    d = det(IminusM)
    return n >= 2 and G.k >= 2 and not char_has_root(M, 1) and d % 2 != 0


def h1_dim_F2(M):
    n = len(M)
    I = identity(n)
    A = [[M[i][j] - I[i][j] for j in range(n)] for i in range(n)]
    return 1 + n - rank_mod2(A)


# ---------------------------------------------------------------- M0
def check_M0():
    mats = []
    # all products of cyclotomic polynomials Phi_d (d <= 30) of total degree <= 6, as block sums of companions
    ds = [d for d in range(1, 31) if sp.totient(d) <= 6]
    blocks = {d: comp_phi(d) for d in ds}
    for r in range(1, 4):
        for combo in itertools.combinations_with_replacement(ds, r):
            if sum(len(blocks[d]) for d in combo) <= 6:
                mats.append((combo, block_sum(*[blocks[d] for d in combo])))
    # also the companion matrix of the product polynomial (a different integral form)
    x = sp.Symbol('x')
    extra = []
    for combo, _ in mats:
        if len(set(combo)) < len(combo):
            continue  # companion of a non-squarefree product is not of finite order
        poly = sp.Poly(sp.prod([sp.cyclotomic_poly(d, x) for d in combo]), x)
        co = [int(c) for c in reversed(poly.all_coeffs())][:-1]
        extra.append((('prod',) + combo, companion(co)))
    mats += extra
    # random unimodular conjugates of a few
    for combo, M in random.sample(mats, 40):
        n = len(M)
        A = identity(n)
        for _ in range(6):
            i, j = random.sample(range(n), 2) if n > 1 else (0, 0)
            if i != j:
                c = random.choice([-1, 1])
                E = identity(n)
                E[i][j] = c
                A = matmul(A, E)
        Ai = [list(map(int, row)) for row in sp.Matrix(A).inv().tolist()]
        mats.append((('conj',) + tuple(combo), matmul(matmul(A, M), Ai)))
    n_R = 0
    for combo, M in mats:
        R = condition_R(M)
        dim = h1_dim_F2(M)
        check((dim == 1) == R, f"M0 equivalence fails for {combo}: dim={dim}, R={R}")
        if R:
            n_R += 1
            check(not char_has_root(M, 1) and not char_has_root(M, -1), f"M0: real eigenvalue under (R) for {combo}")
            check(len(M) % 2 == 0, f"M0: n odd under (R) for {combo}")
    return len(mats), n_R


# ---------------------------------------------------------------- M5
def check_M5():
    rho = comp_phi(12)
    G = Group(rho)
    n, k = G.n, G.k
    assert k == 12
    # rho^r -/+ I nonsingular for odd r
    for r in range(1, 12, 2):
        for eps in (1, -1):
            A = [[G.P(r)[i][j] - eps * int(i == j) for j in range(n)] for i in range(n)]
            check(det(A) != 0, f"M5: rho^{r} has eigenvalue {eps}")
    # brute force: for e in a box, edges between distinct columns kappa_v, kappa_{v+d} via e^{+-1}
    count = 0
    for e in itertools.product(range(-2, 3), repeat=4):
        if not any(e):
            continue
        heights = {}
        for j in range(12):
            for sgn in (1, -1):
                d = tuple(sgn * c for c in matvec(G.P(j), e))
                heights.setdefault(d, set()).add(j % 2)
        for d, pars in heights.items():
            check(len(pars) == 1, f"M5: displacement {d} for e={e} occurs at both parities")
        count += 1
    return count


# ---------------------------------------------------------------- M1 gadget identities
def rand_vec(n, r=3):
    return tuple(random.randint(-r, r) for _ in range(n))


def check_M1(name, rho, trials=30):
    G = Group(rho)
    n, k = G.n, G.k
    done = 0
    for _ in range(trials):
        w = rand_vec(n)
        a = (w, random.choice([1, -1]))
        mprime = random.choice([0, 2, -2, 4, -6])
        u = rand_vec(n)
        b = (u, mprime)
        # b must not lie in <a>
        a1 = a if a[1] == 1 else G.inv(a)
        if G.power(a1, mprime) == b:
            continue
        # U := translation part of b a1^{-m'}
        ba = G.mul(b, G.power(a1, -mprime))
        check(ba[1] == 0, "M1: b a^{-m'} not a translation")
        U = ba[0]
        check(any(U), f"M1 {name}: U = 0 although b not in <a>")
        U0, U1 = U, matvec(rho, U)
        check(sp.Matrix([list(U0), list(U1)]).rank() == 2, f"M1 {name}: U, rho U dependent")
        # identity x_v a^j b = x_{v + rho^j U} a^{j+m'}, with x_v = (v,0)
        for _ in range(5):
            v = rand_vec(n, 5)
            j = random.randint(-3 * k, 3 * k)
            lhs = G.mul(G.mul((v, 0), G.power(a1, j)), b)
            rv = matvec(G.P(j), U)
            rhs = G.mul((tuple(x + y for x, y in zip(v, rv)), 0), G.power(a1, j + mprime))
            check(lhs == rhs, f"M1 {name}: column identity fails")
            # chi(x_v a^j) = j mod 2
            check((G.mul((v, 0), G.power(a1, j))[1] - j) % 2 == 0, "M1: parity")
        # gadgets of the block {q, q+U0, q+U1, q+U0+U1}
        q = rand_vec(n, 4)
        add = lambda p, r: tuple(x + y for x, y in zip(p, r))
        cols = {'q': q, 'q+U0': add(q, U0), 'q+U1': add(q, U1), 'q+U0+U1': add(add(q, U0), U1)}
        for typ, j0 in ((0, 2 * k * random.randint(-2, 2)), (1, 1 + 2 * k * random.randint(-2, 2))):
            if typ == 0:
                pairs = [('q', 'q+U0'), ('q+U1', 'q+U0+U1')]
            else:
                pairs = [('q', 'q+U1'), ('q+U0', 'q+U0+U1')]
            holes = []
            for c1, c2 in pairs:
                z1 = G.mul((cols[c1], 0), G.power(a1, j0))
                z2 = G.mul((cols[c2], 0), G.power(a1, j0 + mprime))
                check(G.mul(z1, b) == z2, f"M1 {name}: gadget edge type {typ} fails")
                holes += [z1, z2]
            check(all(z[1] % 2 == typ for z in holes), f"M1 {name}: gadget hole parity type {typ}")
        done += 1
    return done


# ---------------------------------------------------------------- M2 gadget identities
def check_M2(name, rho, trials=30):
    G = Group(rho)
    n, k = G.n, G.k
    done = 0
    n_eig = 0
    for _ in range(trials):
        m = random.choice([1, -1, 3, -3, 5, 7, -9])
        w = rand_vec(n)
        a = (w, m)
        u = rand_vec(n)
        if not any(u):
            continue
        if random.random() < 0.3:
            # force u into the (+-1)-eigenspace of rho^m when it exists
            A = sp.Matrix(G.P(m)) - sp.eye(n)
            ns = A.nullspace()
            if not ns:
                A = sp.Matrix(G.P(m)) + sp.eye(n)
                ns = A.nullspace()
            if ns:
                vv = ns[0]
                den = sp.ilcm(*[sp.fraction(x)[1] for x in vv])
                u = tuple(int(x * den) for x in vv)
        b = (u, 0)
        r = random.randint(0, abs(m) - 1)
        for _ in range(5):
            v = rand_vec(n, 5)
            j = random.randint(-3 * k, 3 * k)
            x = (v, r)
            lhs = G.mul(G.mul(x, G.power(a, j)), b)
            rv = matvec(G.P(r + j * m), u)
            rhs = G.mul((tuple(p + q for p, q in zip(v, rv)), r), G.power(a, j))
            check(lhs == rhs, f"M2 {name}: column identity fails")
            check((G.mul(x, G.power(a, j))[1] - (r + j)) % 2 == 0, "M2: parity")
        U0 = matvec(G.P(r), u)
        U1 = matvec(G.P(r + m), u)
        rk = sp.Matrix([list(U0), list(U1)]).rank()
        if rk == 1:
            n_eig += 1
            eps = 1 if U1 == U0 else -1
            check(U1 == tuple(eps * c for c in U0), f"M2 {name}: dependent but not +-")
            # every position j: columns (v,r), (v+U0,r) joined at position j
            for j in range(-2 * k, 2 * k):
                rv = matvec(G.P(r + j * m), u)
                check(rv == U0 or rv == tuple(-c for c in U0), f"M2 {name}: eigen case, position {j}")
        else:
            for j in range(-2 * k, 2 * k + 1):
                rv = matvec(G.P(r + j * m), u)
                if j % (2 * k) == 0:
                    check(rv == U0, f"M2 {name}: position {j} should give U0")
                if j % (2 * k) == 1:
                    check(rv == U1, f"M2 {name}: position {j} should give U1")
        done += 1
    return done, n_eig


# ---------------------------------------------------------------- M4(b), M4(c)
def is_cyclic_vector(rho, e):
    n = len(rho)
    cols = [e]
    for _ in range(n - 1):
        cols.append(matvec(rho, cols[-1]))
    return abs(int(sp.Matrix(cols).det())) == 1


def check_M4b(name, rho):
    G = Group(rho)
    n = G.n
    found = 0
    for e in itertools.product(range(-1, 2), repeat=n):
        if not any(e) or not is_cyclic_vector(rho, e):
            continue
        g = (tuple(e), 3)
        f = (tuple(e), 4)
        check(G.mul(G.inv(g), f) == G.t(1), f"M4b {name}: (et^3)^-1 (et^4) != t for e={e}")
        check(G.mul(g, G.t(-3)) == (tuple(e), 0), f"M4b {name}: et^3 t^-3 != e")
        found += 1
    return found


def check_M4c():
    rho = block_sum(comp_phi(3), comp_phi(6))
    bad = 0
    for v in itertools.product(range(2), repeat=4):
        cols = [v]
        for _ in range(3):
            cols.append(matvec(rho, cols[-1]))
        if rank_mod2([list(c) for c in cols]) == 4:
            bad += 1
    check(bad == 0, "M4c: some v generates F_2^4 as F_2[rho]-module")
    return bad


if __name__ == '__main__':
    nm, nR = check_M0()
    print(f"M0: {nm} finite-order matrices (n <= 6), {nR} satisfy (R); equivalence dim H1(F2)=1 <=> (R) checked; "
          f"under (R): no eigenvalue +-1, n even")
    print(f"M5: comp(Phi12): rho^r -+ I nonsingular for odd r; {check_M5()} vectors e checked by brute force")
    for name, rho in EXAMPLES.items():
        assert condition_R(rho), name
        d1 = check_M1(name, rho)
        d2, ne = check_M2(name, rho)
        print(f"M1/M2 identities {name}: k={Group(rho).k}, M1 cases {d1}, M2 cases {d2} (eigen-case {ne})")
    for name in ('comp(Phi12)', 'comp(Phi5)', 'comp(Phi10)', 'comp(Phi7)', 'tricosm'):
        print(f"M4(b) {name}: {check_M4b(name, EXAMPLES[name])} cyclic vectors e in {{-1,0,1}}^n checked")
    print(f"M4(c): comp(Phi3)+comp(Phi6): vectors generating F_2^4 over F_2[rho]: {check_M4c()} (none)")
    if FAIL:
        print("FAILURES:", len(FAIL))
        for f in FAIL[:20]:
            print("  ", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")
