#!/usr/bin/env python3
"""Blind reconstruction A: SAT encoding of F_unit(s,n) and F_bary(s,n).

Units (cells or barycentric tiles of Delta_s) are identified by their centroid, written in the
lattice basis (e1, e2) and multiplied by 18, which makes every centroid an integer vector.
G = Lambda x| D6 acts on these coordinates by p -> M p + 18 t (M in the 12 integer matrices of
the hexagonal point group, t in Z^2).

Encoding (see blind_reconstruction_A.md, Section 2):
  x_v   (v unit of Delta_s)   v belongs to the prototype Q
  z_g   (g in G_rel)          g(Q) is one of the pieces
  c_gu  (g in G_rel, u unit with g^{-1}u in Delta_s)   c_gu <-> z_g & x_{g^{-1}u}
  clauses: z_e, x_{t0};  z_g -> not x_v whenever g(v) is outside Delta_s;
           for every unit u exactly one c_gu;  sum_v x_v = k = |units|/n.
"""
import sys, json, hashlib, argparse
from collections import Counter
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

SC = 18


def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def point_group():
    R = ((0, -1), (1, 1))   # rotation by 60 deg: e1 -> e2, e2 -> e2 - e1
    S = ((1, 1), (0, -1))   # reflection in the e1-axis: e1 -> e1, e2 -> e1 - e2
    I = ((1, 0), (0, 1))
    grp = {I}
    frontier = [I]
    while frontier:
        new = []
        for A in frontier:
            for X in (R, S):
                B = mul(X, A)
                if B not in grp:
                    grp.add(B)
                    new.append(B)
        frontier = new
    grp = sorted(grp)
    assert len(grp) == 12
    gram = ((2, 1), (1, 2))  # 2 x Gram matrix of (e1, e2)
    for M in grp:
        MT = ((M[0][0], M[1][0]), (M[0][1], M[1][1]))
        assert mul(mul(MT, gram), M) == gram
    return grp


def cells(s):
    out = [('U', i, j) for i in range(s) for j in range(s - i)]
    out += [('D', i, j) for i in range(s - 1) for j in range(s - 1 - i)]
    assert len(out) == s * s
    return out


def cell_vertices(c):
    t, i, j = c
    if t == 'U':
        return [(i, j), (i + 1, j), (i, j + 1)]
    return [(i + 1, j), (i, j + 1), (i + 1, j + 1)]


def units(s, kind):
    """Return list of (key, centroid*18 in lattice coords, vertex list in lattice coords as Fractions-free triples*6)."""
    out = []
    for c in cells(s):
        V = cell_vertices(c)
        sx = sum(v[0] for v in V)
        sy = sum(v[1] for v in V)
        if kind == 'unit':
            out.append(((6 * sx, 6 * sy), [(6 * v[0], 6 * v[1]) for v in V]))
        else:
            C6 = (2 * sx, 2 * sy)  # 6 * centroid of the cell
            for a in range(3):
                for b in range(3):
                    if a == b:
                        continue
                    Va6 = (6 * V[a][0], 6 * V[a][1])
                    E6 = (3 * (V[a][0] + V[b][0]), 3 * (V[a][1] + V[b][1]))
                    cen = (Va6[0] + E6[0] + C6[0], Va6[1] + E6[1] + C6[1])  # 18 * tile centroid
                    out.append((cen, [Va6, E6, C6]))  # vertices scaled by 6
    keys = [u[0] for u in out]
    assert len(set(keys)) == len(keys)
    return out


def act(g, p, scale=SC):
    M, t = g
    return (M[0][0] * p[0] + M[0][1] * p[1] + scale * t[0], M[1][0] * p[0] + M[1][1] * p[1] + scale * t[1])


