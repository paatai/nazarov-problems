# Curated by Paata Ivanisvili
"""Second program for the interior position (dimensions 65 to 76), part 1: constants of the position (SYSTEM.md Section 2, NOTE_VT.md), parity constants (4), slices (5), heat flow (6), tails (7).
Written from the formulas after an own derivation; ball arithmetic (python-flint, 160 bits). No function of the first program is called."""
import math, json, functools
from flint import arb, fmpq, fmpz_poly, fmpq_poly, ctx
ctx.prec = 160
def q(s):
    if isinstance(s, (int, fmpq)): return fmpq(s)
    s = str(s)
    if '/' in s: a, b = s.split('/'); return fmpq(int(a), int(b))
    if 'e' in s or 'E' in s:
        m, e = s.lower().split('e'); r = q(m); return r*fmpq(10)**int(e)
    if '.' in s: a, b = s.split('.'); neg = a.startswith('-'); v = fmpq(int((a.replace('-', '') or '0')+b), 10**len(b)); return -v if neg else v
    return fmpq(int(s))
def r(s): return arb(q(s))
def hi(x): return arb(arb(x).upper())
def low(x): return arb(arb(x).lower())
def mn(*v):       # upper bound of a minimum of numbers with these upper bounds
    b = hi(v[0])
    for x in v[1:]:
        x = hi(x); b = x if bool(x < b) else b
    return b
def mx(*v):       # upper bound of a maximum
    b = hi(v[0])
    for x in v[1:]:
        x = hi(x); b = x if bool(x > b) else b
    return b
def cell(a, b): return arb(a).union(arb(b))
PI = arb.pi()
def exp(x): return arb(x).exp()
def lnbeta(a, b): return arb(a).lgamma()+arb(b).lgamma()-arb(a+b).lgamma()
def a_max(n): N = arb(n); return N/2*(PI*(N+2)).log()-(N/2+1).lgamma()-r('1.2296')*N
def kap_ratio2(n): N = arb(n); return PI*(2*((N+1)/2).lgamma()-2*(N/2+1).lgamma()).exp()        # (kappa_n/kappa_{n-1})^2
def CE(n): return r('5.568') if n >= 75 else r('5.36')
def K4(n): return r('28.223') if n >= 75 else r('24.48')
def CAPC(n): return r('1.32') if n >= 66 else r('1.35')
def var_uniform(n, S2):   # Var Q for the uniform law, S2>=|S-Id|^2: Letwin, and Lemma 2 with the constant for even laws
    N = arb(n); xi1 = (N+3)*(N+4)/((N+1)*(N+2)); v = hi((1+8*(N+S2)/N**2)/xi1-1); c = CE(n)
    if bool(S2 < r('.43')*N): v = mn(v, (1+((c*N).sqrt()+((8-c)*S2).sqrt())**2/N**2)/xi1-1)
    return v
def cov_e(n, s, S2):      # upper bound of Cov(T_e^2,Q), e eigenvector with eigenvalue <=s
    N = arb(n); xi = (N+3)*(N+4)/((N+1)*(N+2))-1; return hi((8*s/N-xi+((8-xi)*(8*(N+S2)/N**2-xi)).sqrt())/(2*(1+xi)))
def chi(R): return (R+2)/(2*R*(1+R)**2)
def position(n):
    """2.2: h with both signs proved; bounds of delta/n, |S-Id|^2/n, |S|_op"""
    N = arb(n); l = r('.45'); a = hi(a_max(n)/N); ball = (N/(N+2))**(N/2)
    for k in range(170, 241):
        h = arb(fmpq(k, 100)); qh = low((h-1-h.log())/(h-1)**2); D = hi(-((1-l)*h.log()+(h-1)*l.log())/(2*(h-l))); d = hi((h-1)*(1-l))
        for _ in range(12):
            L = exp(-a-D); u = L*exp(-4/N); assert bool(u < 1); xi1 = (N+3)*(N+4)/((N+1)*(N+2)); vq = hi((1+8*(1+d)/N)/xi1-1)
            bs = hi(1+chi(u)*vq+ball*exp(-4)/((N-1)*u)); D = mn(D, bs-1); d = mn(d, 2*D/qh)
        L = exp(-a-D); op = hi(bs*(1+cov_e(n, h, N*d))**r('1.5'))
        if bool(op < h) and bool(low(L**(3*N/(N-1))) > l): return dict(h=k, D=D, d=d, op=op, bs=bs)
    raise ValueError('position not proved')
def wj(j, c, n): N = n+j; return (lambda t: t**(j+1)*(1+c*(t-1))**(-N)), (lambda t: (j+1)/t-N*c/(1+c*(t-1))), (lambda t: -(j+1)/t**2+N*c*c/(1+c*(t-1))**2)
def sup_low(fun, t1, n, L, m=60):
    """sup_{t<t1} fun(t)_+ t^{n-1}/L^n, fun<=1"""
    a = r('.6'); best = hi(a**(n-1)/L**n); st = (t1-a)/m
    if not bool(st > 0): return best
    for i in range(m):
        v = hi(fun(cell(a+st*i, a+st*(i+1)))); best = mx(best, v*(a+st*(i+1))**(n-1)/L**n) if bool(v > 0) else best
    return best
