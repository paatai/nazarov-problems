# Curated by Paata Ivanisvili
# Fifth report (m = 8, R^26): independent exact recomputation. Nothing is imported from code_A5/r26.py.
# Integrals: F(al,be,n) = int_0^a int_0^b x^al y^be (x+y)^(-n) dy dx is homogeneous of degree al+be+2-n, so by Euler
#   (al+be+2-n) F = a^(al+1) int_0^b y^be (a+y)^(-n) dy + b^(be+1) int_0^a x^al (x+b)^(-n) dx .
# Everything is a combination of a^i b^j S^k (S = a+b, k may be negative) and of two logarithms, whose coefficients have to cancel.
import sympy as sp, sys, time
from sympy import Rational as Q, binomial as C
from collections import defaultdict
t0=time.time()
def ok(name,c):
    print(('ok    ' if c else 'FAIL  ')+name,'[%.0fs]'%(time.time()-t0),flush=True)
    if not c: FAILS.append(name)
FAILS=[]
def mono(al,be,n):
    out=defaultdict(int); lg=defaultdict(int); D=al+be+2-n; assert D>0
    for k in range(be+1):                       # a^(al+1) * sum C(be,k)(-a)^(be-k) int_a^S v^(k-n) dv
        c=C(be,k)*(-1)**(be-k)
        if k-n==-1: lg[('a',al+1+be-k,0)]+=Q(c,D)
        else: q=k-n+1; out[(al+1+be-k,0,q)]+=Q(c,D*q); out[(al+1+be-k+q,0,0)]-=Q(c,D*q)
    for k in range(al+1):
        c=C(al,k)*(-1)**(al-k)
        if k-n==-1: lg[('b',0,be+1+al-k)]+=Q(c,D)
        else: q=k-n+1; out[(0,be+1+al-k,q)]+=Q(c,D*q); out[(0,be+1+al-k+q,0)]-=Q(c,D*q)
    return out,lg
a,b,x,y=sp.symbols('a b x y'); W3=sp.Poly(sp.expand((x*y*(a-x)*(a+y)*(b+x)*(b-y))**3),x,y)
cache={}
def integral(i,l,n):
    """int int W^3 (x-y)^i (xy)^l (x+y)^(-n) (n may be negative) divided by (ab)^7, as a polynomial in a, b"""
    if (i,l,n) in cache: return cache[(i,l,n)]
    P=W3*sp.Poly(sp.expand((x-y)**i*(x*y)**l*(x+y)**max(-n,0)),x,y); n0=max(n,0)
    tot=defaultdict(lambda: sp.Integer(0)); lg=defaultdict(lambda: sp.Integer(0))
    for (al,be),co in P.terms():
        o,g=mono(al,be,n0)
        for k,v in o.items(): tot[k]+=co*v
        for k,v in g.items(): lg[k]+=co*v
    la=sp.expand(sum(v*a**k[1]*b**k[2] for k,v in lg.items() if k[0]=='a')); lb=sp.expand(sum(v*a**k[1]*b**k[2] for k,v in lg.items() if k[0]=='b'))
    assert la==0 and lb==0,'logarithms do not cancel'
    m=max([0]+[-k[2] for k in tot]); num=sp.Poly(sp.expand(sum(v*a**k[0]*b**k[1]*sp.expand((a+b)**(k[2]+m)) for k,v in tot.items())),a,b)
    q,r=sp.div(num,sp.Poly(sp.expand((a+b)**m*(a*b)**7),a,b)); assert r.is_zero
    cache[(i,l,n)]=q.as_expr(); return cache[(i,l,n)]
