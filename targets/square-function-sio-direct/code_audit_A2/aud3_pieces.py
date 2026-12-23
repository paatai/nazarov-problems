# Curated by Paata Ivanisvili
# Audit of constructor_A2.md: (i) D = v.grad_u in the coordinates (P,Q,R): divergence 0, D(Area)=0 (direct proof of 8.4);
# (ii) formula (7.1), symbolic in s, on monomials; (iii) multipliers b_l of good pairs, Lemma 4.3, exceptional values;
# (iv) Lemma 5.1, Step 1; (v) Lemma D on random points.
import sympy as sp, mpmath as mp, random
from itertools import product
P, Q, R = sp.symbols('P Q R', positive=True)
A2 = 2*P*Q+2*Q*R+2*P*R-P**2-Q**2-R**2                      # 16 Area^2
# u = x-y, v = x-z (fixed length and direction), P=|u|^2, Q=|v|^2, R=|u-v|^2: v.grad_u P = 2u.v, v.grad_u R = 2(u-v).v
DP, DR = P+Q-R, P-Q-R
print('(i)  div D =', sp.simplify(sp.diff(DP, P)+sp.diff(DR, R)), '  D(16 Area^2) =', sp.expand(DP*sp.diff(A2, P)+DR*sp.diff(A2, R)))
s, La, xi, eta = sp.symbols('s Lambda xi eta', positive=True); ze = sp.Symbol('zeta', positive=True); w = xi+sp.I*eta
bad = 0
for V in (lambda z: -z, lambda z: z-1, lambda z: z-z**2):
    z = sp.Symbol('z'); v = V(z); v1 = sp.diff(v, z); v2 = sp.diff(v, z, 2)
    ve = sp.expand(V(w)); re, im = ve.as_real_imag(); re = sp.expand(sp.re(ve)); im = sp.expand(sp.im(ve)); dre = sp.expand(sp.re(sp.expand(v1.subs(z, w))))
    for i, j, k in product(range(3), repeat=3):
        for ex in (1, sp.exp(La)):
            h = La**i*xi**j*ze**k*ex; f = eta**s*h.subs(ze, eta**2)
            lhs = re*sp.diff(f, xi)+im*sp.diff(f, eta)-sp.Rational(1, 2)*dre*sp.diff(f, La)
            vx, v1x, v2x = v.subs(z, xi), v1.subs(z, xi), v2.subs(z, xi) if v2 != 0 else 0
            rhs = vx*sp.diff(h, xi)+s*v1x*h-sp.Rational(1, 2)*v1x*sp.diff(h, La)+ze*(2*v1x*sp.diff(h, ze)-sp.Rational(1, 2)*v2x*sp.diff(h, xi))
            if sp.simplify(sp.expand(lhs/eta**s-rhs.subs(ze, eta**2))) != 0: bad += 1
print('(ii) formula (7.1), 3 fields x 54 functions, failures:', bad)
# (iii)
psi = mp.digamma; mp.mp.dps = 25
def good(s, d): return psi(s/2)+psi((d-s)/mp.mpf(2)) - psi(mp.mpf(3)/2)-psi((d+1)/mp.mpf(2))      # <= 0: good
def bl(l, t, s, d):
    z = mp.mpc(l, t)/2; zb = mp.conj(z)
    return t*mp.im(mp.exp(mp.loggamma(z+s/2)+mp.loggamma(zb-mp.mpf(1)/2)-mp.loggamma(z+(d+1)/mp.mpf(2))-mp.loggamma(zb+(d-s)/2)))
print('(iii) min over l <= 60 and tau of |b_l| (1+l+tau)^(d+3-s)/tau^2 (constant c(s,d) omitted; sign normalised by b_1):')
taus = [mp.mpf(10)**(mp.mpf(j)/6) for j in range(-18, 19)]
for s_, d in ((1.2, 2), (1.5, 2), (2, 3), (1.5, 4), (2.5, 5), (5.5, 11), (3, 40), (37, 40), (3.05, 12), (6, 12), (3.5, 14)):
    sm = mp.mpf(s_); sg = mp.sign(bl(1, mp.mpf(1), sm, d)); m = min((sg*bl(l, t, sm, d)*(1+l+t)**(d+3-sm)/t**2, l, t) for l in range(61) for t in taus)
    print('   s=%-5s d=%-3d good: %-5s  min = %s at l=%d, tau=%s' % (s_, d, good(sm, d) <= 0, mp.nstr(m[0], 4), m[1], mp.nstr(m[2], 3)))
