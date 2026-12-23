# Symbolic checks for A = x^4, q = 0 (Theorem 3).  u_n = p_n^2.
from sympy import *
u=symbols('u0:8',positive=True)
# trace densities for q=0 (closed walks)
def dens(n):
    a,b,c=u[n],u[n+1],u[n+2]
    t2=2*a; t4=2*a**2+4*a*b; t6=2*a**3+6*a**2*b+6*a*b**2+6*a*b*c
    return t6/6-t4/2-t2-2*log(a)+Rational(5,3)
# check of the walk counts by brute force on a periodic matrix (period 5)
import itertools
N=9
P=symbols('P0:%d'%N,positive=True)
J=zeros(N,N)
for i in range(N):
    J[i,(i+1)%N]+=P[i]; J[(i+1)%N,i]+=P[i]
J2=J*J; J4=(J2*J2).applyfunc(expand); J6=(J4*J2).applyfunc(expand)
U=[p**2 for p in P]
s2=sum(2*U[i] for i in range(N)); s4=sum(2*U[i]**2+4*U[i]*U[(i+1)%N] for i in range(N))
s6=sum(2*U[i]**3+6*U[i]**2*U[(i+1)%N]+6*U[i]*U[(i+1)%N]**2+6*U[i]*U[(i+1)%N]*U[(i+2)%N] for i in range(N))
print('tr J^2,J^4,J^6 ok:',expand(J2.trace()-s2)==0,expand(J4.trace()-s4)==0,expand(J6.trace()-s6)==0)
# Phi for A=x^4
z,x=symbols('z x')
A=x**4
q=cancel((A-A.subs(x,z))/(x-z))
w=sqrt(4-x**2)/pi
mom={k:integrate(x**k*w,(x,-2,2)) for k in range(0,5)}
q=Poly(expand(q),x)
I=sum(c*mom[k[0]] for k,c in q.terms())
print("Phi' =",expand(z**5-I),' a =',mom[4])
# E2: energy per site of the 2-periodic matrix (u,v)
a,b=symbols('a b',positive=True)
E2=lambda a,b: Rational(1,2)*((a**3+b**3)/3+3*a*b*(a+b)-(a+b)**2-2*a*b-2*(a+b)-2*log(a)-2*log(b)+Rational(10,3))
# identity: dens(n) = E2(u_n,u_{n+1}) - (1/2) u_{n+1}(u_{n+2}-u_n)^2 + (coboundary)
diff_=dens(0)-(E2(u[0],u[1])-Rational(1,2)*u[1]*(u[2]-u[0])**2)
# coboundary candidate G(u0,u1)-G(u1,u2)
G=lambda a,b: a**3/6 - a**2/2 - a - log(a) + Rational(0) + a*b**2*Rational(-1,2)*(-1)
d=simplify(expand_log(expand(diff_),force=True))
print('dens - [E2 - 1/2 u1 (u2-u0)^2] =',d)
W,C=symbols('W C')
e=E2((1+W-C)**2,(1+W+C)**2)
t=symbols('t')
ser=series(expand_log(e.subs({W:t**3*W,C:t*C}),force=True),t,0,9).removeO()
print('E2 with W~t^3, C~t:',factor(simplify(ser)))
ser2=series(expand_log(e.subs({W:t*W,C:t*C}),force=True),t,0,7).removeO()
print('E2 Taylor to total degree 6:',collect(expand(simplify(ser2)),t))
