"""Independent exact verification of Proposition 5.1 (order 15 -> order 14).
Input: only the numbers beta(u,v) of the form (the W_k are recomputed here).  Exact rational arithmetic (python-flint).
Positivity on [0,oo): Bernstein subdivision (no Sturm sequences).  Range x >= 160: discriminant in e (no multiplier)."""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, factorial
from flint import fmpq, fmpq_poly, fmpz_mat, fmpq_mat, fmpq_mpoly_ctx, Ordering
t0 = time.time()
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_A5', 'form15.json')
data = json.load(open(path)); H, K, s0 = 8, 3, 15
beta = {tuple(map(int, k.split(','))): Fr(v) for k, v in data['beta'].items()}
assert all(u > v for u, v in beta)
print('number of coefficients', len(beta), ' max u+v =', max(u+v for u, v in beta), ' min v =', min(v for u, v in beta))

# ---------- Laurent polynomials in P,Q,R as dictionaries
def add(D, m, c):
    x = D.get(m, 0)+c
    if x: D[m] = x
    else: D.pop(m, None)
L = {}
for (u, v), b in beta.items():
    add(L, (u-H, v-H, 1-u-v), b); add(L, (v-H, u-H, 1-u-v), -b)
def V(F):                               # P d_P - Q d_Q + (P-Q) d_R
    G = {}
    for (a, b, c), x in F.items():
        add(G, (a, b, c), (a-b)*x); add(G, (a+1, b, c-1), c*x); add(G, (a, b+1, c-1), -c*x)
    return G
B = V(L)
S = {}
for (a, b, c), x in B.items():          # B(P,Q,R)+B(P,R,Q)+B(Q,R,P)
    add(S, (a, b, c), x); add(S, (a, c, b), x); add(S, (c, a, b), x)
def pterm(i, j, k):                     # (X_i+X_j-X_k)(X_i X_j)^{-H}/2
    out = []
    for w, sg in ((i, 1), (j, 1), (k, -1)):
        m = [0, 0, 0]; m[i] -= H; m[j] -= H; m[w] += 1; out.append((tuple(m), Fr(sg, 2)))
    return out
T = {}
for tr in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
    for m, c in pterm(*tr): add(T, m, c)
ratio = {S[m]/T[m] for m in T if m in S}
assert set(S) == set(T) and len(ratio) == 1
print('(K1)  vertex sum = c_B p_15,  c_B =', ratio.pop())
assert all(sum(m) == -s0 for m in B) and all(B.get((b, a, c)) == x for (a, b, c), x in B.items())
print('      B = VL is symmetric in P,Q and homogeneous of degree -15; number of monomials', len(B))

# ---------- (K2): find W_k by linear algebra.  N = L (PQ)^{H+K} R^{H-1+K}/(P-Q) = sum_k D^k (PQR)^{K-k} W_k
ctx = fmpq_mpoly_ctx.get(('P', 'Q', 'R'), Ordering.lex); P, Q, R = ctx.gens()
def topoly(F, sh):
    return ctx.from_dict({tuple(m[i]+sh[i] for i in range(3)): fmpq(c.numerator, c.denominator) for m, c in F.items()})
num = topoly(L, (H+K, H+K, H-1+K)); N, rem = divmod(num, P-Q); assert rem == 0
D = P**2+Q**2+R**2-2*P*Q-2*Q*R-2*R*P
unk = []                                # symmetric monomials of degree H-1+k; the condition W_k(1,0,1)=0 is one equation
cols = []
for k in range(K+1):
    deg = H-1+k
    for a in range(deg+1):
        for b in range(a+1):
            c = deg-a-b
            if c < 0: continue
            w = P**a*Q**b*R**c + (P**b*Q**a*R**c if a != b else 0)
            unk.append((k, a, b, c)); cols.append(D**k*(P*Q*R)**(K-k)*w)
