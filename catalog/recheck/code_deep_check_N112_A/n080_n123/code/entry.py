# Curated by Paata Ivanisvili
"""Position and entry constants (SYSTEM.md, Section 2), ball arithmetic.
usage: python3 entry.py [n0 n1]      prints, for every n, bounds valid for every 0<a<=a_n
Every number is an arb upper or lower bound."""
import sys, functools
from fractions import Fraction
from flint import arb, ctx, fmpq
ctx.prec = 128

def up(x):  # exact upper bound as arb
    return arb(x.upper()) if isinstance(x, arb) else arb(x)
def lo(x):
    return arb(x.lower()) if isinstance(x, arb) else arb(x)
def amin(*xs):
    """upper bound of the minimum of upper bounds: smallest .upper()"""
    b = None
    for x in xs:
        u = up(x)
        if b is None or bool(u < b): b = u
    return b
def amax(*xs):
    b = None
    for x in xs:
        u = up(x)
        if b is None or bool(u > b): b = u
    return b
@ functools.lru_cache(maxsize=None)
def Q(s):  # decimal string -> exact rational -> arb
    f = Fraction(s)
    return arb(fmpq(f.numerator, f.denominator))
PI = arb.pi()

def a_end(n):
    """a_n = n/2 log(pi(n+2)) - log Gamma(1+n/2) - 1.2296 n"""
    return arb(n)/2*(PI*(n+2)).log() - (1+arb(n)/2).lgamma() - Q('1.2296')*n

def chi(R): return (R+2)/(2*R*(1+R)**2)

H100 = {}
def interior(n):
    """interior position with l=.45 and h=1.81 (n>=90), h=1.70, 1.71, ... (n<90, the first h that works): upper bounds D>=delta/n, d>=|S-1|^2/n, alpha.
    Raises an error if the two active signs are not proved."""
    N = arb(n); l = Q('.45'); eta = arb(fmpq((n+3)*(n+4), (n+1)*(n+2))); xi = eta-1; ball = (N/(N+2))**(N/2)
    ra = Q('.18934') if n >= 90 else up(a_end(n)/N)
    assert bool(a_end(n)/N <= ra)
    for h100 in ([181] if n >= 90 else range(170, 241)):
        h = arb(fmpq(h100, 100)); q = Q('.32') if n >= 90 else lo((h-1-h.log())/(h-1)**2)      # x-1-log x>=q(x-1)^2 for 0<x<=h (the quotient decreases)
        assert bool(h-1-h.log() >= q*(h-1)**2)
        D = up(-((1-l)*h.log()+(h-1)*l.log())/(2*(h-l))); d = up((h-1)*(1-l))
        for rnd in range(9 if n >= 90 else 12):
            L = (-(ra+D)).exp(); u = L*(-arb(4)/N).exp(); v = up((1+8*(1+d)/N)/eta-1); assert bool(u < 1)
            b = up(1+chi(u)*v+ball*(-arb(4)).exp()/((N-1)*u)); D = amin(D, b-1); d = amin(d, 2*D/q)
        L = (-(ra+D)).exp(); v = up((1+8*(1+d)/N)/eta-1)
        cov = up((8*h/N-xi+((8-xi)*(8*(1+d)/N-xi)).sqrt())/(2*eta)); alpha = up(b*(1+cov)**Q('1.5')); low = lo(L**(3*N/(N-1)))
        if bool(alpha < h) and bool(low > l): H100[n] = h100; return dict(D=D, d=d, alpha=alpha, low=low, b=b)
    raise ValueError('interior position not proved for n=%d' % n)

def w4(t, n):  # w_4(t)=t^5 (1+3(t-1)/(n+2))^{-n-4}
    return t**5*(1+3*(t-1)/(n+2))**(-(n+4))
def psi(t): return t+1/t+1/(t+2+1/t)
def phi(t): return (t+2)/2+3/(4*t+2)

def excess(fun, t1, n, L, cells=60):
    """sup_{0<t<t1} fun(t)_+ t^{n-1}/L^n for a function fun<=1: cells on [.6,t1], the bound 1 below .6"""
    best = up(Q('.6')**(n-1)/L**n); lo_ = Q('.6'); st = (arb(t1)-lo_)/cells
    if not bool(st > 0): return best
    for i in range(cells):
        x = lo_+st*i+st*arb(0.5, 0.5000001)
        v = fun(x)
        v = up(v)
        if bool(v > 0): best = amax(best, v*(lo_+st*(i+1))**(n-1)/L**n)
    return best

