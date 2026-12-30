# Curated by Paata Ivanisvili
"""Row integrals T_k, k=8,10,12,14, for the tails sum_{j>=k} w_j (SYSTEM.md, Section 7), ball arithmetic.
usage: python3 tail.py n P     prints T_8,T_10,T_12,T_14 for 0<a<=P
R<=Rmax by the entry bounds, so J0=Rmax (rounded up) leaves no contribution of large R."""
import sys, math
from flint import arb, ctx, fmpq
from entry import up, lo, amin, amax, Q as D, refine, interior, f

def g_corr(y):   # main.tex l. 2960
    return y**5*(100+83*y+13*y*y)/(100*(1+y)**5)*(1-(1+y)**(-4))**3
def g_basic(k):
    return lambda y: y**(k//2)*(1+y/4)/(1+y)**(k//2-1)

def wprime(k): return fmpq(k*k*math.comb(k, k//2), 2**k)

_cv = {}
def convex_ok(kind, k, m=0, ymax=32):
    """g increasing and convex on [0,ymax]: with g=y^p*(smooth), test y L'>0 and (y L')^2+y^2 L''>0, L=log g, by intervals.
    kind 'basic': y^{k/2}(1+y/4)(1+y)^{-(k/2-1)}; 'own': the same times (1-(1+y)^-m)^3=y^3 S^3, S=sum_{j<=m}(1+y)^-j; 'corr': l. 2960 (m=4)"""
    key = (kind, k, m)
    if key in _cv: return _cv[key]
    def test(y):
        u = 1/(1+y)
        if kind == 'corr': p = 8; q0 = 100+83*y+13*y*y; a = y*(83+26*y)/q0; b = y*y*26/q0-a*a; a -= 5*y*u; b += 5*(y*u)**2; mm = 4
        else:
            p = k//2+(3 if kind == 'own' else 0); a = y/(4+y)-(k//2-1)*y*u; b = -(y/(4+y))**2+(k//2-1)*(y*u)**2; mm = m
        if kind != 'basic':
            S = sum((u**j for j in range(1, mm+1)), arb(0)); S1 = -sum((j*u**(j+1) for j in range(1, mm+1)), arb(0)); S2 = sum((j*(j+1)*u**(j+2) for j in range(1, mm+1)), arb(0))
            r = y*S1/S; a += 3*r; b += 3*(y*y*S2/S-r*r)
        yL1 = p+a; y2L2 = -p+b
        return bool(yL1 > 0) and bool(yL1**2+y2L2 > 0)
    st = [(arb(i)/8, arb(i+1)/8, 0) for i in range(8*ymax)]; ok = True
    while st and ok:
        a_, b_, d = st.pop()
        if test(a_.union(b_)): continue
        if d > 16: ok = False
        c_ = (a_+b_)/2; st += [(a_, c_, d+1), (c_, b_, d+1)]
    _cv[key] = ok; return ok
def mono_ok(k, J0, g0='3'):
    """3 log(1+x)-(k-2) log(1-x/J0^2)-g0 x >= 0 on [0,J0^2) (comparison (7.4) with l=1, the worst case)"""
    J2 = J0*J0; s3 = arb(3).sqrt()+arb(k-2).sqrt(); g_ = D(g0)
    if bool(s3**2/(1+J2) >= g_): return True
    F1 = lambda x: 3/(1+x)+(k-2)/(J2-x)-g_
    F = lambda x: 3*(1+x).log()-(k-2)*(1-x/J2).log()-g_*x
    st = [(J2*i/200, J2*(i+1)/200, 0) for i in range(199)]
    while st:
        a, b, d = st.pop(); x = a.union(b)
        if bool(b < 0.6) and bool(F1(x) > 0): continue      # increasing from F(0)=0
        if bool(F(x) > 0): continue
        if d > 22: return False
        c = (a+b)/2; st += [(a, c, d+1), (c, b, d+1)]
    return bool(-(k-2)*(arb(1)/200).log() > g_*J2)           # last piece

_oc = {}
def omega_ok(g0):
    """e^{g0(1-R^2)/2}-1/R-((g0-1)/2)(1-R^2)>=0 for R>=.61: double root at 1 (second derivative); beyond R=3: ((g0-1)/2)(R^2-1)>1/R"""
    if g0 in _oc: return _oc[g0]
    g = D(g0); F = lambda R: (g*(1-R*R)/2).exp()-1/R-(g-1)/2*(1-R*R); F2 = lambda R: (g*g*R*R-g)*(g*(1-R*R)/2).exp()-2/R**3+(g-1)
    ok = True; st = [(D('.61')+arb(i)*D('.01'), D('.61')+arb(i+1)*D('.01'), 0) for i in range(0, 250)]
    while st and ok:
        a, b, d = st.pop(); x = a.union(b)
        if bool(b < D('1.06')) and bool(a > D('.94')):
            if bool(F2(x) > 0): continue
        elif bool(F(x) > 0): continue
        if d > 16: ok = False
        c = (a+b)/2; st += [(a, c, d+1), (c, b, d+1)]
    _oc[g0] = ok and bool((g-1)/2*8 > 1); return _oc[g0]
def b1_of(g0):
    """E_Omega YY^T<=b1 Id for Omega=e^{g0(1-Q)/2}, 2<=g0<=3 (SYSTEM.md 7.2(iv)); the part R<.61 is <10^-7 (asserted in row_integral)"""
    assert omega_ok(g0); g0 = D(g0); return up(((g0-3)/2).exp()*(3/g0)**D('1.5')*(1+arb(10)**-5))

def second_moment_ge(t, n, target, g0='3'):
    """certify E x^2 >= target for density ~ exp(-t x-g0 x^2/(2n)) on x>0. returns lower bound Bstar of the normalising integral or None.
    closed forms with erfc: with s=g0/(2n): I0=int e^{-tx-sx^2}, I1=(1-t I0)/(2s), I2=(I0-t I1)/(2s)."""
    s = D(g0)/(2*n)
    z = t/(2*s.sqrt())
    I0 = (arb.pi()/s).sqrt()/2*(z*z).exp()*z.erfc()
    I1 = (1-t*I0)/(2*s); I2 = (I0-t*I1)/(2*s)
    return lo(I0) if bool(I2 >= target*I0) else None

_ct = {}
def choose_t(n, b1, g0='3'):
    key = (n, g0, float(b1.mid()))
    if key in _ct: return _ct[key]
    old = ctx.prec; ctx.prec = 256
    l, h = 0.5, 2.0
    for _ in range(60):
        m = (l+h)/2
        if second_moment_ge(arb(m), n, b1, g0) is not None: l = m
        else: h = m
    B = second_moment_ge(arb(l), n, b1, g0)
    ctx.prec = old; _ct[key] = (arb(l), B); return _ct[key]

def row_integral(n, L, VQ, Rmax, g, bexp, M=230, g0='3'):
    """upper bound of E h^{-1} g(q^2/h^2) under the uniform law, R<=Rmax, tilt exponent g0"""
    N = arb(n); b1 = arb(1)+arb(10)**-5 if g0 == '3' else b1_of(g0)
    assert bool(2*N/(N-1)*D('.61')**(n-1)/L**n < arb(10)**-7)      # part R<.61 of E(1/R+c(1-Q)-Omega)_+
    J0 = arb(math.ceil(float(Rmax.upper())*1000+1)/1000)
    t, Bst = choose_t(n, b1, g0); lam = t*N.sqrt()
    # density constant 2(n-1) kappa_{n-1}/kappa_n (n/(n+2))^{n/2}
    dens = up(2*(N-1)*((N/2+1).lgamma()-((N+1)/2).lgamma()).exp()/arb.pi().sqrt()*(N/(N+2))**(N/2))
    dx = J0/M
    xs = [dx*i for i in range(M+1)]
    ls = []; E = arb(0)
    for i in range(1, M+1):
        d = amin(15*xs[i], arb(28)); l = lo(L*(-d/N).exp()); ls.append(l)
        assert bool(l <= 1)
        E += (l**(n-1)/L**n)*(1/(N-1-bexp)-1/(N-1))/l*g(xs[i]**2/l**2)*dx
    E = up(E*dens); assert bool((J0/ls[-1])**2 < 32)      # range of convex_ok
    def Bi(i, s):
        l = ls[i-1]
        return up((D(g0)/2*(l*l-1)).exp()*g(s/l**2)/l)
    v = []
    for i in range(M+1):
        s = xs[i]**2; c = []
        if i >= 1: c.append(Bi(i, s))
        if i < M: c.append(Bi(i+1, s))
        v.append(amax(*c))
    b = []; prev = arb(0)
    for j in range(M):
        sl = up((v[j+1]-v[j])/(xs[j+1]**2-xs[j]**2)); prev = amax(prev, sl); b.append(prev)
    S = v[0]; pb = arb(0)
    for j in range(M):
        S += (b[j]-pb)*(-lam*xs[j]).exp()*(2*xs[j]/lam+2/lam**2); pb = b[j]
    main = (1+2*VQ)/(t*Bst)*S
    return up(main+E), up(E)

def T_bounds(n, ent, M=230):
    N = arb(n); L, VQ, Rm = ent['L'], ent['VQ'], ent['Rmax']
    out = {}
    if n < 90: return T_low(n, L, VQ, Rm)
    pre = lambda k: arb((n-4)*(n-6))*arb(wprime(k))
    J0 = arb(math.ceil(float(Rm.upper())*1000+1)/1000)
    assert bool((D('2.6').sqrt()+D('8.4').sqrt())**2/(1+J0*J0) > 3) and all(mono_ok(k, J0) for k in (8, 10, 12, 14)) and convex_ok('corr', 10)
    assert all(convex_ok('basic', k) for k in (8, 10, 12, 14))
    m10b, _ = row_integral(n, L, VQ, Rm, g_basic(10), 11, M=M)
    out['10basic'] = out[10] = up(pre(10)*m10b)
    N0 = 126
    if n <= N0:       # the corrected kernel of main.tex l. 2908-2929 (proved in lemmas.py)
        m10, _ = row_integral(n, L, VQ, Rm, g_corr, 17, M=M)
        out[10] = amin(out[10], pre(10)*(m10+(280+arb(900*N0)/n)/arb(N0)**5))
    for k in (8, 12, 14):
        m, _ = row_integral(n, L, VQ, Rm, g_basic(k), k+1, M=M)
        out[k] = up(pre(k)*m)
    for k in (8, 10, 12, 14):
        for mm, lam in own_kernels(n, k):
            m, _ = row_integral(n, L, VQ, Rm, g_own(k, mm), k+7, M=M)
            out[k] = amin(out[k], pre(k)*(m+lam))
    return out

def T_low(n, L, VQ, Rm, M=160):
    """n<90: for every k the largest admissible tilt g0, the positive kernel and the kernels stored for (n,k)"""
    J0 = arb(math.ceil(float(Rm.upper())*1000+1)/1000); out = {}
    for k in (8, 10, 12, 14):
        pre = arb((n-4)*(n-6))*arb(wprime(k)); assert convex_ok('basic', k); st = own_kernels(n, k)
        g0 = next(g for g in ('3', '2.8', '2.6', '2.4', '2.2', '2') if mono_ok(k, J0, g))
        if not st: out[k] = up(pre*row_integral(n, L, VQ, Rm, g_basic(k), k+1, M=M, g0=g0)[0])
        for mm, lam in st:
            m, _ = row_integral(n, L, VQ, Rm, g_own(k, mm), k+7, M=M, g0=g0); v = up(pre*(m+lam)); out[k] = v if k not in out else amin(out[k], v)
    return out

_own = {}
def g_own(k, m): return lambda y: y**(k//2)*(1+y/4)/(1+y)**(k//2-1)*(1-(1+y)**(-m))**3
def own_kernels(n, k):
    """verified corrected kernels: list of (m, lam0+lam1/n in the original scale)"""
    if (n, k) not in _own:
        import kernels
        out = []
        for m, c, l0, l1 in kernels.stored(n, k):
            assert convex_ok('own', k, m) and kernels.verify(n, k, m, c, l0, l1), 'kernel'
            out.append((m, up((arb(l0)+arb(l1))/arb(n)**(k//2))))
        _own[(n, k)] = out
    return _own[(n, k)]

def psi_ud(i):
    """u=psi(e^i-1), d=-psi'(e^i-1), psi(x)=int_0^1 (1-v)/(1+v x) dv = ((1+x)log(1+x)-x)/x^2"""
    i = arb(i)
    if bool(i == 0): return arb(1)/2, arb(1)/6
    x = i.exp()-1
    u = ((1+x)*i-x)/x**2
    # psi' = [ (log(1+x)+1-1) x^2 - 2x((1+x)log(1+x)-x) ]/x^4 = [x log(1+x) -2(1+x)log(1+x)+2x]/x^3
    d = -(x*i-2*(1+x)*i+2*x)/x**3
    return u, d

if __name__ == '__main__':
    n = int(sys.argv[1]); P = sys.argv[2]; ent = refine(n, r_plus=D(P)/n, start=interior(n)); print('L', f(ent['L']), 'T', {k: f(v, 5) for k, v in T_bounds(n, ent).items()})
