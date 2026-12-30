# Curated by Paata Ivanisvili
# Sanity check (not used in any proof) of Lemmas 6.1 and 6.3 of constructor_B.md, n = 3:
# the corrected saddle function F = f*(1+sum kappa^{-m/2} P_m), f = exp(zeta^2/2), zeta = Z2+i Z1,
# for an operator a^{ij}(z)d_i d_j + b^i(z)d_i + k^2 with a^{ij}(0) = delta_ij; decay of the relative residual as kappa grows.
import random, math
from mpmath import mp, mpf, mpc
mp.dps = 45
I = mpc(0, 1); half = mpf(1)/2
random.seed(5)
# polynomials in (zeta, conj zeta, w=Z3): dict {(p,q,r): coefficient}; they stand for P with the factor f understood
def add(P, Q, c=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0)+c*v
    return {k: v for k, v in R.items() if abs(v) > mpf(10)**(-35)}
def mul(P, Q):
    R = {}
    for (a, b, c), u in P.items():
        for (d, e, f), v in Q.items():
            k = (a+d, b+e, c+f); R[k] = R.get(k, 0)+u*v
    return R
sc = lambda P, c: {k: c*v for k, v in P.items()}
def dz(P):   # d_zeta (P f) / f = (d_zeta + zeta) P
    R = {}
    for (a, b, c), u in P.items():
        if a: R[(a-1, b, c)] = R.get((a-1, b, c), 0)+a*u
        R[(a+1, b, c)] = R.get((a+1, b, c), 0)+u
    return R
def dzb(P): return {(a, b-1, c): b*u for (a, b, c), u in P.items() if b}
def dw(P): return {(a, b, c-1): c*u for (a, b, c), u in P.items() if c}
D = [lambda P: sc(add(dz(P), dzb(P), -1), I), lambda P: add(dz(P), dzb(P)), dw]         # d_{Z1}, d_{Z2}, d_{Z3}
Zc = [{(1, 0, 0): -I*half, (0, 1, 0): I*half}, {(1, 0, 0): half, (0, 1, 0): half}, {(0, 0, 1): mpf(1)}]
G = lambda P: {(a, b, c+2): u/((c+1)*(c+2)) for (a, b, c), u in P.items()}                # right inverse of d_w^2
M_ = lambda P: sc(dzb(dz(P)), 4)
def solve(R):                                                                              # Lemma 6.1
    P, X, j = {}, dict(R), 0
    while X:
        T = X
        for _ in range(j+1): T = G(T)
        P = add(P, T, (-1)**j); X = {k: v for k, v in M_(X).items() if abs(v) > mpf(10)**(-35)}; j += 1
    return P
lap = lambda P: add(add(D[0](D[0](P)), D[1](D[1](P))), D[2](D[2](P)))
ev = lambda P, Z: sum(u*(Z[1]+I*Z[0])**a*(Z[1]-I*Z[0])**b*Z[2]**c for (a, b, c), u in P.items())
# check of Lemma 6.1
R = {(2, 2, 1): 3, (0, 3, 2): -1, (1, 1, 0): 1, (0, 0, 0): 5}
print('Lemma 6.1, error:', max([abs(v) for v in add(lap(solve(R)), R, -1).values()] or [0]))
# coefficients: Taylor coefficients of degree 1..4 (a) and 0..3 (b), random
mon = {0: [()], 1: [(i,) for i in range(3)]}
for d in (2, 3, 4): mon[d] = [m+(i,) for m in mon[d-1] for i in range(m[-1], 3)]
rc = lambda: mpf(random.randint(-300, 300))/1000
a = {d: {(i, j): {m: rc() for m in mon[d]} for i in range(3) for j in range(i, 3)} for d in (1, 2, 3, 4)}
b = {d: {i: {m: rc() for m in mon[d]} for i in range(3)} for d in (0, 1, 2, 3)}
def poly(c):
    P = {}
    for m, u in c.items():
        Q = {(0, 0, 0): u}
        for i in m: Q = mul(Q, Zc[i])
        P = add(P, Q)
    return P
def L(m, P):    # the operator L_m of Lemma 6.3
    R = {}
    if m in a:
        for (i, j), c in a[m].items(): R = add(R, mul(poly(c), D[i](D[j](P))), 1 if i == j else 2)
    if m-1 in b:
        for i, c in b[m-1].items(): R = add(R, mul(poly(c), D[i](P)))
    if m == 2: R = add(R, P, mpf(7)/10)
    return R
Mmax = 4
P = [{(0, 0, 0): mpf(1)}]
for m in range(1, Mmax+1):
    R = {}
    for j in range(1, m+1): R = add(R, L(j, P[m-j]), -1)
    P.append(solve(R)); print('P_%d: %d terms, degree %d' % (m, len(P[m]), max(sum(k) for k in P[m])))
pts = [[mpf(random.uniform(-1, 1)) for _ in range(3)] for _ in range(15)]
for M in (0, 1, 2, 3, 4):
    out = []
    for kap in (mpf(10)**4, mpf(10)**6, mpf(10)**8):
        res = {}
        for m in range(M+1):
            res = add(res, lap(P[m]), kap**(-m*half))
            for j in range(1, 5): res = add(res, L(j, P[m]), kap**(-(m+j)*half))
        out.append(max(abs(ev(res, z)) for z in pts))
    print('M=%d: residual/kappa at kappa=1e4,1e6,1e8:' % M, ['%.2e' % float(o) for o in out], ' observed power of kappa: %.2f, %.2f (predicted %.1f)' % (math.log(float(out[1]/out[0]))/math.log(100), math.log(float(out[2]/out[1]))/math.log(100), -(M+1)/2))
