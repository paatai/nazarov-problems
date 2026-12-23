# Curated by Paata Ivanisvili
# R^26 (m = 8, F_4): exact verification (rational arithmetic) of all polynomial identities and of the inequalities between rational numbers in the section
# on dimension 26. Run: python3 r26.py (sympy; less than one minute). In the paper: (3.2), T^8 part and psi_1, ..., psi_4: lemma on the sections near q;
# A_K(q), 'ball' and 'linear relation': tests; (4.1): the function varphi; (5.3): the formula for H; parts 7 to 10: B >= 28/(1+r), the list of inequalities, the final sum.
import sympy as sp
from sympy import Rational as R
a, b, u, c, s, t, z, et, tau, sg, w, v, x = sp.symbols('a b u c s t z eta tau sigma w v x', positive=True)
r = sp.symbols('r', nonnegative=True)
UNIT = R(1, 21194342400)
def ok(name, cond): print(('ok   ' if cond else 'FAIL ')+name); assert cond

# ---------- 1. integrals of W^3 (x-y)^i2 (xy)^i3/(x+y)^(2j) over (0,a)x(0,b), W = xy(a-x)(a+y)(b+x)(b-y); b = 1, then homogeneity
def integral(j, i2, i3):
    tot = 0; lg = 0
    for tri in (1, 2):             # x = a s, y = s tau  and  x = a s tau, y = s
        X, Y = (a, tau) if tri == 1 else (a*tau, sp.Integer(1))
        P = sp.Poly(sp.expand((X*Y)**3*(X-Y)**i2*(X*Y)**i3*a), tau, a)
        Q = sp.Poly((a-s*X)*(a+s*Y)*(1+s*X)*(1-s*Y), s, tau, a)**3
        p0 = 7+i2+2*i3-2*j; N = sp.Poly(0, tau, a)
        for (ks, kt, ka), co in Q.terms(): N += sp.Poly(co*R(1, p0+ks+1)*tau**kt*a**ka, tau, a)
        N = (N*P).as_expr()
        if j == 0:
            tot += sum(co*R(1, kt+1)*a**ka for (kt, ka), co in sp.Poly(N, tau, a).terms()); continue
        if tri == 1: Nu, jac, lo = sp.expand(N.subs(tau, u-a)), 1, a       # u = a + tau
        else: Nu, jac, lo = sp.expand(sp.expand(N).subs(tau, (u-1)/a)), 1/a, sp.Integer(1)   # u = 1 + a tau
        for (k,), co in sp.Poly(Nu, u).terms():
            q = k-2*j
            if q == -1: lg += co*jac*(sp.log(a+1)-sp.log(lo))
            else: tot += co*jac*((a+1)**(q+1)-lo**(q+1))/(q+1)
    lg = sp.expand(lg); assert sp.simplify(lg.coeff(sp.log(a+1))) == 0 and sp.simplify(lg.coeff(sp.log(a))) == 0
    P = sp.Poly(sp.expand(sp.cancel(sp.together(sp.expand(tot)))), a); d = 20+i2+2*i3-2*j
    return sp.expand(sum(co*a**k*b**(d-k) for (k,), co in P.terms())/(a*b)**7)
I = {(j, i2, i3): integral(j, i2, i3) for j in range(4) for i2 in range(j+1) for i3 in range(j+1-i2)}
print('integrals/(ab)^7:'); [print('  ', k, sp.factor(e)) for k, e in I.items()]

# ---------- 2. the polynomial part of a(eps,t) cos^7(eps), units C_1 = C/2^(7/2); s = sin(eps), c = cos(eps)
T = t+2*et*s; l = sp.sqrt(R(3, 2))*et; sub = {a: (c-sp.sqrt(3)*s)/sp.sqrt(2), b: (c+sp.sqrt(3)*s)/sp.sqrt(2)}
def K(j):
    out = 0
    for i2 in range(j+1):
        for i3 in range(j+1-i2):
            i1 = j-i2-i3; mult = sp.factorial(j)/(sp.factorial(i1)*sp.factorial(i2)*sp.factorial(i3))
            out += mult*T**(2*i1+i2)*l**(i2+2*i3)*2**i2*(-4)**i3*sp.expand(I[(j, i2, i3)].subs(sub, simultaneous=True))
    return sp.expand(out)