print('int W^3/(x+y)^6 =',integral(0,0,6),'(ab)^7;  int W^3 (x+y) =',sp.factor(integral(0,0,-1)),'(ab)^7',flush=True)
# ---- polynomial part of the section function
s,t,z,h,c=sp.symbols('s t z h c')        # h = eta
SUB={a:(c-sp.sqrt(3)*s)/sp.sqrt(2),b:(c+sp.sqrt(3)*s)/sp.sqrt(2)}
def red(e):                               # c^2 = 1-s^2; returns (even part, odd part/c)
    P=sp.Poly(sp.expand(e),c); ev=0; od=0
    for (k,),co in P.terms():
        if k%2==0: ev+=co*(1-s**2)**(k//2)
        else: od+=co*(1-s**2)**((k-1)//2)
    return sp.expand(ev),sp.expand(od)
def I(i,l,n): 
    e,o=red(integral(i,l,n).subs(SUB,simultaneous=True)); return e,o
T=t+2*h*s; ell=sp.sqrt(Q(3,2))*h; main=0
for j in range(4):
    kj=0
    for i2 in range(j+1):
        for i3 in range(j+1-i2):
            i1=j-i2-i3; e,o=I(i2,i3,2*j); assert o==0
            kj+=sp.factorial(j)/(sp.factorial(i1)*sp.factorial(i2)*sp.factorial(i3))*T**(2*i1)*(2*ell*T)**i2*(-4*ell**2)**i3*e
    main+=C(3,j)*(-1)**j*(z/2)**(12-j)/(12-j)*sp.expand(kj)
UNIT=Q(1,21194342400); main=sp.expand(sp.expand(main)/UNIT)       # a(eps,t) = C (ab(a+b))^-7 (ab)^7 ... = C 2^(-7/2) cos^-7 (...) ; (a+b)^-7 = 2^(-7/2) cos^-7
A1=-h*s*(2*(784*s**4-752*s**2+193)*z**11+Q(264,5)*(784*s**4-352*s**2+33)*z**10*h**2+704*(784*s**4-32*s**2+3)*z**9*h**4)
A2=-(1120*s**4-1316*s**2+421)*z**11-Q(198,5)*(1120*s**4-532*s**2+57)*z**10*h**2-352*(2240*s**4-84*s**2+9)*z**9*h**4
A3=-h*s*(4224*(5*s**2-2)*z**10+Q(14080,3)*(130*s**2-3)*z**9*h**2); A4=-Q(924,5)*(28*s**2-13)*z**10-4928*(56*s**2-1)*z**9*h**2; A5=-68992*h*s*z**9; A6=-Q(24640,3)*z**9
ok('(3.2): table of A_1..A_6, degree 6 in t',all(sp.expand(main.coeff(t,k)-v)==0 for k,v in zip(range(1,7),(A1,A2,A3,A4,A5,A6))) and sp.degree(main,t)==6)
ok('(3.3): A_K(q)',sp.expand(main.subs({t:0,s:0})-z**9*(539*z**3+5024*z**2*h**2+15840*z*h**4+16896*h**6)/16)==0)
ok('coefficient 18480 of the second term',2*Q(1,1120)*Q(1,2048)/UNIT==18480)
# ---- psi_k, L_k, H
sg,tau=sp.symbols('sigma tau'); ser7=sum(sp.binomial(-Q(7,2),k)*(-sg)**k for k in range(5))
def coeffs(e):                            # Taylor coefficients in sigma = s^2 of cos^-7 * e(s) (only even powers of s)
    P=sp.Poly(sp.expand(e),s); assert all(k%2==0 for (k,),_ in P.terms())
    E=sp.expand(sum(co*sg**(k//2) for (k,),co in P.terms())*ser7); return [sp.expand(E.coeff(sg,k)) for k in range(5)]
dif=sp.expand((main-main.subs(t,0)).subs(t,tau*s)); psi=coeffs(dif); assert psi[0]==0
psi[4]=sp.expand(psi[4]+18480*z**8*((tau+2*h)**8-(2*h)**8)); Apol=coeffs(main.subs(t,0)); Apol[4]=sp.expand(Apol[4]+18480*z**8*(2*h)**8)
l8=[1,-8,16,-Q(64,5),Q(128,35)]; assert l8==[sp.rf(-4,k)/sp.rf(Q(1,2),k) for k in range(5)]
# n = sum n_i w^i, w = sigma(3-4 sigma)^2: solve the triangular system for n_i from N_k and read off -l_8
Nk=sp.symbols('N1:5'); ni=sp.symbols('n1:5'); ex=sp.expand(sum(ni[i]*(sg*(3-4*sg)**2)**(i+1) for i in range(4)))
so=sp.solve([ex.coeff(sg,k)-Nk[k-1] for k in range(1,5)],ni,dict=True)[0]; lin=sp.expand(-sum(l8[i+1]*so[ni[i]] for i in range(4))); L=[0]+[lin.coeff(Nk[k]) for k in range(4)]
ok('L_1..L_4',L[1:]==[Q(1118104,2066715),-Q(27952,229635),Q(3008,229635),-Q(128,229635)])
H=sp.expand(sum(L[k]*psi[k] for k in range(1,5)))
H53=-Q(32768,2066715)*z**11*(13831*h*tau+13028*tau**2)-Q(720896,1148175)*z**10*(3694*h**3*tau+4236*h**2*tau**2+1455*h*tau**3+399*tau**4)-Q(360448,688905)*z**9*(16064*h**5*tau+22608*h**4*tau**2+15160*h**3*tau**3+6636*h**2*tau**4+1470*h*tau**5+175*tau**6)-Q(22528,2187)*z**8*((tau+2*h)**8-(2*h)**8)
ok('(5.3): H',sp.expand(H-H53)==0)
S=Q(421)*z**11+Q(11286,5)*z**10*h**2+3168*z**9*h**4; J=h*(386*z**11+Q(8712,5)*z**10*h**2+2112*z**9*h**4)
ok('(3.5): psi_1',sp.expand(psi[1]+S*tau**2+J*tau)==0)
p2t=Q(9,2)*z**11*(34*h*tau-35*tau**2)+Q(33,5)*z**10*(1892*h**3*tau+1995*h**2*tau**2+1280*h*tau**3+364*tau**4)+176*z**9*(86*h**5*tau+105*h**4*tau**2+80*h**3*tau**3+28*h**2*tau**4)
p3t=Q(105,8)*z**11*(50*h*tau+13*tau**2)+Q(33,4)*z**10*(1204*h**3*tau+1407*h**2*tau**2+1024*h*tau**3+392*tau**4)-Q(44,3)*z**9*(33390*h**5*tau+48405*h**4*tau**2+38240*h**3*tau**3+17640*h**2*tau**4+4704*h*tau**5+560*tau**6)
ok('(3.6): psi_2, psi_3',sp.expand(psi[2]-p2t)==0 and sp.expand(psi[3]-p3t)==0)
# ---- f_eps(x) = E|<u_eps,g x>| directly from the law of t (no Laplacian): t = -2 ell u2 - ell(x-y) + (x+y) R v, v with density ~ (1-v^2)^3
# int (1-v^2)^3 |k v - c| dv = k (1/4 + g^2 - g^4/2 + g^6/5 - g^8/28), g = c/k, |g| <= 1 (the part |g|>1 gives O(|eps|^9))
v=sp.symbols('v'); assert [sp.integrate((1-v**2)**3,(v,-1,1)),2*sp.integrate(v*(1-v**2)**3,(v,0,1))]==[Q(32,35),Q(1,4)]
co=[Q(1,4),1,-Q(1,2),Q(1,5),-Q(1,28)]
g_=sp.symbols('g'); assert sp.expand(sp.diff(sum(co[j]*g_**(2*j) for j in range(5)),g_,2)-2*(1-g_**2)**3)==0
Zp=integral(0,0,-1); Z0=sp.expand(sp.cancel(Zp/(a+b)**7)); print('int W^3 (x+y) = (ab(a+b))^7 *',Z0)       # normalisation: constant
u2=2*s/sp.sqrt(6); F=[]
for j in range(5):                        # coefficient of R (ell/R)^(2j): co_j int int W^3 (x+y)^2 ((2u2+x-y)/(x+y))^(2j) / (32/35 int W^3(x+y))
    e=0
    for i in range(2*j+1): 
        ev,od=I(i,0,2*j-2); assert od==0; e+=C(2*j,i)*(2*u2)**(2*j-i)*ev
    F.append(coeffs(sp.expand(co[j]*e/(Q(32,35)*Z0*2**Q(7,2)))))
print('coefficients F_j(eps) =',[[sp.nsimplify(q) for q in f] for f in F],flush=True)
# in the chamber: R = xi/sqrt2, ell^2 = 3/2 eta^2, so f_(k) = xi * sum_j F_j^(k) 2^(-1/2) 3^j v^(2j), v = eta/xi
phi=[sp.expand(sum(F[j][k]/sp.sqrt(2)*3**j*v**(2*j) for j in range(5))) for k in range(5)]
ph=(34171+16836*v**2-3558*v**4+1044*v**6-189*v**8)/528
ratio=sp.simplify(phi[0].subs(v,0)/(Q(34171,528))); ok('(4.1): f_* is a multiple of xi*phi(eta/xi)',sp.expand(phi[0]-ratio*ph)==0); print('U/C_W =',ratio,'=',float(ratio))
# U/C_W from the total mass: C B 2^(-7/2) Z0 = 2^8 C_W, U = 2^(-7/2) C UNIT
ok('U/C_W from the normalisation of (1.1)',sp.simplify(ratio-UNIT*2**8/(Q(32,35)*Z0))==0)
rel=sp.expand(phi[0]-sum(L[k]*phi[k] for k in range(1,5))); print('f_(0)-sum L_k f_(k) = xi *',rel); ok('relation of order 8, exactly, from the law of t (gives Theorem 2 of the first report for m=8 again)',not rel.has(v) and rel!=0)
import pickle, os, tempfile; pickle.dump(dict(psi=[str(p) for p in psi],L=[str(q) for q in L],H=str(H),Apol=[str(p) for p in Apol],phi=[str(p) for p in phi],ratio=str(ratio)),open(os.path.join(tempfile.gettempdir(),'a5_exact.pkl'),'wb'))
print('psi_4 =',sp.collect(psi[4],z)); print('FAILS:',FAILS,'time %.0fs'%(time.time()-t0))