def relevant_group(U, k, grp):
    """All g = (M,t) with |g(U) & U| >= k (only these can map a k-unit subset of U into U)."""
    Uset = set(U)
    rel = []
    for M in grp:
        cnt = Counter()
        for p in U:
            q = act((M, (0, 0)), p)
            for r in U:
                dx, dy = r[0] - q[0], r[1] - q[1]
                if dx % SC == 0 and dy % SC == 0:
                    cnt[(dx // SC, dy // SC)] += 1
        for t, m in cnt.items():
            if m >= k:
                rel.append((M, t))
    rel.sort()
    return rel


def unary(lits, cap, pool, tag):
    """Exact unary counter: returns o with o[j] <-> (sum of lits >= j) for j = 1..cap (o[0] unused)."""
    prev = {}  # prev[j] for the first i-1 inputs; missing key j>i-1 means constant false
    clauses = []
    for i, x in enumerate(lits, start=1):
        cur = {}
        for j in range(1, min(i, cap) + 1):
            r = pool.id((tag, i, j))
            cur[j] = r
            a = prev.get(j)              # r_{i-1,j} (None = false)
            b = True if j == 1 else prev.get(j - 1)  # r_{i-1,j-1} (True = constant true, None = false)
            if a is not None:
                clauses.append([-a, r])
            if b is True:
                clauses.append([-x, r])
            elif b is not None:
                clauses.append([-x, -b, r])
            cl1 = [-r, x] + ([a] if a is not None else [])
            clauses.append(cl1)
            if b is not True:
                cl2 = [-r] + ([a] if a is not None else []) + ([b] if b is not None else [])
                clauses.append(cl2)
        prev = cur
    return [None] + [prev.get(j) for j in range(1, cap + 1)], clauses


UNARY_OUT = {}


def character_clauses(kind, n, k, ulist, U, G, X, Z, pool, case_ud=None):
    """Implied constraints (2P-n)(2A-k) = sum_u eps(u) for the sign characters of the point group (Lemma 2.2)."""
    def det(M):
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]

    def cell_is_up(u):
        verts = u[1]
        if kind == 'unit':
            c = u[0]
            return c[0] % 18 == 6
        C6 = verts[2]  # 6 * cell centroid: up -> (6i+2, 6j+2), down -> (6i+4, 6j+4)
        return C6[0] % 6 == 2

    def chi_ud(M):
        q = act((M, (0, 0)), (6, 6))  # image of the centroid of U(0,0)
        return 1 if q[0] % 18 == 6 else -1

    def orient(u):
        V, E, C = u[1]
        cr = (E[0] - V[0]) * (C[1] - V[1]) - (E[1] - V[1]) * (C[0] - V[0])
        return 1 if cr > 0 else -1

    chars = [("ud", [1 if cell_is_up(u) else -1 for u in ulist], lambda g: chi_ud(g[0]))]
    if kind == 'bary':
        chars.append(("ch", [orient(u) for u in ulist], lambda g: det(g[0])))
        chars.append(("pr", [orient(u) * (1 if cell_is_up(u) else -1) for u in ulist],
                      lambda g: det(g[0]) * chi_ud(g[0])))
    clauses = []
    for name, eps, chi in chars:
        Seps = sum(eps)
        oA, cA = unary([X[v] for v in range(len(U)) if eps[v] == 1], k + 1, pool, ('uA', name))
        oP, cP = unary([Z[g] for g in G if chi(g) == 1], n + 1, pool, ('uP', name))
        clauses += cA + cP
        # implied bounds P <= |Z| = n and A <= |Q| = k, made explicit for propagation
        if oP[n + 1] is not None:
            clauses.append([-oP[n + 1]])
        if oA[k + 1] is not None:
            clauses.append([-oA[k + 1]])
        if name == "ud":
            UNARY_OUT["oA_ud"] = oA
        if name == "ud" and case_ud is not None:
            # case "A = case_ud": o[A] true, o[A+1] false (o[0] = true and o[k+1..] = false are constants)
            if case_ud >= 1:
                clauses.append([oA[case_ud]] if oA[case_ud] is not None else [])
            if oA[case_ud + 1] is not None:
                clauses.append([-oA[case_ud + 1]])
        for i in range(n + 1):
            for j in range(k + 1):
                if (2 * i - n) * (2 * j - k) == Seps:
                    continue
                cl = []
                if i >= 1:
                    if oP[i] is None:
                        continue  # P >= i impossible
                    cl.append(-oP[i])
                if oP[i + 1] is not None:
                    cl.append(oP[i + 1])
                if j >= 1:
                    if oA[j] is None:
                        continue
                    cl.append(-oA[j])
                if oA[j + 1] is not None:
                    cl.append(oA[j + 1])
                clauses.append(cl)
    return clauses


def build(s, n, kind, t0_index=0, anchor=True, chars=False, case_ud=None):
    grp = point_group()
    ulist = units(s, kind)
    U = [u[0] for u in ulist]
    N = len(U)
    assert N % n == 0, "n must divide the number of units"
    k = N // n
    idx = {p: i for i, p in enumerate(U)}
    G = relevant_group(U, k, grp)
    if anchor:
        # a placement g with g(Q) inside Delta_s maps t0 (in Q) into Delta_s
        G = [g for g in G if act(g, U[t0_index]) in idx]
    e = (((1, 0), (0, 1)), (0, 0))
    assert e in G
    pool = IDPool()
    X = [pool.id(('x', i)) for i in range(N)]
    Z = {g: pool.id(('z', g)) for g in G}
    clauses = [[Z[e]], [X[t0_index]]]
    cover = [[] for _ in range(N)]
    for g in G:
        zg = Z[g]
        for v in range(N):
            w = idx.get(act(g, U[v]))
            if w is None:
                clauses.append([-zg, -X[v]])
            else:
                c = pool.id(('c', g, w))
                clauses += [[-c, zg], [-c, X[v]], [c, -zg, -X[v]]]
                cover[w].append(c)
    for w in range(N):
        clauses.append(list(cover[w]))
        amo = CardEnc.atmost(lits=cover[w], bound=1, vpool=pool, encoding=EncType.seqcounter)
        clauses += amo.clauses
    card = CardEnc.equals(lits=X, bound=k, vpool=pool, encoding=EncType.seqcounter)
    clauses += card.clauses
    if chars:
        clauses += character_clauses(kind, n, k, ulist, U, G, X, Z, pool, case_ud=case_ud)
    meta = dict(s=s, n=n, kind=kind, N=N, k=k, G=[[list(map(list, g[0])), list(g[1])] for g in G],
                U=U, verts=[u[1] for u in ulist], X=X, Z=[Z[g] for g in G],
                oA_ud=UNARY_OUT.get("oA_ud") if chars else None)
    return pool.top, clauses, meta


def write_dimacs(path, nv, clauses):
    lines = ["p cnf %d %d\n" % (nv, len(clauses))]
    lines += [" ".join(map(str, c)) + " 0\n" for c in clauses]
    data = "".join(lines).encode()
    with open(path, "wb") as f:
        f.write(data)
    return hashlib.md5(data).hexdigest()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["unit", "bary"])
    ap.add_argument("s", type=int)
    ap.add_argument("n", type=int)
    ap.add_argument("--out", required=True)
    ap.add_argument("--t0", type=int, default=0)
    ap.add_argument("--no-anchor", action="store_true")
    ap.add_argument("--chars", action="store_true")
    ap.add_argument("--case-ud", type=int, default=None,
                    help="with --chars: add the case 'exactly A tiles (cells) of Q lie in up-cells'")
    a = ap.parse_args()
    nv, cl, meta = build(a.s, a.n, a.kind, a.t0, anchor=not a.no_anchor, chars=a.chars, case_ud=a.case_ud)
    md5 = write_dimacs(a.out, nv, cl)
    meta["md5"] = md5
    with open(a.out + ".meta.json", "w") as f:
        json.dump(meta, f)
    print("kind=%s s=%d n=%d units=%d k=%d |G_rel|=%d vars=%d clauses=%d md5=%s" % (
        a.kind, a.s, a.n, meta["N"], meta["k"], len(meta["G"]), nv, len(cl), md5))
