# Curated by Paata Ivanisvili
"""Second, independent verification of hypothesis (H) of Proposition 8 for (d,k) = (4,3), (5,4), (6,4).

Different from certificate.py in three ways: (1) the system is not typed in as a matrix but rebuilt from the probabilistic
description of one exposure (colour in the list with probability c/k, one uncoloured neighbour less); (2) ball arithmetic
(python-flint, type arb) with the matrix exponential of the library; (3) positivity on a whole time interval [s, s+w] is
verified directly by evaluating exp(M*[0,w]) z(s) with an interval in place of the time.
For (4,3) also the closed form of the solution (constructor_A.md, Section 7) is compared with the matrix exponential."""
from flint import arb, arb_mat, fmpq, ctx
ctx.prec = 160
PH = {(4, 3): [((4, 3), (1, 100)), ((3, 2), (180, 100))],
      (5, 4): [((5, 4), (1, 100)), ((4, 3), (105, 100)), ((3, 2), (38, 100))],
      (6, 4): [((6, 4), (1, 100)), ((5, 3), (107, 100)), ((4, 2), (33, 100)), ((3, 2), (42, 100))]}

def one_exposure(k, a, c):
    """an uncoloured vertex of type (a,c) gets a coloured neighbour; list of (new type or None if it is coloured, probability)"""
    out = [((a - 1, c), fmpq(k - c, k))]                       # colour not in the list
    out.append(((a - 1, c - 1) if c >= 3 else None, fmpq(c, k)))  # colour in the list; c = 2: the vertex is forced
    return out

def build(d, k, T0):
    types = [(a, c) for a in range(d + 1) for c in range(2, k + 1)]; ix = {t: i for i, t in enumerate(types)}; n = len(types)
    M = [[fmpq(0)] * n for _ in range(n)]
    for (a, c), j in ix.items():
        if a == 0: continue
        M[j][j] -= a                                            # exposure rate of a vertex is proportional to a
        for t, p in one_exposure(k, a, c):
            if t is not None and p != 0: M[ix[t]][j] += a * p
    S = [fmpq(a) for a, c in types]
    # h = S (1-g), S g = sum over exposures of (probability to be forced) * (number of further uncoloured neighbours)
    h = [fmpq(a) - (fmpq(2, k) * a * (a - 1) if c == 2 else 0) for a, c in types]
    for j in range(n): M[ix[T0]][j] -= h[j] / T0[0]
    B = [fmpq(a * (a - 2)) for a, c in types]
    return types, ix, M, S, h, B

def row(c): return arb_mat([[arb(x) for x in c]])

def verify(d, k, phases, w=(1, 400)):
    z = None; ok = True
    for T0, (p, q) in phases:
        types, ix, M, S, h, B = build(d, k, T0); n = len(types)
        if z is None: z = arb_mat([[arb(int(t == (d, k)))] for t in types])
        A = arb_mat([[arb(x) for x in r] for r in M]); W = arb(fmpq(*w)); N = fmpq(p, q) / fmpq(*w); assert N.q == 1
        U = (A * W).exp(); I = (A * (W / 2 + arb(0, W / 2))).exp()      # exp(M u) for all u in [0,w]
        fs = {"S": row(S), "h": row(h), "z_T": row([fmpq(int(t == T0)) for t in types])}
        for _ in range(int(N.p)):
            box = I * z
            for name, f in fs.items():
                v = (f * box)[0, 0]
                if not (v > 0):                                         # refine once: split the time interval into 16 parts
                    for i in range(16):
                        J = (A * (W * (2 * i + 1) / 32 + arb(0, W / 32))).exp()
                        assert (f * (J * z))[0, 0] > 0, (d, k, T0, name)
            z = U * z
    b = (row(B) * z)[0, 0]; assert b < 0
    print(f"(d,k) = ({d},{k}): verified; B(end) = {b.str(8)}")
    return z, types

if __name__ == "__main__":
    for key, ph in PH.items(): verify(*key, ph)
    # closed form for (4,3), started without the first phase: z(0) = e_(4,3), activated type (3,2)
    types, ix, M, S, h, B = build(4, 3, (3, 2)); A = arb_mat([[arb(x) for x in r] for r in M]); r17 = arb(17).sqrt()
    lp, lm = (-11 + r17) / 6, (-11 - r17) / 6
    # y = v e^{-4s} + c1 (0,1,-2/3) e^{-2s} + c2 (lp+2, 1, (2/3)/(lp+1)) e^{lp s} + c3 (...lm...) e^{lm s},  y = (z32, z22, z12)
    v = [arb(fmpq(-36, 19)), arb(fmpq(18, 19)), arb(fmpq(-4, 19))]
    X = arb_mat([[arb(0), lp + 2, lm + 2], [arb(1), arb(1), arb(1)], [arb(fmpq(-2, 3)), arb(fmpq(2, 3)) / (lp + 1), arb(fmpq(2, 3)) / (lm + 1)]])
    c = X.solve(arb_mat([[-x] for x in v]))
    for s in (fmpq(1, 2), fmpq(1), fmpq(9, 5)):
        zz = (A * arb(s)).exp() * arb_mat([[arb(int(t == (4, 3)))] for t in types])
        e = [(arb(l) * arb(s)).exp() for l in (-2, lp, lm)]; e4 = (arb(-4) * arb(s)).exp()
        y = [v[i] * e4 + sum((X[i, j] * c[j, 0] * e[j] for j in range(3)), arb(0)) for i in range(3)]
        assert all(y[i].overlaps(zz[ix[t], 0]) for i, t in enumerate([(3, 2), (2, 2), (1, 2)])) and e4.overlaps(zz[ix[(4, 3)], 0])
        print(f"closed form (4,3) agrees with the matrix exponential at s = {s}: z32 = {y[0].str(8)}, h = {(4*e4 - y[0] + arb(fmpq(2,3))*y[1] + y[2]).str(8)}")
