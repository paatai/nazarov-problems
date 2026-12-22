# Curated by Paata Ivanisvili
"""Exact verification (standard library only, integers and fractions) of the finite computations in
"Heat smoothing in Gauss space: a criterion in L^4 and a comparison with one variable".

1. certificates.json: for each of the eight windows (d,D) the matrices A^{l,j} of Theorem 1.  Stored are the lower
   triangles for the triples (a,b,k) with a >= b; triples that are not listed have zero rows; the other entries are given
   by A_{(b,a,k),J} = (-1)^j A_{(a,b,k),J}.  Checked: the pivots of every stored matrix are positive, and the equation of Theorem 1
        (1/24) sum_{tau in S_4} P(tau Gamma) = |Gamma|/2 - lambda
   holds for every multigraph Gamma on four vertices with all degrees in [d,D].
2. The polynomials g of Section 4 (upper bounds in Theorem 2) and their quotients E g^3 L g / E g^4.
3. The two computations in the proof of Theorem 3(c)."""
import json, os, sys
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def kappa(j, k13, k14, k23, k24):
    return sum((-1) ** (j - r) * factorial(r) * factorial(j - r) * comb(k13, r) * comb(k24, r) * comb(k14, j - r) * comb(k23, j - r)
               for r in range(j + 1))

def multigraphs(d, D):
    """all (k12,k13,k14,k23,k24,k34) with the four degrees in [d,D]"""
    for k12, k13, k14 in product(range(D + 1), repeat=3):
        if not d <= k12 + k13 + k14 <= D: continue
        for k23, k24 in product(range(D - k12 + 1), repeat=2):
            if not d <= k12 + k23 + k24 <= D: continue
            for k34 in range(D + 1):
                if d <= k13 + k23 + k34 <= D and d <= k14 + k24 + k34 <= D: yield (k12, k13, k14, k23, k24, k34)

def renumber(G, tau):
    k = {}
    for (x, y), e in zip(PAIRS, G): k[x, y] = k[y, x] = e
    return tuple(k[tau[x], tau[y]] for x, y in PAIRS)

def P(A, G):
    k12, k13, k14, k23, k24, k34 = G
    I, J, sign = (k12 + k13 + k14, k12 + k23 + k24, k12), (k13 + k23 + k34, k14 + k24 + k34, k34), 1
    if I[0] < I[1]: I, sign = (I[1], I[0], I[2]), -sign
    if J[0] < J[1]: J, sign = (J[1], J[0], J[2]), -sign
    l, s = k13 + k14 + k23 + k24, Q(0)
    for j in range(l // 2 + 1):
        a = A.get((l, j, I, J))
        if a: s += sign ** j * a * kappa(j, k13, k14, k23, k24)
    return s

def positive_definite(M):
    M = [row[:] for row in M]
    for i in range(len(M)):
        if M[i][i] <= 0: return False
        for r in range(i + 1, len(M)):
            q = M[r][i] / M[i][i]
            M[r] = [x - q * y for x, y in zip(M[r], M[i])]
    return True

def certificate(c):
    (d, D), lam, A, ok, longest, size = c["window"], Q(c["lambda"]), {}, True, 0, 0
    ok &= len({(b["l"], b["j"]) for b in c["blocks"]}) == len(c["blocks"])     # at most one matrix for each pair (l,j)
    for b in c["blocks"]:
        l, j, L = b["l"], b["j"], [tuple(i) for i in b["I"]]
        ok &= len(set(L)) == len(L) and 0 <= 2 * j <= l
        ok &= all(d <= i[1] <= i[0] <= D and 0 <= i[2] <= i[1] and i[0] + i[1] - 2 * i[2] == l and not (i[0] == i[1] and j % 2) for i in L)
        M = [[Q(b["A"][max(x, y)][min(x, y)]) for y in range(len(L))] for x in range(len(L))]
        ok &= positive_definite(M)
        size = max(size, len(L)); longest = max([longest] + [len(z) for row in b["A"] for z in row])
        for x, I in enumerate(L):
            for y, J in enumerate(L): A[l, j, I, J] = M[x][y]
    S4, classes, n, eq = list(permutations(range(4))), set(), 0, True
    for G in multigraphs(d, D):
        orbit = [renumber(G, tau) for tau in S4]
        if min(orbit) in classes: continue                      # both sides depend only on the isomorphism class
        classes.add(min(orbit)); n += len(set(orbit))
        eq &= sum(P(A, H) for H in orbit) == 24 * (Q(sum(G), 2) - lam)
    print("window (%d,%d)  lambda = %-4s  matrices %2d, largest %d, longest entry %2d characters;  graphs %4d, classes %3d:  positive %s, equations %s"
          % (d, D, c["lambda"], len(c["blocks"]), size, longest, n, len(classes), ok, eq))
    return ok and eq

# polynomials in one variable: lists of coefficients
def mul(f, g):
    h = [Q(0)] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g): h[i + j] += x * y
    return h
