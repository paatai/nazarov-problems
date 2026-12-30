# Curated by Paata Ivanisvili
"""Lemmas which do not depend on the certificates (numbers (L1)-(L6) as in SYSTEM.md, Section 15). Exact polynomials over Q or ball arithmetic.
usage: python3 lemmas.py all 80 123     all lemmas, dimensions 80..123
       python3 lemmas.py L3 90 95       one lemma, some dimensions"""
import sys, math
from flint import arb, fmpq, fmpz_poly, fmpq_poly
from entry import up, lo, amin, amax, a_end, f, Q as D
from kernels import mult, fcoef

def pos(fun, a, b, n0=200, depth=22):
    """fun>0 on [a,b], bisection with interval enclosures"""
    a, b = arb(a), arb(b); st = [(a+(b-a)*i/n0, a+(b-a)*(i+1)/n0, 0) for i in range(n0)]
    while st:
        x, y, k = st.pop()
        if bool(fun(x.union(y)) > 0): continue
        if k > depth: return False
        m = (x+y)/2; st += [(x, m, k+1), (m, y, k+1)]
    return True
def P(*c): return fmpq_poly(list(c))          # coefficients, constant term first
def positive_on(p, a=None, b=None):
    """rational polynomial > 0 for real a<x<b (default (0,infinity)): no real root there and a positive value"""
    if p.degree() == 0: return p[0] > 0
    q = p.numer(); a = fmpq(0) if a is None else a; k = 0
    while a == 0 and q[k] == 0: k += 1
    q = fmpz_poly([q[i] for i in range(k, q.degree()+1)])
    for r, _ in q.complex_roots():
        if r.imag.contains(0) and not bool(r.real < arb(a)) and not (b is not None and bool(r.real > arb(b))): return False
    x = a+1 if b is None else (a+b)/2
    return p(x) > 0

