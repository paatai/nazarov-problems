# Curated by Paata Ivanisvili
# Own exact check of the identities of the paper constant-maximal-sections-su4 (written without looking at check_identities.py)
import sys; sys.path.insert(0,'/tmp/py')
from sympy import *
X,Y,Z,t,p,z,g=symbols('X Y Z t p z gamma',real=True)
x=[(X+Y+Z)/2,(X-Y-Z)/2,(-X+Y-Z)/2,(-X-Y+Z)/2]
ok=lambda name,e: print('OK ' if simplify(e)==0 else 'FALSE',name)
ok('(2.1) sum = 0',sum(x)); ok('(2.1) orthonormal',sum(a*a for a in x)-X**2-Y**2-Z**2)
Pi=prod(x[i]-x[j] for i in range(4) for j in range(i+1,4)); PiF=(X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2)
ok('(2.2)',expand(Pi-PiF)); ok('Delta Pi = 0',sum(diff(PiF,v,2) for v in (X,Y,Z))); ok('tr x^3 = 3XYZ',expand(sum(a**3 for a in x)-3*X*Y*Z))
U=lambda a,b:(a**2-b**2)*(a**3-b**3)*b**2          # Upsilon(a,b) for a>=b>=0
Us=U(X,Y)+U(Y,Z)-U(X,Z); G=cancel(Us/PiF); Q=Y**4+Y**3*Z+Y**2*Z**2+Y*Z**3+Z**4
ok('(3.6)',together(X-G-Y**2*Z**2/((X+Y)*(X**2-Z**2))-Q/((Y+Z)*(X**2-Z**2))))
Q1=((3*Y+Z)**4+(Y+3*Z)**4)/144+(Y+Z)**4/24+Rational(2,9)*(Y**4+Z**4)
ok('Q = Q1+(Y^4+Z^4)/6',expand(Q-Q1-(Y**4+Z**4)/6))
ok('(3.8)',together(X-G-((Y+Z)**4+(Y-Z)**4)/(12*(X+Y)*(X-Z)*(X+Z))-(Y**4+Z**4)/(6*(X+Y)*(X+Z)*(Y+Z))-Q1/((Y+Z)*(X-Z)*(X+Z))))
# general gamma of Section 7(1)
Ug=lambda a,b:(a**2-b**2)*(a**3-g*b**3)*b**2; Gg=cancel((Ug(X,Y)+Ug(Y,Z)-Ug(X,Z))/PiF)
ok('gamma family',together(X-Gg-((Y+Z)**4+(Y-Z)**4)/(12*(X+Y)*(X-Z)*(X+Z))-(Y**4+Z**4)/(6*(X+Y)*(X+Z)*(Y+Z))-(g*Q-(Y**4+Z**4)/6)/((Y+Z)*(X-Z)*(X+Z))))
H=Matrix([[g-Rational(1,6),g/4,g/6],[g/4,g/6,g/4],[g/6,g/4,g-Rational(1,6)]]); print('Hankel determinant',factor(H.det()))
# mean value
b=(1-2*p**2)**2*(572*p**2*(1-p**2)-32); A=integrate(expand(p**2*(1-p**2)*b),(p,0,1/sqrt(2))); B=integrate(expand((1-p**2)**2*b),(p,1/sqrt(2),1))
print('A =',nsimplify(simplify(A)),' B =',nsimplify(simplify(B)),' J =',simplify(A-B),float(A-B),' A/B =',float(A/B)); ok('J',A-B-Rational(64,63)+26*sqrt(2)/105)
c=symbols('c'); I10=integrate(cos(z)**10,(z,-pi/2,pi/2)); s2=symbols('s2')
E=integrate(expand((cos(z)**14*s2/4+cos(z)**10-3*cos(z)**12+2*cos(z)**14)),(z,-pi/2,pi/2)); ok('zeta integral',E-I10/672*(143*s2-32))
# operator on |sin|^5
th=symbols('theta'); f=sin(th)**5
for a in (1,9,25): f=diff(f,th,2)+a*f
ok('(d^2+1)(d^2+9)(d^2+25) sin^5 = 0',simplify(f)); print('jump of the 5th derivative:',2*diff(sin(th)**5,th,5).subs(th,0))
for k in (0,2,4,6,8): ok(f'a_{k}',integrate(sin(th)**5*cos(k*th),(th,0,pi))/pi-Rational(240)/pi/((1-k**2)*(9-k**2)*(25-k**2)))
print('24*12/240 =',Rational(24*12,240),'; 7!/1! =',factorial(7))
