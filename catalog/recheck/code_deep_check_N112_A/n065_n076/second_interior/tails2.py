# Curated by Paata Ivanisvili
"""Second program, part 3: tails (SYSTEM.md 7).  T_k=C_k sup_e E_mu|F_k+p|(X_e^2/n), kernels from data/kernels.json (numbers only; proved here by Bernstein coefficients)."""
from consts import *
from slices2 import rjs, el
_ker = None
def kernels(n, k, path='/tmp/w65/rel/interior/data/kernels.json'):
    global _ker
    if _ker is None: _ker = json.load(open(path))['kernels']
    return [(m, [q(z) for z in c], q(a), q(b)) for m, c, a, b in _ker[str(n)][str(k)]]
def bern_pos(p, depth=40):
    """rational polynomial p>0 on [0,1]: Bernstein coefficients, de Casteljau subdivision (exact)"""
    d = p.degree(); b = [sum((p[i]*fmpq(math.comb(j, i), math.comb(d, i)) for i in range(j+1)), fmpq(0)) for j in range(d+1)]; st = [(b, 0)]
    while st:
        b, dp = st.pop()
        if all(x > 0 for x in b): continue
        if b[0] <= 0 or b[-1] <= 0 or dp > depth: return False
        L, R, c = [b[0]], [b[-1]], b
        while len(c) > 1: c = [(x+y)/2 for x, y in zip(c, c[1:])]; L.append(c[0]); R.append(c[-1])
        den = 1; st += [(L, dp+1), (R[::-1], dp+1)]
    return True
def moment(n, j):
    v = fmpq(1)
    for i in range(j): v *= fmpq(2*i+1, n+2*i)
    return v
def mult_t(n, j, i):          # multiplier of (u.w)^{2j} on degree 2i
    if i > j: return fmpq(0)
    v = moment(n, j)
    for p in range(i): v *= fmpq(2*(j-p), n+2*(j+p))
    return v
def bco(i):                   # [s^i] (1-3s/4)(1-s)^{-5/2}
    c = lambda m: math.prod([fmpq(2*t+5, 2*(t+1)) for t in range(m)], start=fmpq(1)) if m >= 0 else fmpq(0)
    return c(i)-fmpq(3, 4)*c(i-1)
_kv = {}
def kernel_ok(n, k, m, c, l0, l1):
    """multipliers of F_k+p in degrees 0..k-2 are >=0; |F_k+p|<=F_k[1-(1-s)^m]^3+lam0+lam1 s, scaled by n^{k/2}, times (1-s)^{5/2}, z=(1-s)^{1/2}"""
    h = k//2; assert len(c) == h and 2*m >= 5
    for i in range(h):
        t = sum((bco(j)*mult_t(n, h+j, i) for j in range(60)), fmpq(0))*fmpq(n)**h+sum((c[l]*fmpq(n)**l*mult_t(n, l, i) for l in range(h)), fmpq(0))
        if t < 0: return False
    z = fmpq_poly([0, 1]); s = 1-z**2; w = z**(2*m); F = (n*s)**h*(1-s*fmpq(3, 4)); p = sum((c[l]*(n*s)**l for l in range(h)), fmpq_poly([0])); la = l0+l1*n*s
    up_ = (la-p)*z**5-F*(1-(1-w)**3); dn = (la+p)*z**5+F*(1+(1-w)**3)        # F*(1-(1-w)^3) contains the factor z^5
    for f in (up_, dn):
        k0 = 0
        while f[k0] == 0: k0 += 1
        g = fmpq_poly([f[i] for i in range(k0, f.degree()+1)])
        if not bern_pos(g): return False
    return True
