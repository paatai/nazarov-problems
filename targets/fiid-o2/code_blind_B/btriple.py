r"""Evidence for Theorem B''' (tricosm), Section 6 of blind_reconstruction_B.md.  Evidence only, not a proof.

For a test set S with an odd a and the route of case (i), (ii) or (iv), build the column pairing of Lemma 10.1 and check,
on a box of columns:
  (1) the pairing is a fixed-point-free involution of the set of a-columns;
  (2) every pair {kappa, kappa'} has x in kappa and b in S_even with x b in kappa';
  (3) with y(j) = x a^j, y'(j) = x b a^j: y(j) b = y'(j) for every j in 3Z, and chi(y(j)) = chi(y'(j)) = chi(x) + j;
  (4) D = max |a^{-j} b a^j|_S over j in {0,1,2} and the b used (BFS word length).
Case (i) is checked after the automorphism psi_u^{-1} (psi_u fixes Z^2 and sends t to (u,1)), which maps a to t^q.
Case (iv) builds Q = K / (2 L_K <a>), K = <a, S_even>, finds a perfect matching of Cay(Q, S_even) (networkx), lifts it
to K/<a> and then to every left coset of K/<a> in Gamma/<a>.
"""
import sys
import math
import random
from collections import deque
from functools import reduce

import networkx as nx

from gammagrp import Group, generates, sym, subgroup_info, egcd

G = Group("tri")
ID = (0, 0, 0)


def chi(g):
    return g[2] % 2


def psi(u, g):
    """psi_u(v, n) = (v, 0) (u, 1)^n."""
    return G.mul((g[0], g[1], 0), G.pw((u[0], u[1], 1), g[2]))


def word_lengths(S, targets, rmax=40):
    targets = set(targets)
    dist = {ID: 0}
    dq = deque([ID])
    found = {t: 0 for t in targets if t == ID}
    while dq and len(found) < len(targets):
        g = dq.popleft()
        if dist[g] >= rmax:
            break
        for s in S:
            h = G.mul(g, s)
            if h not in dist:
                dist[h] = dist[g] + 1
                if h in targets:
                    found[h] = dist[h]
                dq.append(h)
    assert len(found) == len(targets), "word length search radius too small"
    return found


def lattice_hnf(vectors):
    rows = [list(v) for v in vectors if tuple(v) != (0, 0)]
    while True:
        nz = [r for r in rows if r[0] != 0]
        if len(nz) <= 1:
            break
        nz.sort(key=lambda r: abs(r[0]))
        p = nz[0]
        for r in nz[1:]:
            k = r[0] // p[0]
            r[0] -= k * p[0]
            r[1] -= k * p[1]
    nz = [r for r in rows if r[0] != 0]
    assert len(nz) == 1, "lattice of rank < 2"
    p = nz[0]
    if p[0] < 0:
        p = [-p[0], -p[1]]
    c = reduce(math.gcd, [abs(r[1]) for r in rows if r[0] == 0], 0)
    assert c > 0, "lattice of rank < 2"
    return (p[0], p[1] % c), (0, c)


def reduce_mod(x, basis):
    (p, q0), (_, c) = basis
    k = x[0] // p
    y0, y1 = x[0] - k * p, x[1] - k * q0
    return (y0, y1 % c)


class Columns:
    """a = t^q (q odd > 0).  Column of g = (x, n): (x, n mod q).  Base point of column (v, e): (v, e)."""

    def __init__(self, q):
        self.q = q

    def col(self, g):
        return (g[0], g[1], g[2] % self.q)


