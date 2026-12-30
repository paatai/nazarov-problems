# Curated by Paata Ivanisvili
# Numerical check (evidence only) of Step 1 in the proof of Proposition 5.7: div_a Z = q, with Z from (5.8) and q from (5.6), at random points of the half-space in R^4,
# for the functions of the data file.  U is the potential (5.2) of a few point masses.  All derivatives are central differences with 80 digits.
import random, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt, log, exp
mp.dps = 80
L = open(sys.argv[1]).read().strip().split('\n'); h = [int(x) for x in L[1].split()]; sref = Fr(h[0], 1000); par = [(Fr(h[1+2*i], 1000), Fr(h[2+2*i], 1000)) for i in range(8)]
sm, hm, nt = [int(x) for x in L[2].split()]; sm, hm = Fr(sm, 10**6), Fr(hm, 10**6); T = [l.split() for l in L[3:]]
R = lambda x: mpf(x.numerator)/x.denominator
random.seed(5); eps = mpf(10)**-20
def run(s, p):
    s1, l, m = [R(a+b*(s-sref)) for a, b in par[:3]]; t = []
    for w in T:
        v = [int(x) for x in w[1:]]; ex = lambda a, b: R(Fr(a, 1000)+Fr(b, 1000)*(s-sref)); t.append((w[0], v[0], ex(v[1], v[2]), ex(v[3], v[4]), ex(v[5], v[6]), v[7], R((Fr(v[8])+Fr(v[9])*(s-sm)/hm)/10**9)))
    S = R(s); n0 = 1-(s1-S)/2; a = s1-3; masses = [((mpf('.3'), mpf('.4'), mpf('-.2')), mpf('1.3')), ((mpf(2), mpf(-1), mpf('.5')), mpf('.7')), ((mpf('-.6'), mpf('.1'), mpf('.9')), mpf('.4'))]
    X = (mpf(1), mpf(0), mpf(0), mpf(0)); nr = lambda v: sqrt(sum(x*x for x in v)); sub = lambda u, v: tuple(x-y for x, y in zip(u, v)); dot = lambda u, v: sum(x*y for x, y in zip(u, v))
    U = lambda q: sum(c*nr(sub(q, z+(mpf(0),)))**(1-s1) for z, c in masses)/(s1-1); c = U(X)
    def geo(q): r, k = nr(sub(q, X)), nr(q); return r, k, log(r), log(k), log((1+k*k)/2)
    def H(q): r, k, lr, lk, lG = geo(q); return sum(x[6]*exp(x[2]*lr+x[3]*lk+x[4]*lG/2) for x in t if x[0] == 'H')
    inv = lambda q: tuple(x/nr(q)**2 for x in q)
    h1 = lambda q: n0*nr(sub(q, X))**(-S-1)+H(q); h0 = lambda q: nr(q)**(l-S-1)*h1(inv(q))
    def F(ty, q):
        r, k, lr, lk, lG = geo(q); P = sub(q, X); out = [mpf(0)]*4
        for x in t:
            if x[0] == ty:
                f = x[6]*exp(x[2]*lr+x[3]*lk+x[4]*lG/2)*(k*k-1)**x[5]; Y = P if x[1] else q
                for i in range(4): out[i] += f*Y[i]
        return out
    sh = lambda q, i, e: tuple(x+(e if j == i else 0) for j, x in enumerate(q)); grad = lambda f, q: [(f(sh(q, i, eps))-f(sh(q, i, -eps)))/(2*eps) for i in range(4)]
    dva = lambda G, q: sum((G(sh(q, i, eps))[i]-G(sh(q, i, -eps))[i])/(2*eps) for i in range(4))+a*G(q)[3]/q[3]
    chi = lambda q: 1/sqrt(1+nr(sub(q, X))**2); W = lambda q: U(q)-c*chi(q)
    def gU(q): return [sum(-k*nr(sub(q, z+(mpf(0),)))**(-1-s1)*(q[i]-(z+(mpf(0),))[i]) for z, k in masses) for i in range(4)]
    def Z(q):
        P = sub(q, X); r = nr(P); g = gU(q); ur = dot(P, g)/r; A, B, C = F('A', q), F('B', q), F('C', q); w = W(q); u = U(q)
        k1 = -r**(-S)*ur+h1(q)*u-h0(q)*c; k2 = r**(-S-1)*dot(g, g)/2-(S+1)*n0*r**(-S-3)*(u-c)**2/2
        return [k1*g[i]+k2*P[i]+w*w*A[i]+2*c*w*B[i]+c*c*C[i] for i in range(4)]
    P = sub(p, X); r = nr(P); g = gU(p); u = U(p); ur = dot(P, g)/r; w = W(p); gW = grad(W, p)
    q = ((S+1)*r**(-S-1)*(ur-n0*(u-c)/r)**2+H(p)*dot(g, g)+u*dot(grad(H, p), g)-c*dot(grad(lambda y: h0(y)-n0*nr(sub(y, X))**(-S-1), p), g)
         +2*w*dot(F('A', p), gW)+dva(lambda y: F('A', y), p)*w*w+2*c*dot(F('B', p), gW)+2*c*dva(lambda y: F('B', y), p)*w+c*c*dva(lambda y: F('C', y), p))
    lap = sum((gU(sh(p, i, eps))[i]-gU(sh(p, i, -eps))[i])/(2*eps) for i in range(4))+a*g[3]/p[3]
    return q, dva(Z, p), lap
for k in range(8):
    s = sm+hm*Fr(random.randint(-1000, 1000), 1000); p = tuple(mpf(random.uniform(-2, 2)) for _ in range(3))+(mpf(random.uniform(.05, 1.5)),)
    q, d, lap = run(s, p); print('s = %.5f  q = %s  relative difference %s  div_a grad U = %s' % (float(s), mp.nstr(q, 10), mp.nstr(abs(q-d)/abs(q), 3), mp.nstr(lap, 3)))