def psi_(t): m = t+1/t; return m+1/(m+2)
def phi_(t): return (t+2)/2+3/(4*t+2)
def A2_(n, L, Vt, m0, U0, tm):
    N = arb(n); best = None; w4 = wj(4, arb(3)/(N+2), n)[0]
    for i in range(4):
        l = low(L*exp(arb(i)/N))
        if bool(l > r('1.04')) or not bool(w4(tm) > w4(l)): continue
        assert bool(l >= r('.76')); f0 = r('2.2') if bool(l > r('.94')) else arb(3); Fa = N*(N+1)/((N+2)*(N+3)*U0*w4(l)); den = 1-Fa*(m0+r('.12')*Vt)
        if bool(den > 0): v = hi((8*Fa+2*f0*exp(i-1)*N/((N-1)*(N+2)*l)+2*m0)/den); best = v if best is None else mn(best, v)
    return best
def entry(n, P):
    """2.3 for 0<a<=P; loop of proved bounds"""
    N = arb(n); st = position(n); rr = hi(arb(P)/N); C0 = CAPC(n); TC = r('3.2'); ball = (N/(N+2))**(N/2); xi1 = (N+3)*(N+4)/((N+1)*(N+2)); w4 = wj(4, arb(3)/(N+2), n)[0]
    dp, S2, al, bs = hi(N*st['D']), hi(N*st['d']), st['op'], st['bs']; VQ = Vt = b = None; c4 = 6*(N+1)*(N+2)/((N+3)*(N+4)); conv = N/(N-1)*(N/(N+2)).sqrt()
    tmaxf = lambda al: hi(C0*(6*(N+1)*al/(PI*(N+2))).sqrt())
    upd = lambda x, y: hi(y) if x is None else mn(x, y)
    for _ in range(14):
        L = low(exp(-(rr+dp/N))); tm = tmaxf(al); assert bool(tm < TC); VQ = upd(VQ, var_uniform(n, S2)); Vt = upd(Vt, N*(N+4)/(N+2)**2*(1+VQ)-1)
        m0 = hi(r('.75')**(n-1)/L**n); U0 = low(1-3*r('.67')**(n-1)/L**n); A2 = A2_(n, L, Vt, m0, U0, tm); b = hi(1/(1-m0-r('.6')*Vt))
        for k in range(8):
            t1 = low(L*exp(-arb(k)/N))
            if bool(t1 < r('.7')): break
            r1 = (t1+2)/(2*t1*(t1+1)**2); b = mn(b, 1/(1-r1*Vt-sup_low(lambda t: (t+2)*(1-t)**2/2-r1*t*(1-t*t)**2, t1, n, L)))
            r3 = mx(psi_(t1), psi_(tm)); S2 = mn(S2, A2*(b*b*sup_low(lambda t: (1-t**3)**2-r3*t*(1-t*t)**2, t1, n, L)+b*Vt*r3))
        S2 = mn(S2, A2*(b*b*m0+b*Vt*mx(psi_(r('.75')), psi_(tm))))
        sm = low(L**(3*N/(N-1))); ka = hi((sm-1-sm.log())/(2*(1-sm)**2)); dp = mn(dp, ka*S2)
        a, c = r('.5'), arb(1)          # chi(Rc)<=.51 strictly
        for _ in range(60):
            m = arb(((a+c)/2).mid())
            if bool(chi(m) < r('.51')): c = m
            else: a = m
        ex = N*r('.6')**(n-1)/(N-1); h = (c-r('.6'))/80
        for k in range(80): x = r('.6')+h*k; ex += (chi(x)-r('.51'))*(1-x*x)**2*((x+h)**n-x**n)
        bs = mn(bs, 1+r('.51')*VQ+ex*ball/L**n, conv*b)
        for _ in range(8): al = mn(al, bs*(1+cov_e(n, al, S2))**r('1.5'))
        for _ in range(3):
            H2 = 8*al**2+S2; c0 = b*b*A2+b*H2/4; den = 1-5*ka*c0/(N-1)
            if not bool(den > 0): break
            ds = hi(N*rr/((N-1)*den)); S2 = mn(S2, (111*b*b*A2+69*b*H2)*ds/40); l = low(L*exp(1/N)); l = arb(1) if bool(l > 1) else l; assert bool(w4(tm) > w4(l)) and bool(l >= r('.76'))
            De = 6*N*(N+1)/((N+2)*(N+3)*U0*w4(l))+9/((N-1)*l)+3*m0-1; He = c4*al**2-2*al+1+VQ+2*((c4-1)*al**2*VQ).sqrt(); al = mn(al, 1+((111*b*b*De+69*b*He)*ds/40).sqrt())
            T0 = tmaxf(al); D0 = hi(b*T0*(T0+1)**2/phi_(T0)*ds); Vt = mn(Vt, D0); VQ = mn(VQ, (N+2)**2/(N*(N+4))*(1+D0)-1)
            if bool(ds < 1): b = mn(b, 1/(1-ds)); bs = mn(bs, conv*b)
            dp = mn(dp, ka*S2)
    L = low(exp(-(rr+dp/N))); tm = tmaxf(al); m0 = hi(r('.75')**(n-1)/L**n); U0 = low(1-3*r('.67')**(n-1)/L**n); A2 = A2_(n, L, Vt, m0, U0, tm)
    assert bool(tm < TC) and bool((PI*(N+2)/(6*(N+1)*al)).sqrt()/b > r('.5'))
    return dict(L=L, dp=dp, S2=S2, al=al, VQ=VQ, Vt=Vt, A2=A2, b=b, bs=bs, tm=tm, Rm=hi(tm*((N+2)/N).sqrt()), m0=m0, U0=U0, ka=ka)
