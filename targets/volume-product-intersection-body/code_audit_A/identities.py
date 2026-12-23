# Audit of constructor_A.md: every algebraic identity (sympy, exact) and every numerical constant (own interval arithmetic, see ival.py).
import sympy as sp
from ival import I, sqrt, log
x,r,t,s,H,L,n=sp.symbols('x r t s H L n',positive=True); pi=sp.pi
ok=lambda name,e: print(('OK   ' if e else 'FAIL ')+name)
z=lambda e: sp.simplify(e)==0
# Section 1 and (2.2)
ok('81*(4pi/3)^2 = 144 pi^2',z(81*(4*pi/3)**2-144*pi**2))
S,m3,m4,vol,C,volpol=sp.symbols('S m3 m4 vol C volpol',positive=True)
ok('(3|K|/C)^3 * 3|K^o| with |K||K^o|=(4pi/3)^2 is 144 pi^2 |K|^2/C^3',z((3*vol/C)**3*3*volpol.subs(volpol,(4*pi/3)**2/vol)-144*pi**2*vol**2/C**3))
V,a3,a4,q3=sp.symbols('V a3 a4 q3',positive=True)   # S=4pi V, int A^k=4pi pi^k a_k, |K|=(4pi/3) q3
lhs=(4*pi*V)**3*(4*pi*pi**3*a3)**4; rhs=144*pi**2*(4*pi/3*q3)**2*(4*pi*pi**4*a4)**3
ok('Theorem B <=> V^3 a3^4 >= q3^2 a4^3',z(lhs/rhs-V**3*a3**4/(q3**2*a4**3)))
# Lemma 1
g=sp.Rational(3,2)/H**3*(H-s)**2
ok('g is a density on [-H,H]',z(2*sp.integrate(g,(s,0,H))-1)); ok('(b) second moment H^2/10',z(2*sp.integrate(s**2*g,(s,0,H))-H**2/10))
f0=sp.symbols('f0',positive=True); LL=3/(2*f0); g2=f0*(1-s/LL)**2
ok('(d) g has mass 1',z(2*sp.integrate(g2,(s,0,LL))-1)); ok('(d) second moment 9/(40 f0^2)',z(2*sp.integrate(s**2*g2,(s,0,LL))-sp.Rational(9,40)/f0**2))
ok('(c) uniform density: 1/(12 f0^2)',z(2*sp.integrate(s**2*f0,(s,0,1/(2*f0)))-1/(12*f0**2)))
# Lemma 2
X=sp.symbols('X',positive=True); chi=X**sp.Rational(5,2)-X**sp.Rational(3,2)
ok("chi'' = (3/4) X^(-1/2)(5X-1)",z(sp.diff(chi,X,2)-sp.Rational(3,4)*X**sp.Rational(-1,2)*(5*X-1)))
th=sp.symbols('theta',positive=True); b=sp.Rational(4,3)*sp.sqrt(sp.Rational(5,12)); lam=sp.symbols('lambda',positive=True)
pref=sp.Rational(4,3)*sp.sqrt(5)   # |K|/(pi q) = (4/3) E rho^3 sqrt(5/lambda) = pref*theta
ok('lower factor of 1+t is b*theta',z(pref/sp.sqrt(12)-b)); ok('upper factor of 1+t is sqrt(2)*theta',z(3*pref/sp.sqrt(40)-sp.sqrt(2)))
quad=(1-b*th)*(sp.sqrt(2)*th-1); thm=sp.solve(sp.diff(quad,th),th)[0]
ok('max of (1-b theta)(sqrt2 theta-1)',z(quad.subs(th,thm)-((b+sp.sqrt(2))**2/(4*sp.sqrt(2)*b)-1)))
# Section 4
om=2*sp.sqrt(r*(r+x)); ok("omega'^2 = r/(r+x)",z(sp.diff(om,x)**2-r/(r+x)))
Sx=2*sp.sqrt(r)/(sp.sqrt(r+x)+sp.sqrt(r+1)); W=(x-1)*Sx
a_,b_=sp.symbols('a_ b_',positive=True)  # a_^2=r+x, b_^2=r+1, x-1=a_^2-b_^2
ok('omega(x)-omega(1)=(x-1)S(x)',z(2*(a_-b_)-(a_**2-b_**2)*2/(a_+b_)))
w1=1/b_; lhs=sp.Rational(1,2)*w1*((a_**2-b_**2)*(a_**2-b_**2+2))-(a_**2-b_**2)*2/(a_+b_); rhs=w1*(a_**2-b_**2)**2*(sp.Rational(1,2)+1/(a_+b_)**2)
ok('Lemma 3 identity (divided by sqrt r)',z(sp.together(lhs-rhs)))
P=1+x+x**2+x**3+x**4; ok('x^5-1=(x-1)P',z(sp.expand((x-1)*P-(x**5-1))))
Sg,Pg=sp.symbols('Sg Pg',positive=True); d=20*Sg**2-sp.Rational(36,100)-14*(Sg-Pg/24)**2
ok('dd/dS = 12 S + (7/6) P',z(sp.diff(d,Sg)-12*Sg-sp.Rational(7,6)*Pg))
# Lemma 4
aa=6*t**2+4*t**3+t**4; bb=3*t**2+t**3
ok('E(1+t)^4, E(1+t)^3 expansions',z(sp.expand((1+t)**4-1-4*t-aa)) and z(sp.expand((1+t)**3-1-3*t-bb)))
ok('a-(4/3)b = 2t^2+(8/3)t^3+t^4',z(sp.expand(aa-sp.Rational(4,3)*bb-(2*t**2+sp.Rational(8,3)*t**3+t**4))))
ok('derivative of (6+4t+t^2)/(3+t) is (t^2+6t+6)/(3+t)^2',z(sp.diff((6+4*t+t**2)/(3+t),t)-(t**2+6*t+6)/(3+t)**2))
# Lemma 5
ok('x^3-(3/2)x^2+1/2=(x-1)^2(x+1/2)',z(sp.expand(x**3-sp.Rational(3,2)*x**2+sp.Rational(1,2)-(x-1)**2*(x+sp.Rational(1,2)))))
ok('P_2(0)=-1/2, P_4(0)=3/8, |P_{k+2}(0)|=(k+1)/(k+2)|P_k(0)|',sp.legendre(2,0)==-sp.Rational(1,2) and sp.legendre(4,0)==sp.Rational(3,8) and all(abs(sp.legendre(k+2,0))==sp.Rational(k+1,k+2)*abs(sp.legendre(k,0)) for k in range(0,40,2)))
# second order at the ball, section 8.3
ok('k=2: 2 and 2; k=4: 9 and 9/8',(sp.Rational(1,2)*2*3-1,8*sp.legendre(2,0)**2,sp.Rational(1,2)*4*5-1,8*sp.legendre(4,0)**2)==(2,2,9,sp.Rational(9,8)))
print('--- numerical constants, outward rounding')
q=lambda p,q_: I(p)/I(q_)
up=lambda name,v,bound: print(('OK   ' if v.hi<=bound else 'FAIL ')+f'{name}: [{v.lo:.8f},{v.hi:.8f}] <= {bound}')
lo=lambda name,v,bound: print(('OK   ' if v.lo>=bound else 'FAIL ')+f'{name}: [{v.lo:.8f},{v.hi:.8f}] >= {bound}')
r35=sqrt(q(3,5)); a=q(2,5)*q(3,5)*r35; chi2=I(2)*sqrt(I(2))
inv=q(3,5)+q(7,5)*a/(chi2+a); lmax=I(1)/inv; up('lambda',lmax,1.4571); up('r',sqrt(q(3,5)*lmax),0.9351); up('rho max',sqrt(I(2)*lmax),1.7072); up('rho max against the end of the table',sqrt(I(2)*lmax),1.71); lo('rho min',r35,0.77)
c1=(sqrt(I(2))-r35)/q(7,5); c0=r35-q(3,5)*c1; lo('c0+c1x equals sqrt at 2: c0+2c1-sqrt2+1e-12',c0+I(2)*c1-sqrt(I(2))+I(1)/I(10**12),0); up('c1/c0',c1/c0,1.0); lo('E rho',c0+c1,0.9573); e=I(2)-I(2)*(c0+c1); up('e',e,0.0854)
bI=q(4,3)*sqrt(q(5,12)); lo('t min',bI/sqrt(I(2))-I(1),-0.3915); up('Et^2',(bI+sqrt(I(2)))*(bI+sqrt(I(2)))/(I(4)*sqrt(I(2))*bI)-I(1),0.063)
rm=I(9351)/I(10000); w=sqrt(rm/(rm+I(1))); den=sqrt(I(2)*r35)+sqrt(r35+I(1)); fac=w*(q(1,2)+I(1)/(den*den)); up('coefficient in -E W',fac,0.453); up('20*0.453^2*0.0854',I(20)*(I(453)/I(1000))*(I(453)/I(1000))*(I(854)/I(10000)),0.36)
tm=sqrt(I(2))-I(1); am=(I(63)/I(1000))*(I(6)+I(4)*tm+tm*tm); up('a',am,0.5); lo('last bracket in Lemma 4',q(1,2)-q(2,3)/(q(7,4)*q(7,4))-am/I(3),0.0); lo('(6+4t+t^2)/(3+t) at t=-0.4',(I(6)-q(8,5)+q(4,25))/(I(3)-q(2,5)),1.75); up('2+(8/3)t+t^2 at sqrt2-1',I(2)+q(8,3)*tm+tm*tm,3.28)
up('4.96*0.0854',(I(496)/I(100))*(I(854)/I(10000)),0.4237); lo('log 1.6',log(q(8,5)),0.47); lo('log(1.6)/0.6',log(q(8,5))/q(3,5),0.78)