def hermite(n):
    a, b = [Q(1)], [Q(0), Q(1)]
    for k in range(1, n + 1): a, b = b, [x - k * y for x, y in zip([Q(0)] + b, a + [Q(0)] * 2)]
    return a
def gauss(f):                                                   # E f(x), x standard Gaussian
    s, m = Q(0), 1
    for i in range(0, len(f), 2): s += f[i] * m; m *= i + 1
    return s
def moments(c):                                                 # c = {n: coefficient of He_n};  (E g^3 L g, E g^4)
    N = max(c) + 1; g, Lg = [Q(0)] * N, [Q(0)] * N
    for n, x in c.items():
        for i, y in enumerate(hermite(n)): g[i] += Q(x) * y; Lg[i] += n * Q(x) * y
    g3 = mul(mul(g, g), g); return gauss(mul(g3, Lg)), gauss(mul(g3, g))

UPPER = [((1, 3), {1: 1, 3: "-0.041"}, "0.9223"), ((1, 5), {1: 1, 3: "-0.049", 5: "0.0029"}, "0.8941"),
         ((2, 4), {2: 1, 4: "-0.048"}, "1.7663"), ((2, 6), {2: 1, 4: "-0.0611", 6: "0.0024"}, "1.6893"),
         ((3, 5), {3: 1, 5: "-0.0464"}, "2.5911"), ((3, 7), {3: 1, 5: "-0.0632", 7: "0.0019"}, "2.4560"),
         ((4, 6), {4: 1, 6: "-0.042"}, "3.4204"), ((5, 7), {5: 1, 7: "-0.0376"}, "4.2601")]

def main():
    here = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(os.path.join(here, "certificates.json")))
    print("1. Certificates (Theorem 2)")
    good = [certificate(c) for c in C]
    lam = {tuple(c["window"]): Q(c["lambda"]) for c in C}
    print("2. Upper bounds (Theorem 2)")
    for w, c, r in UPPER:
        a, b = moments(c); q = a / b; good.append(b > 0 and lam[w] <= q < Q(r) and lam[w] > Q(96, 100) * Q(r))
        print("window (%d,%d)  g = %s  quotient %s = %.8f < r = %s : %s" % (w[0], w[1], " + ".join("(%s)He_%d" % (x, n) for n, x in c.items()), q, float(q), r, q < Q(r)))
    print("3. The example for the window (4,6) (Theorem 3(c))")
    expo = lambda f: sum(x * factorial(i) for i, x in enumerate(f))   # E f(s), s exponential with mean 1
    L2, L3 = [Q(1), Q(-2), Q(1, 2), Q(0)], [Q(1), Q(-3), Q(3, 2), Q(-1, 6)]
    h, Lh = [50 * x + 12 * y for x, y in zip(L2, L3)], [200 * x + 72 * y for x, y in zip(L2, L3)]
    h3 = mul(mul(h, h), h); a, b = expo(mul(h3, Lh)), expo(mul(h3, h))
    ok = 4 * h[0] == 248 and 4 * h[1] == -272 * 2 and 4 * h[2] == 43 * 4 and 4 * h[3] == -8 and a / b == Q(8728812, 2564777) and a / b < Q(3404, 1000)
    print("plane: h = %s, L h = %s, E h^3 L h = %s, E h^4 = %s, quotient %s = %.8f : %s" % ([str(x) for x in h], [str(x) for x in Lh], a, b, a / b, float(a / b), ok)); good.append(ok)
    ok = True                                                   # both sides are forms of degree 4 in (a,b,h): compare on a grid that determines them
    for x, y, z in product(range(5), repeat=3):
        u, v = moments({4: x, 5: y, 6: Q(z - x, 24)})
        rhs = Q(z ** 2 * (9085325 * z ** 2 + 18700 * x * z + 10 * x ** 2) + x ** 2 * (4511300 * z ** 2 + 107020 * x * z + 18701 * x ** 2), 64) \
            + 15 * y ** 2 * (1465375 * z ** 2 + 293170 * x * z + 177103 * x ** 2) + 106088400 * y ** 4
        ok &= u - Q(41, 12) * v == rhs
    disc = [18700 ** 2 - 4 * 9085325 * 10, 107020 ** 2 - 4 * 4511300 * 18701, 293170 ** 2 - 4 * 1465375 * 177103]
    ok &= all(t < 0 for t in disc) and Q(41, 12) > Q(341, 100); good.append(ok)
    print("line: identity for E g^3 L g - (41/12) E g^4 : %s, discriminants %s" % (ok, disc))
    print("ALL CHECKS PASSED" if all(good) else "FAILURE"); return 0 if all(good) else 1

if __name__ == "__main__": sys.exit(main())
