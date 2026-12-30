# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, Proposition "fourth": ||kappa_4||^2 < 28.223 n for isotropic even log-concave laws.
#  (1) scalar inequality .48 + 1.60967 t - x^2 t^2 + sum lambda Q_{w,k+a,c}(x) >= 0 (x>0, t=x-1), w=x[(x-b)_+ + a], printed 4x5 table: exact, by root counting
#  (2) the moment problem: own dual certificate (rational multipliers in part2_stein_cert.json, verified exactly): J <= bound, 72 J < 28.223
# Usage: python3 part2_stein.py        needs only python-flint.  (Only if part2_stein_cert.json is missing: the multipliers are searched again in floating point; this needs numpy, cvxpy and clarabel.)
import os, json
from flint import fmpq, fmpq_poly, fmpq_mat, fmpz_poly, arb, ctx
Q = fmpq; ctx.prec = 200
def P(*c): return fmpq_poly(list(c))
X = P(0, 1); T = P(-1, 1)
rows = [(3020,60,50,70,35),(22924,80,50,70,20),(11917,80,50,85,20),(5800,100,50,85,10)]
def comp(l, r):
    """numerator N and denominator D (positive) of the expression on the interval (l,r) (r=None: infinity)"""
    num = P(Q(48,100)) + P(Q(160967,100000))*T - X*X*T*T; terms = []
    mid = (l+r)/2 if r is not None else l+1
    for lam, b, a, c, k in rows:
        lam = Q(lam, 10**4); b, a, c, k = Q(b,100), Q(a,100), Q(c,100), Q(k,100)
        above = mid > b
        if above: H = (X-P(b))**2*P(Q(1,2)) - P((1-b)**2/2) + P(a)*T
        else: H = P(-(1-b)**2/2) + P(a)*T
        # F = int_0^x u^2((u-b)_+ + a)^2 du
        if above:
            f = X*X*(X-P(b)+P(a))**2; Fi = f.integral(); F0 = (X*X*P(a*a)).integral(); F = Fi - P(Fi(b)) + P(F0(b))
        else: F = (X*X*P(a*a)).integral()
        K = k + a; terms.append((lam, H, H-P(K)*T, P(1)+P(c)*T, F))
    den = X
    for _, _, _, W, _ in terms: den = den*W
    N = num*den
    for i, (lam, H, G, W, F) in enumerate(terms):
        others = P(1)
        for j, t in enumerate(terms):
            if j != i: others = others*t[3]
        N = N + P(lam)*(P(2)*H*H*den - P(2)*G*G*others*X - F*others*W)
    return N, den
def sturm_roots(p, l, r):
    """number of distinct real roots of p in (l,r] (r=None: +infinity), by a Sturm chain over Q"""
    if p.degree() < 1: return 0
    g = p.gcd(p.derivative()); p = p // g if g.degree() > 0 else p
    ch = [p, p.derivative()]
    while ch[-1].degree() > 0:
        ch.append(-(ch[-2] % ch[-1]))
    def sg(q, x):
        if x is None: v = q[q.degree()]
        else: v = q(x)
        return (v > 0) - (v < 0)
    def var(x):
        s = [sg(q, x) for q in ch]; s = [t for t in s if t]; return sum(1 for a, b in zip(s, s[1:]) if a != b)
    return var(l) - var(r)
print('(1) scalar inequality')
for l, r in [(Q(0),Q(6,10)),(Q(6,10),Q(8,10)),(Q(8,10),Q(1)),(Q(1),None)]:
    N, D = comp(l, r); g = N.gcd(D)
    if g.degree() > 0: N = N//g; D = D//g
    vl, dl = N(l), D(l); n1 = sturm_roots(N, l, r)
    # value at the right end
    print('  interval (%s,%s): degree %d, value at left end %s, roots in (l,r]: %d, denominator roots: %d' % (l, r, N.degree(), float(vl.p)/float(vl.q), n1, sturm_roots(D, l, r)))
    lo = vl > 0 and dl > 0
    if not lo:   # allow l=0 with a cancelled factor
        print('   left value not positive?', vl, dl)
    assert n1 == 0 and lo and sturm_roots(D, l, r) == 0
# ---- (2) moment problem. unknowns: V m W S3 T3 U Z3 D m31 J F B4 z2
names = ['V','m','W','S3','T3','U','Z3','D','m31','J','F','B4','z2']; ix = {s: i for i, s in enumerate(names)}; nv = len(names)
def L(const=0, **kw): v = [Q(0)]*(nv+1); v[0] = Q(const) if not isinstance(const, fmpq) else const; \
    [v.__setitem__(1+ix[s], (q if isinstance(q, fmpq) else Q(q))) for s, q in kw.items()]; return v
