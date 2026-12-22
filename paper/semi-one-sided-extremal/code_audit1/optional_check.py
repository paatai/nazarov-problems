# Curated by Paata Ivanisvili
# Paper audit 1: tests of the formulas in the optional section "Laguerre polynomials with gaps" as printed in optional_laguerre.diff (own code, mpmath, 30 digits).
import mpmath as mp, random
mp.mp.dps = 30; random.seed(7)
def ser(z, terms=140):                                       # f_z = sum c_j t^j and the polynomials beta_j(z): (j+1)^2 b_{j+1} + (j+1-z) b_j = [t^j](2f'+f)
    c = [mp.mpc(1)]
    for j in range(terms): c.append(c[j]*(z-1-j)/mp.mpf((j+1)**2))
    b = [mp.mpc(0)]
    for j in range(terms-1): b.append((2*(j+1)*c[j+1]+c[j]-(j+1-z)*b[j])/mp.mpf((j+1)**2))
    return c, b
class Sol:
    def __init__(s, z): s.z = mp.mpc(z); s.c, s.b = ser(s.z)
    def f(s, t): return mp.polyval(s.c[::-1], t)
    def fp(s, t): return mp.polyval([j*s.c[j] for j in range(1, len(s.c))][::-1], t)
    def cz(s): return mp.pi*1j-2*mp.euler-mp.digamma(1-s.z)
    def g(s, t): return -mp.log(t)*s.f(t)+mp.polyval(s.b[::-1], t)+s.cz()*s.f(t)
    def gp(s, t): return -s.f(t)/t-mp.log(t)*s.fp(t)+mp.polyval([j*s.b[j] for j in range(1, len(s.b))][::-1], t)+s.cz()*s.fp(t)
    def W(s, t): return (t*s.gp(t)+s.f(t))/s.g(t)
quad = lambda F, a: mp.quad(F, [0, min(a, mp.mpf('.01')), min(a, mp.mpf('.3')), a] if a > .3 else [0, a/100, a])
e = {k: mp.mpf(0) for k in 'ode wronski contig Wdiff nev c nich values'.split()}; low = {k: mp.inf for k in 'nevF1 nevF2 ImNreal ImNup modulus'.split()}
for _ in range(12):
    z = mp.mpc(random.uniform(-4, 5), random.choice([0, random.uniform(.05, 3)])); t = mp.mpf(random.uniform(.1, 6)); A, B = Sol(z), Sol(z+1); h = mp.mpf(10)**-8
    e['ode'] = max(e['ode'], abs(t*(A.gp(t+h)-A.gp(t-h))/(2*h)+(1+t)*A.gp(t)+(1-z)*A.g(t))); e['wronski'] = max(e['wronski'], abs(A.f(t)*A.gp(t)-A.fp(t)*A.g(t)+mp.exp(-t)/t))
    e['contig'] = max(e['contig'], abs(t*A.gp(t)-z*B.g(t)+(z+t)*A.g(t)), abs(t*B.gp(t)-z*(B.g(t)-A.g(t))), abs(B.gp(t)-A.gp(t)-A.g(t)), abs(B.fp(t)-A.fp(t)-A.f(t)), abs(t*A.fp(t)-z*B.f(t)+(z+t)*A.f(t)))
    I = quad(lambda s: mp.exp(s)*A.g(s)*B.g(s), t); e['Wdiff'] = max(e['Wdiff'], abs(A.W(t)-B.W(t)+I/(mp.exp(t)*A.g(t)*B.g(t)))); e['c'] = max(e['c'], abs(B.cz()-A.cz()+1/z))
    I2 = quad(lambda s: mp.exp(s)*abs(A.g(s))**2, t); e['nev'] = max(e['nev'], abs(t*mp.exp(t)*mp.im(mp.conj(A.g(t))*A.gp(t))-mp.im(A.cz())-mp.im(z)*I2))
    if mp.im(z) > 0: low['nevF1'] = min(low['nevF1'], mp.im(t*A.gp(t)/A.g(t))); low['nevF2'] = min(low['nevF2'], mp.im(-A.f(t)/A.g(t)))