mons = sorted(set(m for f in cols for m in f.monoms()) | set(N.monoms())); idx = {tuple(m): i for i, m in enumerate(mons)}
A = fmpq_mat(len(mons)+K+1, len(cols)+1)
for j, f in enumerate(cols+[N]):
    for m, c in f.terms(): A[idx[tuple(m)], j] = c
for j, (k, a, b, c) in enumerate(unk):
    if b == 0: A[len(mons)+k, j] = 1    # value of the symmetrised monomial at (1,0,1): 1 if one of the exponents a,b is 0
rr, rank = A.rref()
piv = []; r = 0
for i in range(rank):
    j = next(j for j in range(len(cols)+1) if rr[i, j] != 0); piv.append(j)
assert len(cols) not in piv, '(K2) has no solution'
W = [0*P for _ in range(K+1)]
for i, j in enumerate(piv):
    k, a, b, c = unk[j]; x = rr[i, len(cols)]
    W[k] = W[k]+x*(P**a*Q**b*R**c + (P**b*Q**a*R**c if a != b else 0))
assert sum((D**k*(P*Q*R)**(K-k)*W[k] for k in range(K+1)), 0*P) == N
for k in range(K+1):
    assert W[k](fmpq(1), fmpq(0), fmpq(1)) == 0 and W[k].compose(Q, P, R, ctx=ctx) == W[k] and all(sum(m) == H-1+k for m in W[k].monoms())
print('(K2)  own solution W_0..W_3 found (symmetric, degree 7+k, W_k(1,0,1)=0), identity checked')

# ---------- Pi(x,e) from the Gamma products: prod_{j=v}^{u-1}(x+j+i eta) = A + i eta B
c2 = fmpq_mpoly_ctx.get(('x', 'e'), Ordering.lex); x, e = c2.gens(); one = x**0
Pi = 0*x
for (u, v), b in beta.items():
    if u+v < 2: continue
    Re, Im = one, 0*x
    for j in range(v, u): Re, Im = Re*(x+j)-e*Im, Re+Im*(x+j)
    f = Im
    for j in range(-K, v): f = f*((x+j)**2+e)
    q = Fr(b)*factorial(H-2)/factorial(u+v-2)
    Pi = Pi+fmpq(q.numerator, q.denominator)*f
print('Pi: %d terms, degree %d in x, %d in e' % (len(Pi.monoms()), Pi.degrees()[0], Pi.degrees()[1]))
coef = {tuple(map(int, m)): c for m, c in Pi.terms()}
def Pi_at(xv):                          # polynomial in e
    out = [fmpq(0)]*9
    for (i, j), c in coef.items(): out[j] += c*xv**i
    return fmpq_poly(out)
def Dfac(xv): return [(xv+r)**2 for r in range(-K, H)]      # D = prod (a^2+e)

# ---------- positivity on [0,oo) by Bernstein coefficients
def bern(p):                            # Bernstein coefficients on [0,1]
    n = p.degree(); a = [p[i] for i in range(n+1)]
    return [sum((a[i]*comb(k, i)/fmpq(comb(n, i)) for i in range(k+1)), fmpq(0)) for k in range(n+1)]
def pos01(b, depth=0):
    if min(b) > 0: return depth
    if b[0] <= 0 or b[-1] <= 0 or depth > 60: return None
    n = len(b); lo, hi, cur = [], [], b
    while cur:
        lo.append(cur[0]); hi.append(cur[-1]); cur = [(cur[i]+cur[i+1])/2 for i in range(len(cur)-1)]
    r1 = pos01(lo, depth+1); r2 = pos01(hi[::-1], depth+1)
    return None if r1 is None or r2 is None else max(r1, r2)
def positive(p):                        # p > 0 on [0,oo)
    q = fmpq_poly([p[p.degree()-i] for i in range(p.degree()+1)])
    a, b = pos01(bern(p)), pos01(bern(q))
    return None if a is None or b is None else max(a, b)

