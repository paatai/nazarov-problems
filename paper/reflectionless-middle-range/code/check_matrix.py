# Curated by Paata Ivanisvili
# (a) Exact: the conditions (4.1), (4.4), (4.5), (5.5) of the paper for all s in the interval (rational arithmetic; this is the program mentioned in Section 6.1).
# (b) Evidence only, not a proof: the matrix M(p;s) is computed directly from formula (5.12) with 60 digits, at random points p and random s in the interval.
# Usage: python3 check_matrix.py <data file> <points per region> <seed>          (needs mpmath)
import random, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf, matrix, eigsy, sqrt, log, exp, cos, sin, pi
mp.dps = 60
L = open(sys.argv[1]).read().strip().split('\n'); npt = int(sys.argv[2]); random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
h = [int(x) for x in L[1].split()]; sref = Fr(h[0], 1000); par = [(Fr(h[1+2*i], 1000), Fr(h[2+2*i], 1000)) for i in range(8)]
sm, hm, nt = [int(x) for x in L[2].split()]; sm, hm = Fr(sm, 10**6), Fr(hm, 10**6); T = [l.split() for l in L[3:]]; assert len(T) == nt
R = lambda x: mpf(x.numerator)/x.denominator
def data(s):                                             # parameters and terms at the exact rational s
    ex = lambda a, b: a+b*(s-sref)
    p = [ex(*q) for q in par]
    t = [(w[0], int(w[1]), ex(Fr(int(w[2]), 1000), Fr(int(w[3]), 1000)), ex(Fr(int(w[4]), 1000), Fr(int(w[5]), 1000)), ex(Fr(int(w[6]), 1000), Fr(int(w[7]), 1000)), int(w[8]),
          (Fr(int(w[9]))+Fr(int(w[10]))*(s-sm)/hm)/10**9) for w in T]
    return p, t
def conditions(s):
    """conditions (4.1), (4.4), (4.5) and (5.5), exact"""
    (s1, l, m, i0, j0, eta, eta1, eta2), t = data(s); A = s+s1+2*l; jd = s+1-l-m
    assert 2 < s1 < 4-s and l > 0 and 3*s < A < 2+2*s and 0 <= j0 < 1 and 0 <= jd < s1 and max(j0, jd) < l+s1-s and l+s1 > s+1
    for ty, q, a, j, g, k, c in t:
        x, z, inf = a+k+(q if ty != 'H' else 0), (j if (q or ty == 'H') else j+1), a+j+g+2*k+(1 if ty != 'H' else 0)      # orders at the pole, at 0, at infinity
        if ty == 'H': assert x >= -s-1 and a+1 >= -s and z >= -j0 and inf <= -m and k == 0
        else: e = {'A': 2, 'B': 1, 'C': 0}[ty]; assert x+e > -s1 and z > -s1 and inf-e < -s1