for x in (-3.4, -.7, .3, .8): t = mp.mpf(random.uniform(.3, 4)); al = 1-mp.mpf(x); R = 2*mp.quad(lambda xi: mp.exp(2*t*xi)*xi**(al-1)*(1+xi)**(-al)*mp.besselk(0, 2*t*mp.sqrt(xi*(1+xi))), [0, .001, .1, 1, 10, 100, 1000, mp.inf]); e['nich'] = max(e['nich'], abs(abs(Sol(x).g(t))**2/R-1))
for x in (-6.3, -2.5, -.4, .2, .7, 1.5, 3.6): S = Sol(x); ts = [mp.mpf(k)/10 for k in range(1, 90)]; V = [mp.sqrt(t)*mp.exp(t)*abs(S.g(t))**2 for t in ts]; low['modulus'] = min(low['modulus'], min(q/p for p, q in zip(V, V[1:]))-1)
for a in (mp.mpf('.2'), mp.mpf(1), mp.mpf(3), mp.mpf(8)):
    N = lambda z: Sol(z).W(a)-Sol(z+1).W(a)
    for _ in range(15): low['ImNreal'] = min(low['ImNreal'], mp.im(N(mp.mpf(random.uniform(-8, 8))))); low['ImNup'] = min(low['ImNup'], mp.im(N(mp.mpc(random.uniform(-8, 8), random.uniform(.01, 6)))))
    L = lambda m, s: mp.laguerre(m, 0, s); l = [L(m, -a) for m in range(6)]; H = lambda m, n: mp.exp(-a)*mp.quad(lambda s: L(m, s)*L(n, s)*mp.exp(-s), [-a, 0, 5, 20, 60, 200])/(l[m]*l[n]); D = lambda m, n: H(m-1, n-1)-H(m, n); d = mp.mpf(10)**-10; NN = lambda m: N(mp.mpc(m, d))
    for m, n in ((1, 2), (1, 4), (3, 5)): e['values'] = max(e['values'], abs((NN(m)-NN(n))/(m-n)-D(m, n)))
    for m in (1, 3): e['values'] = max(e['values'], abs((N(mp.mpc(m, d))-N(mp.mpc(m, -d)))/(2j*d)-D(m, m)))
print('errors:', {k: mp.nstr(v, 2) for k, v in e.items()}); print('smallest values (all must be >= 0):', {k: mp.nstr(v, 3) for k, v in low.items()})
# (8.2), (8.4), Theorem 6(a) for random J, k, a in exact arithmetic of the coefficients
def coef(a, n, sg):
    c = [mp.mpf(1)]
    for q in range(1, n+1): c.append(sg*a/q*mp.fsum((q-p)*c[p] for p in range(q)))
    return c
def dist2(v, B):
    if not B: return mp.fsum(t*t for t in v)
    G = lambda X: mp.det(mp.matrix(len(X), len(X)) + mp.matrix([[mp.fsum(p*q for p, q in zip(x, y)) for y in X] for x in X])); return G([v]+B)/G(B)
er = mp.mpf(0); mn = mp.inf; mp.mp.dps = 60
for _ in range(60):
    k = random.randint(2, 9); J = sorted(random.sample(range(k), random.randint(0, k-1))); a = mp.mpf(random.uniform(.05, 9)); F = lambda a: dist2([coef(a, k, -1)[k-i] for i in range(k+1)], [[coef(a, k, -1)[j-i] if i <= j else mp.mpf(0) for i in range(k+1)] for j in J]); E = coef(a, k, 1); I = [k-i for i in range(k) if i not in J]
    er = max(er, abs(F(a)*dist2([mp.mpf(1)]+[mp.mpf(0)]*k, [[E[j-i] if i <= j else mp.mpf(0) for i in range(k+1)] for j in I])-1)); h = mp.mpf(10)**-15; mn = min(mn, (F(a+h)-F(a-h))/(2*h))
print('(8.2): largest error %s; smallest derivative of the squared distance in 60 random cases: %s' % (mp.nstr(er, 2), mp.nstr(mn, 3)))