def f0_of(l):  # 1-w_4(t)/w_4(l) <= f0 (1-t/l) for .75<=t<=l (proved in lemmas.py for l>=.76)
    assert bool(l >= Q('.76'))
    return Q('2.2') if bool(l > Q('.94')) else arb(3)

def A2_bound(n, L, Vt, m0, Um, tmax):
    """A_2 with the optimal i in 0..3 (l. 2535-2551)"""
    best = None; N = arb(n)
    for i in (0, 1, 2, 3):
        ell = L*(arb(i)/N).exp()
        ell = lo(ell)
        if bool(ell > Q('1.04')): continue
        if not bool(w4(tmax, n) > w4(ell, n)): continue
        F = N*(N+1)/((N+2)*(N+3)*Um*w4(ell, n))
        den = 1-F*(m0+Q('.12')*Vt)
        if not bool(den > 0): continue
        f0 = f0_of(ell)
        A2 = (8*F+2*f0*(arb(i)-1).exp()/((N-1)*ell)*N/(N+2)+2*m0)/den
        best = up(A2) if best is None else amin(best, A2)
    return best

TCAP = lambda n: Q('2.49') if n >= 90 else Q('3.2')        # range of t in the scalar inequalities (lemmas.py L2)
def CC_of(n):
    """c/A<CC for every solution (lemmas.py L3)"""
    assert n >= 60; return Q('1.32') if n >= 66 else Q('1.35')
