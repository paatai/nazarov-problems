# Curated by Paata Ivanisvili
"""Independent check of section_R26.tex (dimension 26) by the second paper auditor.  The program r26.py is not used.
The integrals over the rectangle are computed by Gauss quadrature with 60 digits and turned into rational numbers; the formulas of the text are typed in below."""
import sympy as sp, mpmath as mp
from sympy import Rational as R
from math import comb
mp.mp.dps = 60
def ok(name, c):
    print(('ok    ' if c else 'FAIL  ')+name); assert c

# Gauss-Legendre nodes on [0,1]
n = 64
def gauss(n):
    xs, ws = [], []
    for i in range(1, n+1):
        x = mp.cos(mp.pi*(i-mp.mpf(1)/4)/(n+mp.mpf(1)/2))
        for _ in range(100):
            p0, p1 = mp.mpf(1), x
            for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1); dx = p1/dp; x -= dx
            if abs(dx) < mp.mpf(10)**(-58): break
        xs.append((x+1)/2); ws.append(1/((1-x*x)*dp*dp))
    return xs, ws
X, WW = gauss(n)
def quad(b1, b2, i, j, e):          # integral of W^3 (alpha-beta)^i (alpha beta)^j (alpha+beta)^(-e)
    b1, b2 = mp.mpf(b1.p)/b1.q, mp.mpf(b2.p)/b2.q; tot = mp.mpf(0)
    for s, ws in zip(X, WW):
        for ta, wt in zip(X, WW):
            for al, be in ((b1*s, b2*s*ta), (b1*s*ta, b2*s)):
                w = al*be*(b1-al)*(b2-be)*(b1+be)*(b2+al)
                tot += ws*wt*b1*b2*s*w**3*(al-be)**i*(al*be)**j/(al+be)**e
    return tot
x1, x2, S, c, t, z, et, tau, r, y, v = sp.symbols('x1 x2 S c t z eta tau r y v', real=True)
DEN = 2116800
pts = [R(1), R(2), R(1, 2), R(3), R(1, 3), R(3, 2), R(2, 3), R(5, 2)]
def poly(i, j, l):                   # the integral divided by (b1 b2)^7 as a homogeneous polynomial of degree D
    D = 6+i+2*j-2*l; m = D+1
    val = [quad(b, R(1), i, j, 2*l)/mp.mpf(b.p)**7*mp.mpf(b.q)**7 for b in pts[:m+1]]
    A = mp.matrix(m, m)
    for a in range(m):
        for k in range(m): A[a, k] = (mp.mpf(pts[a].p)/pts[a].q)**k
    sol = mp.lu_solve(A, mp.matrix(val[:m])); co = []
    for k in range(m):
        q = sol[k]*DEN; assert abs(q-mp.nint(q)) < mp.mpf(10)**(-30), (i, j, l, k, q); co.append(R(int(mp.nint(q)), DEN))
    b = mp.mpf(pts[m].p)/pts[m].q; assert abs(sum(mp.mpf(co[k].p)/co[k].q*b**k for k in range(m))-val[m]) < mp.mpf(10)**(-30)
    return sum(co[k]*x1**k*x2**(D-k) for k in range(m))
I = {(i, j, l): poly(i, j, l) for l in range(4) for i in range(l+1) for j in range(l+1-i)}
print('integrals over the rectangle:', len(I), 'polynomials found by quadrature, one more point checked for each')
ok('integral of W^3 (alpha+beta)^(-6) is (b1 b2)^7/560', I[(0, 0, 3)] == R(1, 560))

# the polynomial part of a(eps,t), in units U = 5k/32768:  C_1 = 184800*(35/32)*8*16*sqrt2, (b1+b2)^7 = 2^(7/2) cos^7
C = R(184800*35*8*16, 32)/8*R(32768, 5)
sub = {x1: (c-sp.sqrt(3)*S)/sp.sqrt(2), x2: (c+sp.sqrt(3)*S)/sp.sqrt(2)}; l0 = sp.sqrt(R(3, 2))*et; T = t+2*et*S
main = 0
for l in range(4):
    El = 0
    for i in range(l+1):
        for j in range(l+1-i):
            k = l-i-j; mult = sp.factorial(l)/(sp.factorial(i)*sp.factorial(j)*sp.factorial(k))
            El += mult*T**(2*k+i)*(2*l0)**i*(-4*l0**2)**j*sp.expand(I[(i, j, l)].subs(sub, simultaneous=True))
    main += (-1)**l*comb(3, l)*(z/2)**(12-l)/(12-l)*sp.expand(El)
