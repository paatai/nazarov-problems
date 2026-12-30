# Curated by Paata Ivanisvili
# Interval arithmetic (mpmath.iv): every decimal number that is used in the proof of T5 for d >= 8.
from mpmath import iv
iv.dps = 30
pi = iv.pi; h = iv.mpf(1)/2; r2 = iv.sqrt(iv.mpf(2)); r3 = iv.sqrt(iv.mpf(3))
res = []
def chk(name, small, large):          # proves small < large
    ok = small.b < large.a; res.append(ok)
    print("%-46s %.6f < %.6f  %s" % (name, float(small.b), float(large.a), ok))
def I(k, x):                           # int_0^x sin^k
    if k == 0: return x
    if k == 1: return 1 - iv.cos(x)
    return (-iv.cos(x)*iv.sin(x)**(k-1) + (k-1)*I(k-2, x))/k
def c(m): return 1/I(m-2, pi)
def F(m, a):
    t = (pi + a)/2
    return 1 + c(m)*(iv.sin(a)**(m-1)/(m-1) + iv.cos(a)*(I(m-2, t) - I(m-2, a)) - (I(m-2, pi) - I(m-2, t)))
q = pi/4; co = iv.cos(pi/8)
# Lemma 2
J5 = (I(5, 5*pi/8) - I(5, q))/co**5; J6 = (I(6, 5*pi/8) - I(6, q))/co**6
chk("(1+sqrt2)/2 < J(5)", (1 + r2)/2, J5); chk("J(5) < J(6)", J5, J6)
chk("1/cos(pi/6) < cot(pi/3)+3.5 tan(pi/8)", 1/iv.cos(pi/6), 1/iv.tan(pi/3) + iv.mpf(7)/2*iv.tan(pi/8))
chk("1 < 2pi/(3 sqrt3)", iv.mpf(1), 2*pi/(3*r3)); chk("1 < pi/3", iv.mpf(1), pi/3)
chk("sqrt3 < J'(7)", r3, (I(5, 2*pi/3) - I(5, pi/3))/(r3/2)**5)
# constants of Section 6
k0 = 4*iv.sin(pi/8)*iv.tan(pi/8); E7 = F(7, q); E9 = F(9, q); T7 = c(7)*(I(5, pi) - I(5, 5*pi/8))
chk("4 sin(pi/8) tan(pi/8) < 0.63406", k0, iv.mpf('0.63406'))
chk("1.4107 < F_7(pi/4)", iv.mpf('1.4107'), E7); chk("1.4730 < F_9(pi/4)", iv.mpf('1.4730'), E9); chk("0.1747 < T_7", iv.mpf('0.1747'), T7)
def G(d): d = iv.mpf(d); return d/(d - h) if int(float(d.a)) % 2 else (d + 1)**2/((d + 2)*(d - h))
def B2(d): return d + 1 if d % 2 else d + 3
def g(d): return iv.sqrt(2/pi*G(d))
def rhs(A, E): return 2*A*E
def lhsR(A, d): return iv.mpf('0.31703')*d*(B2(d) + A**2)/(iv.mpf(d) - 1)**2
print("case R:")
A = 1 - g(8)*(1 - iv.mpf('0.1747')); chk("d=8", lhsR(A, 8), rhs(A, iv.mpf('1.4107')))
A = 1 - g(9); chk("d=9 (covers odd d>=9)", lhsR(iv.mpf('0.2022'), 9), rhs(A, iv.mpf('1.4107')))
A = 1 - g(10); chk("d=10", lhsR(iv.mpf('0.2022'), 10), rhs(A, iv.mpf('1.4730')))
A = 1 - g(12); chk("d=12 (covers even d>=12)", lhsR(iv.mpf('0.2022'), 12), rhs(A, iv.mpf('1.4107')))
chk("1-sqrt(2/pi) < 0.2022", 1 - iv.sqrt(2/pi), iv.mpf('0.2022'))
print("case D:")
chk("g_8 < 0.8292", g(8), iv.mpf('0.8292')); chk("g_9 < 0.8292", g(9), iv.mpf('0.8292'))
m = 2*(1 - iv.mpf('0.8292')); m2 = 1 - iv.mpf('0.8292')/2
chk("d=8 left < 2(1-g)", iv.mpf(8*12)/(6*49), m); chk("d=9 left < 2(1-g)", iv.mpf(9*11)/(6*64), m); chk("2(1-g) < 1-g/2", m, m2)
print("ALL CHECKS:", all(res), len(res))