def refine(n, r_plus=None, CC=None, rounds=14, start=None):
    """bounds valid for a <= r_plus*n (default r_plus=a_n/n)."""
    N = arb(n); CC = CC or CC_of(n)
    st = start or interior(n)
    r = up(a_end(n)/N) if r_plus is None else up(r_plus)
    dplus = up(N*st['D']); d0 = up(N*st['d']); al = st['alpha']; bstar = st['b']
    eta = arb(fmpq((n+3)*(n+4), (n+1)*(n+2))); 
    cn4 = 24*((N+1)*(N+2))**2/((N+1)*(N+2)*(N+3)*(N+4)); c4 = cn4/4
    ball = (N/(N+2))**(N/2)
    VQ = None; Vt = None
    for it in range(rounds):
        L = lo((-(r+dplus/N)).exp())
        tmax = up(CC*(6*(N+1)*al/(PI*(N+2))).sqrt())
        assert bool(tmax < TCAP(n))
        Vr = up((1+8*(N+d0)/N**2)/eta-1)
        VQ = Vr if VQ is None else amin(VQ, Vr)
        vt = up(N*(N+4)/(N+2)**2*(1+VQ)-1)
        Vt = vt if Vt is None else amin(Vt, vt)
        m0 = up(Q('.75')**(n-1)/L**n)
        Um = lo(1-3*Q('.67')**(n-1)/L**n)
        A2 = A2_bound(n, L, Vt, m0, Um, tmax)
        b = up(1/(1-m0-Q('.6')*Vt))
        # sharper: (t+2)(t-1)^2/2 <= r V(t) + excess below t1, r=(t1+2)/(2 t1 (t1+1)^2), excess charged by sup t^{n-1}/L^n
        for k_ in range(0, 8):
            t1 = lo(L*(-arb(k_)/N).exp())
            if bool(t1 < Q('.7')): break
            r1 = (t1+2)/(2*t1*(t1+1)**2)
            exb = excess(lambda t: (t+2)*(1-t)**2/2-r1*t*(1-t*t)**2, t1, n, L)
            b = amin(b, 1/(1-r1*Vt-exb))
            r3 = amax(psi(t1), psi(tmax))
            ex3 = excess(lambda t: (1-t**3)**2-r3*t*(1-t*t)**2, t1, n, L)
            d0 = amin(d0, A2*(b*b*ex3+b*Vt*r3))
        psim = amax(psi(Q('.75')), psi(tmax))
        d0 = amin(d0, A2*(b*b*m0+b*Vt*psim))
        d = lo(L**(3*N/(N-1)))
        kap = up((d-1-d.log())/(2*(1-d)**2))
        dplus = amin(dplus, kap*d0)
        # b_*<=1+.51 Var Q+integral of (chi(R)-.51)_+(1-R^2)^2 n R^{n-1} (n/(n+2))^{n/2}/L^n ; Rc = crossing chi=.51 (chi decreases)
        a_, c_ = Q('.5'), arb(1)
        for _ in range(60):
            mm = arb((a_+c_).mid())/2
            if bool(chi(mm) > Q('.51')): a_ = mm
            else: c_ = mm
        Rc = c_
        # layer sums on [.6,Rc]; below .6 use chi(R)(1-R^2)^2<=1/R (as chi(R)(1-Q)^2=1/R-1-(1-Q)/2)
        exc = N*Q('.6')**(n-1)/(N-1); st_ = (Rc-Q('.6'))/80
        for k_ in range(80):
            r0 = Q('.6')+st_*k_; r1_ = r0+st_
            exc += (chi(r0)-Q('.51'))*(1-r0*r0)**2*(r1_**n-r0**n)
        exc = up(exc*ball/L**n)
        bs = 1+Q('.51')*VQ+exc
        conv = N/(N-1)*(N/(N+2)).sqrt()
        bstar = amin(bstar, bs, conv*b)
        for _ in range(8):
            cov = (8*al-N*(eta-1)+((9-eta)*(8*(N+d0)-(eta-1)*N**2)).sqrt())/(2*N*eta)
            al = amin(al, bstar*(1+cov)**Q('1.5'))
        # bounds from the entropy budget a-H_f<=a
        for _ in range(3):
            H2 = 8*al**2+d0
            C0 = b**2*A2+b*H2/4
            den = 1-5*kap*C0/(N-1)
            if not bool(den > 0): break
            ds = up(N*r/((N-1)*den))
            d0 = amin(d0, (111*b**2*A2+69*b*H2)*ds/40)
            ell = lo(L*(1/N).exp()); 
            if bool(ell > 1): ell = arb(1)
            assert bool(w4(tmax, n) > w4(ell, n))
            H0 = N*(N+1)/((N+2)*(N+3)*Um*w4(ell, n))
            De = 6*H0+9/((N-1)*ell)+3*m0-1
            He = c4*al**2-2*al+1+VQ+2*((c4-1)*al**2*VQ).sqrt()
            al = amin(al, 1+((111*b**2*De+69*b*He)*ds/40).sqrt())
            T0 = up(CC*(6*(N+1)*al/(PI*(N+2))).sqrt()); assert bool(T0 < TCAP(n))
            D0 = up(b*T0*(T0+1)**2/phi(T0)*ds)
            Vt = amin(Vt, D0)
            VQ = amin(VQ, D0+4*(1+D0)/(N*(N+4)))
            if bool(ds < 1):
                b = amin(b, 1/(1-ds))
                bstar = amin(bstar, conv*b)
            dplus = amin(dplus, kap*d0)
    L = lo((-(r+dplus/N)).exp())
    tmax = up(CC*(6*(N+1)*al/(PI*(N+2))).sqrt())
    m0 = up(Q('.75')**(n-1)/L**n); Um = lo(1-3*Q('.67')**(n-1)/L**n)
    A2 = A2_bound(n, L, Vt, m0, Um, tmax)
    zmin = lo((PI*(N+2)/(6*(N+1)*al)).sqrt()/b); assert bool(zmin > Q('.5'))
    # E_mu t(t^2-1)^2 <= V_t (b>=1)
    return dict(n=n, r=r, L=L, delta=dplus, d0=d0, alpha=al, VQ=VQ, Vt=Vt, A2=A2, b=b, bstar=bstar, tmax=tmax,
                Rmax=up(tmax*((N+2)/N).sqrt()), m0=m0, kappa=kap, dmin=d, zmin=zmin)

def f(x, k=6):
    return ('%.'+str(k)+'f') % float(x.mid() if isinstance(x, arb) else x)

if __name__ == '__main__':
    n0, n1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (60, 123)
    print(' n   a_n      delta/int alpha/int | L       delta   d0      alpha   VarQ     E t(t^2-1)^2 A2      b       b_*     tmax    Rmax   zmin')
    for n in range(n0, n1+1):
        st = interior(n)
        R = refine(n, start=st)
        print(n, f(a_end(n), 4), f(st['D']*n, 3), f(st['alpha'], 4), '|', *[f(R[k], 5) for k in ('L', 'delta', 'd0', 'alpha', 'VQ', 'Vt', 'A2', 'b', 'bstar', 'tmax', 'Rmax', 'zmin')], flush=True)
