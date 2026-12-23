# Curated by Paata Ivanisvili
# Third reading of blind_reconstruction_A2.md: the brackets (5.1), the identities (5.3) for the three pairs of vector fields with mu = -E_s^2,
# and Proposition 5.2 in the form used there, as identities of differential operators in (P,Q,R). Exact rational arithmetic; the operators have
# order <= 5 and polynomial coefficients, so the test on all monomials of degree <= 5 (here 6) is a proof. s is a parameter: the operators are
# polynomials in s of degree <= 4, so five values of s suffice (here six).
from fractions import Fraction as Fr
from itertools import product
def lin(M):
    def D(f):
        h = {}
        for k, v in f.items():
            for i in range(3):
                if k[i]:
                    for j in range(3):
                        if M[i][j]:
                            m = list(k); m[i] -= 1; m[j] += 1; m = tuple(m); h[m] = h.get(m, 0)+v*k[i]*M[i][j]
        return {k: v for k, v in h.items() if v}
    return D
def comb(*t):
    h = {}
    for c, f in t:
        for k, v in f.items(): h[k] = h.get(k, 0)+c*v
    return {k: v for k, v in h.items() if v}
h = Fr(1, 2)
X = [[2,0,0],[0,0,0],[1,-1,1]]; Y = [[2,0,0],[1,1,-1],[0,0,0]]; Z = [[1,1,-1],[0,2,0],[0,0,0]]          # rows: images of P, Q, R
H = {n: lin([[Fr(M[i][j])-(1 if i == j else 0) for j in range(3)] for i in range(3)]) for n, M in (('x', X), ('y', Y), ('z', Z))}; E = lin([[2,0,0],[0,2,0],[0,0,2]])
mono = [{m: Fr(1)} for m in product(range(7), repeat=3) if sum(m) <= 6]
br = lambda a, b, f: comb((1, H[a](H[b](f))), (-1, H[b](H[a](f))))
print('(5.1):', all(br('x','y',f) == comb((1,H['y'](f)),(-1,H['x'](f))) and br('x','z',f) == comb((-1,H['x'](f)),(-1,H['z'](f))) and br('y','z',f) == comb((1,H['y'](f)),(-1,H['z'](f))) for f in mono))
ok = True
for s in (Fr(0), Fr(1), Fr(3, 2), Fr(2), Fr(7, 3), Fr(5)):
    Es = lambda f: comb((h, E(f)), (s, f)); mu = lambda f: comb((-1, Es(Es(f))))
    for sa, a, sb, b in ((-1, 'x', -1, 'y'), (1, 'x', -1, 'z'), (1, 'y', 1, 'z')):
        u = lambda f: comb((sa, H[a](f))); v = lambda f: comb((sb, H[b](f)))
        sq = lambda w, c, f: comb((1, w(w(f))), (2*c, w(f)), (c*c, f), (1, mu(f)))                          # (w+c)^2 + mu
        for f in mono:
            d = comb((1, u(f)), (-1, v(f)))
            L1 = comb((1, sq(u, 2, sq(v, 0, f))), (-1, sq(v, 2, sq(u, 0, f)))); L2 = comb((1, sq(u, 0, sq(v, -2, f))), (-1, sq(v, 0, sq(u, -2, f))))
            R = comb((4, mu(d)), (1, d)); ok &= L1 == R and L2 == R
print('(5.3), both identities, three pairs, six values of s, %d monomials:' % len(mono), ok)