def L1():
    """w'_{k+2i}/w'_k <= [s^i](1-3s/4)(1-s)^{-5/2}=:b_i for ALL i>=0, w'_j=j^2 C(j,j/2)/2^j, k=8,10,12,14"""
    ok = True
    for k in (8, 10, 12, 14):
        i = P(0, 1); j = P(k, 2)
        # (b_{i+1}/b_i)/(a_{i+1}/a_i)-1 has the sign of N(i)=(2i+3)(i+7)j^2-(j+2)(j+1)(2i+2)(i+6)
        N = (2*i+3)*(i+7)*j*j-(j+2)*(j+1)*(2*i+2)*(i+6)
        c = [N[t] for t in range(N.degree()+1)]; assert N.degree() <= 2
        if k == 8:
            # positive for i<=15, negative for i>=16: a_i/b_i decreases to i=16, then increases to its limit
            ok &= all(N(t) > 0 for t in range(16)) and N(16) < 0 and c[2] < 0 and positive_on(-N, fmpq(16))
            # limit of a_i/b_i: a_i ~ 4 i^{3/2}/(sqrt(pi) w'_8), b_i ~ i^{3/2}/(6 Gamma(3/2))= i^{3/2}/(3 sqrt(pi)), so the limit is 12/w'_8
            lim = 12/arb(fmpq(k*k*math.comb(k, k//2), 2**k)); ok &= bool(lim < 1); print('   k=8: N(i)=%s, limit of the quotient %s' % (N, f(lim, 4)))
        else:
            ok &= all(x > 0 for x in c); print('   k=%d: N(i)=%s' % (k, N))
    return ok

def L2(dims):
    """scalar inequalities for the radial variable; c=3/(n+2), w_j(t)=t^{j+1}(1+c(t-1))^{-n-j}"""
    t = P(0, 1); ph = 2*t*t+5*t+5                       # phi(t)=(t+2)/2+3/(4t+2)=ph/(2(2t+1))
    p1 = 5*(4+t**5)*ph-8*(2*t+1)*(t*t+t+1)**2           # (a) (t^2+t+1)^2<=5(1+t^5/4)phi
    ok = positive_on(p1)
    p2 = (111+69*t**5)*ph-80*(2*t+1)*(t*t+t+1)**2; q2 = P(475, 1185, 1557, 1289, 621, 138)
    ok &= p2 == (t-1)**2*q2                             # (b) (t^2+t+1)^2<=(111+69t^5)phi/40
    n1 = ph*(t-1)**2                                    # (c) (t^3-t)/2-log t>=phi(t)(t-1)^2: 2t(2t+1)^2 E'(t)=p3(t)=(t-1)^3 q3(t)
    p3 = (3*t**3-t-2)*(2*t+1)**2-t*(n1.derivative()*(2*t+1)-2*n1)
    q3, r3 = divmod(p3, (t-1)); ok &= r3 == 0 and positive_on(q3) or (q3(fmpq(1)) == 0 and all(divmod(q3, (t-1)**2)[1][i] == 0 for i in range(2)) and positive_on(divmod(q3, (t-1)**2)[0]))
    p4 = (2*t*(t+1)**2*(2*t+1)).derivative()*ph-2*t*(t+1)**2*(2*t+1)*ph.derivative(); ok &= positive_on(p4)    # (d) t(t+1)^2/phi increases
    print('   (a)-(d):', ok, ' E\'=(t-1)*(%s)/(2t(2t+1)^2)' % q3)
    # (e) Omega=exp(g0(1-R^2)/2)>=1/R+c1(1-R^2) for R>=.61, (g0,c1)=(3.3,1.15),(3,1): double root at 1
    for g0, c1 in ((D('3.3'), D('1.15')), (arb(3), arb(1))):
        F = lambda R: (g0*(1-R*R)/2).exp()-1/R-c1*(1-R*R)
        F2 = lambda R: (g0*g0*R*R-g0)*(g0*(1-R*R)/2).exp()-2/R**3+2*c1
        ok &= pos(F2, D('.97'), D('1.03'), 20) and pos(F, D('.61'), D('.97')) and pos(F, D('1.03'), 3) and bool(8*c1 > 1)     # R>=3: -c1(1-R^2)>=8 c1
    # (f) exp(1.5 u)-1-1.5u<=2u^2 for u<=1: the quotient increases in u, its value at 1 is < 2
    ok &= bool(D('1.5').exp()-D('2.5') < 2)
    print('   (a)-(f):', ok)
    for n in dims:
        N = arb(n); c = 3/(N+2); kap = 1-3*N/(N+2); TC = D('2.49') if n >= 90 else D('3.2')      # range of t used in entry.refine
        # (g) w_0(t)>=1+(1-3n/(n+2))(t^3-t)/2 on [.67,2.49]
        def w0dd(u):
            b = 1+c*(u-1); p = 1/u-n*c/b; return u*b**(-n)*(p*p-1/u**2+n*c*c/b**2)-3*kap*u
        g0 = lambda u: u*(1+c*(u-1))**(-n)-1-kap*(u**3-u)/2
        r = [pos(w0dd, D('.97'), D('1.03'), 20) and pos(g0, D('.67'), D('.97')) and pos(g0, D('1.03'), TC)]
        # (h) 1-w_4(xl)/w_4(l)<=f0(1-x), .75/l<=x<=1, f0=3 for l>=.76, 2.2 for l>=.94: the quotient x^5(1+cl(1-x)/(1+c(xl-1)))^{n+4} increases with l
        for f0, el in ((D('2.2'), D('.94')), (arb(3), D('.76'))):
            h = lambda x: x**5*((1+c*(el-1))/(1+c*(x*el-1)))**(n+4)
            dh = lambda x: h(x)*(5/x-(n+4)*c*el/(1+c*(x*el-1)))
            x0 = lo(D('.75')/D('1.041')); x1 = D('.9')
            r.append(pos(lambda x: f0-dh(x), x1, 1, 40) and pos(lambda x: h(x)-1+f0*(1-x), x0, x1, 100))
        # (i) (1-w_2)^2<=.12 t(t^2-1)^2 on [.75,2.49]
        w2 = lambda u: u**3*(1+c*(u-1))**(-(n+2))
        def d2(u):
            b = 1+c*(u-1); p = 3/u-(n+2)*c/b; return w2(u)*(p*p-3/u**2+(n+2)*c*c/b**2)
        g2 = lambda u: D('.12')*u*(u*u-1)**2-(1-w2(u))**2; hull = d2(D('.9').union(D('1.1')))
        r.append(pos(g2, D('.75'), D('.9')) and pos(g2, D('1.1'), TC) and bool((abs(hull)/2)**2*D('.01') < D('.12')*D('.9')*D('1.9')**2))
        ok &= all(r)
        if not all(r): print('   n=%d' % n, r)
    print('   (g)-(i) for n=%d..%d:' % (min(dims), max(dims)), ok)
    return ok

# ---------------- L3: c/A<1.32 ----------------
def certify_pair(xi, lam, m=89):
    """lam(y-1)+(1-xi)^2+kap(y^-m-1)/m-y^-5(1-xi y^3)^2>=0 for y>0, kap=lam+5(1-xi)^2+6xi(1-xi); the left side increases with m"""
    kap = lam+5*(1-xi)**2+6*xi*(1-xi); d = D('.012')
    g = lambda y: lam*(y-1)+(1-xi)**2+kap*(y**(-m)-1)/m-(1-xi*y**3)**2/y**5
    g2 = lambda y: kap*(m+1)*y**(-m-2)-(30/y**7-12*xi/y**4)
    if not (pos(g2, 1-d, 1+d, 8, 20) and pos(g, D('.5'), 1-d, 200, 20) and pos(g, 1+d, 4, 400, 20)): return False
    # y<=1/2: kap y^-m/m dominates y^-5 ;  y>=4: y^-5(1-xi y^3)^2<=xi^2 y
    return bool(kap*arb(2)**(m-5)/m > 1+(lam+kap/m)) and bool(xi*64 > 1) and bool((lam-xi**2)*4 > lam+fmpq(kap)/m) and lam > xi**2
def kbeta(a, b): return (a.lgamma()+b.lgamma()-(a+b).lgamma()).exp()
def l0_of(n, C):
    N = arb(n); Y0 = ((N/2+arb(1)/2).lgamma()-(N/2+1).lgamma()).exp()*arb.pi().sqrt()/2/C
    I0 = lambda k: (1-(1-k)**n)/(N*k); a, b = D('.01'), D('.9')
    for _ in range(60):
        q = arb(((a+b)/2).mid())
        if bool(I0(q) > Y0): a = q
        else: b = q
    k = a; assert bool(I0(k) > Y0); e = 1-k
    I2 = 2/(k**3*N*(N+1)*(N+2))*(1-e**(n+2))-2*e**(n+1)/(k**2*N*(N+1))-e**n/(k*N)
    return lo((I0(k)/((N+2)*I2)).sqrt())
def L3(dims, ns=70, na=60):
    """c/A<CC for every nonellipsoidal solution (SYSTEM.md, Section 2.5), CC=1.32 for n>=66, 1.35 for n=60..65"""
    from entry import CC_of
    prs = []; m0 = min(89, min(dims)-1)      # the pairs are proved for all m>=m0
    for xi in (fmpq(1), fmpq(24, 25), fmpq(23, 25), fmpq(22, 25), fmpq(21, 25), fmpq(4, 5), fmpq(3, 4), fmpq(7, 10)):
        l, h = 10, 400
        if not certify_pair(xi, fmpq(h, 100), m0): continue
        while h-l > 1:
            q = (l+h)//2
            if certify_pair(xi, fmpq(q, 100), m0): h = q
            else: l = q
        prs.append((xi, fmpq(h, 100)))
    print('   pairs (xi,lam):', ' '.join('(%s,%s)' % p for p in prs)); ok = True; out = []
    for n in dims:
        N = arb(n); C = CC_of(n); l0 = l0_of(n, C); S = up((a_end(n)/(N-1)).exp()); p = (N+4)/5
        gam = kbeta(arb(1)/2, (N-1)/2)/kbeta(arb(1)/2, (N-2)/2); L1_ = 3*N/2-arb(51)/8
        Bq = ((kbeta(arb(5)/2, (N-1-3*p)/2)/kbeta(arb(1)/2, (N-1)/2)).log()/p).exp(); worst = arb(0)
        for i in range(ns):
            s0 = 1+(S-1)*i/ns; s1 = 1+(S-1)*(i+1)/ns; Am = (N*s0.log()-a_end(n)).exp(); A_ = lo(Am) if bool(Am > 1) else arb(1)
            for j in range(na):
                A0 = A_+(s1-A_)*j/na; A1 = A_+(s1-A_)*(j+1)/na; La = amin(*[lam*(A1-1)+(1-xi)**2 for xi, lam in prs])
                d2 = 8*(N+1)*A1*s1**4/(N*(N+2)*(N+3))*La; D4 = 6*(N+1)*A1*s1**4/(N*(N+2)*(N+3))
                G = gam*(-1+(N-arb(9)/2)*(1/N+d2)+L1_*(D4.log()*(1-1/p)).exp()*Bq); V = N*(N+2)*d2/(2*(N-1)**2)+G/(4*(N+2))
                rr = 1/(s0*l0)**2-1
                worst = amax(worst, (1+V)/(C*A0)+((rr if bool(rr > 0) else arb(0))*(G+V)).sqrt())
        ok &= bool(worst < 1); out.append('%d:%s' % (n, f(worst, 5)))
    print('   largest value of the right side of (2.4) at C=CC:', ' '.join(out)); return ok

def L4():
    """the tenth-order kernel of main.tex l. 2908-2929 (N0=126)"""
    N0 = 126
    def poch(a, i):
        r = fmpq(1)
        for l in range(i): r *= a+l
        return r
    # F=s^5(1-1.17s+.3s^2)/(1-s)^{5/2} has the coefficients d_i; d_i-w'_{10+2i}/w'_10=C(2i,i)4^-i i(34i^5+...)/(3150(i+1)...(i+4)); both sides are rational functions of i
    # times C(2i,i)/4^i, of degree <=10 after clearing denominators, so agreement at 60 integers proves the identity for all i
    c52 = lambda i: poch(fmpq(5, 2), i)/math.factorial(i) if i >= 0 else fmpq(0)
    d = lambda i: poch(fmpq(3, 2), i)/math.factorial(i)*(1+fmpq(13*i, 150)-fmpq(3*i, 10*i+5)); w = lambda j: fmpq(j*j*math.comb(j, j//2), 2**j)
    res = lambda i: fmpq(i*(34*i**5+1183*i**4+7650*i**3+14705*i**2-544*i-15468), 3150*(i+1)*(i+2)*(i+3)*(i+4))
    ok = all(d(i) == c52(i)-fmpq(117, 100)*c52(i-1)+fmpq(3, 10)*c52(i-2) and (d(i)-w(10+2*i)/w(10))/fmpq(math.comb(2*i, i), 4**i) == res(i) for i in range(60))
    sh = P(-15468, -544, 14705, 7650, 1183, 34)(P(1, 1)); ok &= all(sh[i] > 0 for i in range(6))
    c = [fmpq(x, 10**7) for x in (-2611183890, 30288395446, -25522178147, 6125890545, -494390536)]; ra = []
    for i in range(5):
        t = sum((d(j)*mult(N0, 5+j, i) for j in range(0, 16)), fmpq(0))+sum((c[l]*fmpq(N0)**(l-5)*mult(N0, l, i) for l in range(5)), fmpq(0)); ra.append(t/(mult(N0, i, i)*fmpq(N0)**(i-5)))
    ok &= all(x > 0 for x in ra); print('   multipliers in degrees 0,2,4,6,8 (relative):', ' '.join(f(arb(x), 3) for x in ra))
    def cond(z, sg):
        s = 1-z*z; x = N0*s; p = arb(0)
        for l in range(4, -1, -1): p = p*x+c[l]
        lam = 280+900*x; b = x**5*(1-D('1.17')*s+D('.30')*s*s); w8 = z**8
        return (lam+p)*z**5+b*(1+(1-w8)**3) if sg > 0 else lam-p-b*z**3*(3-3*w8+w8*w8)
    return ok and pos(lambda z: cond(z, 1), 0, 1, 60) and pos(lambda z: cond(z, -1), 0, 1, 60)

def L5(dims):
    """Z>16/9 and the two signs of the interior position (l=.45, h=1.81 for n>=90, h printed for n<90); a_n<.18934n for n>=90"""
    from entry import interior
    ok = True
    for n in dims:
        N = arb(n); kr = ((N/2+1).lgamma()-((N+1)/2).lgamma()).exp(); interior(n)
        ok &= (n < 90 or bool(a_end(n) < D('.18934')*n)) and bool(N**2/(2*(N+1))*arb.pi()/kr**2 > arb(16)/9)
    return ok

def L6():
    """the lines V<=alpha Delta+beta n of the mean position (SYSTEM.md 3.4), data/vlines.json"""
    import vlemma
    ok = True
    for L in vlemma.lines(): r, k = vlemma.prove_line(L); ok &= r; print('   V<=%r Delta+%r n: %s (%s intervals)' % (L['alpha'], L['beta'], 'proved' if r else 'FAILED', k))
    return ok

R0U = '6.6'      # Ubar_0<=R0U V on [.75,3.2] (used in model.fourth2_constants)
def L7(dims):
    """th=5/(n+4), U_j=t^{j+1}(1+th(t-1))^{-n-j}, Ubar_j=U_j-1-U_j'(1)(t^3-t)/2, j=0,2, on [.67,3.2]: Ubar_0>=0, 0<=Ubar_2<=Ubar_0/2; Ubar_0<=6.6V on [.75,3.2], <=2 on [.67,.75]; below .67: |Ubar_0|<=20, |Ubar_2|<=3; U_2<=2; n<90"""
    ok = True; T0, T1 = D('.67'), D('3.2'); r0 = D(R0U)
    for n in dims:
        if n >= 90: continue
        N = arb(n); th = 5/(N+4)
        def U(j): return lambda t: t**(j+1)*(1+th*(t-1))**(-(n+j))
        def p1(j): return (j+1)-(N+j)*th
        def dd(j):          # second derivative of Ubar_j
            u = U(j)
            def g(t): b = 1+th*(t-1); q = (j+1)/t-(N+j)*th/b; return u(t)*(q*q-(j+1)/t**2+(N+j)*th*th/b**2)-3*p1(j)*t
            return g
        ub = lambda j: (lambda t: U(j)(t)-1-p1(j)*(t**3-t)/2); V = lambda t: t*(t*t-1)**2; ddV = lambda t: 20*t**3-12*t
        F = [(ub(0), dd(0)), (ub(2), dd(2)), (lambda t: ub(0)(t)/2-ub(2)(t), lambda t: dd(0)(t)/2-dd(2)(t)), (lambda t: r0*V(t)-ub(0)(t), lambda t: r0*ddV(t)-dd(0)(t))]
        r = [pos(h2, D('.98'), D('1.02'), 20) and pos(h, T0 if i < 3 else D('.75'), D('.98'), 100) and pos(h, D('1.02'), T1, 200) for i, (h, h2) in enumerate(F)]+[pos(lambda t: 2-ub(0)(t), T0, D('.75'), 40)]
        r += [pos(lambda t: 20-ub(0)(t), D('.0001'), T0, 100) and pos(lambda t: 20+ub(0)(t), D('.0001'), T0, 100) and pos(lambda t: 3-ub(2)(t), D('.0001'), T0, 100) and pos(lambda t: 3+ub(2)(t), D('.0001'), T0, 100) and pos(lambda t: 2-U(2)(t), D('.0001'), 1, 100)]
        ok &= all(r)
        if not all(r): print('   n=%d' % n, r)
    return ok

if __name__ == '__main__':
    a = sys.argv[1:]; which = a[0] if a and a[0] != 'all' else None; dims = list(range(int(a[1]), int(a[2])+1)) if len(a) > 2 else list(range(90, 124))
    for name, fun, arg in (('L1', L1, ()), ('L2', L2, (dims,)), ('L3', L3, (dims,)), ('L4', L4, ()), ('L5', L5, (dims,)), ('L6', L6, ()), ('L7', L7, (dims,))):
        if which in (None, name): print(name, fun.__doc__.split('\n')[0]); r = fun(*arg); print(name, 'PROVED' if r else 'FAILED', flush=True)
