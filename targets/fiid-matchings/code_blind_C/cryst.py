"""Exact first-homology data of crystallographic groups (blind reconstruction C, N196).

A crystallographic group Gamma with translation lattice L is given by symmetry
operations x -> A x + b (standard settings of the International Tables) and a
lattice basis P.  Everything is converted to lattice coordinates, where L = Z^n.

For every m >= 1 every homomorphism Gamma -> Z/m kills mL, hence
    Gamma^ab (x) Z/m  =  Q^ab (x) Z/m,   Q = Gamma / mL   (a finite group),
and |Q^ab (x) Z/m| = |Q| / |[Q,Q] Q^m|.  In particular
    dim_F2 H_1(Gamma; F_2) = log_2 |Q_2| / |[Q_2,Q_2] Q_2^2|.
All arithmetic is exact (fractions / integers).
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, log2
import sys


def parse_op(s, n):
    """'-y+1/2, x-y, z+1/3' -> (A, b) with rational entries."""
    names = "xyz"[:n]
    parts = [p.strip() for p in s.split(",")]
    assert len(parts) == n
    A = [[F(0)] * n for _ in range(n)]
    b = [F(0)] * n
    for i, p in enumerate(parts):
        p = p.replace(" ", "")
        if p[0] not in "+-":
            p = "+" + p
        tokens = []
        cur = p[0]
        for ch in p[1:]:
            if ch in "+-":
                tokens.append(cur)
                cur = ch
            else:
                cur += ch
        tokens.append(cur)
        for t in tokens:
            sign = -1 if t[0] == "-" else 1
            body = t[1:]
            if body in names:
                A[i][names.index(body)] += sign
            else:
                b[i] += sign * F(body)
    return A, b


def matmul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))]
            for i in range(len(X))]


def matvec(X, v):
    return [sum(X[i][k] * v[k] for k in range(len(v))) for i in range(len(X))]


def inv(M):
    n = len(M)
    a = [[F(M[i][j]) for j in range(n)] + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        piv = a[c][c]
        a[c] = [x / piv for x in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [row[n:] for row in a]


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    return sum((-1) ** j * M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]]) for j in range(n))


class Group:
    """Gamma in lattice coordinates; elements of Gamma/mL encoded with denominator D."""

    def __init__(self, name, n, ops, P=None):
        self.name, self.n = name, n
        P = P or [[F(int(i == j)) for j in range(n)] for i in range(n)]
        P = [[F(x) for x in row] for row in P]
        Pi = inv(P)
        self.ops = []
        for s in ops:
            A, b = parse_op(s, n)
            A2 = matmul(matmul(Pi, A), P)
            b2 = matvec(Pi, b)
            assert all(x.denominator == 1 for row in A2 for x in row), (name, s)
            self.ops.append(([[int(x) for x in row] for row in A2], b2))
        dens = [x.denominator for _, b in self.ops for x in b]
        D = 1
        for d in dens:
            D = D * d // gcd(D, d)
        self.D = D
        # holonomy group (linear parts) must be closed
        lin = {tuple(map(tuple, A)) for A, _ in self.ops}
        for X in lin:
            for Y in lin:
                assert tuple(map(tuple, matmul([list(r) for r in X], [list(r) for r in Y]))) in lin
        self.holonomy = lin

    def gens(self):
        n = self.n
        g = [(tuple(map(tuple, A)), tuple(int(x * self.D) for x in b)) for A, b in self.ops]
        for i in range(n):
            g.append((tuple(tuple(int(r == c) for c in range(n)) for r in range(n)),
                      tuple(self.D * int(j == i) for j in range(n))))
        return g

    def mul(self, x, y, mod):
        A, a = x
        B, b = y
        n = self.n
        C = tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)) for i in range(n))
        c = tuple((sum(A[i][k] * b[k] for k in range(n)) + a[i]) % mod for i in range(n))
        return (C, c)

    def quotient(self, m):
        """Elements of Q = Gamma/mL (closure from generators)."""
        mod = self.D * m
        gens = [(A, tuple(x % mod for x in b)) for A, b in self.gens()]
        e = (tuple(tuple(int(r == c) for c in range(self.n)) for r in range(self.n)), (0,) * self.n)
        seen = {e}
        frontier = [e]
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = self.mul(x, g, mod)
                    if y not in seen:
                        seen.add(y)
                        new.append(y)
            frontier = new
        return seen, gens, mod

    def inverse(self, x, Q, mod):
        # finite group: x^{-1} = x^{ord-1}
        e = (tuple(tuple(int(r == c) for c in range(self.n)) for r in range(self.n)), (0,) * self.n)
        y, prev = x, e
        while y != e:
            prev = y
            y = self.mul(y, x, mod)
        return prev

    def subgroup(self, S, mod):
        """Subgroup of the finite group Q generated by S (BFS by right multiplication)."""
        e = (tuple(tuple(int(r == c) for c in range(self.n)) for r in range(self.n)), (0,) * self.n)
        H = {e}
        frontier = [e]
        while frontier:
            new = []
            for x in frontier:
                for s in S:
                    y = self.mul(x, s, mod)
                    if y not in H:
                        H.add(y)
                        new.append(y)
            frontier = new
        return H

    def closure(self, S, gens, mod, normal=True):
        """Subgroup generated by S (normal closure if normal=True) inside Q."""
        S = list(S)
        ginv = [self.inverse(g, None, mod) for g in gens]
        H = self.subgroup(S, mod)
        while normal:
            new = []
            for s in S:
                for g, gi in zip(gens, ginv):
                    c = self.mul(self.mul(gi, s, mod), g, mod)
                    if c not in H:
                        new.append(c)
            if not new:
                break
            S += new
            H = self.subgroup(S, mod)
        return H

    def ab_tensor(self, m):
        """|Gamma^ab (x) Z/m| computed in Q = Gamma/mL."""
        Q, gens, mod = self.quotient(m)
        comms = []
        ginv = [self.inverse(g, Q, mod) for g in gens]
        for g, gi in zip(gens, ginv):
            for h, hi in zip(gens, ginv):
                comms.append(self.mul(self.mul(gi, hi, mod), self.mul(g, h, mod), mod))
        powers = []
        for g in gens:
            y = g
            for _ in range(m - 1):
                y = self.mul(y, g, mod)
            powers.append(y)
        H = self.closure(comms + powers, gens, mod, normal=True)
        assert len(Q) % len(H) == 0
        return len(Q) // len(H), len(Q)

    def torsion_free(self):
        """(A,c) with A of order k has finite order iff N_A c = 0, N_A = I + A + ... + A^{k-1}.
        Gamma is torsion-free iff for every op (A,b) with A != I: N_A b is not in N_A Z^n
        (exact lattice-membership test via an integer echelon basis of the column lattice)."""
        n = self.n
        I = [[int(i == j) for j in range(n)] for i in range(n)]
        for A, b in self.ops:
            if A == I:
                continue
            k, Y = 0, [row[:] for row in I]
            NA = [[0] * n for _ in range(n)]
            while True:
                NA = [[NA[i][j] + Y[i][j] for j in range(n)] for i in range(n)]
                Y = [[int(v) for v in row] for row in matmul(Y, A)]
                k += 1
                if Y == I:
                    break
            v = [-x for x in matvec(NA, b)]
            if in_lattice(v, [[NA[i][j] for i in range(n)] for j in range(n)]):
                return False
        return True


def in_lattice(v, cols):
    """Is the rational vector v an integer combination of the integer vectors cols?"""
    n = len(v)
    basis = [list(c) for c in cols if any(c)]
    # integer row-echelon form of the lattice spanned by basis (vectors as rows)
    rows = [r[:] for r in basis]
    ech = []
    for piv in range(n):
        rows = [r for r in rows if any(r)]
        cand = [r for r in rows if r[piv] != 0]
        rest = [r for r in rows if r[piv] == 0]
        while len(cand) > 1:
            cand.sort(key=lambda r: abs(r[piv]))
            p = cand[0]
            new = [p]
            for r in cand[1:]:
                q = r[piv] // p[piv]
                r2 = [x - q * y for x, y in zip(r, p)]
                (new if r2[piv] != 0 else rest).append(r2)
            cand = new
        if cand:
            ech.append((piv, cand[0]))
        rows = rest
    w = [F(x) for x in v]
    for piv, r in ech:
        if w[piv] == 0:
            continue
        q = w[piv] / r[piv]
        if q.denominator != 1:
            return False
        w = [x - q * y for x, y in zip(w, r)]
    return all(x == 0 for x in w)


def orientable(G):
    return all(det([[F(x) for x in row] for row in A]) == 1 for A in G.holonomy)


WALLPAPER = {
    "p1": (["x,y"], None),
    "p2": (["x,y", "-x,-y"], None),
    "pm": (["x,y", "-x,y"], None),
    "pg": (["x,y", "-x,y+1/2"], None),
    "cm": (["x,y", "-x,y"], [[F(1, 2), F(-1, 2)], [F(1, 2), F(1, 2)]]),
    "pmm": (["x,y", "-x,-y", "-x,y", "x,-y"], None),
    "pmg": (["x,y", "-x,-y", "-x+1/2,y", "x+1/2,-y"], None),
    "pgg": (["x,y", "-x,-y", "-x+1/2,y+1/2", "x+1/2,-y+1/2"], None),
    "cmm": (["x,y", "-x,-y", "-x,y", "x,-y"], [[F(1, 2), F(-1, 2)], [F(1, 2), F(1, 2)]]),
    "p4": (["x,y", "-x,-y", "-y,x", "y,-x"], None),
    "p4m": (["x,y", "-x,-y", "-y,x", "y,-x", "-x,y", "x,-y", "y,x", "-y,-x"], None),
    "p4g": (["x,y", "-x,-y", "-y,x", "y,-x", "-x+1/2,y+1/2", "x+1/2,-y+1/2", "y+1/2,x+1/2",
             "-y+1/2,-x+1/2"], None),
    "p3": (["x,y", "-y,x-y", "-x+y,-x"], None),
    "p3m1": (["x,y", "-y,x-y", "-x+y,-x", "-y,-x", "-x+y,y", "x,x-y"], None),
    "p31m": (["x,y", "-y,x-y", "-x+y,-x", "y,x", "x-y,-y", "-x,-x+y"], None),
    "p6": (["x,y", "-y,x-y", "-x+y,-x", "-x,-y", "y,-x+y", "x-y,x"], None),
    "p6m": (["x,y", "-y,x-y", "-x+y,-x", "-x,-y", "y,-x+y", "x-y,x", "-y,-x", "-x+y,y", "x,x-y",
             "y,x", "x-y,-y", "-x,-x+y"], None),
}
CLAIM_V9A = {"p1": 2, "p2": 3, "pm": 3, "pg": 2, "cm": 2, "pmm": 4, "pmg": 3, "pgg": 2, "cmm": 3,
             "p4": 2, "p4m": 3, "p4g": 2, "p3": 0, "p3m1": 1, "p31m": 1, "p6": 1, "p6m": 2}

# The ten torsion-free 3-dimensional space groups (standard settings).
BIEBERBACH = {
    "P1": (["x,y,z"], None),
    "P2_1": (["x,y,z", "-x,y+1/2,-z"], None),
    "P3_1": (["x,y,z", "-y,x-y,z+1/3", "-x+y,-x,z+2/3"], None),
    "P4_1": (["x,y,z", "-x,-y,z+1/2", "-y,x,z+1/4", "y,-x,z+3/4"], None),
    "P6_1": (["x,y,z", "-y,x-y,z+1/3", "-x+y,-x,z+2/3", "-x,-y,z+1/2", "y,-x+y,z+5/6",
              "x-y,x,z+1/6"], None),
    "P2_12_12_1": (["x,y,z", "-x+1/2,-y,z+1/2", "-x,y+1/2,-z+1/2", "x+1/2,-y+1/2,-z"], None),
    "Pc": (["x,y,z", "x,-y,z+1/2"], None),
    "Cc": (["x,y,z", "x,-y,z+1/2"], [[F(1, 2), F(1, 2), 0], [F(1, 2), F(-1, 2), 0], [0, 0, 1]]),
    "Pca2_1": (["x,y,z", "-x,-y,z+1/2", "x+1/2,-y,z", "-x+1/2,y,z+1/2"], None),
    "Pna2_1": (["x,y,z", "-x,-y,z+1/2", "x+1/2,-y+1/2,z", "-x+1/2,y+1/2,z+1/2"], None),
}


def invariants_from_counts(counts):
    return counts


def main():
    out = []
    out.append("== Wallpaper groups: |Gamma^ab (x) Z/m| for m = 2,3,4,8 ; dim H1(F2) vs claim V9(a) ==")
    ok_all = True
    for name, (ops, P) in WALLPAPER.items():
        G = Group(name, 2, ops, P)
        vals = {m: G.ab_tensor(m)[0] for m in (2, 3, 4, 8)}
        d2 = int(round(log2(vals[2])))
        ok = d2 == CLAIM_V9A[name]
        ok_all &= ok
        out.append(f"{name:5s} |G|={len(G.holonomy):2d} orient={orientable(G)!s:5s} "
                   f"m=2:{vals[2]:3d} m=3:{vals[3]:3d} m=4:{vals[4]:3d} m=8:{vals[8]:4d} "
                   f"dimH1(F2)={d2} claim={CLAIM_V9A[name]} {'OK' if ok else 'MISMATCH'}")
    out.append(f"all wallpaper dims agree with V9(a): {ok_all}")
    out.append("")
    out.append("== 3-dim Bieberbach groups ==")
    for name, (ops, P) in BIEBERBACH.items():
        G = Group(name, 3, ops, P)
        tf = G.torsion_free()
        vals = {m: G.ab_tensor(m)[0] for m in (2, 3, 4, 8)}
        d2 = int(round(log2(vals[2])))
        out.append(f"{name:11s} |hol|={len(G.holonomy):2d} orient={orientable(G)!s:5s} torsion-free={tf!s:5s} "
                   f"m=2:{vals[2]:3d} m=3:{vals[3]:3d} m=4:{vals[4]:3d} m=8:{vals[8]:4d} dimH1(F2)={d2}")
    print("\n".join(out))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
