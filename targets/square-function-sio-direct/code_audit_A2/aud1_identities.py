# Curated by Paata Ivanisvili
# Audit of constructor_A2.md: identities (3.1), (3.2) and their cyclic images as identities of differential operators.
# Own program, exact rational arithmetic. A differential operator of order <= m with polynomial coefficients that kills all
# polynomials of degree <= m is zero (its coefficients at a point are read off from Taylor polynomials). The operators below
# have order <= 5, so the test on all monomials P^a Q^b R^c of degree <= 6 is a proof, not only a check.
from fractions import Fraction as Fr
from itertools import product
def add(f, g, c=1):
    h = dict(f)
    for k, v in g.items():
        h[k] = h.get(k, 0) + c*v
        if h[k] == 0: del h[k]
    return h
def mul(f, c): return {k: v*c for k, v in f.items()} if c else {}
def deriv(mat):
    # linear vector field: coordinate i -> sum_j mat[i][j] coordinate j ; acts as a derivation on polynomials
    def D(f):
        h = {}
        for k, v in f.items():
            for i in range(3):
                if k[i]:
                    for j in range(3):
                        if mat[i][j]:
                            m = list(k); m[i] -= 1; m[j] += 1; m = tuple(m)
                            h[m] = h.get(m, 0) + v*k[i]*mat[i][j]
        return {k: v for k, v in h.items() if v}
    return D
E = deriv([[1,0,0],[0,1,0],[0,0,1]])
X = deriv([[1,0,0],[0,-1,0],[1,-1,0]])      # L_x: P->P, Q->-Q, R->P-Q
Y = deriv([[-1,0,0],[-1,0,1],[0,0,1]])      # L_y: R->R, P->-P, Q->R-P
Z = deriv([[0,1,-1],[0,1,0],[0,0,-1]])      # L_z: Q->Q, R->-R, P->Q-R
def word(w, f):                              # product of operators: the last letter acts first
    for A in reversed(w): f = A(f)
    return f
def apply(op, f):
    h = {}
    for c, w in op: h = add(h, word(w, f), c)
    return h
def times(op1, op2): return [(c*d, v+w) for c, v in op1 for d, w in op2]
h, q, e = Fr(1,2), Fr(1,4), Fr(1,8)
def sq(A): return [(1, (E, E)), (-1, (A, A))]
def id31(X, Y, Z):
    lhs = [(1, (E, E, X)), (-q, (X,))]
    rhs = times(sq(X), [(h,(Z,)),(h,(Y,)),(e,(Z,Z)),(-e,(Y,Y))]) \
        + times(sq(Y), [(1,()),(-h,(Z,)),(h,(X,)),(-q,(E,E)),(e,(Z,Z)),(e,(X,X))]) \
        + times(sq(Z), [(-1,()),(-h,(Y,)),(h,(X,)),(q,(E,E)),(-e,(Y,Y)),(-e,(X,X))])
    return lhs + [(-c, w) for c, w in rhs]
def id32(X, Y, Z):
    lhs = [(1, (E,)*4), (-q, (E, E))]
    rhs = times(sq(X), [(1,(Z,)),(h,(Z,Z)),(-h,(Y,Z)),(-q,(Z,E,E)),(e,(Z,Z,Z)),(e,(Y,Y,Z))]) \
        + times(sq(Y), [(-1,(Z,)),(h,(Z,Z)),(-h,(X,Z)),(q,(Z,E,E)),(-e,(Z,Z,Z)),(-e,(X,X,Z))]) \
        + times(sq(Z), [(-q,()),(1,(E,E)),(h,(Y,Z)),(h,(X,Z)),(e,(Y,Y,Z)),(-e,(X,X,Z))])
    return lhs + [(-c, w) for c, w in rhs]
mono = [m for m in product(range(7), repeat=3) if sum(m) <= 6]
com = lambda A, B, C, D: [(1,(A,B)),(-1,(B,A)),(-1,(C,)),(-1,(D,))]
tests = {'[Lx,Ly]=Lx+Ly': com(X,Y,X,Y), '[Ly,Lz]=Ly+Lz': com(Y,Z,Y,Z), '[Lz,Lx]=Lz+Lx': com(Z,X,Z,X),
         '(3.1) for Lx': id31(X,Y,Z), '(3.1) for Ly': id31(Y,Z,X), '(3.1) for Lz': id31(Z,X,Y), '(3.2)': id32(X,Y,Z)}
for name, op in tests.items():
    order = max(len(w) for c, w in op); bad = sum(1 for m in mono if apply(op, {m: Fr(1)}))
    print('%-16s order <= %d, monomials of degree <= 6: %d, failures: %d' % (name, order, len(mono), bad)); assert bad == 0 and order <= 6
# the test detects a wrong coefficient
w = id31(X,Y,Z); w[5] = (w[5][0]*Fr(9,8), w[5][1]); print('changed coefficient detected:', any(apply(w, {m: Fr(1)}) for m in mono))
# 16 Area^2 is invariant under L_v and homogeneous
A2 = {(1,1,0):2,(0,1,1):2,(1,0,1):2,(2,0,0):-1,(0,2,0):-1,(0,0,2):-1}
print('L_v(Area)=0:', not X(A2), not Y(A2), not Z(A2), '  E(16 Area^2) = 2*16 Area^2:', E(A2) == mul(A2, 2))