main = sp.expand(C*main); red = 0
for (k,), co in sp.Poly(main, c).terms():
    assert k % 2 == 0; red += co*(1-S**2)**(k//2)
red = sp.expand(red); cos7 = sum(sp.binomial(R(-7, 2), k)*(-1)**k*S**(2*k) for k in range(5))
C8 = R(184800*35*8*16, 32)*R(32768, 5)/8*2/2293760     # sqrt2 * 2 / 2^(7/2) = 1/4, that is 2/8
ok('coefficient 18480 of the term with z^8', C8 == 18480)
G = sp.expand(sp.expand((red-red.subs(t, 0)).subs(t, tau*S))*cos7)
psi = {k: G.coeff(S, 2*k) for k in range(1, 5)}; ok('no odd powers of S', all(G.coeff(S, k) == 0 for k in (1, 3, 5, 7)))
psi[4] = sp.expand(psi[4]+18480*z**8*((tau+2*et)**8-(2*et)**8))
# the formulas of the text
Sd = 421*z**11+R(11286, 5)*z**10*et**2+3168*z**9*et**4; Id = et*(386*z**11+R(8712, 5)*z**10*et**2+2112*z**9*et**4)
tx = {1: -Sd*tau**2-Id*tau,
 2: R(9, 2)*z**11*(34*et*tau-35*tau**2)+R(33, 5)*z**10*(1892*et**3*tau+1995*et**2*tau**2+1280*et*tau**3+364*tau**4)+176*z**9*(86*et**5*tau+105*et**4*tau**2+80*et**3*tau**3+28*et**2*tau**4),
 3: R(105, 8)*z**11*(50*et*tau+13*tau**2)+R(33, 4)*z**10*(1204*et**3*tau+1407*et**2*tau**2+1024*et*tau**3+392*tau**4)-R(44, 3)*z**9*(33390*et**5*tau+48405*et**4*tau**2+38240*et**3*tau**3+17640*et**2*tau**4+4704*et*tau**5+560*tau**6),
 4: R(35, 16)*z**11*(358*et*tau+167*tau**2)-R(231, 8)*z**10*(820*et**3*tau+759*et**2*tau**2+256*et*tau**3-28*tau**4)-R(154, 3)*z**9*(34770*et**5*tau+50115*et**4*tau**2+39440*et**3*tau**3+18060*et**2*tau**4+4704*et*tau**5+560*tau**6)+18480*z**8*((tau+2*et)**8-(2*et)**8)}
for k in range(1, 5): ok('psi_%d' % k, sp.expand(psi[k]-tx[k]) == 0)

# the unit ball: z = 1-4 eta^2 on (-1/2,1/2), a(eps,t) = const (1-t^2)^(25/2)
def ball(e): return sum(co*sp.integrate(sp.expand((1-4*et**2)**a*et**b), (et, -R(1, 2), R(1, 2))) for (a, b), co in sp.Poly(sp.expand(e), z, et).terms())
B = {k: sp.expand(ball(tx[k])) for k in tx}; k0 = -B[1].coeff(tau, 2)/R(25, 2)
ok('unit ball: psi_k(tau) = const*binom(25/2,k)(-1)^k tau^(2k), k = 1,...,4', all(sp.expand(B[k]-k0*sp.binomial(R(25, 2), k)*(-1)**k*tau**(2*k)) == 0 for k in B))

# the numbers L_k
s2 = sp.symbols('s2'); g = [R(1), -8, 16, -R(64, 5), R(128, 35)]
cf = [sp.binomial(R(7, 2), 4-k)*(-1)**(4-k) for k in range(5)]; ok('values of l_8 on F^(2k)', [q/cf[0] for q in cf] == g)
f = sp.expand(s2*(3-4*s2)**2)         # F^2 as a function of S^2; invert the matrix of the powers of F^2
Mx = sp.Matrix(4, 4, lambda a, b: sp.expand(f**(b+1)).coeff(s2, a+1)); Lk = -(sp.Matrix([g[1:]])*Mx.inv())
L = {1: R(1118104, 2066715), 2: -R(27952, 229635), 3: R(3008, 229635), 4: -R(128, 229635)}; ok('L_1,...,L_4', all(Lk[k-1] == L[k] for k in L))

# H
H = sp.expand(sum(L[k]*tx[k] for k in L))
Ht = -R(32768, 2066715)*z**11*(13831*et*tau+13028*tau**2)-R(720896, 1148175)*z**10*(3694*et**3*tau+4236*et**2*tau**2+1455*et*tau**3+399*tau**4) \
 -R(360448, 688905)*z**9*(16064*et**5*tau+22608*et**4*tau**2+15160*et**3*tau**3+6636*et**2*tau**4+1470*et*tau**5+175*tau**6)-R(22528, 2187)*z**8*((tau+2*et)**8-(2*et)**8)
ok('formula for H', sp.expand(H-Ht) == 0)
kp = R(32768*13028, 2066715*421); print('      kappa =', float(kp))
q2 = sp.Poly(R(720896, 1148175)*(4236+1455*y+399*y**2)-kp*R(11286, 5), y); q4 = sp.Poly(R(360448, 688905)*(22608+15160*y+6636*y**2+1470*y**3+175*y**4)-3168*kp, y)
ok('the quadratic and the quartic form are positive', all(len(p.real_roots()) == 0 and p.eval(0) > 0 for p in (q2, q4)))

# reduction of odd integrals: moments of omega z^11 r^i
def red_odd(e):
    p = 0
    for (a, b), co in sp.Poly(sp.expand(e), z, et).terms():
        assert b % 2 == 1 and a == 11-(b-1)//2
        def R0(j, i1):                # int z^j eta^(i1) = int omega z^11 (polynomial in r)
            i = i1-1; return R(1, 4)*r**(i//2)+(R(i, 8*(j+1))*R0(j+1, i-1) if i > 0 else 0)
        p += co*R0(a, b)
    return sp.expand(p)
p1 = red_odd(Id); pH = red_odd(-H.coeff(tau, 1)); p2 = sp.expand(pH-kp/2*p1); p3 = red_odd(sp.expand(tx[2]).coeff(tau, 1)); p4 = red_odd(sp.expand(tx[3]).coeff(tau, 1))
ok('p_1, p_3, p_4', p1 == 107+462*r+528*r**2 and p3 == R(227, 2)+3311*r+3784*r**2 and p4 == R(651, 8)-R(14553, 4)*r-122430*r**2)
P2 = R(4439, 100)+R(5826, 10)*r+R(21915, 10)*r**2+R(26371, 10)*r**3
ok('0 < p_2 <= upper bounds', all(0 < a <= b for a, b in zip(sp.Poly(p2, r).all_coeffs(), sp.Poly(P2, r).all_coeffs())))

# phi: E (alpha+beta)|c-zeta|/sqrt2 for b1 = b2 = 1/sqrt2, from the law; scaling: b = 1 gives (1/sqrt2)*(1/sqrt2)
jk = [R(1, 4), 1, -R(1, 2), R(1, 5), -R(1, 28)]; co = []
for k in range(5):
    q = quad(R(1), R(1), 2*k, 0, 2*k-2)*mp.mpf(35)/32*184800/2**7/2*mp.mpf(jk[k].p if hasattr(jk[k], 'p') else jk[k])/(jk[k].q if hasattr(jk[k], 'q') else 1)*3**k
    q = q*2048/5*528; assert abs(q-mp.nint(q)) < mp.mpf(10)**(-30), q; co.append(int(mp.nint(q)))
print('      528*phi:', co); ok('phi', co == [34171, 16836, -3558, 1044, -189])
phi = sum(R(co[k], 528)*v**(2*k) for k in range(5)); ok("phi''", sp.expand(sp.diff(phi, v, 2)-(1403-1779*v**2+1305*v**4-441*v**6)/R(22)) == 0)
w3 = sp.sqrt(3); pB = sp.expand((1-2*v**2)*(R(1403, 44)-R(1779, 264)*(R(1, 3)+2*v/w3+3*v**2))-28*(1-3*v**2)).subs(v, y/w3)   # y in [0,1]
pB = sp.Poly(sp.expand(pB), y); ok('B >= 28/(1+r)', all(co.is_rational for co in pB.all_coeffs()) and pB.count_roots(0, 1) == 0 and pB.eval(0) > 0)
print('      minimum of the polynomial on [0,1]:', min(float(pB.eval(R(k, 1000))) for k in range(1001)))

# majorants, coefficients and vertices of the moment region {0 <= M_(j+1) <= q_j M_j}
q = [R(17, 231), R(2, 15), R(13, 63), R(25, 84)]; Sr = 421+R(11286, 5)*r+3168*r**2
ok('moment ratios', q == [R(2, 7)*(R(2*i+1, 11-i)+R(1, 6)) for i in range(4)])
def maj(h, num): return all(a >= 0 for a in sp.Poly(sp.expand((1+3*r)**3*h-num*(1+r)), r).all_coeffs())
def vert(h, K):                       # h <= K*S for all moment vectors: a linear function is maximal at a vertex (1,..,q0..q_(i-1),0,..)
    d = sp.Poly(sp.expand(h-K*Sr), r); m = [R(1)]
    for a in q: m.append(m[-1]*a)
    return max(sum(d.coeff_monomial(r**i)*m[i] for i in range(k+1)) for k in range(5)) <= 0
h2 = 5813+25390*r+150810*r**2+217500*r**3+257600*r**4; h3 = 12883+1299500*r+530400*r**2; h4 = 6622+1764500000*r**3
ok('four majorants', maj(R(136, 5)*Sr, p1**2) and maj(h2, R(2, 5)*p1**2+R(5, 8)*P2**2) and maj(h3, p3**2) and maj(h4, p4**2))
ok('16 S, 185 S, 5900 S', vert(h2, 16) and vert(h3, 185) and vert(h4, 5900))
ok('4 tau_0^2 <= z_*/10', vert(421*q[0]+R(11286, 5)*q[1]*r+3168*q[2]*r**2, R(1, 10)))
# the terms with tau in G, psi_2'', G_3
N = lambda a: sp.N(a, 30); a10 = R(23, 840); a9 = R(8, 105)*a10; e1 = sp.sqrt(a10*q[0]); e2 = sp.sqrt(a9*q[0]*q[1]); e3 = sp.sqrt(R(23, 19)*R(8, 105)*R(23, 21)/40**3); e4 = R(23, 19)/1600
d2 = sp.Poly(sp.diff(tx[2], tau), tau, z, et); d3 = sp.Poly(sp.diff(tx[3], tau), tau, z, et); cc = lambda d, a, b, e: d.coeff_monomial(tau**a*z**b*et**e)
A2 = [abs(cc(d2, 2, 10, 1))*e1+abs(cc(d2, 2, 9, 3))*e2, abs(cc(d2, 3, 10, 0))*a10+abs(cc(d2, 3, 9, 2))*a9]
A3 = [abs(cc(d3, 2, 10, 1))*e1+abs(cc(d3, 2, 9, 3))*e2, abs(cc(d3, 3, 10, 0))*a10+abs(cc(d3, 3, 9, 2))*a9, abs(cc(d3, 4, 9, 1))*e3, abs(cc(d3, 5, 9, 0))*e4]
print('      terms with tau:', N(A2[0]+A2[1]), N(2*A2[0]+3*A2[1]), N(sum(A3)))
ok('1634, 3571, 11735', N(A2[0]+A2[1]) < 1634 and N(2*A2[0]+3*A2[1]) < 3571 and N(sum(A3)) < 11735)
g2 = sum(cc(d2, 1, 11-i, 2*i)*r**i for i in range(3)); g3 = sum(cc(d3, 1, 11-i, 2*i)*r**i for i in range(3))
ok('G <= 6 S, psi_2" <= 10 S, G_3 <= 44 S in absolute value', all(vert(sg*g+rest, K) for g, rest, K in ((g2, 1634, 6), (g2, 3571, 10), (g3, 11735, 44)) for sg in (1, -1)))
T0 = sp.sqrt(R(136, 5))/2; T1 = sp.sqrt(185)/2+3*T0; ok('2.61, 14.7, 77', N(T0) < 2.61 and N(sp.sqrt(185)/2)+3*2.61 < 14.7 and N(sp.sqrt(5900)) < 77)
ok('2.84, 2.2, 13.04', N(L[3])*14.7**2 <= 2.84 and N(-L[4])*((77+44*2.61)*14.7+5*14.7**2) <= 2.2 and L[3] <= R(1310, 100000) and -L[4] <= R(558, 1000000))
print('      sharper total:', N(8+L[3]*T1**2-L[4]*((sp.sqrt(5900)+44*T0)*T1+5*T1**2)), '< 14')

# Lemma 10.1: moments of <u,g.x> from the law, against the exact values.  F_4 has no invariants on E of degree 2 and 4 except |x|^2 and |x|^4,
# and E<u,gx>^3 is a multiple of F(u)F(x); so for unit vectors E<u,gx> = 0, E<u,gx>^2 = 1/26, E<u,gx>^4 = 3/(26*28), and E<u,gx>^3/(F(u)F(x)) is a constant.
def law_moments(th, ph):
    d = lambda a: [mp.sqrt(mp.mpf(2)/3)*mp.cos(a-k*2*mp.pi/3) for k in (0, 1, -1)]
    U0, X0 = sorted(d(th), reverse=True), sorted(d(ph), reverse=True); b1, b2 = U0[0]-U0[1], U0[1]-U0[2]
    xi = (X0[0]-X0[2])/mp.sqrt(2); eta = X0[1]*mp.sqrt(6)/2; ell = mp.sqrt(mp.mpf(3)/2)*eta
    c2, c4 = mp.mpf(1)/9, mp.mpf(3)/99      # E c^2, E c^4 for a coordinate on the sphere S^8
    m = [mp.mpf(0)]*5; Q = (b1*b2*(b1+b2))**7
    for s, ws in zip(X, WW):
        for ta, wt in zip(X, WW):
            for al, be in ((b1*s, b2*s*ta), (b1*s*ta, b2*s)):
                w = al*be*(b1-al)*(b2-be)*(b1+be)*(b2+al); g0 = ws*wt*b1*b2*s*184800*(al+be)*w**3/Q
                A, B0 = xi*(al+be)/mp.sqrt(2), -ell*(2*U0[1]+al-be)
                m[0] += g0; m[1] += g0*B0; m[2] += g0*(A**2*c2+B0**2); m[3] += g0*(3*A**2*c2*B0+B0**3); m[4] += g0*(A**4*c4+6*A**2*c2*B0**2+B0**4)
    F = lambda v0: 3*mp.sqrt(6)*v0[0]*v0[1]*v0[2]
    return m, m[3]/(F(U0)*F(X0))
res = [law_moments(mp.mpf(a), mp.mpf(b)) for a, b in (('0.2', '0.7'), ('0.9', '0.35'), ('0.45', '0.1'))]; eps = mp.mpf(10)**(-30)
ok('moments of order 0, 1, 2, 4 of the law in Lemma 10.1', all(abs(m[0]-1) < eps and abs(m[1]) < eps and abs(m[2]-mp.mpf(1)/26) < eps and abs(m[4]-mp.mpf(3)/728) < eps for m, _ in res))
ok('third moment is a multiple of F(u)F(x)', all(abs(q0-res[0][1]) < eps for _, q0 in res)); print('      constant:', mp.nstr(res[0][1], 15))

# normalization with the unit ball: k from the volume, then U*k0 = kappa_25 and P_K(q) = kappa_25
kap = lambda d: mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2+1)
k_ = kap(26)*1248*128/(35*mp.pi); U_ = 5*k_/32768
ok('unit ball: -a_tt(0,0)/25 = kappa_25', abs(U_*mp.mpf(k0.p)/k0.q-kap(25)) < mp.mpf(10)**(-25))
CO = [34171, 16836, -3558, 1044, -189]
pq = k_/2*mp.quad(lambda a: mp.cos(3*a)**8/16*mp.mpf(5)/2048*mp.cos(a)*sum(mp.mpf(CO[k])/528*mp.tan(a)**(2*k) for k in range(5)), mp.linspace(-mp.pi/6, mp.pi/6, 5))
ok('unit ball: P_K(q) = kappa_25', abs(pq-kap(25)) < mp.mpf(10)**(-25))
