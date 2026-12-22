# Symbolic check of the identities used in Sections 9.2, 9.3 and 9.5.
import sympy as sp
y,d,l,mu,al,be,w,r0,q0,s,Y,t = sp.symbols('y d lambda mu alpha beta w rho0 q0 varsigma Y t')
a,b,W = sp.Function('a')(y),sp.Function('b')(y),sp.Function('W')(y)
nat = lambda g: g-y*sp.diff(g,y)
print('a^n b^n=(ab)^n+y^2a\'b\':', sp.simplify(nat(a)*nat(b)-nat(a*b)-y**2*sp.diff(a,y)*sp.diff(b,y))==0)
print('((1-y^2)W/2)^n:', sp.simplify(nat((1-y**2)*W/2)-(1+y**2)*W/2+y*(1-y**2)*sp.diff(W,y)/2)==0)
Es=(1-y**2)*sp.diff(a,y)*sp.diff(b,y)/2-(d-2)*a*b/2
ode=sp.expand(-2*(nat(Es)+(d-2)*nat(a)*nat(b)/2))
w1=sp.diff(a,y)*sp.diff(b,y)
print('ODE for w=a\'b\':', sp.simplify(ode-(y*(1-y**2)*sp.diff(w1,y)-(1+(d-1)*y**2)*w1))==0)
ws=y*(1-y**2)**(-d/2)
# (simplify does not reduce the symbolic power by itself, so the logarithmic derivative is compared)
ld=sp.cancel(sp.together(sp.expand_log(sp.log(y),force=True).diff(y)-d/2*sp.log(1-y**2).diff(y)))
print('log-derivative of y(1-y^2)^(-d/2) is (1+(d-1)y^2)/(y(1-y^2)):', sp.cancel(ld-(1+(d-1)*y**2)/(y*(1-y**2)))==0)
yy=sp.Rational(3,7)
print('direct values for d=3,4,5,8 at y=3/7:', [sp.simplify((y*(1-y**2)*sp.diff(ws,y)-(1+(d-1)*y**2)*ws).subs({d:D}).subs(y,yy))==0 for D in (3,4,5,8)])
e=sp.symbols('e')
for i,j in [(1,1),(1,2),(2,3),(3,1)]:
    xi=lambda T: e*((2*i+1)*al*l*T**(2*i)+(2*j+1)*be*mu*T**(2*j))
    eta=lambda T: e*(i*al*l*T**(2*i+1)+j*be*mu*T**(2*j+1))
    th=lambda T: e*(al*l*T**(2*i+1)+be*mu*T**(2*j+1))
    T=w
    for _ in range(3): T=sp.series(sp.expand(w-xi(T)/q0),e,0,3).removeO()
    lhs=sp.series(sp.expand(-r0*q0*T**2-4*r0*eta(T)),e,0,3).removeO()
    rhs=-r0*q0*w**2+2*r0*th(w)-r0/q0*xi(w)**2
    print('bracket of (9.9), i=%d j=%d:'%(i,j), sp.simplify(sp.expand(lhs-rhs))==0)
# derivative of Psi in r^2 at r=0
R,E0,E2,Pa,Z0,Z2=sp.symbols('R E0 E2 eta Z0 Z2')   # R=r^2, E''(0)=E2
P=E0-R*E2*t**2/2-2*R*Pa
Psi=(1-R*t**2)*P**2-(1-R)*(s-Z0-R*Z2)**2
print('d Psi/d r^2:', sp.simplify(sp.diff(Psi,R).subs(R,0)-(-E0*(E0+E2)*t**2-4*E0*Pa+(s-Z0)**2+2*(s-Z0)*Z2))==0)
G=lambda D,rho,om: sum(sp.binomial(D-1,2*k)*rho**(D-1-2*k)*om**k for k in range(0,(D-1)//2+1))
rho,om,o=sp.symbols('rho omega o')
for D in (3,4,5,6,7):
    q=sp.simplify((sp.diff(G(D,rho,om),om)/sp.diff(G(D,rho,om),rho)).subs({om:0,rho:1}))
    ok=sp.expand((rho+o)**(D-1)+(rho-o)**(D-1)-2*G(D,rho,o**2))==0
    print('d=%d: even part identity %s, quotient at (1,0) = %s, (d-2)/2 = %s'%(D,ok,q,sp.Rational(D-2,2)))
