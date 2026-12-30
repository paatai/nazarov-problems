# Curated by Paata Ivanisvili
"""own proof of the scalar inequalities L2 (a)-(i) and L7 of SYSTEM.md for n=65..76"""
import sys
from consts import *
import sympy as sp
t = sp.symbols('t', positive=True); ph = (t+2)/2+sp.Rational(3)/(4*t+2)
def pos_poly(e):          # numerator polynomial of e positive for t>0: no real root in (0,oo), exact Sturm sequence
    nu, de = sp.fraction(sp.together(e)); nu, de = sp.Poly(sp.expand(nu), t), sp.Poly(sp.expand(de), t); return all(p.count_roots(0, sp.oo) == (1 if p.eval(0) == 0 else 0) and p.eval(1) > 0 for p in (nu, de))
A = pos_poly(5*(1+t**5/4)*ph-(t*t+t+1)**2); B = sp.simplify((111+69*t**5)*ph/40-(t*t+t+1)**2-(t-1)**2*(138*t**5+621*t**4+1289*t**3+1557*t**2+1185*t+475)/(80*(2*t+1))) == 0
C = sp.simplify(sp.diff((t**3-t)/2-sp.log(t)-ph*(t-1)**2, t)-(t-1)**3/(t*(2*t+1)**2)) == 0          # so the difference has its minimum 0 at t=1
Dd = pos_poly(sp.diff(t*(t+1)**2/ph, t)); print('(a)-(d)', A, B, C, Dd)
def ge0(f, a, b, f2=None, w=None):
    """f>=0 on [a,b]; if f2 is given, f has a double zero at 1 and f2=f''>0 on [1-w,1+w]"""
    st = [(a, b)] if f2 is None else [(a, 1-w), (1+w, b)]; st = [(x+(y-x)*i/64, x+(y-x)*(i+1)/64) for x, y in st if bool(y > x) for i in range(64)]
    if f2 is not None and not all(bool(f2(cell(1-w+2*w*i/32, 1-w+2*w*(i+1)/32)) > 0) for i in range(32)): return False
    while st:
        x, y = st.pop()
        if bool(f(cell(x, y)) > 0): continue
        if float(y-x) < 1e-9: return False
        m = (x+y)/2; st += [(x, m), (m, y)]
    return True
R = r
for g0, c1 in ((R('3.3'), R('1.15')), (arb(3), arb(1))):
    f = lambda x: exp(g0*(1-x*x)/2)-1/x-c1*(1-x*x); f2 = lambda x: (g0*g0*x*x-g0)*exp(g0*(1-x*x)/2)-2/x**3+2*c1; print('(e)', ge0(f, R('.61'), arb(4), f2, R('.03')) and bool(15*c1 > 1))
print('(f)', bool(exp(R('1.5'))-R('2.5') < 2))          # (e^{1.5v}-1-1.5v)/v^2 increases in v, value at v=1
def deriv(j, c, n):
    f, p, p1 = wj(j, c, n); return f, (lambda x: f(x)*p(x)), (lambda x: f(x)*(p(x)**2+p1(x)))
for n in range(77, 124):
    N = arb(n); c = 3/(N+2); T = R('3.2'); w0, d0, dd0 = deriv(0, c, n); w2, d2, dd2 = deriv(2, c, n); w4, d4, dd4 = deriv(4, c, n); k = 1-n*c; out = []
    out.append(ge0(lambda x: w0(x)-1-k*(x**3-x)/2, R('.67'), T, lambda x: dd0(x)-3*k*x, R('.03')))
    # (h): 1-w4(xl)/w4(l)<=f0(1-x), x in [.75/l,1]; the quotient increases with l, so the smallest l; near x=1: derivative of the quotient <=f0
    for f0, l in ((R('2.2'), R('.94')), (arb(3), R('.76'))): h = lambda x: w4(x*l)/w4(l); dh = lambda x: d4(x*l)*l/w4(l); out.append(ge0(lambda x: f0-dh(x), R('.9'), arb(1)) and ge0(lambda x: h(x)-1+f0*(1-x), R('.75')/R('1.041'), R('.9')))
    # (i): (1-w2)^2<=.12 t(t^2-1)^2: near 1 |1-w2|<=(t-1)^2 sup|w2''|/2 (w2'(1)=0)
    s = mx(*[abs(dd2(cell(R('.9')+arb(i)/100, R('.91')+arb(i)/100))) for i in range(20)]); out.append(ge0(lambda x: R('.12')*x*(x*x-1)**2-(1-w2(x))**2, R('.75'), R('.9')) and ge0(lambda x: R('.12')*x*(x*x-1)**2-(1-w2(x))**2, R('1.1'), T) and bool((s/2)**2*R('.01') < R('.12')*R('.9')*R('1.9')**2))
    # L7
    th = 5/(N+4); U0, e0, f0_ = deriv(0, th, n); U2, e2, f2_ = deriv(2, th, n); k0, k2 = 1-n*th, 3-(n+2)*th; b0 = lambda x: U0(x)-1-k0*(x**3-x)/2; b2 = lambda x: U2(x)-1-k2*(x**3-x)/2; g0 = lambda x: f0_(x)-3*k0*x; g2 = lambda x: f2_(x)-3*k2*x; V = lambda x: x*(x*x-1)**2; ddV = lambda x: 20*x**3-12*x
    out += [ge0(b0, R('.67'), T, g0, R('.02')), ge0(b2, R('.67'), T, g2, R('.02')), ge0(lambda x: b0(x)/2-b2(x), R('.67'), T, lambda x: g0(x)/2-g2(x), R('.02')), ge0(lambda x: R('6.6')*V(x)-b0(x), R('.75'), T, lambda x: R('6.6')*ddV(x)-g0(x), R('.02')), ge0(lambda x: 2-b0(x), R('.67'), R('.75'))]
    z = R('1e-6'); low_ = [ge0(lambda x: 20-b0(x), z, R('.67')), ge0(lambda x: 20+b0(x), z, R('.67')), ge0(lambda x: 3-b2(x), z, R('.67')), ge0(lambda x: 3+b2(x), z, R('.67')), ge0(lambda x: 2-U2(x), z, arb(1))]
    # at t<=1e-6: 0<=U_j<=t^{j+1}(1-th)^{-n-j}<1, |b_j|<=1+|k_j|/2 t
    out.append(all(low_) and bool(z*(1-th)**(-n-2) < 1)); print('n=%d' % n, all(out), '' if all(out) else out, flush=True)