def M(p1, p2, s, st):
    (s1, l, m, i0, j0, eta, eta1, eta2), t = st; s_, s1, l = R(s), R(s1), R(l); n0 = 1-(s1-s_)/2; N = s1+1
    P = (p1-1, p2); p = (p1, p2); r2 = P[0]**2+P[1]**2; q2 = p1*p1+p2*p2; r = sqrt(r2); lr, lq, lG = log(r2)/2, log(q2)/2, log((1+q2)/2)
    def f(a, j, g, k):
        v = exp(a*lr+j*lq+g*lG/2); w = q2-1; d = [v*(a*P[i]/r2+j*p[i]/q2+g*p[i]/(1+q2)) for i in (0, 1)]
        return (v, d) if k == 0 else (v*w**k, [d[i]*w**k+v*k*w**(k-1)*2*p[i] for i in (0, 1)])
    H = mpf(0); dH = [mpf(0)]*2; dh = [mpf(0)]*2; V = {x: [mpf(0)]*3 for x in 'ABC'}
    for i in (0, 1): dh[i] = n0*(f(-s_-1, l, 0, 0)[1][i]-f(-s_-1, 0, 0, 0)[1][i])          # gradient of h_0-n_0 rho^{-s-1}, first part
    for ty, q, a, j, g, k, c in t:
        a, j, g, c = R(a), R(j), R(g), R(c); v, d = f(a, j, g, k)
        if ty == 'H':
            H += c*v; e = f(a, l-s_-1-a-j-g, g, 0)[1]
            for i in (0, 1): dH[i] += c*d[i]; dh[i] += c*e[i]
        else:
            X = P if q else p
            for i in (0, 1): V[ty][i] += c*v*X[i]
            V[ty][2] += c*(N*v+X[0]*d[0]+X[1]*d[1])
    chi = 1/sqrt(1+r2); dc = [-P[i]*chi**3 for i in (0, 1)]; beta = (P[0]*dc[0]+P[1]*dc[1])/r+n0*(1-chi)/r; dot = lambda x, y: x[0]*y[0]+x[1]*y[1]
    def q(g1, g2, W, c):                                  # formula (5.12)
        G = (g1, g2); D = dot(P, G)/r-n0*W/r; Gc = (g1+c*dc[0], g2+c*dc[1])
        return ((s_+1)*r**(-s_-1)*(D+c*beta)**2+H*dot(Gc, Gc)+(W+c*chi)*dot(dH, Gc)-c*dot(dh, Gc)+2*W*dot(V['A'], G)+V['A'][2]*W*W+2*c*dot(V['B'], G)+2*c*V['B'][2]*W+c*c*V['C'][2])
    e = [[mpf(int(i == j)) for j in range(4)] for i in range(4)]; d = [q(*x) for x in e]
    return matrix(4, 4) if False else [[(q(*[x+y for x, y in zip(e[i], e[j])])-d[i]-d[j])/2 for j in range(4)] for i in range(4)], H
def scaled(reg, u, v, s, st):
    (s1, l, m, i0, j0, eta, eta1, eta2), t = st; jd = s+1-l-m; z = exp(mpf(u)); v = mpf(v)
    if reg == 0: p, z_ = (1+z*cos(v), z*sin(v)), z; sg = [-s-1, -i0, -s-3+eta, -s-1-eta1]
    elif reg == 1: p, z_ = (z*cos(v), z*sin(v)), z; sg = [-j0, -j0, -j0-2, -2*jd-2+j0]
    elif reg == 2: p, z_ = (cos(v)/z, sin(v)/z), z; sg = [m, m, m+2, s1+1+eta2]
    else: p, z_ = (mpf(u), v), mpf(1); sg = [0]*4; v = mpf(0)
    X, H = M(p[0], p[1], s, st); n0 = 1-(R(s1)-R(s))/2; G = [[cos(v), -sin(v), 0, 0], [sin(v), cos(v), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    if reg == 0: G[0][2] = cos(v)*n0/z; G[1][2] = sin(v)*n0/z                              # variable D in place of the radial derivative
    sc = [z_**(-R(Fr(x))/2) for x in sg]
    Y = matrix(4, 4)
    for i in range(4):
        for j in range(4): Y[i, j] = sum(G[k][i]*X[k][n]*G[n][j] for k in range(4) for n in range(4))*sc[i]*sc[j]
    return min(eigsy(Y, eigvals_only=True)), H*sc[1]**2
for s in (sm-hm, sm, sm+hm): conditions(s)                 # the exponents are affine functions of s, so the end points are sufficient
print('conditions (4.1), (4.4), (4.5), (5.5): hold for all s in [%s, %s]' % (float(sm-hm), float(sm+hm)))
for reg, name in enumerate(('pole', 'origin', 'infinity', 'middle')):
    best = (9, None); hb = 9
    for _ in range(npt):
        s = sm+hm*Fr(random.randint(-1000, 1000), 1000)
        if reg < 3: u, v = (random.uniform(-60, -1) if random.random() < .4 else random.uniform(-5, -.99)), random.uniform(0, 3.14159265)
        else: u, v = random.uniform(-2.7, 2.7), random.uniform(0, 2.7)
        ev, H = scaled(reg, u, v, s, data(s)); hb = min(hb, H)
        if ev < best[0]: best = (ev, (u, v, float(s)))
    print('%-9s smallest eigenvalue %.3e at %s; smallest H (scaled) %.3e' % (name, float(best[0]), best[1], float(hb)))