# (i)
print('(i)   n: degree of the numerator of P_n, subdivision depth')
half = fmpq(1, 2)
for n in range(13):
    xn = fmpq(n-1, 2); I = [i for i in range(40) if xn+i <= 12]
    facs = {}
    for i in I:
        loc = {}
        for a in Dfac(xn+i): loc[a] = loc.get(a, 0)+1
        for a, m in loc.items(): facs[a] = max(facs.get(a, 0), m)
    E = fmpq_poly([0, 1]); num = fmpq_poly([0]); w = fmpq(1)
    for i in I:
        rest = dict(facs)
        for a in Dfac(xn+i): rest[a] -= 1
        t = Pi_at(xn+i)*w
        for a, m in rest.items(): t = t*(E+a)**m
        num += t; w = w*(half+i)/(i+1)
    d = positive(num); neg = [str(xn+i) for i in I if positive(Pi_at(xn+i)) is None]
    assert d is not None and num[0] > 0
    print('      n=%2d: %2d, %d ; double factors: %s ; Pi(x,.) takes values <= 0 for x in %s' % (n, num.degree(), d, any(m > 1 for m in facs.values()), neg))
# (ii)
dm = 0; mn = 1
for n in range(13, 322):
    p = Pi_at(fmpq(n-1, 2)); d = positive(p); assert d is not None, n; dm = max(dm, d)
print('(ii)  Pi(x_n,e) > 0 for n = 13..321 and e >= 0; largest subdivision depth', dm)
# (iii) by the discriminant
coefx = [fmpq_poly([coef.get((i, j), fmpq(0)) for i in range(14)]) for j in range(9)]   # coefficient of e^j as polynomial in x
def nopos(p, x0):                       # no zero of p in [x0,oo): all coefficients of p(x0+X) of one sign, or Bernstein
    q = p(fmpq_poly([x0, 1])); s = 1 if q[q.degree()] > 0 else -1; q = q*s
    if all(q[i] >= 0 for i in range(q.degree()+1)) and q[0] > 0: return True, s, 'all coefficients of one sign'
    d = positive(q); return d is not None, s, 'Bernstein depth %s' % d
def disc_at(xv):                        # resultant of p and p' (p of degree 8) as an exact determinant
    p = [c(xv) for c in coefx]; n = 8; dp = [i*p[i] for i in range(1, 9)]
    M = fmpq_mat(15, 15)
    for r in range(7):
        for i in range(9): M[r, r+i] = p[8-i]
    for r in range(8):
        for i in range(8): M[7+r, r+i] = dp[7-i]
    return M.det()
degb = 15*13+1; xs = [fmpq(i) for i in range(1, degb+2)]
# Newton interpolation
c = [disc_at(t) for t in xs]
for j in range(1, len(xs)):
    for i in range(len(xs)-1, j-1, -1): c[i] = (c[i]-c[i-1])/(xs[i]-xs[i-j])
disc = fmpq_poly([c[-1]])
for i in range(len(xs)-2, -1, -1): disc = disc*fmpq_poly([-xs[i], 1])+c[i]
assert disc(fmpq(977, 3)) == disc_at(fmpq(977, 3)) and disc.degree() < degb
print('(iii) discriminant in e: polynomial in x of degree', disc.degree())
for x0 in (160,):
    X0 = fmpq(x0)
    r0, r8, rd = nopos(coefx[0], X0), nopos(coefx[8], X0), nopos(disc, X0)
    print('      on [%d,oo): constant term %s; leading coefficient %s; discriminant %s; at x=%d Pi > 0 for e >= 0: %s' % (x0, r0, r8, rd, x0, positive(Pi_at(X0)) is not None))
    assert r0[0] and r0[1] == 1 and r8[0] and r8[1] == 1 and rd[0] and positive(Pi_at(X0)) is not None
print('=> Pi(x,e) > 0 for all real x >= 160, e >= 0.   Time %.1f s' % (time.time()-t0))