h = z/2; main = sp.expand(h**12/12*K(0)-3*h**11/11*K(1)+3*h**10/10*K(2)-h**9/9*K(3)); red = 0
for (k,), co in sp.Poly(main, c).terms(): assert k % 2 == 0; red += co*(1-s**2)**(k//2)
red = sp.expand(red/UNIT); extra = 18480*z**8*(t+2*et*s)**8        # T^8 part: 2/(1120*8) (z/2)^8 T^8 / UNIT
ok('coefficient of the T^8 part', R(2, 1120*8)/2**8/UNIT == 18480)
A = {0: None,
 1: -et*s*(2*(784*s**4-752*s**2+193)*z**11+R(264, 5)*(784*s**4-352*s**2+33)*z**10*et**2+704*(784*s**4-32*s**2+3)*z**9*et**4),
 2: -((1120*s**4-1316*s**2+421)*z**11+R(198, 5)*(1120*s**4-532*s**2+57)*z**10*et**2+352*(2240*s**4-84*s**2+9)*z**9*et**4),
 3: -et*s*(4224*(5*s**2-2)*z**10+R(14080, 3)*(130*s**2-3)*z**9*et**2),
 4: -(R(924, 5)*(28*s**2-13)*z**10+4928*(56*s**2-1)*z**9*et**2), 5: -68992*et*s*z**9, 6: -R(24640, 3)*z**9}
ok('table (3.2) of the coefficients of t^1,...,t^6', all(sp.expand(red.coeff(t, k)-A[k]) == 0 for k in range(1, 7)) and sp.degree(red, t) == 6)
Q0 = sp.expand(red.subs({t: 0, s: 0})); ok('A_K(q)', sp.expand(Q0-z**9*(539*z**3+5024*z**2*et**2+15840*z*et**4+16896*et**6)/16) == 0)

# ---------- 3. test: for the unit ball a(eps,t) = const (1-t^2)^(25/2) up to order 8
def mom(e):
    out = 0
    for (n, j), co in sp.Poly(sp.expand(e), z, et).terms():
        if j % 2 == 0: out += co*sp.gamma(R(j+1, 2))*sp.gamma(n+1)/sp.gamma(R(j+1, 2)+n+1)/sp.Integer(2)**(j+1)
    return sp.expand(sp.simplify(out))
c7 = sp.series((1-sg)**R(-7, 2), sg, 0, 5).removeO()
M = sp.expand(sp.expand(mom(red)*c7.subs(sg, s**2)).subs({s: w*s, t: w*t})+w**8*mom(extra)); A0 = M.coeff(w, 0)
ok('ball', all(sp.simplify(M.coeff(w, k)/A0-(sp.binomial(R(25, 2), k//2)*(-1)**(k//2)*t**k if k % 2 == 0 else 0)) == 0 for k in range(9)))

# ---------- 4. psi_k (coefficients of sigma^k = sin^(2k) eps in a(eps, tau sin eps)-a(eps,0)), the numbers L_k, H = sum L_k psi_k
G = sp.expand(sp.expand((red-red.subs(t, 0)).subs(t, tau*s)).subs(s, sp.sqrt(sg))*c7); X = sp.expand((extra-extra.subs(t, 0)).subs(t, tau*s).subs(s, sp.sqrt(sg)))
psi = [0]+[sp.expand(G.coeff(sg, k)) for k in range(1, 5)]; psi[4] = sp.expand(psi[4]+X.coeff(sg, 4))
l8 = [sp.rf(-4, k)/sp.rf(R(1, 2), k) for k in range(5)]; co = sp.symbols('k1:5'); si = sum(co[i]*w**(i+1) for i in range(4)); eq = sp.expand(si*(3-4*si)**2-w); sol = {}
for i in range(1, 5): sol[co[i-1]] = sp.solve(eq.coeff(w, i).subs(sol), co[i-1])[0]
si = si.subs(sol); L = [0]+[-sum(sp.expand(si**k).coeff(w, i)*l8[i] for i in range(1, 5)) for k in range(1, 5)]
print('l_8 on s^(2k):', l8, ' L_k:', L); ok('L_k', L[1:] == [R(1118104, 2066715), -R(27952, 229635), R(3008, 229635), -R(128, 229635)])
for k in range(1, 5): print('  psi_%d ='%k, ' + '.join('z^%d*(%s)' % (n, sp.factor(q)) for (n,), q in sp.Poly(psi[k], z).terms()))
H = sp.expand(sum(L[k]*psi[k] for k in range(1, 5)))
Ht = -R(32768, 2066715)*z**11*(13831*et*tau+13028*tau**2)-R(720896, 1148175)*z**10*(3694*et**3*tau+4236*et**2*tau**2+1455*et*tau**3+399*tau**4) \
     -R(360448, 688905)*z**9*(16064*et**5*tau+22608*et**4*tau**2+15160*et**3*tau**3+6636*et**2*tau**4+1470*et*tau**5+175*tau**6)-R(22528, 2187)*z**8*((tau+2*et)**8-(2*et)**8)
ok('formula (5.3) for H', sp.expand(H-Ht) == 0)

# ---------- 5. kernels: f = xi*phi(eta/xi), Laplace f = 2 e, e = 2 dQ/dz /(xi^7 z^8)
def kernel(Q):
    e = sp.expand(sp.expand(2*sp.diff(Q, z)/z**8).subs(z, x**2-3*et**2)/x**7); cs = sp.symbols('c0:5'); f = sum(cs[j]*et**(2*j)/x**(2*j-1) for j in range(5)); zz = x**2-3*et**2
    lap = sp.diff(f, x, 2)+sp.diff(f, et, 2)+8*(3*(x**2-et**2)/(x*zz)*sp.diff(f, x)-6*et/zz*sp.diff(f, et))
    so = sp.solve(sp.Poly(sp.expand(sp.cancel(sp.together((lap-2*e)*zz*x**9))), x, et).coeffs(), cs, dict=True); assert len(so) == 1
    return sp.expand(sum(so[0][cs[j]]*v**(2*j) for j in range(5)))
A_0 = sp.expand(sp.expand(red.subs(t, 0).subs(s, sp.sqrt(sg)))*c7)+extra.subs(t, 0).subs(s, sp.sqrt(sg)); A_0 = sp.expand(A_0)
phi = [kernel(sp.expand(A_0.coeff(sg, k))) for k in range(5)]
ok('phi (4.1)', sp.expand(phi[0]-(34171+16836*v**2-3558*v**4+1044*v**6-189*v**8)/R(528)) == 0)
d = sp.expand(phi[0]-sum(L[k]*phi[k] for k in range(1, 5))); print('phi_0 - sum L_k phi_k =', d); ok('linear relation of order 8 (independent test of [A, Theorem 2])', d.is_number)

# ---------- 6. odd functionals: int c z^n eta^(2k+1) = int Lambda z^11 p(r), r = eta^2/z
def lam(e):
    d = {k: q for k, q in sp.Poly(sp.expand(e), z, et).terms()}; out = 0
    for k in (7, 5, 3, 1):
        for (n, j) in [kk for kk in d if kk[1] == k]:
            q = d.pop((n, j)); i = j-1; out += q*R(1, 4)*r**(i//2)
            if i > 0: d[(n+1, i-1)] = d.get((n+1, i-1), 0)+q*R(i, 8*(n+1))
    assert not d; return sp.expand(out)
kS = R(32768*13028, 2066715*421)
p1 = lam(-psi[1].coeff(tau, 1)); p2 = sp.expand(lam(-H.coeff(tau, 1))-kS/2*p1); p3 = lam(psi[2].coeff(tau, 1)); p4 = lam(psi[3].coeff(tau, 1))
ok('p1, p3, p4', [sp.expand(e) for e in (p1-107-462*r-528*r**2, p3-R(227, 2)-3311*r-3784*r**2, p4-R(651, 8)+R(14553, 4)*r+122430*r**2)] == [0, 0, 0])
p2u = [R(4439, 100), R(5826, 10), R(21915, 10), R(26371, 10)]; p2c = sp.Poly(p2, r).all_coeffs()[::-1]; print('p2 =', [float(q) for q in p2c]); ok('0 < p2 <= upper coefficients', all(0 < q <= q2 for q, q2 in zip(p2c, p2u)))
print('kappa =', kS, float(kS))
# lower bounds of the even remainders in H by kappa*S*tau^2 : quadratic and quartic in y = tau/eta
y = sp.symbols('y', real=True)
f2 = R(720896, 1148175)*(4236+1455*y+399*y**2)-kS*R(11286, 5); f3 = R(360448, 688905)*(22608+15160*y+6636*y**2+1470*y**3+175*y**4)-kS*3168
ok('quadratic and quartic positive', all(sp.Poly(f, y).count_roots() == 0 and f.subs(y, 0) > 0 for f in (f2, f3)))

# ---------- 7. kernel bound: B >= 28/(1+r), with v^2 = r/(1+3r)
q0, q1 = R(1403, 44), R(1779, 44)    # phi''/2 >= q0-q1 v^2 ; B >= q0-q1 (1/3+2|v|/sqrt3+3v^2)/6
ok('half second derivative of phi >= q0-q1 v^2 for v^2 <= 1/3', sp.expand(sp.diff(phi[0], v, 2)/2-(q0-q1*v**2)-(R(1305, 44)*v**4-R(441, 44)*v**6)) == 0 and R(1305, 44)-R(441, 44)/3 > 0)
f = (q0-q1*(R(1, 3)+2*v*R(5774, 10000)+3*v**2)/6)*(1-2*v**2)-28*(1-3*v**2)
ok('B >= 28/(1+r)', sp.Poly(f, v).count_roots(0, R(5774, 10000)) == 0 and f.subs(v, 0) > 0 and R(5774, 10000)**2 > R(1, 3))

# ---------- 8. majorants, compared coefficient by coefficient after multiplication with (1+3r)^3
D = sp.expand((1+3*r)**3); S = 421+R(11286, 5)*r+3168*r**2; P2 = sum(q*r**i for i, q in enumerate(p2u))
def dominated(maj, num): return all(q >= 0 for q in sp.Poly(sp.expand(maj*D-num), r).all_coeffs())
g1, g2, g3, g4 = [sp.expand(p**2*(1+r)) for p in (p1, P2, p3, p4)]
m12 = 5813+25390*r+150810*r**2+217500*r**3+257600*r**4; m3 = 12883+1299500*r+530400*r**2; m4 = 6622+R(17645, 10)*10**6*r**3
ok('||p1||^2 <= 27.2 S', dominated(R(272, 10)*S, g1)); ok('majorant of 0.4 g1+0.625 g2', dominated(m12, R(2, 5)*g1+R(5, 8)*g2)); ok('majorant of g3', dominated(m3, g3)); ok('majorant of g4', dominated(m4, g4))

# ---------- 9. inequalities between moments. M0 = 1; M1 <= q[0], M2 <= q[1] M1, M3 <= q[2] M2, M4 <= q[3] M3
q = [R(2, 7)*(R(2*i+1, 11-i)+R(1, 6)) for i in range(4)]; print('moment ratios', q); ok('moment ratios', q == [R(17, 231), R(2, 15), R(13, 63), R(25, 84)])
def linear_ok(maj, K):       # int maj dmu <= K*(421+2257.2 M1+3168 M2) for all admissible moments
    cf = [sp.Poly(maj-K*S, r).coeff_monomial(r**i) for i in range(5)]
    c3 = cf[3]+max(cf[4], 0)*q[3]; c2 = cf[2]+max(c3, 0)*q[2]; c1 = cf[1]+max(c2, 0)*q[1]; return cf[0]+max(c1, 0)*q[0] <= 0
ok('0.4||p1||^2+0.625||p2||^2 <= 16 S', linear_ok(m12, 16)); ok('||p3||^2 <= 185 S', linear_ok(m3, 185))
# p4: here M1 >= M2/q[1] is used
ok('||p4||^2 <= 5900 S', 6622+(R(17645, 10)*10**6*q[2]-5900*3168-5900*R(11286, 5)/q[1])*q[0]*q[1] <= 5900*421)
ok('tau0^2 <= z_m/40', linear_ok(421*q[0]+R(11286, 5)*q[1]*r+3168*q[2]*r**2, R(1, 10)))
def up(e): e = sp.sqrt(e); f = R(int(sp.floor(e*10**7))+1, 10**7); assert f**2 >= e**2; return f    # rational upper bound of a square root
Z10 = R(23, 21)/40; Z9 = R(8, 105)*Z10; m1, m2 = q[0], q[0]*q[1]
e1, e2, e3, e4 = up(Z10*m1), up(Z9*m2), up(R(23, 19)*R(8, 105)*R(23, 21)/40**3), R(23, 19)/1600   # |tau0| int z^10|eta|, |tau0| int z^9|eta|^3, |tau0|^3 int z^9|eta|, tau0^4 int z^9
rest2 = 25344*e1+42240*e2+R(48048, 5)*Z10+19712*Z9; rest22 = 2*(25344*e1+42240*e2)+3*(R(48048, 5)*Z10+19712*Z9); rest3 = 25344*e1+1682560*e2+12936*Z10+1034880*Z9+344960*e3+49280*e4
print('rests', float(rest2), float(rest22), float(rest3))
ok('|G2| <= 6 S', linear_ok(-315+rest2+26334*r+36960*r**2, 6) and 315+rest2 <= 6*421)
ok('|second derivative of psi_2| <= 10 S', linear_ok(-315+rest22+26334*r+36960*r**2, 10) and 315+rest22 <= 10*421)
ok('|G3| <= 44 S', linear_ok(R(1365, 4)+rest3+R(46431, 2)*r, 44) and rest3+max(0, (1419880-44*3168-44*R(11286, 5)/q[1]))*m2 <= 44*421)
# coefficients of the nonlinear terms, read off from psi_2 and psi_3
def cf(e, i, n, j): return sp.Poly(sp.expand(e), tau, z, et).coeff_monomial(tau**i*z**n*et**j)
d2, d3 = sp.diff(psi[2], tau), sp.diff(psi[3], tau)
ok('coefficients in G2, G3', [cf(d2, 1, 11, 0), cf(d2, 1, 10, 2), cf(d2, 1, 9, 4), cf(d2, 2, 10, 1), cf(d2, 2, 9, 3), cf(d2, 3, 10, 0), cf(d2, 3, 9, 2)] == [-315, 26334, 36960, 25344, 42240, R(48048, 5), 19712]
   and [cf(d3, 1, 11, 0), cf(d3, 1, 10, 2), cf(d3, 1, 9, 4), cf(d3, 2, 10, 1), cf(d3, 2, 9, 3), cf(d3, 3, 10, 0), cf(d3, 3, 9, 2), cf(d3, 4, 9, 1), cf(d3, 5, 9, 0)] == [R(1365, 4), R(46431, 2), -1419880, 25344, -1682560, 12936, -1034880, -344960, -49280])
# ---------- 10. the sum
T0 = up(R(272, 10))/2; T1 = up(sp.Integer(185))/2+3*T0; total = 8+L[3]*T1**2-L[4]*((up(sp.Integer(5900))+44*T0)*T1+5*T1**2)
print('T0 <=', float(T0), ' T1 <=', float(T1), ' total <=', float(total)); ok('total < 13 < 14', total < 13)