sd = mp.findroot(lambda x: good(x, 12), (3.0, 3.6), solver='anderson'); t = [mp.mpf(1)/100, mp.mpf(1)/200]
for val in (sd, 12-sd):
    b = [abs(bl(0, x, val, 12)) for x in t]; print('   exceptional value s=%s, d=12: local exponent of b_0 at 0: %s' % (mp.nstr(val, 6), mp.nstr(mp.log(b[0]/b[1])/mp.log(2), 5)))
print('   largest value of the criterion for d<=11 (negative = strict):', mp.nstr(max(good(mp.mpf(d)/2, d) for d in range(2, 12)), 4))
# (iv) sigma_0 >= 0 and its coefficients
for s_ in (1.1, 1.5, 1.9):
    be = mp.mpf(s_)-2; c = [mp.mpf(1)]
    for k in range(1, 4001): c.append(c[-1]*mp.sqrt((k-1-be/2)/(k+be/2)))
    e = 1/(1+be); T = (mp.pi/2)**(1+be); f = lambda y, w: (mp.sin(y**e)/y**e)**be*w(y**e) if y else w(mp.mpf(0))       # x = y^e removes the singularity
    a2 = mp.quad(lambda y: f(y, lambda x: mp.cos(2*x)), [0, T])/mp.quad(lambda y: f(y, lambda x: 1), [0, T])
    # Fejer representation: sigma_0 = sum (j)(second difference) F_{j-1} >= 0
    print('(iv) s=%s: a_2/a_0 = %s, c_1^2 = %s, all second differences > 0: %s' % (s_, mp.nstr(a2, 8), mp.nstr(c[1]**2, 8), all(c[k-1]-2*c[k]+c[k+1] > 0 for k in range(1, 4000))))
# (v) Lemma D, d = 2, degree l, random points on [1,e^3], weights random
random.seed(3); mp.mp.dps = 15
g = lambda r: mp.exp(-(2*mp.log(r))**2)
for s_, l, mu in ((mp.mpf('1.5'), 2, 0.7), (mp.mpf('1.3'), 0, 3.0)):
    pts = [(mp.exp(3*random.random()), 2*mp.pi*random.random(), random.random()) for _ in range(6)]
    a = lambda r: g(r)*r**(-s_)*(1+mp.mpc(0, 1)*mp.log(r)); c = lambda r: r**(-s_)*(-8*mp.log(r))*g(r)          # int c r^{s-1} dr = int (g)' = 0
    V = lambda f, t: [mp.fsum(m*t**(-s_)*f(p/t)*fun(l*th) for p, th, m in pts) for fun in (mp.cos, mp.sin)]
    lhs = mp.quad(lambda x: sum(p*mp.conj(q) for p, q in zip(V(a, mp.exp(x)), V(c, mp.exp(x-mu)))), mp.linspace(-4, 10, 15))
    ach = lambda t: mp.quad(lambda y: a(mp.exp(y))*mp.exp((s_+mp.mpc(0, 1)*t)*y), mp.linspace(-4, 4, 5)); cch = lambda t: mp.quad(lambda y: c(mp.exp(y))*mp.exp((s_+mp.mpc(0, 1)*t)*y), mp.linspace(-4, 4, 5))
    A = lambda t: sum(abs(mp.fsum(m*p**(-s_-mp.mpc(0, 1)*t)*fun(l*th) for p, th, m in pts))**2 for fun in (mp.cos, mp.sin))
    be = lambda t: ach(t)*mp.conj(cch(t))*mp.exp(mp.mpc(0, 1)*t*mu)
    N = 240; H = mp.mpf(1)/8; rhs = mp.fsum((be(j*H)+be(-j*H))*A(j*H) for j in range(-N//2, N//2+1))*H/(4*mp.pi)
    print('(v)  Lemma D, s=%s l=%d mu=%s: left %s, right %s' % (mp.nstr(s_, 3), l, mu, mp.nstr(lhs, 8), mp.nstr(rhs, 8)))