def orbit_pairing(cols_box, step):
    """step: column -> next column along an f-orbit (f a bijection without finite orbits, translation drift
    constant on each orbit).  Pair f^{2i}(base) with f^{2i+1}(base) using the drift functional."""
    def index(cv):
        v0, v1, e = cv
        nxt = step(cv)
        d = (nxt[0] - v0, nxt[1] - v1)
        g = math.gcd(abs(d[0]), abs(d[1]))
        x, y, _ = egcd(d[0] // g, d[1] // g)
        return (x * v0 + y * v1) // g, (x, y, g)
    def partner(cv):
        i, _ = index(cv)
        if i % 2 == 0:
            return step(cv), "fwd"
        return None, "bwd"
    return index, partner


def check_pairing(Sfull, a, pairs, base, label):
    """pairs: dict column -> partner column; base: dict column -> (x, b) with x in column, x b in partner."""
    q = a[2]
    bad = 0
    used_b = set()
    for c, c2 in pairs.items():
        if pairs.get(c2) != c or c2 == c:
            bad += 1
            continue
        if c in base:
            x, b = base[c]
            used_b.add(b)
            if b not in Sfull or b[2] % 2 != 0:
                bad += 1
            xb = G.mul(x, b)
            if (xb[0], xb[1], xb[2] % q) != c2 or (x[0], x[1], x[2] % q) != c:
                bad += 1
            for j in range(-9, 10):
                yj = G.mul(x, G.pw(a, j))
                ypj = G.mul(xb, G.pw(a, j))
                if j % 3 == 0:
                    if G.mul(yj, b) != ypj:
                        bad += 1
                    if not (chi(yj) == chi(ypj) == (chi(x) + j) % 2):
                        bad += 1
    targets = set()
    for b in used_b:
        for j in range(3):
            targets.add(G.mul(G.mul(G.pw(a, -j), b), G.pw(a, j)))
    wl = word_lengths(Sfull, targets)
    D = max(wl.values()) if wl else 0
    print(f"  [{label}] columns checked={len(pairs)}, defects={bad}, D={D}")
    return bad


def case_i(S, a, b, R=6):
    q = a[2]
    if q < 0:
        a, q = G.inv(a), -q
    assert q % 2 == 1 and q % 3 != 0 and not G.commute(a, b) and b[2] % 2 == 0
    # psi_u(t^q) = (sigma_q u, q); sigma_q = I (q = 1 mod 3) or I + rho (q = 2 mod 3)
    best = None
    for u0 in range(-12, 13):
        for u1 in range(-12, 13):
            if psi((u0, u1), (0, 0, q)) == a:
                best = (u0, u1)
                break
        if best:
            break
    assert best is not None
    u = best
    S0 = [psi((-u[0], -u[1]), s) for s in S]
    assert psi(u, (0, 0, q)) == a and (0, 0, q) in S0
    a0 = (0, 0, q)
    b0 = psi((-u[0], -u[1]), b)
    assert sorted(psi(u, s) for s in S0) == sorted(S)
    wb, hb = (b0[0], b0[1]), b0[2]
    assert wb != (0, 0)
    cols = Columns(q)
    def f(cv):
        return (cv[0] + wb[0], cv[1] + wb[1], (cv[2] + hb) % q)
    index, _ = orbit_pairing(None, f)
    pairs, base = {}, {}
    for v0 in range(-R, R + 1):
        for v1 in range(-R, R + 1):
            for e in range(q):
                c = (v0, v1, e)
                i, _ = index(c)
                if i % 2 == 0:
                    c2 = f(c)
                    j = next(j for j in range(3) if (e + q * j) % 3 == 0)
                    x = (v0, v1, e + q * j)
                    pairs[c] = c2
                    pairs[c2] = c
                    base[c] = (x, b0)
    S0full = S0
    return check_pairing(S0full, a0, pairs, base, f"(i) after psi_u^-1, u={u}, a=t^{q}, b={b0}")


def case_ii(S, a, b, R=6):
    q = a[2]
    if q < 0:
        a, q = G.inv(a), -q
    assert G.is_central(a) and q % 2 == 1 and b[2] % 2 == 0 and b[2] % 3 == 0 and (b[0], b[1]) != (0, 0)
    def f(cv):
        x = (cv[0], cv[1], cv[2])
        xb = G.mul(x, b)
        return (xb[0], xb[1], xb[2] % q)
    index, _ = orbit_pairing(None, f)
    pairs, base = {}, {}
    for v0 in range(-R, R + 1):
        for v1 in range(-R, R + 1):
            for e in range(q):
                c = (v0, v1, e)
                i, _ = index(c)
                if i % 2 == 0:
                    c2 = f(c)
                    pairs[c] = c2
                    pairs[c2] = c
                    base[c] = ((v0, v1, e), b)
    return check_pairing(S, a, pairs, base, f"(ii) a=t^{q}, b={b}")


def case_iv(S, a, R=4):
    q = a[2]
    if q < 0:
        a, q = G.inv(a), -q
    assert G.is_central(a) and q % 2 == 1
    Se = [s for s in S if s[2] % 2 == 0]
    Kgens = [a] + Se
    d, rank, ixZ2, full = subgroup_info(G, Kgens)
    assert full is not None, "K has infinite index"
    # L_K basis: recompute the vectors of subgroup_info
    hs = [s[2] for s in Kgens]
    from gammagrp import ext_coeffs
    co = ext_coeffs(hs)
    g0 = ID
    for s, c in zip(Kgens, co):
        g0 = G.mul(g0, G.pw(s, c))
    assert g0[2] == d
    vecs = []
    for s in Kgens:
        tt = G.mul(s, G.pw(g0, -(s[2] // d)))
        for i in range(3):
            vecs.append(G.rp(d * i, (tt[0], tt[1])))
    LK = lattice_hnf(vecs)
    twoLK = ((2 * LK[0][0], 2 * LK[0][1]), (0, 2 * LK[1][1]))
    twoLK = lattice_hnf([twoLK[0], twoLK[1]])
    def qform(g):
        """canonical form of g (in K) modulo N0 = 2 L_K <a>: (v mod 2L_K, n mod q)."""
        v = reduce_mod((g[0], g[1]), twoLK)
        return (v[0], v[1], g[2] % q)
    # enumerate Q by BFS
    start = qform(ID)
    rep = {start: ID}
    dq = deque([ID])
    while dq:
        g = dq.popleft()
        for s in Se:
            h = G.mul(g, s)
            k = qform(h)
            if k not in rep:
                rep[k] = h
                dq.append(h)
    order = len(rep)
    assert order == 4 * q // d, (order, q, d)
    Gq = nx.Graph()
    Gq.add_nodes_from(rep)
    lab = {}
    for k, g in rep.items():
        for s in Se:
            k2 = qform(G.mul(g, s))
            if k2 != k:
                Gq.add_edge(k, k2)
                lab.setdefault((k, k2), s)
    assert nx.is_connected(Gq)
    M = nx.max_weight_matching(Gq, maxcardinality=True)
    pm = len(M) * 2 == order
    matchQ = {}
    for (x, y) in M:
        matchQ[x] = y
        matchQ[y] = x
    # consistent labels: s_{x,y} and s_{y,x} = s_{x,y}^{-1}
    slab = {}
    for (x, y) in M:
        s = lab.get((x, y))
        if s is None:
            s = G.inv(lab[(y, x)])
        slab[(x, y)] = s
        slab[(y, x)] = G.inv(s)
    def inK(g):
        if g[2] % d != 0:
            return False
        r = G.mul(g, G.pw(g0, -(g[2] // d)))
        return reduce_mod((r[0], r[1]), LK) == (0, 0)
    def coset_rep(g):
        """canonical r with r^{-1} g in K: h(r) = h(g) mod d, translation reduced mod rho^i L_K."""
        i = g[2] % d
        k1 = G.pw(g0, (g[2] - i) // d)
        r = G.mul(g, G.inv(k1))
        assert r[2] == i
        basis_i = lattice_hnf([G.rp(i, LK[0]), G.rp(i, LK[1])])
        v = reduce_mod((r[0], r[1]), basis_i)
        r2 = (v[0], v[1], i)
        assert inK(G.mul(G.inv(r2), g))
        return r2
    def m(g):
        r = coset_rep(g)
        k = G.mul(G.inv(r), g)
        x = qform(k)
        y = matchQ[x]
        return G.mul(g, slab[(x, y)]), slab[(x, y)]
    pairs, base = {}, {}
    bad = 0
    for v0 in range(-R, R + 1):
        for v1 in range(-R, R + 1):
            for e in range(q):
                g = (v0, v1, e)
                h, s = m(g)
                c, c2 = (g[0], g[1], g[2] % q), (h[0], h[1], h[2] % q)
                hh, s2 = m(h)
                if (hh[0], hh[1], hh[2] % q) != c:
                    bad += 1
                pairs[c] = c2
                pairs[c2] = c
                base[c] = (g, s)
    ncos = full
    print(f"  [(iv)] a=t^{q}: K=<a,S_even> has h(K)={d}Z, [Gamma:K]={full} (bound q/3={q // 3}), "
          f"|Q|={order}=4q/d, Cay(Q,S_even) connected, perfect matching found: {pm}")
    return bad + (0 if pm else 1) + check_pairing(S, a, pairs, base, f"(iv) a=t^{q}")


def main():
    total = 0
    T = lambda n: (0, 0, n)
    print("Case (i): a odd with 3 not dividing h(a), b even not commuting with a")
    for gens, ia, ib in [
        ([(1, 0, 5), (0, 1, 6)], 0, 1),          # P6 test set {(e1 t^5), (e2 t^6)}
        ([(1, 0, 7), (0, 1, 4), (0, 0, 10)], 0, 1),
        ([(2, -1, 5), (1, 1, 10), (0, 0, 4)], 0, 1),
        ([(0, 0, 11), (1, 0, 2)], 0, 1),
    ]:
        S = sym(gens, G)
        print(" S =", gens, "generates:", generates(G, S))
        total += case_i(S, gens[ia], gens[ib])
    print("Case (ii): a = t^q central, b = (w,h) even, w != 0, 3 | h")
    for gens, ia, ib in [
        ([T(3), (1, 0, 6), (0, 0, 4)], 0, 1),
        ([T(9), (2, 1, 12), (1, 0, 4), T(8)], 0, 1),
    ]:
        S = sym(gens, G)
        print(" S =", gens, "generates:", generates(G, S))
        total += case_ii(S, gens[ia], gens[ib])
    print("Case (iv): a = t^q central, <a, S_even> of finite index")
    for gens, ia in [
        ([T(3), T(8), (1, 0, 8)], 0),                         # P6 test set
        ([T(15), (1, 0, 10), (2, 0, 10), T(6)], 0),           # P6 test set (needs (iv))
        ([T(3), T(15), (1, 0, 10), (2, 0, 10)], 1),           # index 5 = 15/3: several cosets
        ([T(9), (1, 0, 4), (0, 1, 2)], 0),
    ]:
        S = sym(gens, G)
        print(" S =", gens, "generates:", generates(G, S))
        total += case_iv(S, gens[ia])
    print("TOTAL DEFECTS:", total)


if __name__ == "__main__":
    main()