mom = {(0,0): L(1), (1,0): L(0), (0,1): L(0), (2,0): L(V=1), (1,1): L(m=1), (0,2): L(W=1), (3,0): L(S3=1), (2,1): L(T3=1), (1,2): L(U=1), (0,3): L(Z3=1),
       (4,0): L(D=1), (3,1): L(m31=1), (2,2): L(J=1), (1,3): L(F=1), (0,4): L(B4=1)}
bas = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
H = [[mom[(p[0]+q[0], p[1]+q[1])] for q in bas] for p in bas]
AA = [[L(Q(1,3), V=Q(1,3)-2), L(V=1, m=-3)],[L(V=1, m=-3), L(m=1, W=-3)]]
BB = [[L(z2=1), L(m=1)],[L(m=1), L(1)]]
CC = [[L(m=1, W=-3), L(U=1, Z3=-3)],[L(U=1, Z3=-3), L(F=Q(4,3), B4=Q(-10,3), z2=Q(2,9))]]
def Rl(l): return L(Q(1,5)+Q(l,2)+Q(l*l,3), V=Q(6,5)+Q(3*l,2)+Q(l*l,3)-2*(1+l)**2, S3=Q(4,5)+Q(l,2)-2*(1+l), D=Q(1,5))
lin = [L(Q(48,100), D=-1, S3=-2, V=-1), Rl(1), Rl(2)]
mats = [H, AA, BB, CC]
k, c = Q(23,100), Q(6,100)
g = 2*k*c/(k+2*(1+k)*c); gp = 2*k*k/(k+2*(1+k)*c)**2
J = L(Q(16,3)*c*c*gp, V=1, m=2-Q(16,3)*(g+c*gp), W=1, T3=2, U=2, J=1+k, z2=-(1+k))
CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part2_stein_cert.json')
def search():
    """multipliers by floating point semidefinite programming, rounded to rationals: matrices R (the multiplier is R R^T, exactly positive semidefinite) and numbers y >= 0"""
    import numpy as np, cvxpy as cp
    x = cp.Variable(nv); f = lambda v: float(v.p)/float(v.q)
    ev = lambda v: f(v[0]) + sum(f(v[1+i])*x[i] for i in range(nv) if v[1+i] != 0)
    cons = []
    for M in mats:
        n = len(M); S = cp.Variable((n, n), PSD=True)
        cons.append([S[i, j] == ev(M[i][j]) for i in range(n) for j in range(i, n)])
    lc = [ev(v) >= 0 for v in lin]
    prob = cp.Problem(cp.Maximize(ev(J)), sum(cons, []) + lc); prob.solve(solver=cp.CLARABEL)
    print('    numerical optimum J* =', prob.value, ' 72 J* =', 72*prob.value, ' (printed 28.223)'); d = 10**10; Rs = []
    for M, cs in zip(mats, cons):
        n = len(M); Y = np.zeros((n, n)); t = 0
        for i in range(n):
            for j in range(i, n):
                v = float(cs[t].dual_value); t += 1
                if i == j: Y[i, i] = v
                else: Y[i, j] = Y[j, i] = v/2
        if np.trace(Y) < 0: Y = -Y
        w, U = np.linalg.eigh(Y); Rf = U*np.sqrt(np.maximum(w, 1e-9)); Rs.append([['%d/%d' % (round(Rf[i, j]*d), d) for j in range(n)] for i in range(n)])
    json.dump({'curated': 'Curated by Paata Ivanisvili', 'R': Rs, 'y': ['%d/%d' % (round(max(float(q.dual_value), 0)*d), d) for q in lc]}, open(CERT, 'w'))
if not os.path.exists(CERT): search()
rd = lambda z: Q(*[int(t) for t in z.split('/')]); cert = json.load(open(CERT)); Ys = []
for M, R_ in zip(mats, cert['R']):
    n = len(M); R = [[rd(z) for z in row] for row in R_]; assert len(R) == n and all(len(row) == len(R[0]) for row in R)
    Ys.append([[sum((R[i][l]*R[j][l] for l in range(len(R[0]))), Q(0)) for j in range(n)] for i in range(n)])   # exactly R R^T >= 0
ys = [rd(z) for z in cert['y']]; assert len(cert['R']) == len(mats) and len(ys) == len(lin) and all(y >= 0 for y in ys)
print('(2) moment problem: %d matrix multipliers, %d numbers' % (len(Ys), len(ys)))
tot = list(J)
for M, Y in zip(mats, Ys):
    n = len(M)
    for i in range(n):
        for j in range(n): tot = [a + Y[i][j]*b for a, b in zip(tot, M[i][j])]
for v, y in zip(lin, ys): tot = [a + y*b for a, b in zip(tot, v)]
bound = tot[0] + sum((abs(v) if v >= 0 else -v for v in tot[1:]), Q(0))
print('    certified (exact rationals, all |unknown|<=1): J <=', arb(bound), ' 72 J <=', arb(72*bound), ' printed 72*%s' % arb(Q(12280503740131517070967, 31329000000000000000000)))
assert 72*bound < Q(28223, 1000)
print('ALL OK')
