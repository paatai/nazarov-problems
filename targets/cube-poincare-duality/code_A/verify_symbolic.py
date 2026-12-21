# Curated by Paata Ivanisvili
"""Second, symbolic verification of identity (3.3) of constructor_A.md (Lemma 3.1), independent of the set-based script.

The kernels K are written as explicit polynomials in the region counts and the difference of the two sides of (3.3) is
expanded with sympy; it must be the zero polynomial in each of the three cases (no / one / two empty sets).
Needs sympy.   usage: python3 verify_symbolic.py
"""
import sympy as sp

R = sp.Rational
G0 = sp.Matrix([[44, 40], [40, 79]]) / 48
G1e = sp.Matrix([[48, -22, -43], [-22, 852, 123], [-43, 123, 56]]) / 48
G1o = sp.Matrix([[216, 573, 93, 339], [573, 2040, 411, 864], [93, 411, 98, 144], [339, 864, 144, 576]]) / 288
G2oo = sp.Matrix([[480, 201, 480], [201, 88, 192], [480, 192, 576]]) / 288
G2oe = sp.Matrix([[12, -6], [-6, 8]]) / 3
G2ee = sp.Matrix([[109, -18], [-18, 6]]) / 6
al, be = R(221 + 108, 72), R(-108, 72)          # G3ooo = al*I + be*J
g3s, g3d, g3oee, g3eee = R(5, 8), R(44, 8), R(19, 3), R(1)


def bil(G, x, y):
    return (sp.Matrix([x]) * G * sp.Matrix(y))[0]


def K_full(nAB, nCD, nAC, nBD, nAD, nBC, n4):
    """K(A,B;C,D) for four non-empty sets"""
    a, b = nAB + nAC + nAD + n4, nAB + nBC + nBD + n4
    c, d = nCD + nAC + nBC + n4, nCD + nAD + nBD + n4
    p, q = nAB + n4, nCD + n4                                   # |A&B|, |C&D|
    U = nAC + nAD + nBC + nBD
    # the four regions of U: (count, side in (A,B), side in (C,D), size of the other set in (A,B), in (C,D))
    reg = [(nAC, 0, 0, b, d), (nAD, 0, 1, b, c), (nBC, 1, 0, a, d), (nBD, 1, 1, a, c)]
    r = bil(G0, [a * b - p, 0], [c * d - q, 0])
    r += n4 * bil(G1e, [a * b - 1, p - 1, U], [c * d - 1, q - 1, U])
    for n, s1, s2, o1, o2 in reg:
        r += n * bil(G1o, [a * b, p, o1 - p, 0], [c * d, q, o2 - q, 0])
        r += n * n4 * bil(G2oe, [1, o1], [1, o2])
        r += n * n4 * (n4 - 1) / 2 * g3oee
    for i, (n, s1, s2, o1, o2) in enumerate(reg):
        for j, (m, t1, t2, _, _) in enumerate(reg):
            cnt = n * (n - 1) if i == j else n * m              # ordered pairs
            x = [o1, 0, 0] if s1 == t1 else [0, 1, 0]
            y = [o2, 0, 0] if s2 == t2 else [0, 1, 0]
            r += cnt * bil(G2oo, x, y)
            if s1 == t1 and s2 == t2:
                r += cnt / 2 * n4 * g3s
            elif s1 != t1 and s2 != t2:
                r += cnt / 2 * n4 * g3d
    r += n4 * (n4 - 1) * bil(G2ee, [1, a + b], [1, c + d])
    r += n4 * (n4 - 1) * (n4 - 2) / 6 * g3eee
    # 3ooo: unordered triples in U, not all together in (A,B) and not all together in (C,D)
    # total weight = be * #(both not all together) + al * #(same index apart in both)
    N = [n for n, *_ in reg]
    side1, side2 = [s for _, s, *_ in reg], [s for _, _, s, *_ in reg]

    def triples(ms):                                            # number of unordered triples with given region multiplicities
        out = 1
        for k in range(4):
            e = ms.count(k)
            for h in range(e):
                out = out * (N[k] - h)
            out = out / sp.factorial(e)
        return out
    for i in range(4):
        for j in range(i, 4):
            for k in range(j, 4):
                t1, t2 = [side1[z] for z in (i, j, k)], [side2[z] for z in (i, j, k)]
                if len(set(t1)) == 2 and len(set(t2)) == 2:
                    a1 = [z for z in range(3) if t1.count(t1[z]) == 1][0]
                    a2 = [z for z in range(3) if t2.count(t2[z]) == 1][0]
                    r += triples([i, j, k]) * (be + (al if a1 == a2 else 0))
    return r


