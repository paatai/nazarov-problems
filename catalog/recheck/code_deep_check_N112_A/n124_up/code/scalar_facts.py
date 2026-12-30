# Curated by Paata Ivanisvili
"""RIGOROUS proof (exact polynomials, arb intervals) of the one-variable inequalities used in Part R of PROOFS.md (there: section R.0a); valid for every dimension N>=100.
usage: python3 scalar_facts.py
Notation: M=N+2>=102, x=t-1, phi(t)=(t+2)/2+3/(4t+2), w_j(t)=t^(j+1) (1+g x/M)^(-(M+j-2)) for j=0,2,4 (radial weights of the auxiliary gauge with parameter g/M).
 (S1) D(t)=(t^3-t)/2-log t-phi(t)x^2 >=0 for t>0            [D'(t)=x^3/(t(2t+1)^2), D(1)=0]
 (S2) (t^2+t+1)^2<=5(1+t^5/4)phi(t), t>0        (S3) (t^2+t+1)^2<=((111+69t^5)/40)phi(t), t>0        (S4) l(t)=t(t+1)^2/phi(t) increasing
 (S5) g=3  : 0<=w_2<=1 and (1-w_2)^2<=.16 phi x^2 on [.75,2.3]
 (S6) g=3.3: (1-w_2)^2<=.25 phi x^2 on [.75,2.3], and w_2<=1.05 on [0,.75]
 (S7) g=3.3: (1-w_4)^2<=1.72 phi x^2 ;  g=3: (1-w_4)^2<=2.1 phi x^2 on [.75,2.3] ;  w_4<=1 on [0,.75] for both
 (S8) g=3 and g=3.3: w_0>=1+(1-gN/M)(t^3-t)/2 on [.67,2.3] ; 1+(1-gN/M)(t^3-t)/2 lies in [0,1.4] (g=3), [0,1.5] (g=3.3) for 0<=t<=.67
 (S9) g=3  : w_4(2.3)>w_4(l) for .5<=l<=1.055 (w_4 is unimodal with maximum at 5/3)
Uniformity in N: M log(1+gx/M) lies between 102 log(1+gx/102) and gx, and 1+gx/M between 1+gx/102 and 1."""
from flint import arb, fmpq, fmpq_poly, ctx
ctx.prec = 80
A = lambda s: arb(str(s))
F = fmpq
def Iv(a, b): return arb(F(a)).union(arb(F(b)))
def phi(t): return (t+2)/2+3/(4*t+2)
# ---- exact part
t = fmpq_poly([0, 1]); nphi = 4*t*t+10*t+10; dphi = 8*t+4                      # phi=nphi/dphi
num = (3*t*t-1)*t*dphi**2-2*dphi**2-2*t*((nphi*(t-1)**2).derivative()*dphi-nphi*(t-1)**2*dphi.derivative())
assert num == 32*(t-1)**3                                                         # 2 t dphi^2 D' = 32 (t-1)^3, dphi=4(2t+1)
print('OK (S1)')
q = 138*t**5+621*t**4+1289*t**3+1557*t**2+1185*t+475
assert (111+69*t**5)*nphi*80*(2*t+1)-(t*t+t+1)**2*40*dphi*80*(2*t+1) == (t-1)**2*q*40*dphi and all(q[i] > 0 for i in range(6)); print('OK (S3)')
# (S2): 5(1+t^5/4) - (111+69 t^5)/40 = (89-19 t^5)/40 >=0 for t^5<=89/19 ; for t>=1.3 directly: 5(1+t^5/4)phi>= (5/4)t^5 (t/2) and (t^2+t+1)^2<=(t^2(1+1/1.3+1/1.69))^2
assert F(89, 19) > F(13, 10)**5 and F(5, 8)*F(13, 10)**2 < (1+F(10, 13)+F(100, 169))**2
p = 5*(4+t**5)*nphi-4*(t*t+t+1)**2*dphi                                           # shift t=13/10+u : nonnegative coefficients
sh = p(fmpq_poly([F(13, 10), 1])); assert all(sh[i] >= 0 for i in range(sh.degree()+1)); print('OK (S2)')
d = (t*(t+1)**2*dphi).derivative()*nphi-t*(t+1)**2*dphi*nphi.derivative(); assert all(d[i] >= 0 for i in range(d.degree()+1)); print('OK (S4)')
# ---- interval part
def cover(f, a, b, n, name, depth=16):
    a, b = F(a), F(b); st = [(a+(b-a)*i/n, a+(b-a)*(i+1)/n, 0) for i in range(n)]; cnt = 0
    while st:
        p, q, d = st.pop(); cnt += 1
        if f(p, q): continue
        assert d < depth, (name, p, q)
        m = (p+q)/2; st += [(p, m, d+1), (m, q, d+1)]
    print('OK', name, cnt, 'intervals', flush=True)
