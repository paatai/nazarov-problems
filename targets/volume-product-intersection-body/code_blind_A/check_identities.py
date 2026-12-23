# Exact check of the constants and identities used in blind_reconstruction_A.md (sympy / fractions).
import random
from fractions import Fraction as F
from sympy import symbols, integrate, Rational as R, sqrt, simplify, pi, legendre, expand
t,h,V,A,M,m3,m5,b,p,e,z,s2=symbols('t h V A M m3 m5 b p e z s2',positive=True)
ok=lambda name,c: (print(f'{name:62s} {"ok" if c else "FALSE"}'), (_ for _ in ()).throw(AssertionError(name)) if not c else None)
D=3*V/(2*h)*(1-t/h)**2
ok('3.2(a): 2 int_0^h D = V, 2 int_0^h t^2 D = h^2 V/10', simplify(2*integrate(D,(t,0,h))-V)==0 and simplify(2*integrate(t**2*D,(t,0,h))-h**2*V/10)==0)
l=V/(2*A); ok('3.2(b): cylinder 2 A l^3/3 = V^3/(12 A^2)', simplify(2*A*l**3/3-V**3/(12*A**2))==0)
l=3*V/(2*A); D=A*(1-t/l)**2
ok('3.2(b): cone 2 int D = V, 2 int t^2 D = 9 V^3/(40 A^2)', simplify(2*integrate(expand(D),(t,0,l))-V)==0 and simplify(2*integrate(expand(t**2*D),(t,0,l))-9*V**3/(40*A**2))==0)
Vv,Mm=4*pi/3*m3,4*pi/15*m5
ok('3.2(b): 9 V^3/(40 pi^2 M) = 2 m3^3/m5', simplify(9*Vv**3/(40*pi**2*Mm)-2*m3**3/m5)==0)
ok('3.2(b): (9/40)*12 = 27/10 and (2-sqrt2)^2 < 10/27', R(9,40)*12==R(27,10) and bool((2-sqrt(2))**2<R(10,27)))
ok('3.1: 144 pi^2 (4pi/3)^2 = (4pi)^4', simplify(144*pi**2*(4*pi/3)**2-(4*pi)**4)==0)
ok('F5: |P_2(0)|=1/2, |P_4(0)|=3/8, |P_l(0)| decreasing (l<=60)', abs(legendre(2,0))==R(1,2) and legendre(4,0)==R(3,8) and all(abs(legendre(k+2,0))<abs(legendre(k,0)) for k in range(2,60,2)))
ok('3.5: 1/4 - 9/64 = 7/64', R(1,4)-R(9,64)==R(7,64))
be=sqrt(2)-1; ok('3.4: 2 beta + beta^2 = 1, 9 + 2 beta = 7 + 2 sqrt2, 3-beta > 2', simplify(2*be+be**2-1)==0 and simplify(9+2*be-7-2*sqrt(2))==0 and bool(3-be>2))
ok('3.4: (1+p)^4 = (z+p^2)^2 for z = 1+2p', expand((1+p)**4-((1+2*p)+p**2)**2)==0)
ok('3.4: (z+3e)(z^2+2zp^2) - (z^3+3z^2e+2z^2p^2) = 6 e z p^2', expand((z+3*e)*(z**2+2*z*p**2)-(z**3+3*z**2*e+2*z**2*p**2)-6*e*z*p**2)==0)
x=symbols('x'); q=lambda y:1+y+y**2+y**3+y**4
ok('rho^5 - 1 = x q(rho)', expand((1+x)**5-1-x*q(1+x))==0)
# identity (3.5) for random finite distributions with mean 1, exact arithmetic
random.seed(4); c,k=F(3538,10000),F(983,100)
def psi(y): return 60*c-3-2*(y-1)-42*c*(1-q(y)/18)**2-k*(F(9,64)*(1+y)**2+F(7,64)*(1+y-q(y)/6)**2)
good=True
for _ in range(50):
    r=[F(random.randint(55,180),100) for _ in range(6)]; w=[F(random.randint(1,30)) for _ in r]; W=sum(w); w=[a/W for a in w]; mu=sum(a*b for a,b in zip(w,r)); r=[a/mu for a in r]
    E=lambda f: sum(a*f(y) for a,y in zip(w,r))
    n=E(lambda y:(y-1)**2); E1=E(lambda y:(y-1-(y**5-1)/18)**2); E2=E(lambda y:(y**2-1-(y**5-1)/6)**2)
    X=n+c*(20*n-14*E1); Y=E(lambda y:y**3)-1; Z=k*(F(9,64)*E(lambda y:(y**2-1)**2)+F(7,64)*E2)
    good&= Y==3*n+E(lambda y:(y-1)**3) and E(lambda y:y*y)==1+n and 3*X-2*Y-Z==E(lambda y:(y-1)**2*psi(y))
ok('(3.5) and Y, mu for 50 random distributions', good)
Q=sqrt(R(10,3)); ok('Remark 1: (Q-1)^2/(4Q) < 0.094; 1+21*0.094/3 < 1.66', bool((Q-1)**2/(4*Q)<R(94,1000)) and 1+R(21)*R(94,1000)/3<R(166,100))
fine=[F(547,1000)+F(i,1000) for i in range(0,1280)]
ok('Remark 1: 6+2(t-1)+k(9/64)(1+t)^2+k(7/64)(1+t-q/6)^2 < 21 (grid)', max(6+2*(y-1)+k*F(9,64)*(1+y)**2+k*F(7,64)*(1+y-q(y)/6)**2 for y in fine)<21)