def K_one(nBC, nBD, nCD):
    """K(empty,B;C,D) for non-empty B,C,D"""
    b, c, d, q = nBC + nBD, nBC + nCD, nBD + nCD, nCD
    r = bil(G0, [0, b], [c * d - q, 0])
    r += nBC * bil(G1o, [b, 0, 0, 1], [c * d, q, d - q, 0]) + nBD * bil(G1o, [b, 0, 0, 1], [c * d, q, c - q, 0])
    r += nBC * (nBC - 1) * bil(G2oo, [0, 0, 1], [d, 0, 0]) + nBD * (nBD - 1) * bil(G2oo, [0, 0, 1], [c, 0, 0])
    r += 2 * nBC * nBD * bil(G2oo, [0, 0, 1], [0, 1, 0])
    return r


ab, cd, ac, bd, ad, bc, n4 = sp.symbols("ab cd ac bd ad bc n4")
A, B, C, D = ab + ac + ad + n4, ab + bc + bd + n4, cd + ac + bc + n4, cd + ad + bd + n4
X = 3 * A * B * C * D - (ab + n4) * (cd + n4) - (ac + n4) * (bd + n4) - (ad + n4) * (bc + n4)
left = ((A + B + C + D) / 4 + 4) * X
right = (K_full(ab, cd, ac, bd, ad, bc, n4)                     # (A,B;C,D)
         + K_full(ac, bd, ab, cd, ad, bc, n4)                   # (A,C;B,D): roles B<->C
         + K_full(ad, bc, ac, bd, ab, cd, n4))                  # (A,D;B,C): roles A,D,C,B  (regions AD|BC ; AC,DB,AB,DC)
diff = sp.expand(left - right)
print("no empty set:  difference =", diff, "  total degree of the left side:", sp.Poly(sp.expand(left), ab, cd, ac, bd, ad, bc, n4).total_degree())
u, v, w = sp.symbols("u v w")                                   # n_BC, n_BD, n_CD ; A empty
b, c, d = u + v, u + w, v + w
left1 = (sp.Rational(1, 4) * (b + c + d) + 4) * 3 * b * c * d
right1 = K_one(u, v, w) + K_one(u, w, v) + K_one(v, w, u)
diff1 = sp.expand(left1 - right1)
print("one empty set: difference =", diff1)
s = sp.symbols("s")
K2 = bil(G0, [0, s], [0, s]) + s * bil(G1o, [s, 0, 0, 1], [s, 0, 0, 1]) + s * (s - 1) * G2oo[2, 2]
diff2 = sp.expand((s / 2 + 4) * 3 * s ** 2 - 2 * K2)
print("two empty sets: difference =", diff2)
for M in (G0, G1e, G1o, G2oo, G2oe, G2ee, al * sp.eye(3) + be * sp.ones(3, 3)):
    assert all(M[:k, :k].det() > 0 for k in range(1, M.shape[0] + 1))
assert diff == 0 and diff1 == 0 and diff2 == 0 and min(g3s, g3d, g3oee, g3eee) > 0
print("ALL IDENTITIES HOLD; all matrices positive definite (leading minors)")