def gfun(k, m): return lambda y: y**(k//2)*(1+y/4)*(1+y)**(1-k//2)*(1-(1+y)**(-m))**3
_cv = {}
def g_convex(k, m, top=32):
    """g increasing and convex on [0,top]: g=y^{k/2+3}*G(y), G smooth and positive; test (yL')>0 and (yL')^2+y^2L''>0 with L=log g"""
    if (k, m) in _cv: return _cv[k, m]
    p = k//2+3; st = [(fmpq(i, 4), fmpq(i+1, 4)) for i in range(4*top)]; ok = True
    while st and ok:
        a, b = st.pop(); y = cell(a, b); v = 1/(1+y); S = sum((v**j for j in range(1, m+1)), arb(0)); S1 = -sum((j*v**(j+1) for j in range(1, m+1)), arb(0)); S2 = sum((j*(j+1)*v**(j+2) for j in range(1, m+1)), arb(0))
        d1 = p+y/(4+y)-(k//2-1)*y*v+3*y*S1/S; d2 = -p-(y/(4+y))**2+(k//2-1)*(y*v)**2+3*(y*y*S2/S-(y*S1/S)**2)
        if bool(d1 > 0) and bool(d1*d1+d2 > 0): continue
        if b-a < fmpq(1, 10**5): ok = False
        c = (a+b)/2; st += [(a, c), (c, b)]
    _cv[k, m] = ok; return ok
def tilt_ok(k, J2, g0):
    """3 log(1+x)-(k-2)log(1-x/J2)-g0 x>=0 on [0,J2): zero at x=0; near 0 by the derivative, then by subdivision, last piece directly"""
    f = lambda x: 3*(1+x).log()-(k-2)*(1-x/J2).log()-g0*x; d = lambda x: 3/(1+x)+(k-2)/(J2-x)-g0; N = 200; i = 0
    while i < N-1 and bool(d(cell(J2*i/N, J2*(i+1)/N)) > 0): i += 1          # f increases from 0 up to J2 i/N
    st = [(J2*j/N, J2*(j+1)/N, 0) for j in range(i, N-1)]
    if i == 0: return False
    while st:
        a, b, dp = st.pop()
        if bool(f(cell(a, b)) > 0): continue
        if dp > 24: return False
        c = (a+b)/2; st += [(a, c, dp+1), (c, b, dp+1)]
    return bool((k-2)*arb(N).log() > g0*J2)
_om = {}
def omega_line(g0):
    """exp(g0(1-R^2)/2)>=1/R+((g0-1)/2)(1-R^2) for R>=.61"""
    if g0 in _om: return _om[g0]
    g = r(g0); f = lambda R: exp(g*(1-R*R)/2)-1/R-(g-1)/2*(1-R*R); f2 = lambda R: (g*g*R*R-g)*exp(g*(1-R*R)/2)-2/R**3+g-1; ok = bool(f2(cell(r('.93'), r('1.07'))) > 0) or all(bool(f2(cell(r('.93')+arb(i)/500, r('.93')+arb(i+1)/500)) > 0) for i in range(70))
    for a, b in (('.61', '.93'), ('1.07', '3.1')):
        a, b = r(a), r(b); ok &= all(bool(f(cell(a+(b-a)*i/2000, a+(b-a)*(i+1)/2000)) > 0) for i in range(2000))
    _om[g0] = ok and bool(4*(g-1) > 1); return _om[g0]
_tt = {}
def exp_law(n, g0):
    """t and a lower bound of int e^{-tx-g0x^2/2n} such that the second moment of the normalised density is >=b_1(g0)"""
    if (n, g0) in _tt: return _tt[n, g0]
    old = ctx.prec; ctx.prec = 300; g = r(g0); b1 = hi(exp((g-3)/2)*(3/g)**r('1.5')*(1+r('1e-5'))); s = g/(2*n)
    def mom(t): z = t/(2*s.sqrt()); I0 = (PI/s).sqrt()/2*(z*z).exp()*z.erfc(); I1 = (1-t*I0)/(2*s); return I0, (I0-t*I1)/(2*s)
    a, b = arb(.3), arb(3)
    for _ in range(60):
        m = arb(((a+b)/2).mid()); I0, I2 = mom(m)
        if bool(I2 >= b1*I0): a = m
        else: b = m
    I0, I2 = mom(a); assert bool(I2 >= b1*I0); ctx.prec = old; _tt[n, g0] = (a, low(I0)); return _tt[n, g0]
def row_int(n, k, m, E, g0, M=160):
    N = arb(n); L, J0 = E['L'], arb(fmpq(math.ceil(float(E['Rm'])*1000+1), 1000)); g = gfun(k, m); bb = k+7; assert bool(2*N/(N-1)*r('.61')**(n-1)/L**n < r('1e-7')) and omega_line(g0) and bool(J0 >= E['Rm'])
    t, Bn = exp_law(n, g0); lam = t*N.sqrt(); dens = 2*(N-1)/kap_ratio2(n).sqrt()*(N/(N+2))**(N/2); dx = J0/M; x = [dx*i for i in range(M+1)]; G = r(g0); ls, ex = [], arb(0)
    for i in range(1, M+1):
        l = low(L*exp(-mn(15*x[i], arb(28))/N)); assert bool(l <= 1); ls.append(l); ex += g(x[i]**2/l**2)*l**(n-2)/L**n*(1/(N-1-bb)-1/(N-1))*dx
    assert bool((J0/ls[-1])**2 < 32); B = lambda i, s: hi(exp(G/2*(ls[i]**2-1))*g(s/ls[i]**2)/ls[i])
    v = [mx(*([B(i-1, x[i]**2)] if i else []), *([B(i, x[i]**2)] if i < M else [])) for i in range(M+1)]; S, sl = v[0], arb(0)
    for j in range(M):
        nw = mx(sl, (v[j+1]-v[j])/(x[j+1]**2-x[j]**2)); S += (nw-sl)*exp(-lam*x[j])*(2*x[j]/lam+2/lam**2); sl = nw
    return hi((1+2*E['VQ'])/(t*Bn)*S+dens*ex)
def L1_ok():
    """w'_{k+2i}<=w'_k b_i: direct for i<=400, and for i>400 the sign of the increment (polynomial of degree 2, checked by its coefficients) plus the limit"""
    ok = True; wp = lambda j: fmpq(j*j*math.comb(j, j//2), 2**j)
    for k in (8, 10, 12, 14):
        ok &= all(wp(k+2*i) <= wp(k)*bco(i) for i in range(401)); i = fmpq_poly([0, 1]); j = k+2*i; Np = (2*i+3)*(i+7)*j*j-(j+2)*(j+1)*(2*i+2)*(i+6); assert Np.degree() <= 2
        if Np[2] > 0: ok &= all(Np(fmpq(401)+t) > 0 for t in (0, 1)) and Np.derivative()(fmpq(401)) > 0          # the quotient decreases from i=401 on
        else: ok &= Np(fmpq(401)) < 0 and Np.derivative()(fmpq(401)) < 0 and 12/wp(k) < 1                           # it increases to its limit 12/w'_k
    return ok
def tails(n, E):
    N = arb(n); J2 = (arb(fmpq(math.ceil(float(E['Rm'])*1000+1), 1000)))**2; T = {}
    for k in (8, 10, 12, 14):
        Ck = arb((n-4)*(n-6))*fmpq(k*k*math.comb(k, k//2), 2**k); g0 = next(g for g in ('3', '2.8', '2.6', '2.4', '2.2', '2') if tilt_ok(k, J2, r(g))); vals = []
        for m, c, a, b in kernels(n, k):
            if (n, k, m, str(c)) not in _kv: _kv[n, k, m, str(c)] = kernel_ok(n, k, m, c, a, b) and g_convex(k, m)
            assert _kv[n, k, m, str(c)], 'kernel'; vals.append(Ck*(row_int(n, k, m, E, g0)+arb(a+b)/N**(k//2)))
        T[k] = mn(*vals)
    om = {k: hi(arb(el(n, k)*rjs(n)[k])**2) for k in T}; return T, om