M0 = arb(102)
def hull(a, b): return arb(a).union(arb(b))
def w(j, g, T):
    """enclosure of w_j(t), t in T, for all M>=102"""
    x = T-1; E = hull(M0*(1+g*x/M0).log(), g*x); z = hull(arb(0), (1+g*x/M0).log())*(j-2)          # M log(1+gx/M), (j-2) log(1+gx/M)
    return T**(j+1)*(-E-z).exp()
def dlog(j, g, T):
    """enclosure of w_j'/w_j = (j+1)/t - g (M+j-2)/M/(1+gx/M)"""
    x = T-1; return (j+1)/T-g*hull(1, (M0+j-2)/M0)/hull(1, 1+g*x/M0)
def ratio_test(j, g, C, r):
    """(1-w_j)^2<=C phi x^2 : direct for |x| away from 0 ; |1-w_j|<=sup|w_j'| |x| inside |x|<=r"""
    g = A(g); C = A(C); T = Iv(1-r, 1+r); s = (dlog(j, g, T)*w(j, g, T))**2; assert s <= C*phi(T).lower(), (j, g, float(s.mid()))
    def f(p, q):
        if p >= 1-r and q <= 1+r: return True
        X = Iv(p, q); return bool((1-w(j, g, X))**2 <= C*phi(X)*(X-1)**2)
    return f
# (S5) g=3: w_2 has its maximum 1 at t=1 : w_2'/w_2=3/t-3/(1+3x/M), equal iff t=1 ; lower bound t^3 e^{-3x}
def f5(p, q):
    X = Iv(p, q)
    if p >= F(9, 10) and q <= F(11, 10): return True
    return bool((1-X**3*(-3*(X-1)).exp())**2 <= A('.16')*phi(X)*(X-1)**2)
T = Iv(F(9, 10), F(11, 10)); s = 3*T**2*(-3*(T-1)).exp()*A('.1')                  # derivative of t^3e^{-3x} is -3t^2 e^{-3x} x
assert s**2 <= A('.16')*phi(T).lower(); cover(f5, F(3, 4), F(23, 10), 400, '(S5) g=3, w_2')
cover(ratio_test(2, '3.3', '.25', F(1, 20)), F(3, 4), F(23, 10), 800, '(S6) g=3.3, w_2')
cover(ratio_test(4, '3.3', '1.72', F(1, 300)), F(3, 4), F(23, 10), 1500, '(S7) g=3.3, w_4')
cover(ratio_test(4, '3', '2.1', F(1, 500)), F(3, 4), F(23, 10), 3000, '(S7) g=3, w_4')
for g in ('3', '3.3'):                                                            # on [0,.75] w_2 and w_4 increase (their maxima are at t>=.9): value at 3/4
    X = arb(F(3, 4)); assert dlog(2, A(g), X) > 0 and dlog(4, A(g), X) > 0 and w(2, A(g), X) < A('1.05') and w(4, A(g), X) < 1
assert (3-3*A('3.3')/M0)/(A('3.3')-3*A('3.3')/M0) > A('.9')
print('OK (S6),(S7) on [0,.75]')
# (S8) : w_0>=t e^{-a x}, a=gN/M in [g 100/102, g] ; G(x)=t e^{-ax}-1-(1-a)(t^3-t)/2, G(0)=G'(0)=0, G''=e^{-ax}(a^2 t-2a)+3(a-1)t
for g, up in (('3', '1.4'), ('3.3', '1.5')):
    def f8(p, q, g=A(g)):
        X = Iv(p, q); x = X-1; near = p >= F(9, 10) and q <= F(11, 10); T = Iv(F(9, 10), F(11, 10))
        for i in range(4):
            a = g*Iv(F(100, 102)+F(2, 102)*i/4, F(100, 102)+F(2, 102)*(i+1)/4)
            if near:
                if not ((-a*(T-1)).exp()*(a*a*T-2*a)+3*(a-1)*T > 0): return False
            elif not (X*(-a*x).exp()-1-(1-a)*(X**3-X)/2 >= 0): return False
        return True
    cover(f8, F(67, 100), F(23, 10), 800, '(S8) g=%s' % g)
    assert (A(g)-1)/2*2/(3*arb(3).sqrt()) < A(up)-1                              # max of t-t^3 on [0,1] is 2/(3 sqrt 3)
assert w(4, A(3), A('2.3')) > w(4, A(3), A('1.055'))                             # w_4 increases on [0,5/3]
print('OK (S9)'); print('ALL OK')
